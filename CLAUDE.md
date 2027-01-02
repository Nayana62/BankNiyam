# BankNiyam

Ask a question about RBI loan rules (when a loan counts as bad, or NPA) in normal English. Get a short answer with the document, page and exact paragraph. If the answer isn't in the documents, say so.

A learning and portfolio project for Nayana, a frontend developer who is new to RAG. The goal is to learn RAG and evals by building.

## Read first

- `docs/phase-1-design.md`: the agreed design, known gaps and blog notes
- `docs/answer-key.md`: 30 checked test questions. Don't change one without asking

## How to work with me

- Use plain words and go one step at a time.
- Agree on the design before writing code. Recommend one option, with the reason and the tradeoff.
- For a new tool, say what problem it solves that the last one couldn't. Point me to the official docs first.
- Ask me questions so I think it through, and use diagrams where they help.
- Only quote results we actually measured.
- Add mistakes and surprises to the blog notes in `docs/phase-1-design.md`.
- If I suggest something out of scope, add it to `docs/later.md`.

## Setup

Windows, PowerShell, Python in `.venv`. Activate it with `.venv\Scripts\Activate.ps1`.

- `data/`: the 5 RBI PDFs, named 01 to 05. Never edit them
- `out/`: text copies for checking by eye. Safe to regenerate
- `read_pdfs.py`: PDF to lines, each with its page number
- `split_paras.py`: lines to numbered paragraphs

Agreed tools: plain Python, pypdf, ChromaDB, Gemini API. No LangChain for now.
The Gemini key goes in `.env`, which must never be committed.

## Check after every change to the splitter

Run `python split_paras.py`. It must print:

| File | Numbered | Deleted by RBI | Intros and annexes | Kept |
|---|---|---|---|---|
| 01 | 157 | 1 | 3 | 159 |
| 02 | 207 | 1 | 3 | 209 |
| 03 | 150 | 0 | 4 | 154 |
| 04 | 536 | 67 | 12 | 481 |
| 05 | 24 | 0 | 3 | 27 |

Matching counts aren't enough. Version 1 matched them and still lost 14 pages. Also check that no lines go missing and that every source in the answer key is still on the right page.

## Status (2027-01-02)

Done: reading the PDFs and grouping them into paragraphs.

Next: split long paragraphs at their sub-points. The plan is in the design doc under "Proposed sub-point split". Nayana hasn't agreed to it yet, so confirm it with her before writing code.

After that: embeddings and ChromaDB, then the Ask program, then the 30 questions.
