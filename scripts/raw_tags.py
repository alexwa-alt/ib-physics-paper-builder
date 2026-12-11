"""The "raw" tagging layer: one verbose, syllabus-independent description of every question.

Why a separate layer? The IB syllabus has changed (2016 guide, 2025 guide, earlier ones). If the AI is asked
only "which 2025 objective is this?", a later change of mind (or an older era) means paying for the AI again.
So the AI describes the PHYSICS once, in detail, and ordinary code (scripts/derive_tags.py) works out the
syllabus views afterwards. Changing a mapping file then costs nothing.

This module holds:
  * the schema (pydantic = a Python library that checks the shape of data; every AI answer goes through it)
  * validate_raw(): turns one AI answer into a clean record, or says why it is unusable
  * the storage format: tagging/raw/<bank>.jsonl ("JSON Lines": one JSON record per line, easy to append to)
  * instructions(): the prompt text, with a version number so old and new answers are never confused

Nothing here calls an AI.
"""
import hashlib
import json
import re
from pathlib import Path
from typing import List, Literal, Optional

from pydantic import BaseModel, Field, ValidationError, field_validator

ROOT = Path(__file__).resolve().parent.parent
RAW_DIR = ROOT / "tagging" / "raw"
PROMPT_VERSION = 2          # raise this whenever instructions() changes meaning; old answers keep their number

COMMAND_TERMS = [           # the IB command terms (glossary in the subject guide), lower case
    "annotate", "calculate", "comment", "compare", "compare and contrast", "construct", "contrast", "deduce",
    "define", "derive", "describe", "determine", "discuss", "distinguish", "draw", "estimate", "evaluate",
    "explain", "identify", "justify", "label", "list", "measure", "outline", "plot", "predict", "show",
    "sketch", "solve", "state", "suggest", "sum up", "other"]
MATHS = ["arithmetic", "algebra", "trigonometry", "logs_exponentials", "vectors", "calculus",
         "graph_gradient_or_area", "estimation", "uncertainty_propagation", "statistics"]
SKILLS = ["readings", "tables", "graphs", "calculations", "uncertainties", "conclusions", "planning",
          "precautions"]                          # same ids as `skills:` in config.yaml
MCQ_TYPES = ["calculation", "graph_or_diagram", "conceptual", "practical"]
Coverage = Literal["full", "partial", "none"]

# Code shapes. Which guide uses which is set in eras.yaml (`codes:`). Objective ids as the IB prints them: theme letter, topic, optional objective number: "A.2", "A.2.3".
CURRENT_CODE = re.compile(r"^[A-E]\.[1-9]\d?(\.\d{1,2})?$")
# Old (2016) ids: core/AHL topic "2.1" or "10.2", option "A.2" / "D.4" (options A-D). Earlier eras reuse this shape.
OLD_CODE = re.compile(r"^(\d{1,2}\.\d{1,2}|[A-G]\.\d{1,2})$")
OLD_DEEP = re.compile(r"^(\d{1,2}\.\d{1,2}|[A-G]\.\d{1,2})(\.\d{1,2})+$")      # 7.1.5 -> 7.1: only the topic is kept
SLUG = re.compile(r"^[a-z][a-z0-9_]{2,47}$")


def as_list(v):
    """Models sometimes send a single string, null, or a comma/semicolon-separated string instead of a list."""
    if v is None or v == "":
        return []
    if isinstance(v, str):
        return [x.strip() for x in re.split(r"[;\n]", v) if x.strip()]
    if isinstance(v, (list, tuple)):
        return [x if isinstance(x, str) else str(x) for x in v if x not in (None, "")]
    return [str(v)]


def slug(text):
    """'Simple harmonic motion' -> 'simple_harmonic_motion'. Open vocabulary, but always the same spelling rules."""
    s = re.sub(r"[^a-z0-9]+", "_", str(text).lower()).strip("_")
    return s[:48].rstrip("_")


class Link(BaseModel):
    """How a question (or one part of it) relates to one learning objective or topic of ONE syllabus guide."""
    code: str
    coverage: Coverage = "full"      # full: the objective is what is tested; partial: some of it / needs more;
    confidence: float = Field(0.7, ge=0, le=1)     # none: nearest objective, but the question is not really in it
    note: str = ""

    @field_validator("note", mode="before")
    @classmethod
    def _note(cls, v):
        return "" if v is None else str(v)

    @field_validator("code")
    @classmethod
    def _code(cls, v):
        return str(v).strip().upper()


def guide_formats():
    """{guide id: compiled code pattern}, from tagging/mapping/eras.yaml (`codes: current` = Theme letters, else old)."""
    import yaml
    eras = yaml.safe_load((ROOT / "tagging" / "mapping" / "eras.yaml").read_text(encoding="utf-8"))["eras"]
    return {e["id"]: CURRENT_CODE if e["codes"] == "current" else OLD_CODE for e in eras}


def clean_links(links):
    """Validate a {guide id: [link, ...]} dict. Unknown guides and links with codes that are not objective ids
    (such as "Tool 3", the skills sections) are dropped rather than failing the whole question."""
    formats = guide_formats()
    out = {}
    for guide, items in (links or {}).items():
        if guide not in formats:
            continue
        seen = {}
        for item in items:
            try:
                l = item if isinstance(item, Link) else Link.model_validate(item)
            except ValidationError:
                continue
            if formats[guide] is OLD_CODE and OLD_DEEP.match(l.code):
                l = l.model_copy(update={"code": ".".join(l.code.split(".")[:2])})
            if not formats[guide].match(l.code):
                continue
            seen.setdefault(l.code, l)
        out[guide] = list(seen.values())
    return out


class Part(BaseModel):
    """One part of a structured question, e.g. (b)(ii). MCQs have no parts."""
    label: str = Field(min_length=1, max_length=20)
    marks: Optional[int] = Field(None, ge=0, le=40)
    command_term: str = "other"
    skills: List[str] = []
    concepts: List[str] = []
    links: dict = {}                 # {guide id: [Link]}, see clean_links
    needs_data_booklet: bool = False

    @field_validator("links")
    @classmethod
    def _links(cls, v):
        return {g: [l.model_dump() for l in ls] for g, ls in clean_links(v).items()}

    @field_validator("command_term")
    @classmethod
    def _ct(cls, v):
        v = str(v).strip().lower()
        return v if v in COMMAND_TERMS else "other"

    @field_validator("concepts", "skills", mode="before")
    @classmethod
    def _lists(cls, v):
        return as_list(v)

    @field_validator("concepts")
    @classmethod
    def _concepts(cls, v):
        return list(dict.fromkeys(s for s in (slug(c) for c in v) if SLUG.match(s)))[:6]


class RawTags(BaseModel):
    text: str = ""                   # multiple choice only: plain-text transcription of the stem and options A-D
    summary: str = Field(min_length=10, max_length=900)     # a short plain-text restatement of the question
    concepts: List[str] = Field(min_length=1)   # fine-grained physics ideas, open vocabulary
    keywords: List[str] = []
    context: str = ""                # real-world setting, e.g. "satellite orbit", "photocell", "ski jump"
    maths: List[str] = []
    formulas: List[str] = []         # as words or symbols: "F = ma", "E = hf"
    difficulty: int = Field(ge=1, le=3)
    difficulty_reason: str = ""
    mcq_type: Optional[str] = None
    option: Optional[str] = None     # Paper 3 option letter(s)
    needs_data_booklet: bool = False
    parts: List[Part] = []
    links: dict = {}                 # {guide id: [Link]}: question-level (the union of the parts' links is fine)
    syllabus_notes: str = ""         # anything unusual: "uses a topic dropped from the current guide"
    unreadable: bool = False         # the scan could not be read; tags are then not trusted

    @field_validator("concepts", "keywords", "formulas", "maths", mode="before")
    @classmethod
    def _lists(cls, v):
        return as_list(v)

    @field_validator("concepts")
    @classmethod
    def _concepts(cls, v):
        out = list(dict.fromkeys(s for s in (slug(c) for c in v) if SLUG.match(s)))
        if not out:
            raise ValueError("no usable concept")
        return out[:10]

    @field_validator("links", mode="before")
    @classmethod
    def _links_dict(cls, v):
        return v if isinstance(v, dict) else {}

    @field_validator("summary", mode="before")
    @classmethod
    def _summary(cls, v):
        return str(v or "").strip()[:900]

    @field_validator("text", mode="before")
    @classmethod
    def _transcript(cls, v):
        return "" if v is None else str(v).strip()[:3000]

    @field_validator("context", "difficulty_reason", "syllabus_notes", mode="before")
    @classmethod
    def _text(cls, v):
        return "" if v is None else str(v)

    @field_validator("links")
    @classmethod
    def _links(cls, v):
        return {g: [l.model_dump() for l in ls] for g, ls in clean_links(v).items()}

    @field_validator("keywords", "formulas")
    @classmethod
    def _short(cls, v):
        return [str(x).strip()[:80] for x in v if str(x).strip()][:12]

    @field_validator("maths")
    @classmethod
    def _maths(cls, v):
        return [m for m in dict.fromkeys(slug(x) for x in v) if m in MATHS]

    @field_validator("mcq_type")
    @classmethod
    def _mt(cls, v):
        return v if v in MCQ_TYPES else None


def repair_parts(item):
    """Fix the two slips that cost whole answers: a part with a blank label gets "(a)", "(b)" ... by position, and a
    structured question with no parts at all (a one-part question) gets a single part "(a)" carrying the question's
    concepts. Nothing else about the answer is touched."""
    item = dict(item)
    parts = [dict(p) for p in (item.get("parts") or []) if isinstance(p, dict)]
    for i, p in enumerate(parts):
        if not str(p.get("label") or "").strip():
            p["label"] = f"({chr(97 + i % 26)})"
    if not parts:
        parts = [{"label": "(a)", "concepts": item.get("concepts") or []}]
    item["parts"] = parts
    return item


def validate_raw(item, kind):
    """(record, None) for a usable AI answer, or (None, reason). `kind` is the bank kind: mcq or structured."""
    if not isinstance(item, dict):
        return None, "answer is not an object"
    if kind != "mcq":
        item = repair_parts(item)
    try:
        rec = RawTags.model_validate(item)
    except ValidationError as e:
        err = e.errors()[0]
        return None, f"{'.'.join(str(p) for p in err['loc'])}: {err['msg']}"
    if kind == "mcq":
        if rec.mcq_type is None:
            return None, "mcq_type missing or not one of the allowed types"
        rec.parts = []
    elif not rec.parts:
        return None, "a structured question needs at least one part"
    return rec.model_dump(), None


# ------------------------------------------------------------------ storage
def raw_path(bank_id):
    return RAW_DIR / f"{bank_id}.jsonl"


def append_rejected(bank_id, qid, reason, answer, path=None):
    """Keep an answer that failed the checks (with the reason) so the checks can be tuned without paying again."""
    path = Path(path) if path else RAW_DIR / f"{bank_id}.rejected.jsonl"
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps({"id": qid, "reason": reason, "answer": answer}, ensure_ascii=False,
                           separators=(",", ":")) + "\n")


def load_raw(bank_id, path=None):
    """{question id: newest record}. Later lines win, so a re-run simply appends."""
    path = Path(path) if path else raw_path(bank_id)
    out = {}
    if path.exists():
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.strip():
                rec = json.loads(line)
                out[rec["id"]] = rec
    return out


def append_raw(bank_id, qid, tags, *, model, syllabus_fingerprint="", raw_answer=None, path=None, now="", usage=None,
               variant="full"):
    """Add one record. The AI's original answer is kept verbatim in `raw_answer` so nothing is ever lost."""
    path = Path(path) if path else raw_path(bank_id)
    path.parent.mkdir(parents=True, exist_ok=True)
    rec = {"id": qid, "prompt_version": PROMPT_VERSION, "variant": variant, "model": model, "when": now,
           "syllabus": syllabus_fingerprint, "tags": tags, "raw_answer": raw_answer, "usage": usage}
    with path.open("a", encoding="utf-8") as f:
        f.write(json.dumps(rec, ensure_ascii=False, separators=(",", ":")) + "\n")
    return rec


def fingerprint(*paths):
    """Short hash of the syllabus files the AI was shown, so a changed guide is noticed later."""
    h = hashlib.sha256()
    for p in paths:
        p = Path(p)
        if p.exists():
            h.update(p.read_bytes())
    return h.hexdigest()[:12]


# ------------------------------------------------------------------ prompt
def instructions(guides, era_note="", lean=False):
    """The text the AI is given with the question images. `guides` = {guide id: description}, the guides it is shown
    (usually the current guide plus the one in force when the question was set).
    (Wording is reviewed on a pilot of ~30 questions first.)"""
    listing = "\n".join(f'  - "{g}": {d}' for g, d in guides.items())
    full = f"""You are describing IB Physics exam questions for a question bank. Do NOT assume which syllabus applies:
the question may come from any year, and the syllabus has changed over time. First describe the physics itself,
then relate it to the syllabus guides you are given.
{era_note}
For each question return one JSON object with these fields:
- summary: 1-3 sentences restating what the question asks, in plain text (describe diagrams in [square brackets]).
- concepts: 1-10 short fine-grained physics ideas in snake_case, e.g. "terminal_velocity", "photoelectric_effect",
  "capacitor_discharge". Be specific; reuse a name you have already used for the same idea. Not syllabus codes.
- keywords: up to 12 words or phrases a teacher might search for.
- context: the real-world setting if any ("satellite orbit", "ski jump"), else "".
- maths: any of {MATHS}.
- formulas: the equations needed, e.g. "v = u + at".
- difficulty: 1 (recall / one step), 2 (several steps), 3 (demanding: unfamiliar context or long reasoning).
- difficulty_reason: one sentence.
- needs_data_booklet: true if a data booklet value or formula is needed.
- links: an object keyed by guide id, for these guides:
{listing}
  Each value is a list of {{"code": "...", "coverage": "full"|"partial"|"none", "confidence": 0-1, "note": "..."}}.
  Use each guide's own code style (Themes A-E give "A.2" or "A.2.3"; older guides give topics such as "2.1" or
  options such as "D.4"). "full" = the objective is what is being tested; "partial" = only some of what is needed is
  in it; "none" = that guide does not include the topic (give the nearest code anyway).
- syllabus_notes: anything unusual.
- unreadable: true only if the scan cannot be read.
Multiple-choice questions also need mcq_type: one of {MCQ_TYPES}, and text: a plain-text transcription of the question
stem and the options A to D, one per line (write superscripts as ^, as in m s^-2; describe a diagram or graph briefly
in [square brackets]). Structured questions need no text.
Structured questions also need parts: a list with one entry per part, e.g. (a)(i), each with label, marks,
command_term (one of {COMMAND_TERMS}), skills (any of {SKILLS}), concepts, and links (as above).
Paper 3 questions also give option (the option letter, e.g. "B").
Return {{"results": [{{"id": ..., ...}}]}}, one entry per question, using the ids given."""
    if not lean:
        return full
    # Lean variant: the same fields minus the ones that only cost output tokens (every output token costs 5x an input
    # token). Link notes and the difficulty reason were never used by the site; part links replace question-level links.
    return full + """

Keep the answer compact (it is read by a program, not a person):
- Leave out difficulty_reason, and leave "note" out of every link.
- summary: at most two short sentences. keywords: at most 6. concepts: at most 6 per question and 3 per part.
- Structured questions: give links only inside each part, and none at the top level.
- Give a link only when you are fairly sure of it; at most 3 per guide per part."""
