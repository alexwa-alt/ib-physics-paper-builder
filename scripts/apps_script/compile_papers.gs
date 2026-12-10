/**
 * Compile the IB Physics past papers in Google Drive into a few big "super PDFs" for the question bank.
 *
 * HOW TO USE (Google Apps Script, https://script.google.com):
 *   1. New project > paste this whole file in > save.
 *   2. Edit CONFIG_ALL below if needed (folder IDs are already filled in; set outputFolderId to a Drive folder you
 *      can write to, or leave it blank to save in My Drive).
 *   3. TRY ONE SESSION FIRST: choose the function  compileTrial  in the toolbar > Run. Approve the permissions the
 *      first time. It makes  ib_trial.pdf  from CONFIG_ALL.trial (default: Standard Level, 2024 May). Open it and check
 *      the divider pages look right. Check View > Logs for anything skipped or unrecognised.
 *   4. FOR EVERYTHING: choose  compileAll  > Run. Apps Script stops any run after 6 minutes, so compileAll stops itself
 *      at about 4, saves what it has, and tells you to run it again. It remembers what is done (in "script
 *      properties", the script's own saved notes), so keep pressing Run until the log says ALL DONE.
 *      Run  resetCompileAll  first if you want to start over.
 *   5. Download all  ib_physics_compiled_part*.pdf  and attach them to ONE release of the private GitHub repo
 *      (see the README, "Adding a subject's PDFs").
 *
 * WHAT IT DOES
 *   - Walks each level's folder and its session sub-folders ("2024 May Examination Session", ...).
 *   - Recognises IB file names such as  Physics_paper_2__TZ1_SL_markscheme.pdf  /  Physics_paper_1_SL.pdf
 *     (one or two underscores, with or without TZ1/TZ2, question paper or markscheme). The session comes from the
 *     folder name, because the file names do not contain it.
 *   - SKIPS translated copies (e.g. _French) because they duplicate the English paper. The log counts them.
 *   - Logs any PDF whose name it does not recognise (a data booklet, say) instead of silently dropping it.
 *   - Orders papers oldest first, May before November, then Paper 1, 1A, 1B, 2, 3, then TZ1, TZ2, TZ3; each question paper is
 *     followed by its own markscheme.
 *   - Puts a SECTION page before each group ("Standard Level (SL) / Paper 2") and a SOURCE FILE divider page before
 *     every file, with an ID in plain text, e.g.  ibphys_sl_2024may_qp_p2tz1 , so the ingest scripts can tell where
 *     each paper starts and stops. ID pattern:  ibphys_<sl|hl>_<year><may|nov>_<qp|ms>_p<paper, e.g. 2 or 1a>[tz1|tz2|tz3]
 *
 * pdf-lib is a free PDF library. Apps Script cannot merge PDFs by itself, so this file downloads pdf-lib from a CDN
 * (a public file host) each time it runs. If your school network or Google blocks that, the log will say so.
 */

const CONFIG_ALL = {
  jobs: [
    { level: "sl", name: "Standard Level", folderId: "1_AKHcV8GOMJChGeNI8IIGA_vCU8Hf_xI" },
    { level: "hl", name: "Higher Level",   folderId: "1YGqCBaCIEBmCCZI1eAT75fMq5feP1HA1" },
  ],
  components: ["1", "1A", "1B", "2", "3"],   // Paper 1A/1B exist from the 2022 November session onwards
  outputFolderId: "",                  // blank = save in My Drive
  outputName: "ib_physics_compiled",   // -> ib_physics_compiled_part1.pdf ...
  maxPartMB: 20,                       // start a new file after this much input (Apps Script has little memory; lower it if a run fails)
  stopAfterSeconds: 240,               // leave time to save before Apps Script's 6 minute limit
  pdfLibUrl: "https://cdn.jsdelivr.net/npm/pdf-lib@1.17.1/dist/pdf-lib.min.js",
  trial: { level: "sl", session: "2024may" },   // used by compileTrial
};
const PAPER_TITLES = {
  "1": "Paper 1 - Multiple choice",
  "1A": "Paper 1A - Multiple choice",
  "1B": "Paper 1B - Data-based questions",
  "2": "Paper 2 - Structured questions",
  "3": "Paper 3 - Data, practical and options",
};

/** Several levels and papers into one set of files. Safe to run again: groups already saved are skipped. */
async function compileAll() {
  const started = Date.now();
  const props = PropertiesService.getScriptProperties();
  // done: groups (level + paper) completely saved. partial: files of the group in progress that are already saved.
  const state = Object.assign({ done: [], part: 1, partial: null }, JSON.parse(props.getProperty("compileAll") || "{}"));
  const PDFLib = loadPdfLib_();

  // every group = one level + one paper number, e.g. Standard Level Paper 2
  const groups = [];
  for (const job of CONFIG_ALL.jobs) {
    const files = collectFiles_(DriveApp.getFolderById(job.folderId), [], job.level, { skipped: [], unknown: [] }, true);
    for (const c of CONFIG_ALL.components) {
      const wanted = files.filter(f => f.component === c).sort(compareFiles_);
      const key = `${job.level}_paper${c}`;
      Logger.log("%s %s: %s PDFs (%s question papers, %s markschemes)", job.name, PAPER_TITLES[c], String(wanted.length),
                 String(wanted.filter(f => f.kind === "qp").length), String(wanted.filter(f => f.kind === "ms").length));
      const unpaired = findUnpaired_(wanted);
      if (unpaired.length) Logger.log("  WARNING: no partner file for: %s", unpaired.join(", "));
      if (wanted.length) groups.push({ key, job, c, wanted });
    }
  }

  let doc = null, bytesIn = 0, ids = [];
  let cur = null;               // the group being read: {key, saved: ids of its files that are in a saved part or in doc}
  let pendingDone = [];         // groups fully read into doc; they count as done once doc is saved
  const persist = () => props.setProperty("compileAll", JSON.stringify(state));
  const saveNow = async () => {
    if (!doc) return;
    const d = doc;
    doc = null; bytesIn = 0;                          // let the memory go before the (big) save
    await saveAll_(d, `${CONFIG_ALL.outputName}_part${state.part++}.pdf`, ids.length);
    ids = [];
    state.done.push(...pendingDone);
    pendingDone = [];
    // files of an unfinished group that are now safely saved (so a restart does not repeat them)
    state.partial = cur && cur.saved.length && state.done.indexOf(cur.key) < 0 ? { key: cur.key, ids: cur.saved.slice() } : null;
    persist();
  };
  const timeUp = () => (Date.now() - started) / 1000 > CONFIG_ALL.stopAfterSeconds;

  for (const g of groups) {
    if (state.done.indexOf(g.key) >= 0) { Logger.log("Already done: %s", g.key); continue; }
    const before = state.partial && state.partial.key === g.key ? state.partial.ids : [];
    const todo = g.wanted.filter(f => before.indexOf(f.id) < 0);
    cur = { key: g.key, saved: before.slice() };
    let section = before.length ? "continued" : "new";    // the section page to print before the next file
    for (const f of todo) {
      // start a new part only before a question paper, so a paper and its markscheme stay together
      if (doc && f.kind === "qp" && bytesIn > CONFIG_ALL.maxPartMB * 1048576) {
        await saveNow();
        section = "continued";
      }
      if (timeUp()) {
        await saveNow();
        Logger.log("STOPPED EARLY to stay inside Apps Script's time limit. Run compileAll again to carry on.");
        return;
      }
      if (!doc) { doc = await PDFLib.PDFDocument.create(); section = section || "continued"; }
      if (section) { await addSectionPage_(PDFLib, doc, g, section === "continued"); section = null; }
      const n = await appendFile_(PDFLib, doc, f);
      if (n) { bytesIn += n; ids.push(f.id); cur.saved.push(f.id); }
    }
    pendingDone.push(g.key);
    Logger.log("Read %s (%s files)", g.key, String(g.wanted.length));
  }
  await saveNow();
  Logger.log("ALL DONE. Parts saved: %s. Put every %s_part*.pdf in one GitHub release.", String(state.part - 1), CONFIG_ALL.outputName);
}

/** One session only (CONFIG_ALL.trial) into ib_trial.pdf, to check the result before the full run. Keeps no progress. */
async function compileTrial() {
  const t = CONFIG_ALL.trial;
  const job = CONFIG_ALL.jobs.filter(j => j.level === t.level)[0];
  if (!job) throw new Error("CONFIG_ALL.trial.level must be one of the levels in CONFIG_ALL.jobs.");
  const PDFLib = loadPdfLib_();
  const report = { skipped: [], unknown: [] };
  const files = collectFiles_(DriveApp.getFolderById(job.folderId), [], job.level, report, true)
    .filter(f => f.sessionKey === t.session).sort(compareFiles_);
  if (!files.length) throw new Error(`No recognised PDFs for ${t.level} ${t.session}. Session names look like "2024may" / "2019nov".`);
  const unpaired = findUnpaired_(files);
  if (unpaired.length) Logger.log("WARNING: no partner file for: %s", unpaired.join(", "));
  const doc = await PDFLib.PDFDocument.create();
  await addSectionPage_(PDFLib, doc, { job, c: "", wanted: files, title: `Trial: ${t.session}` }, false);
  let ids = 0;
  for (const f of files) if (await appendFile_(PDFLib, doc, f)) ids++;
  await saveAll_(doc, "ib_trial.pdf", ids);
}

/** Forget what compileAll has finished, so the next run starts from the beginning. */
function resetCompileAll() {
  PropertiesService.getScriptProperties().deleteProperty("compileAll");
  Logger.log("compileAll progress cleared.");
}

/** A page that says which level and paper the next files belong to. The ingest scripts ignore it; people read it. */
async function addSectionPage_(PDFLib, doc, g, continued) {
  const font = await doc.embedFont(PDFLib.StandardFonts.HelveticaBold);
  const page = doc.addPage([595, 842]);
  page.drawText("SECTION", { x: 60, y: 760, size: 14, font });
  page.drawText(`${g.job.name} (${g.job.level.toUpperCase()})`, { x: 60, y: 710, size: 30, font });
  page.drawText(g.title || PAPER_TITLES[g.c], { x: 60, y: 670, size: 20, font });
  page.drawText(continued ? "(continued from the previous file)"
                           : `${g.wanted.length} files in this section: each question paper, then its markscheme`,
                { x: 60, y: 640, size: 10, font });
}

async function saveAll_(doc, name, fileCount) {
  const bytes = await doc.save();
  // Signed-byte round trip: Utilities wants signed bytes, pdf-lib gives unsigned.
  const blob = Utilities.newBlob(Utilities.base64Decode(Utilities.base64Encode(bytes)), "application/pdf", name);
  const folder = CONFIG_ALL.outputFolderId ? DriveApp.getFolderById(CONFIG_ALL.outputFolderId) : DriveApp.getRootFolder();
  const out = folder.createFile(blob);
  Logger.log("Saved %s (%s MB, %s source files)\n%s", name, (bytes.length / 1048576).toFixed(1), String(fileCount), out.getUrl());
}

/** Append a divider page and then the file's pages. Returns bytes read, or 0 if the file was skipped. */
async function appendFile_(PDFLib, doc, f) {
  let src;
  try {
    const raw = f.file.getBlob().getBytes();
    const loaded = await quietWarnings_(() => PDFLib.PDFDocument.load(new Uint8Array(raw), { ignoreEncryption: true }));
    src = loaded.result;
    if (loaded.count) Logger.log("Note: %s had %s minor oddities in its PDF structure (ignored).", f.id, String(loaded.count));
    const font = await doc.embedFont(PDFLib.StandardFonts.HelveticaBold);
    const page = doc.addPage([595, 842]);
    page.drawText("SOURCE FILE", { x: 60, y: 760, size: 14, font });
    page.drawText(f.id, { x: 60, y: 720, size: 24, font });
    page.drawText(f.name.slice(0, 80), { x: 60, y: 690, size: 10, font });
    const pages = await doc.copyPages(src, src.getPageIndices());
    pages.forEach(p => doc.addPage(p));
    return raw.length;
  } catch (e) {
    Logger.log("SKIPPED %s (%s): %s", f.id, f.name, e);
    return 0;
  }
}

/* ---------- finding and naming files ---------- */

/**
 * Collect the recognised PDFs of one level under a folder. The session ("2024may") comes from the nearest folder
 * called "<year> <May|November> Examination Session". report.skipped / report.unknown count what was left out;
 * they are logged once at the end (top = true).
 */
function collectFiles_(folder, out, level, report, top, sessionKey) {
  const name = folder.getName();
  sessionKey = parseSession_(name) || sessionKey || null;
  const files = folder.getFilesByType(MimeType.PDF);
  while (files.hasNext()) {
    const file = files.next();
    const info = parseName_(file.getName());
    if (!info) { report.unknown.push(`${name}/${file.getName()}`); continue; }
    if (info.skip) { report.skipped.push(`${name}/${file.getName()}`); continue; }
    if (info.level !== level) { report.unknown.push(`${name}/${file.getName()} (level ${info.level} in a ${level} folder)`); continue; }
    if (!sessionKey) { report.unknown.push(`${name}/${file.getName()} (not inside a session folder)`); continue; }
    out.push(Object.assign({ file, name: file.getName() }, build_(info, sessionKey)));
  }
  const subs = folder.getFolders();
  while (subs.hasNext()) collectFiles_(subs.next(), out, level, report, false, sessionKey);
  if (top) {
    Logger.log("%s: %s recognised PDFs; %s translated copies skipped (e.g. French).", level.toUpperCase(),
               String(out.length), String(report.skipped.length));
    // desktop.ini and similar are not PDFs, so they never get here
    if (report.unknown.length) Logger.log("NOT RECOGNISED (left out): %s", report.unknown.join("; "));
  }
  return out;
}

/** "2024 May Examination Session" -> "2024may";  "2019 November Examination Session" -> "2019nov"; otherwise null */
function parseSession_(folderName) {
  const m = folderName.match(/^(\d{4})\s+(may|november|nov)\b/i);
  if (!m) return null;
  return m[1] + (m[2].toLowerCase() === "may" ? "may" : "nov");
}

/**
 * "Physics_paper_2__TZ1_SL_markscheme.pdf" -> {level:"sl", paper:"2" (or "1A"), tz:"tz1", kind:"ms"}
 * Any other word after the level (French, Spanish, ...) -> {skip:true}. Not a Physics paper at all -> null.
 */
function parseName_(name) {
  const m = name.match(/^Physics_paper_(\d[AB]?)_+(?:(TZ\d)_+)?(SL|HL)((?:_+[A-Za-z]+)*)\.pdf$/i);
  if (!m) return null;
  const rest = m[4].toLowerCase().split(/_+/).filter(Boolean);
  const isMs = rest.indexOf("markscheme") >= 0;
  if (rest.filter(w => w !== "markscheme").length) return { skip: true };   // a translated copy
  return { level: m[3].toLowerCase(), paper: m[1].toUpperCase(), tz: m[2] ? m[2].toLowerCase() : "", kind: isMs ? "ms" : "qp" };
}

function build_(info, sessionKey) {
  return { level: info.level, component: info.paper, kind: info.kind, tz: info.tz, sessionKey,
           year: parseInt(sessionKey.slice(0, 4), 10), term: sessionKey.slice(4) === "may" ? 0 : 1,
           id: `ibphys_${info.level}_${sessionKey}_${info.kind}_p${info.paper.toLowerCase()}${info.tz}` };
}

function compareFiles_(a, b) {
  return (a.year - b.year) || (a.term - b.term) || (a.component < b.component ? -1 : a.component > b.component ? 1 : 0) ||
         (a.tz < b.tz ? -1 : a.tz > b.tz ? 1 : 0) || (a.kind === b.kind ? 0 : a.kind === "qp" ? -1 : 1);
}

function findUnpaired_(files) {
  const have = new Set(files.map(f => f.id));
  return files.filter(f => !have.has(f.id.replace(/_(qp|ms)_/, f.kind === "qp" ? "_ms_" : "_qp_"))).map(f => f.id);
}

/* ---------- loading pdf-lib and waiting for its promises ---------- */

function loadPdfLib_() {
  // pdf-lib pauses now and then while reading big files, using setTimeout, which Apps Script doesn't have.
  // Running the callback straight away is all it needs.
  if (typeof setTimeout === "undefined") {
    globalThis.setTimeout = (fn) => { fn(); return 0; };
  }
  const code = UrlFetchApp.fetch(CONFIG_ALL.pdfLibUrl).getContentText();
  // The library attaches itself to the global object when run as a plain function.
  const lib = new Function(code + "\nreturn (typeof PDFLib !== 'undefined') ? PDFLib : this.PDFLib;")();
  if (!lib) throw new Error("Could not load pdf-lib from " + CONFIG_ALL.pdfLibUrl);
  return lib;
}

/** pdf-lib warns about small oddities inside some PDFs. They don't stop it, so they are counted per file. */
function quietWarnings_(fn) {
  const original = console.warn;
  let count = 0;
  console.warn = () => { count++; };
  return fn().finally(() => { console.warn = original; }).then(result => ({ result, count }));
}
