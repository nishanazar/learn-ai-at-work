# Statement pack index: overdue customers as at Monday 2 November 2026 (Step 05)

**File naming:** `statement-pack/` already held `C0xx-<name>.md` and `-v2.md` files plus `index.md` and `index-v2.md`, so a `-v2` name would have overwritten existing work. Every file in this run is named `-v3`, including this index (`index-v3.md`). No existing file was changed, overwritten or deleted.

All letters are **DRAFT, NOT SENT** and need a person to read and send them (policy 5.3). The statements and letters use roles, not personal names.

## Customers in the pack

| Customer no. | Name | Balance | Total overdue (not in dispute) | Oldest overdue days (not in dispute) | Stage | File |
| --- | --- | --- | --- | --- | --- | --- |
| C001 | Harbourline Hotels Group | 10211.79 | 10211.79 | 72 | 60 days: final notice drafted, hold proposal | C001-harbourline-v3.md |
| C004 | Brickyard Bistro | 1880.25 | 0.00 | none (only overdue invoice is in dispute) | None: statement only | C004-brickyard-bistro-v3.md |
| C005 | Morning Tide Coffee | 1539.89 | 202.72 | 5 | None: statement only | C005-morning-tide-v3.md |
| C009 | Pocket Espresso Bar | 339.22 | 339.22 | 37 | 35 days: phone call, no letter | C009-pocket-espresso-v3.md |
| C010 | Riverside Deli | 1144.43 | 495.46 | 17 | 7 days: friendly reminder drafted | C010-riverside-deli-v3.md |
| C019 | Westgate College Catering | 4699.53 | 3978.99 | 15 | 7 days: friendly reminder drafted | C019-westgate-college-v3.md |
| C024 | Maple Court Care Home | 2417.84 | 1487.44 | 16 | 7 days: friendly reminder drafted | C024-maple-court-v3.md |
| C025 | Fig & Honey Patisserie | 1316.03 | 708.88 | 8 | 7 days: friendly reminder drafted | C025-fig-and-honey-v3.md |
| C030 | Seven Bridges Hostel | 341.14 | 341.14 | 19 | 7 days: friendly reminder drafted | C030-seven-bridges-v3.md |

Drafts: 1 final notice (Finance Manager to sign) and 5 friendly reminders (Credit Controller to sign). No customer reached the 21-day stage.

## Needs a person

I have not resolved any of these.

1. **C009 Pocket Espresso Bar: call due (Credit Controller).** The oldest overdue invoice, INV-4196 (210.07, due 2026-09-26), is 37 days overdue, which reaches the 35-day phone-call stage (policy 5.1). Total overdue is 339.22. A call is not a letter, so no letter is drafted. The Credit Controller decides when to call.
2. **C001 Harbourline Hotels Group: hold proposal.** INV-4141 (1414.76, due 2026-08-22) is 72 days overdue, past the 60-day trigger (policy 4.1). The Credit Controller proposes and the Finance Manager approves (4.3, section 11). The credit limit is 25000, above 10,000, so the Owner is told the same day (4.3). The draft final notice does not say the account is on hold. Decision for a person: whether to propose and approve a hold.
3. **C001 Harbourline Hotels Group: account status is "Active - under review"**, not "Active". The files don't say what "under review" means, so I haven't guessed. A person should say whether it changes how the account is handled.
4. **C001 Harbourline Hotels Group: final notice signature.** The 45-day final notice is for the Finance Manager to read, sign and send (5.1, 11). It lists all five overdue invoices, in total 10211.79.
5. **C004 Brickyard Bistro: disputed invoice.** INV-4199 (1084.06, due 2026-09-30, 33 days past due) is marked Disputed in `figures.csv`. The reason and evidence are not in the three files. Policy 6.1 says a dispute is logged with the invoice number, reason and evidence, so a person needs to find that record. The invoice is not chased (5.2, 6.2). Its other invoice, INV-4283 (796.19), is not yet due.
6. **Letters need things the three files don't hold.** Policy 5.2 says reminders are drafted from the approved templates. I had no approved template, so the wording is my own and should be compared with the template. The files have no credits or unallocated payments (the statements say so), and I wrote no bank details or payment instructions beyond "as shown on the invoice". Also, the files give no currency.

**Checked, nothing to report:** no customer's balance is over its credit limit (3.5); every other account status is "Active"; every customer and name in `figures.csv` is in `customers.csv` and the names match; my recomputed days overdue match the `days_overdue` column for every invoice, so there are no differences from Step 1.

## Left out

Customers with open invoices but none past due on 2 November 2026:

| Customer no. | Name | Open balance | Reason |
| --- | --- | --- | --- |
| C002 | Little Fern Café | 431.80 | All open invoices are not yet due |
| C006 | Olive & Thyme Kitchen | 773.13 | All open invoices are not yet due |
| C007 | Saltmarsh Inn | 2157.01 | All open invoices are not yet due |
| C014 | Quarry Lane Café | 208.04 | All open invoices are not yet due |
| C015 | The Lantern Room | 6484.91 | All open invoices are not yet due |
| C016 | Bluebell Tea House | 50.50 | Only open invoice (part paid) is not yet due |
| C017 | Ember Grill House | 471.09 | All open invoices are not yet due |
| C018 | Station Square Kiosks | 996.85 | All open invoices are not yet due |
| C026 | Corner Cup Coffee Co. | 818.52 | All open invoices are not yet due |
| C028 | Peppercorn Noodle Bar | 596.28 | All open invoices are not yet due |

## Self-check (brief, Step 6)

- Re-added every statement's balance from its rows: all agree with `figures.csv`, and each overdue total agrees too (also checked by script).
- No letter lists a disputed invoice, a personal name or bank details, and none says an account is on hold.
- Each stage was checked against the policy 5.1 table above: 72 days gives 60, 37 gives 35, 19, 17, 16, 15 and 8 give 7, and 5 gives none.

## Finished

- **Time finished:** 9 December 2026. I have no clock, so I can't give the time of day. Please add it if you want it recorded.
- **Files read:** `AGENTS.md`; `step-05-overnight-client-job/work/brief.md`; and the three files the brief allows: `step-02-three-deliverables/work/claude/figures.csv`, `copperleaf/customers.csv`, `copperleaf/policies/credit-and-collections-policy.md` (version 4.0). I also listed the contents of the `step-05-overnight-client-job` folder, its `work` folder and `statement-pack/` to find file names, but did not open any existing statement-pack file, `morning-check.md` or any other `copperleaf/` file.
- **Not sure of:**
  - You didn't choose between my options A and B on file naming, so I used A (the `-v3` names). The brief only covers `-v2` and its last step asks for the notes on `index.md`; I put them here in `index-v3.md` instead so that nothing existing was edited.
  - The policy says the hold trigger is "more than 60" days in 4.1 but lists 60 days in the 5.1 table. It doesn't matter here (the longest overdue is 72 days), but the Finance Manager should confirm which applies on day 60 exactly.
  - Stage-7 reminders were written from my own wording because no approved template was in the allowed files.
