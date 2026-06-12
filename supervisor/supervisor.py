#!/usr/bin/env python3
"""
The Digital Margherita
======================

A pre-submission supervision pass for the thesis. It reads the master file and
returns the two things your supervisor reliably gives you:

  1. The obvious mistakes she catches on sight (mechanical, deterministic).
  2. The questions she will ask in the room (her recurring interrogation).

This is not a grammar checker and not a UX review. It encodes the feedback
corpus collected April to May 2026 (feedbacks/*.md, writings/feedback_may26_verbatim.md,
writings/second_half_diagnostic.md) so that the obvious catches happen here,
in private, before they happen in front of her.

Usage
-----
    python3 supervisor/supervisor.py [PATH] [options]

    PATH                 thesis markdown to read. Defaults to the newest
                         writings/*master*.md, falling back to writings/may22-master.md
    --brief              verdict, counts and blockers only
    --checks-only        only the mechanical catches, skip the interrogation
    --questions-only     only the interrogation, skip the mechanical catches
    --no-color           plain text, no ANSI
    -h, --help           this message

Exit codes
----------
    0   nothing critical: defensible to send
    1   critical blockers present (unwritten sections, message not landed)

The voice in this file is hers, reconstructed from your notes. Treat it the way
you would treat her: argue back where you have grounds, fix what you cannot defend.
"""

import os
import re
import sys
import glob

# --------------------------------------------------------------------------- #
# Severity model
# --------------------------------------------------------------------------- #

CRITICAL, HIGH, MEDIUM, LOW, INFO = "CRITICAL", "HIGH", "MEDIUM", "LOW", "INFO"
SEV_ORDER = {CRITICAL: 0, HIGH: 1, MEDIUM: 2, LOW: 3, INFO: 4}
SEV_RANK = {CRITICAL: 4, HIGH: 3, MEDIUM: 2, LOW: 1, INFO: 0}


class Finding:
    def __init__(self, severity, label, note, locations=None, sample=None):
        self.severity = severity
        self.label = label          # short headline
        self.note = note            # her reading of why it matters
        self.locations = locations or []   # list of "line N" or "§x.y (line N)"
        self.sample = sample        # optional illustrative snippet


# --------------------------------------------------------------------------- #
# Color
# --------------------------------------------------------------------------- #

class C:
    enabled = True

    @classmethod
    def setup(cls, want_color):
        cls.enabled = want_color and sys.stdout.isatty() and os.environ.get("NO_COLOR") is None

    @staticmethod
    def _w(code, s):
        return f"\033[{code}m{s}\033[0m" if C.enabled else s

    @staticmethod
    def red(s):    return C._w("31", s)
    @staticmethod
    def yellow(s): return C._w("33", s)
    @staticmethod
    def blue(s):   return C._w("34", s)
    @staticmethod
    def cyan(s):   return C._w("36", s)
    @staticmethod
    def green(s):  return C._w("32", s)
    @staticmethod
    def dim(s):    return C._w("2", s)
    @staticmethod
    def bold(s):   return C._w("1", s)
    @staticmethod
    def mag(s):    return C._w("35", s)


SEV_COLOR = {
    CRITICAL: C.red,
    HIGH:     C.yellow,
    MEDIUM:   C.blue,
    LOW:      C.dim,
    INFO:     C.dim,
}


# --------------------------------------------------------------------------- #
# Section parsing
# --------------------------------------------------------------------------- #

HEADING_RE = re.compile(r"^(#{1,4})\s+(.*\S)\s*$")
NUMBER_RE = re.compile(r"^(\d+(?:\.\d+)*)")

# Sections that are scaffolding, not thesis prose. Excluded from style detectors
# (dashes, oxford commas, ux vocabulary) so the convention legend, the table of
# contents and the bibliography do not generate noise.
BACKMATTER_TITLES = (
    "structure", "references", "notes on this md",
    "thesis: master working document",
)

# Factsheets (3.1-3.3) and the reparative-jobs summaries legitimately use the
# bold run-in pattern: they are specifications, not prose. The user's own rule.
BOLD_PATTERN_ALLOWED_PREFIXES = ("3.1", "3.2", "3.3", "3.5")


class Section:
    def __init__(self, level, number, title, head_line):
        self.level = level
        self.number = number       # "4.4.4" or None
        self.title = title         # without the number
        self.raw_title = title
        self.head_line = head_line # 1-based
        self.body_lines = []       # list of (lineno, text)
        self.chapter = None        # top-level chapter number as int, if any

    @property
    def words(self):
        return sum(len(t.split()) for _, t in self.body_lines)

    @property
    def body_text(self):
        return "\n".join(t for _, t in self.body_lines)

    @property
    def display(self):
        n = (self.number + " ") if self.number else ""
        return f"§{n}{self.title}".replace("§ ", "§") if self.number else self.title

    @property
    def is_backmatter(self):
        t = self.raw_title.strip().lower()
        return any(t == b or t.startswith("notes on this") for b in BACKMATTER_TITLES)


def parse_sections(lines):
    sections = []
    cur = None
    chapter = None
    for i, line in enumerate(lines, start=1):
        m = HEADING_RE.match(line)
        if m:
            hashes, title = m.group(1), m.group(2).strip()
            num_m = NUMBER_RE.match(title)
            number = None
            clean_title = title
            if num_m:
                number = num_m.group(1)
                clean_title = title[num_m.end():].lstrip(" .:-").strip()
            level = len(hashes)
            if level == 1 and number and number.isdigit():
                chapter = int(number)
            elif level == 1:
                # top-level non-numbered (Abstract, References...) resets chapter
                chapter = None
            sec = Section(level, number, clean_title, i)
            # chapter inheritance for subsections
            if number:
                try:
                    sec.chapter = int(number.split(".")[0])
                except ValueError:
                    sec.chapter = chapter
            else:
                sec.chapter = chapter
            sections.append(sec)
            cur = sec
        else:
            if cur is not None:
                cur.body_lines.append((i, line))
    return sections


def line_to_section_map(sections, total_lines):
    """Array index = lineno; value = Section (or None)."""
    arr = [None] * (total_lines + 2)
    for sec in sections:
        arr[sec.head_line] = sec
        for ln, _ in sec.body_lines:
            arr[ln] = sec
    return arr


# --------------------------------------------------------------------------- #
# Placeholder taxonomy (the user's own convention)
# --------------------------------------------------------------------------- #
#   [SECTION TBD ...]  reserved, outline-only: UNWRITTEN PROSE  -> blocker
#   [EVIDENCE GAP ...] open author task (e.g. citation check)   -> high
#   [FIGURE TBD ...]   image not yet placed                     -> medium

# Real placeholder markers are bold blockquote lines: `> **[SECTION TBD. ...]**`.
# Mentions of the tokens (the convention legend, prose, table cells) appear inside
# backticks, inside table rows, or without the bold brackets, and must not count.
_MARKER_RE = re.compile(r"\*\*\[\s*(SECTION TBD|FIGURE TBD|EVIDENCE GAP)", re.I)
_CODE_SPAN_RE = re.compile(r"`[^`]*`")


def marker_type(text):
    """Return SECTION TBD / FIGURE TBD / EVIDENCE GAP for a real marker line, else None."""
    if text.lstrip().startswith("|"):          # table row, never a real marker
        return None
    cleaned = _CODE_SPAN_RE.sub("", text)      # drop inline-code mentions (the legend)
    m = _MARKER_RE.search(cleaned)
    return m.group(1).upper() if m else None


def detect_unwritten_sections(sections):
    """[SECTION TBD] = a section that exists as a heading but is outline-only."""
    hits = []
    for sec in sections:
        if sec.is_backmatter:
            continue
        for ln, text in sec.body_lines:
            if marker_type(text) == "SECTION TBD":
                hits.append((sec, ln))
                break
    if not hits:
        return None
    locs = [f"{s.display}  (line {ln})" for s, ln in hits]
    return Finding(
        CRITICAL,
        f"{len(hits)} sections are still outline-only ([SECTION TBD])",
        "These have a heading and an outline but no written prose. This is the "
        "first thing I see when I open the file. It is also the exact shape of "
        "the complaint from May: the second half is thinner than the first. "
        "Every one of these sits in Chapter 4 or Chapter 5, which is where the "
        "positive proposition and the message are supposed to land. An outline "
        "is not a draft. Decide for each: write it tonight, or cut the heading "
        "so the gap does not announce itself.",
        locations=locs,
    )


def detect_evidence_gaps(sections):
    hits = []
    for sec in sections:
        if sec.raw_title.strip().lower() in ("structure",) or sec.raw_title.strip().lower().startswith("notes on this"):
            continue
        for ln, text in sec.body_lines:
            if marker_type(text) == "EVIDENCE GAP":
                snippet = re.sub(r"\s+", " ", text).strip()
                hits.append((sec, ln, snippet))
    if not hits:
        return None
    locs = []
    for s, ln, snip in hits:
        short = snip[:130] + ("..." if len(snip) > 130 else "")
        locs.append(f"{s.display}  (line {ln}): {short}")
    return Finding(
        HIGH,
        f"{len(hits)} open evidence gaps ([EVIDENCE GAP]) still in the document",
        "These are tasks you left for yourself: a claim not yet backed by a "
        "captured screenshot, a citation list not yet verified. If one of them "
        "is the reference-list check, do it: I will open the bibliography and "
        "the panel will too. Do not submit a document that still tells me where "
        "its evidence is missing.",
        locations=locs,
    )


def detect_pending_figures(sections):
    n = 0
    samples = []
    for sec in sections:
        if sec.is_backmatter:
            continue
        for ln, text in sec.body_lines:
            if marker_type(text) == "FIGURE TBD":
                n += 1
                if len(samples) < 8:
                    samples.append(f"{sec.display}  (line {ln})")
    if n == 0:
        return None
    return Finding(
        MEDIUM,
        f"{n} figures are still placeholders ([FIGURE TBD])",
        "You told me a designer is someone who can draw what is in their head. "
        "Each of these is a place where the visual language is promised and not "
        "yet delivered. The benchmark half especially is supposed to make the "
        "reader feel the engagement these apps manufacture, in images, not only "
        "in prose. Count how many of these are the journey maps and conceptual "
        "models I asked for, and how many can be rendered before the deadline.",
        locations=samples + ([f"... and {n - len(samples)} more"] if n > len(samples) else []),
    )


# --------------------------------------------------------------------------- #
# AI tells and the user's own style rules
# --------------------------------------------------------------------------- #

def _content_lines(sections, line_map, total):
    """Yield (lineno, text, section) for prose lines, skipping backmatter,
    headings, image lines, blockquote placeholders and code/legend lines."""
    for sec in sections:
        if sec.is_backmatter:
            continue
        for ln, text in sec.body_lines:
            stripped = text.strip()
            if not stripped:
                continue
            if stripped.startswith("!["):           # image
                continue
            if stripped.startswith("`") or "`>" in stripped:  # legend / code
                continue
            if marker_type(text):
                continue
            yield ln, text, sec


def detect_dashes(sections, line_map, total):
    em = []
    en = []
    for ln, text, sec in _content_lines(sections, line_map, total):
        if "—" in text:
            em.append(ln)
        if "–" in text:
            en.append(ln)
    if not em and not en:
        return None
    locs = []
    if em:
        locs.append("em dash (—) at lines: " + ", ".join(map(str, em[:25])) +
                    (f"  (+{len(em)-25} more)" if len(em) > 25 else ""))
    if en:
        locs.append("en dash (–) at lines: " + ", ".join(map(str, en[:25])) +
                    (f"  (+{len(en)-25} more)" if len(en) > 25 else ""))
    total_n = len(em) + len(en)
    return Finding(
        MEDIUM,
        f"{total_n} em/en dashes in the prose",
        "You stripped these in the May style sweep and they have come back, "
        "only in the later chapters. That is the tell. When the second half "
        "reads as machine-written, this is one of the marks I read it by. "
        "Replace every one with a plain hyphen or, better, restructure the "
        "sentence so it does not need the pause.",
        locations=locs,
    )


# "X, Y, and Z" / "X, Y, or Z" with a comma before the conjunction.
OXFORD_RE = re.compile(r"\w+,\s+[^,]{1,40},\s+(?:and|or)\s+\w")

def detect_oxford(sections, line_map, total):
    hits = []
    for ln, text, sec in _content_lines(sections, line_map, total):
        for m in OXFORD_RE.finditer(text):
            frag = m.group(0)
            hits.append((ln, frag.strip()))
    if not hits:
        return None
    locs = [f"line {ln}: ...{frag}..." for ln, frag in hits[:15]]
    if len(hits) > 15:
        locs.append(f"... and {len(hits) - 15} more")
    return Finding(
        LOW,
        f"{len(hits)} possible Oxford commas (comma before and/or)",
        "You strip these by hand. Some of these are real and some are book "
        "titles in citations (Design, Fiction, and Social Dreaming) or "
        "independent-clause joins, which are fine. Eyeball the list and cut the "
        "comma where it is a plain list of three.",
        locations=locs,
    )


# Bold run-in heads in prose: **Word.** at line start, outside the factsheets.
BOLD_PERIOD_RE = re.compile(r"^\s*\*\*[^*\n]{1,60}?\.\*\*")

def detect_bold_period(sections, line_map, total):
    hits = []
    for sec in sections:
        if sec.is_backmatter:
            continue
        if sec.number and sec.number.startswith(BOLD_PATTERN_ALLOWED_PREFIXES):
            continue
        for ln, text in sec.body_lines:
            if text.strip().startswith(">"):     # table/quote spec, skip
                continue
            if BOLD_PERIOD_RE.match(text):
                hits.append((sec, ln, text.strip()[:60]))
    if not hits:
        return None
    locs = [f"{s.display} (line {ln}): {snip}..." for s, ln, snip in hits[:12]]
    if len(hits) > 12:
        locs.append(f"... and {len(hits) - 12} more")
    return Finding(
        LOW,
        f"{len(hits)} bold-period run-in heads in prose (**Word.** ...)",
        "This is a product-brief convention, not academic writing. Your rule, "
        "not only mine. The factsheets in 3.1 to 3.3 may keep it because they "
        "are specifications. Everywhere else, use an italic run-in head or a "
        "real subheading.",
        locations=locs,
    )


# UX optimization vocabulary. In THIS thesis most uses are critical (you argue
# against usability and retention), so this is advisory: it points, it does not
# accuse.
UX_TERMS = [
    "delightful", "delight", "seamless", "seamlessly", "seamlessness",
    "frictionless", "user-friendly", "intuitive", "pain point", "pain-point",
    "best practice", "ease of use", "engaging experience", "smooth experience",
    "user journey is delightful",
]
UX_RE = re.compile(r"\b(" + "|".join(re.escape(t) for t in UX_TERMS) + r")\b", re.I)

def detect_ux_language(sections, line_map, total):
    hits = []
    for ln, text, sec in _content_lines(sections, line_map, total):
        # skip section titles that argue against the concept (e.g. "Beyond Usability")
        for m in UX_RE.finditer(text):
            hits.append((ln, m.group(0).lower(), sec))
    if not hits:
        return None
    from collections import Counter
    counts = Counter(w for _, w, _ in hits)
    summary = ", ".join(f"{w} x{c}" for w, c in counts.most_common())
    locs = [f"line {ln}: \"{w}\"" for ln, w, _ in hits[:14]]
    if len(hits) > 14:
        locs.append(f"... and {len(hits) - 14} more")
    return Finding(
        LOW,
        f"{len(hits)} optimization-register words ({summary})",
        "Advisory. This thesis is allowed to name these words because it argues "
        "against them. The rule is about your own voice: never describe your own "
        "artifact, or what good design should do, as seamless, intuitive or "
        "delightful. Read each line and ask: am I critiquing the word, or "
        "reaching for it? Cut only the second kind.",
        locations=locs,
    )


# The specific recurring mistake: handing your analytical authority back to the
# supervision conversation instead of owning the claim.
ATTRIBUTION_RES = [
    re.compile(r"supervision\s+(discussion|pressure|feedback|moment|conversation|meeting)", re.I),
    re.compile(r"responds?\s+(?:directly\s+)?to\s+the\s+supervision", re.I),
    re.compile(r"\bas\s+Margherita\s+(said|noted|suggested|asked|wanted|put it)", re.I),
    re.compile(r"(?:the\s+)?April\s+10[^.\n]{0,45}\b(named|suggested|prioriti[sz]ed|asked|wanted)", re.I),
    re.compile(r"per\s+(?:the\s+)?supervision", re.I),
]

def detect_attribution(sections, line_map, total):
    hits = []
    for ln, text, sec in _content_lines(sections, line_map, total):
        for rx in ATTRIBUTION_RES:
            m = rx.search(text)
            if m:
                ctx = re.sub(r"\s+", " ", text).strip()
                idx = ctx.lower().find(m.group(0).lower())
                start = max(0, idx - 25)
                frag = ("..." if start > 0 else "") + ctx[start:idx + len(m.group(0)) + 35] + "..."
                hits.append((sec, ln, frag))
                break
    if not hits:
        return None
    locs = [f"{s.display} (line {ln}): {frag}" for s, ln, frag in hits]
    return Finding(
        HIGH,
        f"{len(hits)} places where you hand the claim back to the supervision",
        "Read these. Every time you write that the April 10 discussion named "
        "the model of interaction, or that a choice responds to supervision "
        "pressure, you drain the authority of the chapter back to a meeting "
        "with me. The distinction between interface and model of interaction is "
        "your thesis's claim now, argued in 2.2.5. The decision to lead with "
        "the Refusenik is your analytical decision, grounded in 3.4.4. State "
        "them as yours. Cut every 'the supervision named'. I do not want to be "
        "in your sentences.",
        locations=locs,
    )


# Working-file links leaking into the prose ([something](working_file.md)).
WORKFILE_LINK_RE = re.compile(r"\[[^\]]+\]\(([^)]+\.md)\)")

def detect_workfile_links(sections, line_map, total):
    hits = []
    for ln, text, sec in _content_lines(sections, line_map, total):
        for m in WORKFILE_LINK_RE.finditer(text):
            hits.append((sec, ln, m.group(1)))
    if not hits:
        return None
    locs = [f"{s.display} (line {ln}) -> {tgt}" for s, ln, tgt in hits]
    return Finding(
        MEDIUM,
        f"{len(hits)} links to working files (.md) inside the prose",
        "These point at your process notes. They are scaffolding that leaked "
        "into the building. Move the provenance to a footnote or a references "
        "entry, or cut it.",
        locations=locs,
    )


# --------------------------------------------------------------------------- #
# Evidence density and the second-half drop
# --------------------------------------------------------------------------- #

SEC_REF_RE = re.compile(r"§\s*\d+(?:\.\d+)*")
FIGTAB_REF_RE = re.compile(r"\b(?:Figure|Fig\.?|Table)\s+\d+(?:\.\d+)*", re.I)
CITE_RE = re.compile(
    r"\b[A-ZÀ-Þ][A-Za-zÀ-ÿ]+"
    r"(?:\s+(?:and|&)\s+[A-ZÀ-Þ][A-Za-zÀ-ÿ]+)?"
    r"(?:\s+et al\.?)?,?\s*\(?(?:19|20)\d{2}[a-z]?\)?"
)
IMG_RE = re.compile(r"!\[[^\]]*\]")

def section_density(sec):
    text = sec.body_text
    words = sec.words
    if words == 0:
        return 0.0, 0
    anchors = (len(SEC_REF_RE.findall(text)) +
               len(FIGTAB_REF_RE.findall(text)) +
               len(CITE_RE.findall(text)) +
               len(IMG_RE.findall(text)))
    return anchors / words * 200.0, anchors


SPEC_TITLE_HINTS = ("table", "objective factsheet", "expert scoring",
                    "evidence note", "summary", "scoring overview")

def _is_spec_section(sec):
    t = sec.raw_title.strip().lower()
    return sec.level >= 4 or any(t.startswith(h) or h in t for h in SPEC_TITLE_HINTS)

def detect_density(sections):
    """Anchor density: a thin-prose list scoped to the second half (where the
    'second half is weaker' concern lives), plus a first vs second comparison."""
    SUBSTANTIAL = 150
    thin = []
    first, second = [], []
    for sec in sections:
        if sec.is_backmatter or sec.chapter is None:
            continue
        if _is_spec_section(sec):                 # tables and factsheet specs are data, not prose
            continue
        if any(marker_type(t) == "SECTION TBD" for _, t in sec.body_lines):
            continue                              # outline-only stubs already reported
        if sec.words < SUBSTANTIAL:
            continue
        dens, _ = section_density(sec)
        bucket = first if sec.chapter <= 3 else second
        bucket.append((sec, dens))
        if dens < 0.5 and sec.chapter >= 4:       # only flag the second half by name
            thin.append((sec, dens, sec.words))

    findings = []
    if thin:
        thin.sort(key=lambda x: x[1])
        locs = [f"{s.display}: {d:.2f} anchors / 200 words  ({w} words)"
                for s, d, w in thin[:8]]
        if len(thin) > 8:
            locs.append(f"... and {len(thin) - 8} more")
        findings.append(Finding(
            HIGH,
            f"{len(thin)} second-half sections interpret with almost no evidence anchor",
            "An anchor is a section reference, a figure or table reference, a "
            "captured interface quote or a cited author. Below half an anchor "
            "per two hundred words the prose is asserting, not showing. Your own "
            "rule is to start from the interface evidence and then interpret. "
            "These Chapter 4 to 5 sections interpret first and point at nothing. "
            "Anchor each claim to a 3.4.4 mechanism, a 3.5.5 contract move, a "
            "figure or a captured line.",
            locations=locs,
        ))

    if first and second:
        avg1 = sum(d for _, d in first) / len(first)
        avg2 = sum(d for _, d in second) / len(second)
        if avg2 < 0.7 * avg1 and avg1 > 0:
            drop = (1 - avg2 / avg1) * 100
            findings.append(Finding(
                HIGH,
                f"Evidence density drops {drop:.0f}% from the first half to the second",
                f"Chapters 1 to 3 average {avg1:.2f} anchors per 200 words. "
                f"Chapters 4 to 5 average {avg2:.2f}. This is the measurable "
                "version of what I said in May: the second half is weaker. It is "
                "not a matter of taste. The later chapters stop pointing at "
                "evidence. Either they are arguing from assertion, or they were "
                "written faster, or they were written by the machine. Bring the "
                "second half up to the discipline of the first.",
                locations=[
                    f"first half (Ch1-3): {avg1:.2f} anchors / 200 words across {len(first)} sections",
                    f"second half (Ch4-5): {avg2:.2f} anchors / 200 words across {len(second)} sections",
                ],
            ))
    return findings


# --------------------------------------------------------------------------- #
# Does the message actually land in the text?
# --------------------------------------------------------------------------- #

MESSAGE_PHRASES = [
    re.compile(r"already enough", re.I),
    re.compile(r"gi[aà]\s+abbastanza", re.I),
    re.compile(r"do(?:\s+not|n['’]t)\s+need\s+these\s+apps", re.I),
    re.compile(r"still\s+(?:themselves\s+and\s+still\s+)?enough", re.I),
]

def detect_message_landing(sections):
    # find the closing reflection and chapter 5
    closing = None
    ch5 = []
    for sec in sections:
        if sec.number == "5.5" or "closing reflection" in sec.title.lower():
            closing = sec
        if sec.chapter == 5:
            ch5.append(sec)

    findings = []

    # Is the message phrase anywhere in chapter 5?
    ch5_text = "\n".join(s.body_text for s in ch5)
    msg_in_ch5 = any(p.search(ch5_text) for p in MESSAGE_PHRASES)

    if closing is None:
        findings.append(Finding(
            CRITICAL,
            "No Closing Reflection section found",
            "Section 5.5 is where the message lands. I cannot find it. The "
            "message you locked (they do not need these apps, the pressure is a "
            "lie, they are still enough) has to live in the thesis, not only in "
            "your worksheet.",
        ))
        return findings

    is_stub = (closing.words < 80) or any(marker_type(t) == "SECTION TBD" for _, t in closing.body_lines)
    if is_stub:
        findings.append(Finding(
            CRITICAL,
            f"The Closing Reflection (§5.5) is unwritten ({closing.words} words)",
            "This is the single most important paragraph in the thesis and it is "
            "a stub. In May I asked you the only question that matters: so what? "
            "Still improving yourself, but avoiding what? Against who and what? "
            "The answer is supposed to be here. The worksheet is full. The "
            "thesis is empty in the one place the reader looks for the point. "
            "Write 5.5 before you write anything else.",
            locations=[f"§5.5 {closing.title} (line {closing.head_line})"],
        ))
    elif not msg_in_ch5:
        findings.append(Finding(
            HIGH,
            "The locked message does not appear in the conclusion's wording",
            "Section 5.5 has prose, but none of the message phrases you locked "
            "(already enough, they do not need these apps, still enough) surface "
            "in Chapter 5. The message can be paraphrased, but if a reader "
            "cannot find the thought anywhere in the closing, ask whether it "
            "actually landed or only got summarized around.",
            locations=[f"§5.5 {closing.title} (line {closing.head_line})"],
        ))
    return findings


# --------------------------------------------------------------------------- #
# The interrogation: the questions she reliably asks
# --------------------------------------------------------------------------- #

class Theme:
    def __init__(self, key, title, source, questions, emphasize_if=None):
        self.key = key
        self.title = title
        self.source = source
        self.questions = questions
        self.emphasize_if = emphasize_if or (lambda ctx: False)


THEMES = [
    Theme(
        "message", "The message and the so-what", "May 26",
        [
            "Say it in one sentence. What does the reader carry away, refuse or embrace? If you need a paragraph, you have not found it yet.",
            "Still improving yourself, but avoiding what? Avoiding the apps? Against who, against what? Answer all three out loud.",
            "Where in the thesis text does the message live? Not the worksheet. The text. Point me to the line.",
            "What is the philosophy of life behind this? If you cannot name it, the reader cannot feel it.",
        ],
        emphasize_if=lambda ctx: ctx["message_problem"],
    ),
    Theme(
        "positive", "The positive proposition", "April 10 and May 26",
        [
            "The negative reading is endless. Anyone can do it. The positive proposition is the rare thing. Is yours complete?",
            "Does the artifact land as a proposition, or as one more critique wearing a costume?",
            "The project is the third part, the positive part. When I read Chapter 4, do I meet a proposition, or an unfinished promise?",
        ],
        emphasize_if=lambda ctx: ctx["ch4_ch5_stub"],
    ),
    Theme(
        "visual", "The visual language of design", "May 26",
        [
            "You are a designer. Where is the visual representation of what is in your head? Show me, do not tell me.",
            "Show me the user journey. The conceptual model. The interaction map. The map that summarizes the insight and the takeaway.",
            "The benchmark half should make me feel the kind of engagement these apps manufacture, in visual language. That is the language of design. Where is it?",
            "Is the design still foggy? Did you open the UX class material I pointed you to?",
        ],
        emphasize_if=lambda ctx: ctx["figures_pending"],
    ),
    Theme(
        "secondhalf", "The second half", "May 26",
        [
            "Why is the second half thinner than the first? Was it time, or did you hand it to the machine?",
            "Read me one paragraph from Chapter 4 that you are certain you wrote yourself. Then one you are not sure about.",
            "The first half points at evidence on every page. The second half asserts. Why did the discipline stop at Chapter 4?",
        ],
        emphasize_if=lambda ctx: ctx["density_drop"] or ctx["ch4_ch5_stub"],
    ),
    Theme(
        "structure", "The structure of the audit", "May 26",
        [
            "Did you start from the evaluation, then analyze the three applications? In that order? Show me the order in the text.",
            "Separate the four stages cleanly: data collection, interaction model, assessment, categorization of assessment. Can the reader see four distinct things, or do they blur?",
        ],
    ),
    Theme(
        "register", "The register of the artifact", "May 26",
        [
            "Is this artifact functional, communication, or art? Name the register for each piece.",
            "If a piece is art, it needs no caption and no story. Can I read your intention from the thing itself?",
            "If it needs the thesis next to it to be understood, it is communication, not art. Are you honest about which is which?",
        ],
    ),
    Theme(
        "ending", "The ending", "May 26",
        [
            "Where does it end? Is the last move provocative, or is it a summary in a nicer coat?",
            "You earn the provocation by first showing the designerly way of presenting knowledge. Did you earn it, or did you reach for it?",
        ],
        emphasize_if=lambda ctx: ctx["message_problem"] or ctx["ch4_ch5_stub"],
    ),
    Theme(
        "ownership", "Own the claim", "from your draft",
        [
            "When you write that the supervision named something, you give your authority back to me. Whose claim is it?",
            "Say the interface-versus-model-of-interaction distinction as your thesis's claim, with no meeting attached to it. Can you?",
        ],
        emphasize_if=lambda ctx: ctx["attribution"],
    ),
    Theme(
        "evidence", "Evidence discipline", "your method",
        [
            "Every interpretation: where is the interface evidence? The exact copy, the screenshot, the captured line. Show me for the claim you are least sure of.",
            "Where the evidence is weak, did you say so in the text, or did you force the claim and hope I would not notice?",
        ],
        emphasize_if=lambda ctx: ctx["density_problem"],
    ),
    Theme(
        "room", "In the room", "the defense",
        [
            "Your last sentence invites a question. Is it the question you want the panel to ask? If not, change the sentence.",
            "The title and the final presentation are one deliverable with the thesis, not an afterthought. Where are they, and do they carry the same message?",
            "If a hostile reader said this is just critique dressed as design, what is your one-sentence answer?",
        ],
    ),
]


def build_context(findings_by_key):
    """Decide which themes to emphasize from what the mechanical pass found."""
    def has(key):
        return findings_by_key.get(key) is not None
    ctx = {
        "ch4_ch5_stub": has("unwritten") or has("message"),
        "message_problem": has("message"),
        "figures_pending": has("figures"),
        "density_drop": has("density_drop"),
        "density_problem": has("density_thin") or has("density_drop"),
        "attribution": has("attribution"),
    }
    return ctx


# --------------------------------------------------------------------------- #
# Rendering
# --------------------------------------------------------------------------- #

def hr(char="-", n=74):
    return char * n


def render_header(path, words, n_sections, n_critical, n_high):
    print()
    print(C.bold(C.mag("  MARGHERITA  ")) + C.dim("  the supervisor you can run before you send"))
    print(hr("="))
    print(f"  reading   {C.cyan(path)}")
    print(f"  size      {words:,} words, {n_sections} sections")
    verdict_color = C.red if n_critical else (C.yellow if n_high else C.green)
    state = ("blockers present" if n_critical
             else "no blockers, open issues remain" if n_high
             else "defensible to send")
    print(f"  verdict   {verdict_color(state.upper())}  "
          f"({C.red(str(n_critical)+' critical')}, {C.yellow(str(n_high)+' high')})")
    print(hr("="))


def render_opening_remarks(findings_by_key):
    """A short spoken-voice preface that adapts to what was found."""
    lines = []
    if findings_by_key.get("unwritten") or findings_by_key.get("message"):
        lines.append(
            "I opened the file before reading a word of the argument and I found "
            "rooms with no furniture. We will start there. An outline with a "
            "heading on top is not a chapter.")
    elif findings_by_key.get("density_drop"):
        lines.append(
            "The argument is here. But it thins out as it goes, and I can measure "
            "where. We will talk about the second half.")
    else:
        lines.append(
            "The skeleton holds. Now I am reading for the message and for whether "
            "the design carries it. Do not relax yet.")
    lines.append(
        "Two passes below. First the things I catch on sight, the ones you could "
        "have caught yourself. Then the questions I will actually ask you. The "
        "second pass is the one that matters.")
    print()
    for para in lines:
        print(C.dim("  " + _wrap(para, 70, "  ")))
        print()


def _wrap(text, width, indent=""):
    words = text.split()
    out, line = [], ""
    for w in words:
        if len(line) + len(w) + 1 > width:
            out.append(line)
            line = w
        else:
            line = (line + " " + w).strip()
    if line:
        out.append(line)
    return ("\n" + indent).join(out)


def render_finding(f, idx):
    color = SEV_COLOR[f.severity]
    tag = color(f"[{f.severity}]")
    print(f"  {tag} {C.bold(f.label)}")
    print("       " + _wrap(f.note, 66, "       "))
    if f.locations:
        print()
        for loc in f.locations:
            print("       " + C.dim("- " + loc))
    print()


def render_checks(findings):
    print()
    print(C.bold("  PASS 1  ") + C.dim("what I catch on sight"))
    print(hr())
    print()
    if not findings:
        print("  " + C.green("Nothing mechanical. Clean. Now the real questions."))
        print()
        return
    findings.sort(key=lambda f: SEV_ORDER[f.severity])
    for i, f in enumerate(findings, 1):
        render_finding(f, i)


def render_questions(ctx):
    print()
    print(C.bold("  PASS 2  ") + C.dim("what I will ask you in the room"))
    print(hr())
    print()
    # emphasized themes first, in declared order
    emphasized = [t for t in THEMES if t.emphasize_if(ctx)]
    rest = [t for t in THEMES if not t.emphasize_if(ctx)]
    ordered = emphasized + rest
    for t in ordered:
        star = C.red(" <- start here") if t in emphasized else ""
        print("  " + C.bold(C.cyan(t.title)) + "  " + C.dim(f"({t.source})") + star)
        for q in t.questions:
            print("       " + C.yellow("?") + " " + _wrap(q, 66, "         "))
        print()


def render_footer(n_critical, n_high):
    print(hr("="))
    if n_critical:
        print("  " + C.red(C.bold("Do not send this yet.")) +
              " The critical items are not taste. They are gaps a reader sees in")
        print("  ten seconds. Close them, or cut the headings that announce them, then run me again.")
    elif n_high:
        print("  " + C.yellow(C.bold("Sendable, but I would wait.")) +
              " The high items are the ones I would raise first in the room.")
    else:
        print("  " + C.green(C.bold("Send it.")) +
              " Then read every question above out loud and have an answer for each.")
    print(hr("="))
    print(C.dim("  This is a rehearsal, not a verdict. Argue back where you have grounds."))
    print()


# --------------------------------------------------------------------------- #
# Orchestration
# --------------------------------------------------------------------------- #

def find_default_target():
    here = os.path.dirname(os.path.abspath(__file__))
    root = os.path.dirname(here)
    candidates = glob.glob(os.path.join(root, "writings", "*master*.md"))
    if candidates:
        candidates.sort(key=lambda p: os.path.getmtime(p), reverse=True)
        return candidates[0]
    fallback = os.path.join(root, "writings", "may22-master.md")
    return fallback


def run(path, mode):
    with open(path, encoding="utf-8") as fh:
        raw = fh.read()
    lines = raw.splitlines()
    total = len(lines)
    sections = parse_sections(lines)
    line_map = line_to_section_map(sections, total)

    # collect mechanical findings, keyed for the interrogation context
    fk = {}
    fk["unwritten"] = detect_unwritten_sections(sections)
    msg = detect_message_landing(sections)
    fk["message"] = msg[0] if msg else None
    fk["evidence_gaps"] = detect_evidence_gaps(sections)
    fk["attribution"] = detect_attribution(sections, line_map, total)
    dens = detect_density(sections)
    fk["density_thin"] = next((f for f in dens if "almost no evidence" in f.label), None)
    fk["density_drop"] = next((f for f in dens if "drops" in f.label), None)
    fk["figures"] = detect_pending_figures(sections)
    fk["dashes"] = detect_dashes(sections, line_map, total)
    fk["workfile"] = detect_workfile_links(sections, line_map, total)
    fk["bold"] = detect_bold_period(sections, line_map, total)
    fk["ux"] = detect_ux_language(sections, line_map, total)
    fk["oxford"] = detect_oxford(sections, line_map, total)

    all_findings = [f for f in fk.values() if f] + (msg[1:] if len(msg) > 1 else [])
    n_critical = sum(1 for f in all_findings if f.severity == CRITICAL)
    n_high = sum(1 for f in all_findings if f.severity == HIGH)

    ctx = build_context(fk)
    body_words = sum(s.words for s in sections if not s.is_backmatter)

    if mode != "questions-only":
        render_header(os.path.relpath(path), body_words, len(sections), n_critical, n_high)
    if mode == "brief":
        print()
        for f in sorted([x for x in all_findings if x.severity in (CRITICAL, HIGH)],
                        key=lambda f: SEV_ORDER[f.severity]):
            print(f"  {SEV_COLOR[f.severity]('['+f.severity+']')} {f.label}")
        print()
        render_footer(n_critical, n_high)
        return 1 if n_critical else 0

    if mode in ("full", "checks-only"):
        render_opening_remarks(fk)
        render_checks(all_findings)
    if mode in ("full", "questions-only"):
        render_questions(ctx)
    if mode != "questions-only":
        render_footer(n_critical, n_high)

    # The interrogation alone is a rehearsal, not a submission gate.
    if mode == "questions-only":
        return 0
    return 1 if n_critical else 0


def main(argv):
    args = argv[1:]
    if "-h" in args or "--help" in args:
        print(__doc__)
        return 0
    want_color = "--no-color" not in args
    mode = "full"
    if "--brief" in args:
        mode = "brief"
    elif "--checks-only" in args:
        mode = "checks-only"
    elif "--questions-only" in args:
        mode = "questions-only"
    positional = [a for a in args if not a.startswith("-")]
    path = positional[0] if positional else find_default_target()
    C.setup(want_color)
    if not os.path.exists(path):
        sys.stderr.write(f"supervisor: cannot find thesis file: {path}\n")
        return 2
    try:
        return run(path, mode)
    except Exception as exc:  # never crash the hook
        sys.stderr.write(f"supervisor: {type(exc).__name__}: {exc}\n")
        return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv))
