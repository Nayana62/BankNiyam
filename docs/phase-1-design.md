# BankNiyam: Phase 1 design (basic pipeline)

Agreed with Nayana on 2026-12-31. Code started the same day: read_pdfs.py, then split_paras.py.

## Shape

Two small programs, no UI:

- **Index** (runs once): PDFs -> extract text, keeping page numbers -> split into chunks -> store
- **Ask** (runs per question): question -> search -> answer from the chunks only -> show document, page, paragraph

## Split

Split by RBI's numbered paragraphs, not by blank lines, page or fixed size.

- Short paragraph: one chunk.
- Long paragraph: split at its sub-points (1), (2), (3), and repeat the opening line in each chunk.
- Tradeoff: some repeated text and custom code.

Why: a quick test with pypdf on 2026-12-31 (chunk boundaries not checked one by one):

| Document | Blank-line split (practice app method) | By paragraph number |
|---|---|---|
| 01 NPA rules | 1 chunk (the whole 52-page PDF) | 157 |
| 02 Stressed assets | 2 | 207 |
| 03 Loan transfers | 1 | 150 |
| 04 Credit facilities | 2 | 536 |
| 05 Wilful defaulters | 1 | 24 |

Median paragraph is about 300 characters in documents 01 to 04, and about 1,050 in 05. The longest are over 11,000 (for example, the definitions in 05).

Things to handle in the code:
- Paragraph numbers with letters, such as 62A and 124J, and inserted text that starts with a footnote number and bracket, such as "2[62A."
- Page numbers and footnotes that land in the middle of a paragraph
- Paragraphs that run across pages (para 42 in 01 covers pages 17 to 19)
- The last paragraph swallowing the annexes (seen in 03)
- Document 05 numbers its sub-paragraphs (1), (2) and then (i), (ii)

## What each chunk stores

| Field | Example | Why |
|---|---|---|
| file | 01-npa-rules-2025.pdf | Source shown to the user |
| page | 18 | Source shown to the user |
| para | 42 | Source, and automatic check against the answer key |
| sub_para | 6 | Same |
| section | Classification as non-performing asset | Keeps the heading with its text |
| version | Updated as on October 01, 2026 | Rules change on April 1, 2027 |
| search_text | Opening line + sub-point | Used for search and given to the AI |
| exact_text | RBI's wording, untouched | Shown to the user (RBI allows only unmodified text, with credit) |

Each chunk also needs a unique ID.

## Search

- By meaning (embeddings). Keyword and hybrid wait for Phase 3.
- Pass the top 5 chunks. Keep the number as an easy setting.
- Watch for: the para 42 chunks all share an opening line, so they may fill the top 5 and push out para 57 (Q4).

## Answer

- The AI judges whether the chunks answer the question. No score cutoff, because Q30 would probably score high.
- The AI returns the IDs of the chunks it used. Our code looks up file, page and paragraph, so it can't invent a page number.
- Don't write prompt rules aimed at single test questions.

First draft of the prompt:

```text
You help people find rules in RBI documents for commercial banks.

1. Answer using only the notes below. Do not use outside knowledge.
2. If the notes don't answer the question, or they cover a different type
   of lender than the one asked about, set found to false. Don't guess.
3. If the answer depends on something the question doesn't say, give the
   answer for each case.
4. If one note is a general rule and another is an exception, include both.
5. Keep it short and in plain English. Say who the rule applies to.

Return JSON: {"found": true or false, "answer": "...", "chunk_ids": ["..."]}

Notes: {notes_chunk}
Question: {question}
```

## Tools

| Job | Tool | Why |
|---|---|---|
| Read PDFs | pypdf | Worked in the test |
| Embeddings and answers | Gemini API | Known from the practice app |
| Store chunks | ChromaDB | Handles search and filtering, which store.json doesn't |
| Glue | Plain Python | No LangChain yet: we need our own splitter. Reconsider in Phase 3 if it solves a real problem |

## Next step

Version 1 of split_paras.py matched all five paragraph counts above (2027-01-02). The first run of version 2 on the PDFs found 0 paragraphs, because it took the contents page's "Annex I" for the real annex. Fixed the same day by skipping everything before the "Introduction" line, and confirmed on the PDFs: 157, 207, 150, 536 and 24 numbered paragraphs, and 1,030 entries kept in total. Next: agree how to split long paragraphs at their sub-points.

What version 2 does:
- Drops footnotes, lone brackets and the signature
- Saves part, chapter, section and subsection with each paragraph. A new chapter clears the old section
- Keeps annexes and chapter introductions as their own entries
- Skips paragraphs RBI has deleted (69 across the five files, 67 of them in 04)

Proposed sub-point split (2027-01-02, waiting for Nayana's yes):
- 1,500 characters or less: keep the paragraph whole. Only 53 of 1,005 paragraphs are longer.
- Longer: split one level down and repeat every opening line above the piece. If a piece is still over the limit, go down another level.
- "Provided that..." and "Explanation" stay with the point they follow.
- Keep the limit as a setting. The 30 questions will show whether it's right.
- Why 1,500: at 1,000, the three "out of order" conditions in para 5(7) of 01 land in separate chunks, so search could find only one of them.
- Para 57(2)(i) of 01 becomes one chunk, so the answer-key check must accept "57(2)(i)" for a source of "57(2)(i)(a)".
- List the pieces that stay over the limit because they have no sub-points (for example, para 99 of 02) and look at them together.

Known gaps: tables come out as loose lines (for example, para 15 in 02 and para 91 in 01), and the headings Q.2 and Q.3 in 04 are replaced by the smaller headings under them.

For the sub-point split: inserted sub-points have odd numbers, such as "1(3A)", "2(8A)" and "3[15A." in para 6 of 02. Check the chunks by eye before adding embeddings. Good ones to check in 01: para 42 (long list, three pages), 5 (definitions), 57 (nested list), 62A (inserted text).

## Notes for the blog

- The practice app's splitter turned a 52-page PDF into one chunk.
- On pages 17 to 19 of document 01, the page number comes out as the first line of the page, so it lands inside para 42 twice, once in the middle of a sentence.
- Matching counts weren't enough. Version 1 found the right number of paragraphs in all five files, but footnotes and chapter titles were stuck inside some of them, and the last paragraph held the annexes.
- Version 2 then found 0 paragraphs in every file. The contents page lists "Annex I", and the code stopped looking for paragraphs there. The test data had no contents pages, so the tests passed.
- Version 1 also dropped pages 44 to 57 of 03 without any warning: a line in the annex looked like a heading, and everything after it was added to that heading.
- Para 124A in 02 (calamity rules) was labelled "Projects Under Implementation", a heading from the chapter before.
- In 04, a sentence wraps onto a line that reads "Chapter XI – Acquisition Finance." and looks exactly like a heading.
- The counts still matched while 13 paragraphs in 04 (219S to 219ZE) had the wrong chapter. The heading "Chapter XIII A" has a space before the A, which the code didn't expect (found 2027-01-02, not fixed yet).
