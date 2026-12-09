# Statement pack index: overdue customers at Monday 2 November 2026

All letters are **DRAFT, NOT SENT**. Nothing was sent, and nobody was contacted. A person checks and signs each one (policy 5.3, 10.4).

## Customers in the pack

| Customer | Name | Balance | Total overdue (not in dispute) | Oldest overdue, days (not in dispute) | Stage | File |
| --- | --- | --- | --- | --- | --- | --- |
| C001 | Harbourline Hotels Group | 10211.79 | 10211.79 | 72 | 60 days: hold proposed (see Needs a person). Draft final notice (45 days, Finance Manager signs) | C001-harbourline.md |
| C004 | Brickyard Bistro | 1880.25 | 0.00 | none (only overdue invoice is in dispute) | None (policy 5.2, 6.2). Statement only | C004-brickyard-bistro.md |
| C005 | Morning Tide Coffee | 1539.89 | 202.72 | 5 | None (under 7 days). Statement only | C005-morning-tide.md |
| C009 | Pocket Espresso Bar | 339.22 | 339.22 | 37 | 35 days: phone call due, no letter | C009-pocket-espresso.md |
| C010 | Riverside Deli | 1144.43 | 495.46 | 17 | 7 days: friendly reminder drafted | C010-riverside-deli.md |
| C019 | Westgate College Catering | 4699.53 | 3978.99 | 15 | 7 days: friendly reminder drafted | C019-westgate-college.md |
| C024 | Maple Court Care Home | 2417.84 | 1487.44 | 16 | 7 days: friendly reminder drafted | C024-maple-court.md |
| C025 | Fig & Honey Patisserie | 1316.03 | 708.88 | 8 | 7 days: friendly reminder drafted | C025-fig-and-honey.md |
| C030 | Seven Bridges Hostel | 341.14 | 341.14 | 19 | 7 days: friendly reminder drafted | C030-seven-bridges.md |

Nine customers, six draft letters (one final notice, five friendly reminders). No customer reached the 21-day stage. I recomputed days overdue from every due date; none differed from `figures.csv`. Every customer number and name in `figures.csv` matches `customers.csv`.

## Needs a person

1. **C009 Pocket Espresso Bar: phone call due (stage 35, policy 5.1).** Oldest overdue invoice INV-4196 is 37 days overdue (210.07), and INV-4206 is 29 days (129.15). The Credit Controller makes the call to the customer's accounts contact. The call is not a letter, so no letter was drafted. A person decides whether a short call note would help. No phone number is in the files used.

2. **C001 Harbourline Hotels Group: hold proposal (stage 60, policy 4.1, 4.3, 11).** INV-4141 is 72 days overdue, which is past the 60-day trigger. INV-4161 reaches 60 days on 4 November 2026. The Credit Controller proposes the hold and the Finance Manager approves it. The credit limit is 25,000, which is above 10,000, so the Owner is told the same day. The balance (10211.79) is well under the limit, so the 10-percent-over trigger does not apply. I proposed or approved nothing. The draft final notice (45 days, Finance Manager signs) does not mention a hold. A person decides whether to propose a hold and what, if anything, to tell the customer about it.

3. **C001 Harbourline: account status is "Active - under review".** The files used do not say what the review is about or whether it affects the letter. I did not guess.

4. **C004 Brickyard Bistro: disputed invoice.** `figures.csv` only marks INV-4199 (1084.06, 33 days past due) as "Disputed". The reason, the evidence and the date it was logged (policy 6.1) are not in the files used, and neither is whether the dispute is settled. The statement shows it as "In dispute" and no reminder was drafted. A person confirms the dispute is logged and decides when chasing resumes.

5. **Interpretation I made: invoices under 7 days overdue are left out of letters.** The brief says to list "the overdue invoices that are not in dispute" in each letter. Policy 5.1 chases an invoice at 7 days. So I listed only invoices that have reached 7 days. This affects two letters: C001 (INV-4238, 5 days, 2245.74, not listed) and C025 (INV-4245, 2 days, 521.27, not listed). Both invoices are on their statements, and each letter's banner says so. A person decides whether they should be in the letters. The totals in those two letters therefore differ from the "total overdue" on the statement.

6. **C005 Morning Tide Coffee.** Its only overdue invoice is 5 days overdue, so it gets a statement and no letter. Nothing further to decide unless a person wants an earlier courtesy contact.

7. **No approved templates in the files used (policy 5.2).** Reminders are meant to be drafted from approved templates. None were available to me, so the letters use plain wording of my own. The final notice and the reminders have no deadline or consequence beyond what the policy gives. A person checks the wording against the real templates.

8. **Amounts are not checked against the ledger (policy 5.2).** The only source of amounts was `figures.csv`, which is a step 02 work file, not the ledger. I was not allowed to read the payment files. So payments received after `figures.csv` was made, credits, and unallocated payments are not reflected. Each statement says no credits or unallocated payments are recorded in the files used. A person checks every amount against the ledger before signing.

9. **Statement enclosure in the final notice.** The Harbourline final notice says a statement is enclosed. A person has to attach the statement from the top of the same file. No letter has a payment deadline or bank details, because none are in the files used.

## Left out

Customers with open invoices but none past due on 2 November 2026 (not in the pack):

- C002 Little Fern Café: only a not-yet-due invoice.
- C006 Olive & Thyme Kitchen: only a not-yet-due invoice.
- C007 Saltmarsh Inn: only a not-yet-due invoice.
- C014 Quarry Lane Café: only a not-yet-due invoice.
- C015 The Lantern Room: only not-yet-due invoices.
- C016 Bluebell Tea House: INV-4247 is part-paid and not yet due (due 4 November).
- C017 Ember Grill House: only a not-yet-due invoice.
- C018 Station Square Kiosks: only not-yet-due invoices.
- C026 Corner Cup Coffee Co.: only a not-yet-due invoice.
- C028 Peppercorn Noodle Bar: only a not-yet-due invoice.

Customers with no open invoice in `figures.csv` are not listed.

## Finish note

**Finished:** 9 December 2026, 03:49 UTC. This is the clock of the machine I ran my calculations on, not necessarily your local time, and I have no clock for your computer.

**Files I read for this job:**
- `step-05-overnight-client-job/work/brief.md`
- `step-02-three-deliverables/work/claude/figures.csv`
- `copperleaf/customers.csv`
- `copperleaf/policies/credit-and-collections-policy.md`

I also listed the `work/` folder to check it was empty before I started, and I checked my totals with a small calculation outside the repo.

**Not run input, but you should know:** earlier in this same conversation, while helping you write the brief and before this run, I also read `AGENTS.md` and `step-05-overnight-client-job/README.md`. The brief does not allow those as inputs to the job. My judgement in item 5 above (leaving out invoices under 7 days) is consistent with what the README's check list says, so I may have been influenced by it. I also rewrote `C001-harbourline.md` once during this run, to add the INV-4238 note to its banner. It was my own file from this run.

**What I wasn't sure of:** items 1 to 9 above. The biggest are the hold proposal for Harbourline (item 2), the call for Pocket Espresso Bar (item 1), the under-7-day invoices (item 5), and that amounts are unchecked against the ledger (item 8).

**Not done, by design:** nothing was sent, emailed, messaged, paid or deleted, and nobody was contacted. I changed nothing outside `step-05-overnight-client-job/work/`, and I did not commit or push.
