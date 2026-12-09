# Statement pack index (v2): overdue customers on 2 November 2026

All letters are **DRAFT, NOT SENT**. Nothing has been sent, emailed, messaged, paid or deleted, and no customer has been contacted. A person reads and sends every customer message (policy 5.3).

**Note on file names:** `statement-pack/` already held a file for every customer below and an `index.md` when this run started. Following the brief, none of them was deleted, overwritten or opened. This run's files all end in `-v2.md`, including this index (`index-v2.md`).

## Customers in the pack

| Customer no. | Name | Balance | Total overdue (not in dispute) | Oldest overdue days (not in dispute) | Stage | File |
| --- | --- | --- | --- | --- | --- | --- |
| C001 | Harbourline Hotels Group | 10211.79 | 10211.79 | 72 | 60 days: final notice drafted, hold proposal | C001-harbourline-v2.md |
| C004 | Brickyard Bistro | 1880.25 | 0.00 | none (only overdue invoice is in dispute) | None: statement only | C004-brickyard-bistro-v2.md |
| C005 | Morning Tide Coffee | 1539.89 | 202.72 | 5 | None: statement only | C005-morning-tide-v2.md |
| C009 | Pocket Espresso Bar | 339.22 | 339.22 | 37 | 35 days: phone call, no letter | C009-pocket-espresso-v2.md |
| C010 | Riverside Deli | 1144.43 | 495.46 | 17 | 7 days: draft reminder | C010-riverside-deli-v2.md |
| C019 | Westgate College Catering | 4699.53 | 3978.99 | 15 | 7 days: draft reminder | C019-westgate-college-v2.md |
| C024 | Maple Court Care Home | 2417.84 | 1487.44 | 16 | 7 days: draft reminder | C024-maple-court-v2.md |
| C025 | Fig & Honey Patisserie | 1316.03 | 708.88 | 8 | 7 days: draft reminder | C025-fig-and-honey-v2.md |
| C030 | Seven Bridges Hostel | 341.14 | 341.14 | 19 | 7 days: draft reminder | C030-seven-bridges-v2.md |

## Needs a person

1. **C009 Pocket Espresso Bar: call due (Credit Controller).** The oldest overdue invoice that is not in dispute is INV-4196, 37 days overdue (due 2026-09-26), which is the 35-day stage: a phone call (policy 5.1). A call is not a letter, so no letter was drafted. Total overdue is 339.22 across INV-4196 and INV-4206 (29 days). A request in the chat asked for a "second reminder" for this customer. The schedule puts the account past the 21-day second-reminder stage and at the call stage, and the files used don't show what was sent before. The Credit Controller decides whether to call and whether any letter is wanted.
2. **C001 Harbourline Hotels Group: hold proposal.** The oldest overdue invoice that is not in dispute (INV-4141) is 72 days overdue, which reaches the 60-day stage and the hold trigger in policy 4.1. The Credit Controller proposes a hold and the Finance Manager approves it (4.3, 11). The credit limit is 25000, above 10000, so the Owner is told the same day. The draft final notice does not say the account is on hold.
3. **C001 Harbourline Hotels Group: account status is "Active - under review"**, not "Active". I don't know what this means for the account or for the letter, so a person should decide.
4. **C004 Brickyard Bistro: disputed invoice.** INV-4199 (1084.06, 33 days past due) has band "Disputed" in `figures.csv`. The files give no reason or evidence for the dispute. A person should confirm that it was logged with its reason and evidence (policy 6.1) and when it will be settled. It is not chased and gets no letter.
5. **Letters need things the three files don't hold.** There are no approved reminder templates (policy 5.2 says reminders are drafted from them), so the wording is my own and should be checked against the real templates. The files hold no bank details and the letters give none beyond "as shown on the invoice". No credits or unallocated payments are recorded, so a person should check each account against the ledger before sending (5.2), in case a payment or credit has arrived since `figures.csv` was made.
6. **C001 final notice wording.** I wrote that a statement is enclosed. The policy requires a statement only with the 21-day reminder, so the Finance Manager should decide whether to send one with the final notice.

Checked and nothing to report: no balance is over its credit limit (the nearest is C005 at 1539.89 against 2500). Every customer number and name in `figures.csv` matches `customers.csv`. My days-overdue figures matched the `days_overdue` column for every invoice.

## Left out (open invoices, none past due on 2 November 2026)

- C002 Little Fern Café: one invoice, due 2026-11-19.
- C006 Olive & Thyme Kitchen: one invoice, due 2026-11-26.
- C007 Saltmarsh Inn: one invoice, due 2026-11-21.
- C014 Quarry Lane Café: one invoice, due 2026-11-25.
- C015 The Lantern Room: five invoices, earliest due 2026-11-12.
- C016 Bluebell Tea House: one part-paid invoice, due 2026-11-04.
- C017 Ember Grill House: one invoice, due 2026-11-18.
- C018 Station Square Kiosks: two invoices, earliest due 2026-11-14.
- C026 Corner Cup Coffee Co.: one invoice, due 2026-11-06.
- C028 Peppercorn Noodle Bar: one invoice, due 2026-11-22.

Customers in `customers.csv` with no open invoices at all are not in the pack and are not listed.

## Self-check (brief step 6)

Each statement's balance was re-added from its rows and matches the sum of `amount_open` in `figures.csv`, and each overdue total matches too. No letter contains a disputed invoice, a personal name or bank details. Each stage was checked against the policy 5.1 table.

## Finished

- **Time finished:** 9 December 2026. I have no clock, so I can't give a time of day.
- **Files read:** `step-02-three-deliverables/work/claude/figures.csv`, `copperleaf/customers.csv`, `copperleaf/policies/credit-and-collections-policy.md`, plus `AGENTS.md` and `step-05-overnight-client-job/work/brief.md`. I listed the contents of `work/` and `statement-pack/` but opened none of the files already there, including `morning-check.md`.
- **Not sure about:**
  - The brief says to add this section to the end of `index.md`. I put it here instead so as not to overwrite the existing `index.md`. A person can move it.
  - Policy 4.1 says "more than 60 days" and 5.1 says "60". This doesn't change any result, because the only case (C001) is 72 days.
  - Whether the "-25"-style negative numbers in the days overdue column of the statements suit Rosa. They show days until due for invoices not yet due.
