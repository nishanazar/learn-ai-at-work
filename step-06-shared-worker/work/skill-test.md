# Skill test: Westgate College Catering, INV-4224

Comparing two drafts of a payment reminder to Westgate College Catering that cover INV-4224. Nothing was sent. Nothing was committed or pushed.

## What is being compared

| | Without the skill | With the skill |
| --- | --- | --- |
| File | `step-05-overnight-client-job/work/statement-pack/C019-westgate-college-v2.md` (the letter below the statement) | `step-06-shared-worker/work/reminder-westgate-college-INV-4224.md` |
| How it was made | During the overnight statement pack job, run from `brief.md`, before the skill was saved | After the skill was saved, following its six steps |
| Request | Every overdue customer on 2 November 2026 | "Draft a payment reminder to Westgate College Catering for INV-4224" |

**Limits of this test (read before trusting it):**
- The "without" draft was not made as a clean A/B test. It came from a different job, and it was written by the same worker that later wrote the "with" draft. It is the closest no-skill draft that exists. A fresh no-skill draft of INV-4224 alone was not made.
- The two requests differ. The pack letter covers all of Westgate's overdue invoices, and the new request named one. Some differences below come from the request, not the skill, and the table says which.
- The `brief.md` already held most of the skill's rules, so the skill's effect on the letter itself is small. Its main effect is on the process around it.

## What the two drafts have in common

- Both are marked DRAFT, NOT SENT, with the Credit Controller as signer and "Stage: 7 days, policy 5.1".
- Both are addressed to "Accounts team, Westgate College Catering" at the accounts email in `customers.csv`.
- Both use the same plain, friendly tone, and neither mentions a hold, bank details, a phone number or a personal name.
- Both ask for payment "as shown on the invoice" or for the customer to get in touch.
- INV-4224 is the same in both: due 2026-10-18, 3037.99 open, 15 days overdue on 2 November 2026.

## What changed

| # | Change | Without the skill | With the skill | Caused by the skill, or by the request? |
| --- | --- | --- | --- | --- |
| 1 | Invoices listed | INV-4224 and INV-4231, total 3978.99 | INV-4224 only, total 3037.99 | The request (it named one invoice). The skill's step 4 would list all overdue invoices that are not in dispute, so the skill alone would not have narrowed it. |
| 2 | Subject line | "Friendly reminder: invoices past their due dates" | "Friendly reminder: invoice INV-4224 past its due date" | Neither; wording follows from change 1. |
| 3 | Figures re-checked before drafting | Figures read once for the whole pack | The latest `figures.csv` was read again first, to confirm the invoice is open and not disputed | The skill (step 1). |
| 4 | "Basis" line at the top | None | "Basis: figures as of 2 November 2026 ... 15 days overdue" | Neither. The skill doesn't ask for it. It was added by the worker. Consider adding it to the skill, or remove it from the letter. |
| 5 | Date assumption flagged | Brief fixed "today" as 2 November 2026 | No date given, so 2 November 2026 was assumed, and the reply said a later date changes the stage (52 days overdue on 9 December would mean a final notice signed by the Finance Manager) | The skill (step 2: use the date the person gives). |
| 6 | Other overdue invoice flagged | INV-4231 was in the letter | INV-4231 was left out and flagged in the reply | The request, plus the skill's stop-and-tell habit. |
| 7 | Staleness warning | In the index under "Needs a person" | In the reply: the figures file may be out of date, so check the ledger before sending | The skill (step 1) and policy 5.2. |
| 8 | Statement | Statement of the account above the letter | No statement | The request. The 7-day stage doesn't require a statement. |

## Summary

- The wording of the letter is almost the same. The skill mainly changed how the draft was made: a fresh check of the figures, an explicit date check, and a warning that the stage depends on the date.
- The two most useful changes (3 and 5) guard against sending a letter at the wrong stage or for a paid invoice.
- Change 4 is not from the skill. If Rosa doesn't want a "Basis" line in a letter, it should be removed.

## Confirmation

Ben, please fill in below. This has not been confirmed by anyone yet.

- [ ] I have read every change above, and each one is a change Rosa would want.
- Changes Rosa would not want (by number), and why: ______________________
- Confirmed by: ______________________ Date: ______________________

Rosa has not seen this. Any approval of the skill's rules is hers to give, not the worker's.
