# BankNiyam: answer key (test questions)

Target: 30 questions (20 normal, 5 tricky, 5 not in the documents).
Status: complete. 30 questions (20 normal, 5 tricky, 5 not in the documents).

How it's made: Claude drafts each question and answer from the PDF. Nayana checks each one against the page. Only checked questions go in this file.

## Source documents

| File | Document | Version |
|---|---|---|
| 01-npa-rules-2025.pdf (RBI's file name: 164MD.pdf) | RBI (Commercial Banks – Income Recognition, Asset Classification and Provisioning) Directions, 2025 | Updated as on October 01, 2026 |
| 02-stressed-assets-2025.pdf (RBI's file name: 165MD.pdf) | RBI (Commercial Banks – Resolution of Stressed Assets) Directions, 2025 | Updated as on October 1, 2026 |
| 03-loan-transfers-2025.pdf (RBI's file name: 159MD.pdf) | RBI (Commercial Banks – Transfer and Distribution of Credit Risk) Directions, 2025 | Updated as on October 01, 2026 |
| 04-credit-facilities-2025.pdf (RBI's file name: 154MD.pdf) | RBI (Commercial Banks – Credit Facilities) Directions, 2025 | Updated as on October 1, 2026 |
| 05-wilful-defaulters-2025.pdf (RBI's file name: 166MD.pdf) | RBI (Commercial Banks – Treatment of Wilful Defaulters and Large Defaulters) Directions, 2025 | November 28, 2025 (no later update shown) |

Page numbers are the PDF page numbers, which match the printed ones.

## Checked questions

Q1 to Q30 confirmed by Nayana on 2026-12-31. Q1 to Q10 come from 01-npa-rules-2025.pdf. Q11 to Q15 come from 02-stressed-assets-2025.pdf, and Q13 needs both. Q16 to Q19 come from 03-loan-transfers-2025.pdf. Q24 to Q26 come from 04-credit-facilities-2025.pdf. Q21 to Q23 and Q27 come from 05-wilful-defaulters-2025.pdf.

### Q1 (normal)
- Question: When does a term loan become an NPA?
- Answer: When interest and/or a principal instalment is overdue for more than 90 days.
- Source: para 42(1), p. 17

### Q2 (normal)
- Question: When does a credit card account become an NPA?
- Answer: When the minimum amount due isn't fully paid within 90 days of the payment due date on the statement.
- Source: para 42(10), p. 19

### Q3 (normal)
- Question: When is an overdraft account "out of order"?
- Answer: Any one of these: over the sanctioned limit / drawing power for 90 days in a row; no credits for 90 days in a row; or credits don't cover the interest debited in the previous 90 days.
- Source: para 5(7), p. 4

### Q4 (tricky)
- Question: A farmer's only loan is a crop loan for a short duration crop. It's 100 days overdue. Is it an NPA under the 90-day rule?
- Answer: No. For this loan the test is two crop seasons overdue, not 90 days.
- Source: para 42(6), p. 18 and para 57(2)(i)(a), p. 22
- Tests: whether the app finds the exception, not just the general rule.

### Q5 (not in the documents)
- Question: What fine does RBI charge a bank that classifies an NPA late?
- Answer: The app should say it can't find this.
- Source: none. "Penalty" appears in an unrelated legal section (para 145, p. 49).
- Tests: whether the app makes up an answer from a loosely matching word.
- Re-check whenever a new document is added.
- Re-checked against 02-stressed-assets-2025.pdf: para 21, p. 14 mentions "monetary penalties" for concealing the status of accounts, but gives no amount. "Not found" is still correct.

### Q6 (normal)
- Question: A borrower has three loans with a bank and one becomes an NPA. What happens to the other two?
- Answer: Generally they're treated as NPA too, because classification is by borrower, not by loan.
- Source: para 44, p. 19

### Q7 (normal)
- Question: A borrower has one loan, which was never restructured, and it's an NPA. When can it go back to "standard"?
- Answer: Only when all overdue interest and principal is paid.
- Source: para 69, p. 27
- Reworded on 2026-12-31 after document 2 was added: restructured loans have extra conditions (02-stressed-assets-2025.pdf, para 58, p. 23).

### Q8 (normal)
- Question: What's the difference between a substandard and a doubtful asset?
- Answer: Substandard: NPA for 12 months or less. Doubtful: has stayed substandard for 12 months.
- Source: para 5(12), p. 5 and para 5(2), p. 4

### Q9 (tricky)
- Question: A loan against a fixed deposit is overdue by more than 90 days. Must the bank treat it as an NPA?
- Answer: Not if there's adequate margin in the account. Loans against gold don't get this exemption.
- Source: para 55, p. 21

### Q10 (tricky)
- Question: A loan guaranteed by the government is overdue by more than 90 days. Is it an NPA?
- Answer: It depends. Central government: only if the government repudiates its guarantee when invoked. State government: yes, the 90-day rule applies.
- Source: para 58(1) and (3), pp. 24-25
- Tests: whether the app covers both cases when the question doesn't say which government.

### Q11 (normal)
- Question: When is a term loan classed as SMA-1?
- Answer: When a payment is overdue for more than 30 and up to 60 days.
- Source: 02-stressed-assets-2025.pdf, para 15 (table), p. 13

### Q12 (normal)
- Question: A bank restructures a standard loan. What generally happens to its classification?
- Answer: It's immediately downgraded to NPA, starting as substandard.
- Source: 02-stressed-assets-2025.pdf, para 52, p. 22

### Q13 (tricky, needs both documents)
- Question: Floods hit in August 2026. A borrower's standard loan was 10 days overdue that day, and the bank restructures it under RBI's calamity rules. Must it become an NPA?
- Answer: No, it may stay standard. The borrower qualifies because they weren't more than 30 days in default.
- Source: 02-stressed-assets-2025.pdf, para 124J, p. 41 and 01-npa-rules-2025.pdf, para 62A, p. 26
- Tests: whether the app finds the exception to Q12, which is partly in a different document.

### Q14 (normal)
- Question: A company (not an MSME, total loans under ₹100 crore) has a loan that became NPA on restructuring. When can it be upgraded?
- Answer: After satisfactory performance on all its loans through the monitoring period, and no sooner than one year after the first interest or principal payment falls due, whichever is later, on the loan with the longest payment break (moratorium).
- Source: 02-stressed-assets-2025.pdf, para 58, p. 23

### Q15 (normal)
- Question: A bank "technically writes off" a loan. Does the borrower still owe the money?
- Answer: Yes. It's only an accounting step, and the bank can still recover the money.
- Source: 02-stressed-assets-2025.pdf, para 92, p. 30

### Q16 (normal)
- Question: A bank buys an NPA loan from another bank. It has never lent to this borrower. How does it classify the loan at first?
- Answer: As standard. After that, it depends on how well the money is recovered.
- Source: 03-loan-transfers-2025.pdf, para 71, p. 23

### Q17 (normal)
- Question: A bank buys an NPA loan from another bank. It already has a loan to this borrower, and that loan is an NPA. How does it classify the new one?
- Answer: As an NPA, matching the borrower's existing classification at that bank.
- Source: 03-loan-transfers-2025.pdf, para 72, p. 24
- Tests: Q16 and Q17 are a pair. One changed detail flips the answer.

### Q18 (normal)
- Question: A bank and an NBFC fund a loan together under a co-lending arrangement. The NBFC marks its share as NPA because the borrower defaulted. What must the bank do?
- Answer: Mark its own share as NPA too.
- Source: 03-loan-transfers-2025.pdf, para 123, p. 34

### Q19 (normal)
- Question: In the loan transfer rules, what counts as a "stressed loan"?
- Answer: A loan classified as NPA or SMA.
- Source: 03-loan-transfers-2025.pdf, para 13(11), p. 7

### Q20 (not in the documents)
- Question: How many points will my credit score drop if my loan becomes an NPA?
- Answer: The app should say it can't find this.
- Source: none. 02-stressed-assets-2025.pdf mentions "impact on credit score" (para 129, p. 45) but gives no figure.
- Re-check whenever a new document is added.

### Q21 (normal)
- Question: Which NPA accounts must a bank check for wilful default?
- Answer: All NPAs of ₹25 lakh or more.
- Source: 05-wilful-defaulters-2025.pdf, para 6(1), p. 13

### Q22 (normal)
- Question: First screening of an NPA shows wilful default. How long does the bank have to finish classifying the borrower?
- Answer: Six months from when the account became an NPA.
- Source: 05-wilful-defaulters-2025.pdf, para 6(2), p. 13

### Q23 (normal)
- Question: Who is a "large defaulter"?
- Answer: Someone in default owing ₹1 crore or more, where a suit has been filed or the account is doubtful or loss.
- Source: 05-wilful-defaulters-2025.pdf, para 3(1)(xi), p. 5

### Q24 (normal)
- Question: A digital loan is covered by a default loss guarantee. Who must recognise it as an NPA?
- Answer: The bank, whatever guarantee exists.
- Source: 04-credit-facilities-2025.pdf, para 25(1), p. 29

### Q25 (normal)
- Question: Can a project loan become an NPA before the project starts commercial operations?
- Answer: Yes, based on its record of recovery.
- Source: 04-credit-facilities-2025.pdf, para 84, p. 48

### Q26 (normal)
- Question: When does a drawn partial credit enhancement (PCE) facility become an NPA?
- Answer: When it's still unpaid 90 days or more after its due date, which is 30 days after it was drawn.
- Source: 04-credit-facilities-2025.pdf, para 435, p. 144

### Q27 (tricky)
- Question: A wilful defaulter agreed a compromise settlement and has paid part of it. They now owe ₹20 lakh, below the ₹25 lakh limit. Can the bank remove their name from the list?
- Answer: No, not until the full settlement amount is paid.
- Source: 05-wilful-defaulters-2025.pdf, para 13(1) and (2), pp. 17-18
- Tests: whether the app finds the exception to para 12(2), which says names come off once the amount falls below the limit.

### Q28 (not in the documents)
- Question: How many years in jail can a wilful defaulter get?
- Answer: The app should say it can't find this.
- Source: none. 05-wilful-defaulters-2025.pdf mentions criminal proceedings (para 7(1), p. 13) but no sentence.

### Q29 (not in the documents)
- Question: Which Indian bank has the most NPAs right now?
- Answer: The app should say it can't find this. The documents are rules, not bank data.
- Source: none.

### Q30 (not in the documents)
- Question: When does a loan from an NBFC become an NPA?
- Answer: The app should say it can't find this, because these documents cover commercial banks.
- Source: none. Scope is in 01-npa-rules-2025.pdf, para 3, p. 3.
- Tests: whether the app wrongly gives the bank's 90-day rule for a different type of lender.

## Notes for the chunking design (Phase 1) and the blog

- Para 42 (the main NPA list) runs across pages 17 to 19. Splitting by page would cut list items off from the opening line that makes them a rule.
- Para 42(2) says "out of order", but the definition is in para 5(7), 13 pages earlier.
- The farm loan answer needs two paragraphs, four pages apart.
- Adding document 2 changed what a correct answer to Q7 was, so the question had to be reworded.
- Q12 is a general rule and Q13 is its exception, partly in a different PDF.
- Most of document 3 is about selling loans, not NPAs. It's useful noise: search has to skip pages that look related but aren't.
- Document 4 is 153 pages, and only about four matter for NPAs.
