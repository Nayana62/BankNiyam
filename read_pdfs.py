"""Step 1 of Index: read the PDFs, remembering which page each line came from."""

from pathlib import Path

from pypdf import PdfReader

DATA = Path("data")
OUT = Path("out")


def read_lines(pdf_path):
    """Return every non-empty line in a PDF as {"page": 18, "text": "..."}."""
    lines = []
    for page_number, page in enumerate(PdfReader(pdf_path).pages, start=1):
        for text in (page.extract_text() or "").splitlines():
            if text.strip():
                lines.append({"page": page_number, "text": text.strip()})
    return lines


if __name__ == "__main__":
    pdfs = sorted(DATA.glob("*.pdf"))
    if not pdfs:
        raise SystemExit("No PDFs found. Put them in the data folder.")

    OUT.mkdir(exist_ok=True)
    for pdf in pdfs:
        lines = read_lines(pdf)
        # A text copy for checking by eye: "p18 | (6) the instalment of..."
        dump = "\n".join(f"p{line['page']} | {line['text']}" for line in lines)
        (OUT / f"{pdf.stem}.txt").write_text(dump, encoding="utf-8")
        pages = len({line["page"] for line in lines})
        print(f"{pdf.name}: {pages} pages with text, {len(lines)} lines")