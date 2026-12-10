// Checks site/timing.js: the exam ratios, and that length -> size -> time agree. Called by tests/test_timing.py.
// Prints a JSON list of problems (empty when all is well).
import { createRequire } from "node:module";
import { fileURLToPath } from "node:url";
import { dirname, join } from "node:path";

const require = createRequire(import.meta.url);
const SITE = join(dirname(fileURLToPath(import.meta.url)), "..", "site");
const T = require(join(SITE, "timing.js"));
const problems = [];
const eq = (got, want, what) => { if (got !== want) problems.push(`${what}: got ${got}, expected ${want}`); };

const mcq = { key: "p2", kind: "mcq", focus: null, minutes_per_mark: null };
const p4 = { key: "p4", kind: "structured", focus: "theory", minutes_per_mark: 1.0 };
const p6 = { key: "p6", kind: "structured", focus: "practical", minutes_per_mark: 1.5 };
const bare = { key: "x", kind: "structured", focus: null, minutes_per_mark: null };

// The official papers, exactly (the figures in site/timing.js: IB Physics SL).
eq(T.minutesFor(mcq, 25), 45, "Paper 1A: 25 questions");
eq(T.minutesFor(p4, 0, 50), 90, "Paper 2: 50 marks");
eq(T.minutesFor(p6, 0, 20), 45, "Paper 1B: 20 marks");
eq(T.words(T.minutesFor(p4, 0, 50)), "1 hour 30 minutes", "Paper 2 in words");
// The same pace for other sizes, to the next 5 minutes.
eq(T.minutesFor(p4, 0, 25), 45, "Paper 2 pace: 25 marks");
eq(T.minutesFor(p6, 0, 10), 25, "Paper 1B pace: 10 marks");
eq(T.minutesFor(mcq, 10), 20, "Paper 1A pace: 10 questions");
eq(T.minutesFor(bare, 0, 20), 45, "a structured bank with no focus counts as practical");
eq(T.minutesFor(p4, 3, null), 55, "untagged questions are guessed at 10 marks each");
eq(T.minutesFor(mcq, 1), 5, "never less than 5 minutes");

// Mixed: sections are added before rounding, not rounded one by one. Balanced mix: 10 questions, 33 + 7 marks.
eq(T.minutesForSections([{ bank: mcq, count: 10 }, { bank: p4, count: 0, marks: 33 }, { bank: p6, count: 0, marks: 7 }]), 95,
   "balanced mix time");
eq(T.minutesForSections([{ bank: mcq, count: 20 }, { bank: p4, count: 0, marks: 25 }]), 85, "mixed total");

// Words.
eq(T.words(45), "45 minutes", "words 45");
eq(T.words(60), "1 hour", "words 60");
eq(T.words(80), "1 hour 20 minutes", "words 80");

// Balanced split: adds up to the total (to the nearest 5, at least 15), in fives, Paper 4 the biggest share.
for (const total of [10, 15, 20, 25, 30, 47, 60, 80, 100, 150, 300]) {
  const s = T.balancedSplit(total), want = Math.max(15, Math.round(total / 5) * 5);
  eq(s.p2 + s.p4 + s.p6, want, `balanced split of ${total} adds up`);
  if ([s.p2, s.p4, s.p6].some((n) => n < 5 || n % 5)) problems.push(`balanced split of ${total}: ${JSON.stringify(s)} not in fives`);
  if (want >= 30 && !(s.p4 >= s.p2 && s.p4 >= s.p6)) problems.push(`balanced split of ${total}: Paper 4 not the largest ${JSON.stringify(s)}`);
}
eq(JSON.stringify(T.balancedSplit(60)), JSON.stringify({ p2: 20, p4: 30, p6: 10 }), "balanced split of 60");

console.log(JSON.stringify({ problems }));
process.exit(problems.length ? 1 : 0);
