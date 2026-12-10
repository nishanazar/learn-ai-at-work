# Statement pack index (version 4): overdue customers on Monday 2 November 2026

**All drafts. Nothing has been sent.** Every letter is marked DRAFT, NOT SENT. A person reads and sends every customer message (policy 5.3). Rosa (Finance Manager) checks and signs.

**File names:** `statement-pack/` already held the original files and `-v2` and `-v3` versions. None was read, changed or deleted. This run's files end in `-v4`, and this index is `index-v4.md`. The finish note is at the end of this file, not appended to the existing `index.md`.

## Customers in the pack (9)

| Customer no. | Name | Balance | Total overdue (not in dispute) | Oldest overdue days (not in dispute) | Stage | File |
| --- | --- | --- | --- | --- | --- | --- |
| C001 | Harbourline Hotels Group | 10211.79 | 10211.79 | 72 | 60 days: final notice drafted, hold proposal | C001-harbourline-v4.md |
| C004 | Brickyard Bistro | 1880.25 | 0.00 | none (only overdue invoice is in dispute) | None, statement only | C004-brickyard-bistro-v4.md |
| C005 | Morning Tide Coffee | 1539.89 | 202.72 | 5 | None, statement only | C005-morning-tide-v4.md |
| C009 | Pocket Espresso Bar | 339.22 | 339.22 | 37 | 35 days: phone call, no letter | C009-pocket-espresso-v4.md |
| C010 | Riverside Deli | 1144.43 | 495.46 | 17 | 7 days: friendly reminder (draft) | C010-riverside-deli-v4.md |
| C019 | Westgate College Catering | 4699.53 | 3978.99 | 15 | 7 days: friendly reminder (draft) | C019-westgate-college-v4.md |
| C024 | Maple Court Care Home | 2417.84 | 1487.44 | 16 | 7 days: friendly reminder (draft) | C024-maple-court-v4.md |
| C025 | Fig & Honey Patisserie | 1316.03 | 708.88 | 8 | 7 days: friendly reminder (draft) | C025-fig-and-honey-v4.md |
| C030 | Seven Bridges Hostel | 341.14 | 341.14 | 19 | 7 days: friendly reminder (draft) | C030-seven-bridges-v4.md |

## Needs a person

1. **Harbourline Hotels Group (C001): hold proposal (policy 4.1, 4.3, 11).** Oldest overdue invoice INV-4141 is 72 days overdue, past the 60-day trigger. Total overdue and balance are 10211.79 against a credit limit of 25000. The Credit Controller proposes a hold and the Finance Manager approves. The limit is above 10,000, so the Owner is told the same day. A final notice is drafted for the Finance Manager to sign. It does not say the account is on hold.
2. **Harbourline Hotels Group (C001): account status.** `customers.csv` shows "Active - under review". The files don't say what "under review" means or who is reviewing. A person decides whether it affects the hold proposal or the final notice.
3. **Pocket Espresso Bar (C009): call due (Credit Controller).** Oldest overdue invoice INV-4196 is 37 days overdue, at the 35-day stage. Overdue total 339.22 across INV-4196 (37 days) and INV-4206 (29 days). The Credit Controller decides when to phone the accounts contact. No letter is drafted.
4. **Brickyard Bistro (C004): disputed invoice.** INV-4199, 1084.06, due 2026-09-30, is marked "Disputed" in `figures.csv`. The files don't hold the reason or the evidence, and policy 6.1 says a dispute is logged with both. It is not chased (5.2, 6.2), so there is no reminder. A person decides who owns the dispute, whether it is logged and how it gets settled. INV-4283 (796.19) is not yet due.
5. **Reminder wording and checks the files don't hold.** The policy (5.2) says reminders are drafted from approved templates and checked against the ledger before sending. No template and no ledger are in the three files. The letters were written from the brief's description and may not match the approved templates. A person checks each against the ledger for payments or credits since `figures.csv` was made. No bank details are in the files, so the letters say only "as shown on the invoice". No credits or unallocated payments are recorded in the files.
6. **Balance over credit limit (3.5): none found.** Every customer in the pack is under its limit. The nearest is Westgate College Catering at 4699.53 against 15000.
7. **Customer or name mismatches: none found.** Every customer and name in `figures.csv` matches `customers.csv`.
8. **Differences in days overdue (Step 1): none found.** Every recomputed figure matches the `days_overdue` column.

## Left out (open invoices, none past due on 2 November 2026)

| Customer no. | Name | Reason |
| --- | --- | --- |
| C002 | Little Fern Café | Only open invoice INV-4271 is due 2026-11-19. |
| C006 | Olive & Thyme Kitchen | Only open invoice INV-4281 is due 2026-11-26. |
| C007 | Saltmarsh Inn | Only open invoice INV-4275 is due 2026-11-21. |
| C014 | Quarry Lane Café | Only open invoice INV-4277 is due 2026-11-25. |
| C015 | The Lantern Room | Earliest due date among its five open invoices is 2026-11-12 (INV-4262). |
| C016 | Bluebell Tea House | Only open invoice INV-4247 (50.50 open, part paid) is due 2026-11-04. |
| C017 | Ember Grill House | Only open invoice INV-4268 is due 2026-11-18. |
| C018 | Station Square Kiosks | Earliest due date among its two open invoices is 2026-11-14 (INV-4265). |
| C026 | Corner Cup Coffee Co. | Only open invoice INV-4251 is due 2026-11-06. |
| C028 | Peppercorn Noodle Bar | Only open invoice INV-4276 is due 2026-11-22. |

## Finish note

- **Time finished:** 9 December 2026 (the date I was given). I have no clock, so I can't give the time of day.
- **Files read (only the three the brief allows):**
  1. `step-02-three-deliverables/work/claude/figures.csv`
  2. `copperleaf/customers.csv`
  3. `copperleaf/policies/credit-and-collections-policy.md` (version 4.0)

  I also read `AGENTS.md` and `step-05-overnight-client-job/work/brief.md`, and listed the `work/` and `statement-pack/` folders to see what already existed.
- **Checks done:** Every statement's balance was re-added from its rows. Each balance and overdue total was compared with `figures.csv`. Each stage was checked against the brief's table. No letter has a disputed invoice, a personal name, bank details or hold wording.
- **Not sure about:**
  - The files say "today" is 2 November 2026, but this run happened on 9 December 2026. All figures use 2 November, as the brief says.
  - Policy 4.1 says "more than 60 days" and 5.1 says "60". Harbourline is at 72, so both agree here.
  - The brief doesn't say what to show in the days overdue column for invoices not yet due. I used a dash, explained under each statement.
  - The letters say a statement is enclosed (Harbourline's final notice only). Whether to attach one is for the Finance Manager.
  - The brief tells me to add this note to `index.md`, which already exists. I put it here instead, to avoid changing a file that was already there.
