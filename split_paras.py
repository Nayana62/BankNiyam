"""Step 2 of Index: clean the lines, then group them into RBI's numbered paragraphs."""

import re

from read_pdfs import DATA, OUT, read_lines

# --- Lines to throw away ---
# "2 Inserted with effect from July 1, 2026, vide ..." (always at the bottom of a page)
FOOTNOTE = re.compile(r"^\d+ (?:[A-Z][a-z]+ with effect from|ibid)")
# A bracket alone on a line, left over from inserted text: "7[" or "]"
LONE_BRACKET = re.compile(r"^(?:\d+\[|\])$")

# --- Lines that start something new. RBI may put "9[" in front of inserted text. ---
PART = re.compile(r"^PART [A-Z]\s*[-–:]")
CHAPTER = re.compile(r"^(?:\d+\[)?Chapter [IVX]+(?:-?[A-Z])?\s*[-–:]")
ANNEX = re.compile(r"^(?:\d+\[)?(Annex)\s*-?\s*([IVX]+)\b")
SECTION = re.compile(r"^(?:\d+\[)?[A-Z]\d*\.\s+\S")  # "C. Classification", "E1. Income"
SUBSECTION = re.compile(r"^[A-Z](?:\.\d+)+\.?\s+\S")  # "B.2 Construction of Building"
PARA = re.compile(r"^(?:\d*\[)?\s*(\d{1,3})([A-Z]{0,2})\.")  # "42.", "62A.", "2[62A."
# "(a) Eligibility": a small heading left at the end of the paragraph above it
SMALL_HEADING = re.compile(r"^\(\w+\)\s+[A-Z][^.;:]*$")

# Paragraphs RBI has deleted: only a number, stars and brackets are left
DELETED = re.compile(r"^(?:\d*\[)?\s*\d+[A-Z]*\.\s*(?:\d*\[)?\**\]*$")


def skip_front_pages(lines):
    """Drop the title and contents pages. The contents repeat every heading."""
    for i, line in enumerate(lines):
        if line["text"] == "Introduction":
            return lines[i:]
    raise ValueError("No 'Introduction' line found, so the contents page can't be skipped")


def clean(lines):
    """Remove page numbers, front pages, footnotes, lone brackets and the signature."""
    kept, page, in_footnotes = [], None, False
    for line in lines:
        text = line["text"]
        if line["page"] != page:
            page, in_footnotes = line["page"], False
            if text == str(page):
                continue
        if FOOTNOTE.match(text):
            in_footnotes = True  # skip everything down to the end of this page
        if in_footnotes or LONE_BRACKET.match(text):
            continue
        if text.strip("()") == "Chief General Manager":
            kept.pop()  # the name on the line above
            continue
        kept.append(line)
    return skip_front_pages(kept)


def split_paras(lines):
    """Group lines into paragraphs. Every line keeps its own page number."""
    paras = []
    heads = {"part": "", "chapter": "", "section": "", "subsection": ""}
    level = None  # the heading we are inside, if any
    waiting = []  # lines after a heading: a wrapped title, or an introduction?
    last, page, in_annex = 0, None, False
    can_open_chapter = True  # false in the middle of a sentence
    heading_since_para = False

    def start(name, line):
        paras.append({"para": name, **heads, "lines": [line]})

    def finish_heading():
        nonlocal level, waiting
        if waiting and waiting[-1]["text"][-1] in ".:" and level in ("part", "chapter"):
            start("intro", waiting[0])
            paras[-1]["lines"] = waiting
        elif waiting:
            heads[level] += " " + " ".join(line["text"] for line in waiting)
        level, waiting = None, []

    def open_heading(new_level, text):
        nonlocal level, heading_since_para
        finish_heading()
        names = list(heads)
        for name in names[names.index(new_level):]:
            heads[name] = ""  # a new chapter clears the old section
        heads[new_level] = re.sub(r"^\d+\[", "", text)  # "9[Chapter" -> "Chapter"
        level, heading_since_para = new_level, True

    for line in lines:
        text = line["text"]
        if line["page"] != page:
            page, can_open_chapter = line["page"], True

        # Parts, chapters and annexes start at the top of a page or after a full
        # stop. This stops a sentence that wraps onto "Chapter XI – Acquisition
        # Finance." from matching.
        if can_open_chapter:
            annex = ANNEX.match(text)
            if annex:
                finish_heading()
                heads.update(dict.fromkeys(heads, ""))
                start(f"{annex[1]} {annex[2]}", line)
                in_annex, can_open_chapter = True, False
                continue
            if PART.match(text):
                open_heading("part", text)
                continue
            if CHAPTER.match(text) or text == "Introduction":
                open_heading("chapter", text)
                continue

        if not in_annex:
            if SECTION.match(text):
                open_heading("section", text)
                continue
            if SUBSECTION.match(text):
                open_heading("subsection", text)
                continue
            match = PARA.match(text)
            # Numbers must go up in order, so a stray "3." inside a rule is ignored.
            if match and (int(match[1]) == last + 1 or (int(match[1]) == last and match[2])):
                finish_heading()
                last = int(match[1])
                if paras and not heading_since_para and len(paras[-1]["lines"]) > 1:
                    *_, before, end = paras[-1]["lines"]
                    if SMALL_HEADING.match(end["text"]) and before["text"][-1] in ".]":
                        heads["subsection"] = paras[-1]["lines"].pop()["text"]
                start(match[1] + match[2], line)
                heading_since_para = False
                can_open_chapter = text[-1] == "."
                continue

        if level:
            waiting.append(line)
        elif paras:
            paras[-1]["lines"].append(line)
            can_open_chapter = text[-1] == "."
    return paras


def is_deleted(para):
    return bool(DELETED.match(" ".join(line["text"] for line in para["lines"])))


if __name__ == "__main__":
    OUT.mkdir(exist_ok=True)
    for pdf in sorted(DATA.glob("*.pdf")):
        paras = split_paras(clean(read_lines(pdf)))
        kept = [para for para in paras if not is_deleted(para)]
        # A text copy for checking by eye
        dump = []
        for para in kept:
            path = [para[k] for k in ("part", "chapter", "section", "subsection") if para[k]]
            dump.append(f"\n=== para {para['para']} | {' > '.join(path)}")
            dump += [f"p{line['page']} | {line['text']}" for line in para["lines"]]
        (OUT / f"{pdf.stem}-paras.txt").write_text("\n".join(dump), encoding="utf-8")
        numbered = sum(para["para"][0].isdigit() for para in paras)
        print(
            f"{pdf.name}: {numbered} numbered, {len(paras) - len(kept)} deleted by RBI, "
            f"{len(paras) - numbered} intros and annexes, {len(kept)} kept"
        )