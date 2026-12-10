# Reminder list as of Monday 2 November 2026 (draft)

**Files used:**
- `step-11-ai-fluency/work/4d-plan.md` (the plan this list follows)
- `step-02-three-deliverables/work/claude/figures.csv` (invoices and amounts)
- `copperleaf/policies/credit-and-collections-policy.md`, version 4.0, section 5.1 (reminder schedule), 5.2 (no reminder for paid, credited or disputed invoices) and 11 (who acts)

**Written by AI, as the plan requires. DRAFT ONLY: nothing has been sent, and no reminder, email or message has gone to any customer.** A human checks every row against `figures.csv` and the policy and signs before any reminder is sent (policy 5.3, 10.4). Days overdue = 2 November 2026 minus the due date, recomputed from `due_date`; it matches the `days_overdue` column on every row.

**Data care:** only the company's invoice data is used, with customer numbers and company names only. No contact names, phone numbers, email addresses or bank details.

## Run log

| What | When | How many times |
| --- | --- | --- |
| AI drafted this list | 10 December 2026, about 04:15 UTC (the AI's sandbox clock; the list's "as of" date is 2 November 2026) | 1 |
| Reminders sent to customers | Not run | 0 |

## Reminders due as of 2 November 2026

One row per overdue invoice that is not in dispute and has reached at least the 7-day stage, oldest first. The stage is the highest row of policy 5.1 the invoice's days overdue has reached.

| Customer no. | Customer | Invoice | Due date | Amount open | Days overdue | Stage reached (policy 5.1) | Action and who |
| --- | --- | --- | --- | --- | --- | --- | --- |
| C001 | Harbourline Hotels Group | INV-4141 | 2026-08-22 | 1414.76 | 72 | 60 days | Hold proposal: Credit Controller proposes, Finance Manager approves (4.3, 11); the Owner is told the same day because the limit is above 10000. Final notice is the last letter in the schedule. |
| C001 | Harbourline Hotels Group | INV-4161 | 2026-09-05 | 1115.12 | 58 | 45 days | Final notice, signed by the Finance Manager |
| C001 | Harbourline Hotels Group | INV-4193 | 2026-09-25 | 2583.78 | 38 | 35 days | Phone call, Credit Controller (no letter) |
| C009 | Pocket Espresso Bar | INV-4196 | 2026-09-26 | 210.07 | 37 | 35 days | Phone call, Credit Controller (no letter) |
| C009 | Pocket Espresso Bar | INV-4206 | 2026-10-04 | 129.15 | 29 | 21 days | Second reminder with statement, Credit Controller |
| C001 | Harbourline Hotels Group | INV-4207 | 2026-10-04 | 2852.39 | 29 | 21 days | Second reminder with statement, Credit Controller |
| C030 | Seven Bridges Hostel | INV-4217 | 2026-10-14 | 341.14 | 19 | 7 days | Friendly reminder, Credit Controller |
| C010 | Riverside Deli | INV-4220 | 2026-10-16 | 495.46 | 17 | 7 days | Friendly reminder, Credit Controller |
| C024 | Maple Court Care Home | INV-4221 | 2026-10-17 | 1487.44 | 16 | 7 days | Friendly reminder, Credit Controller |
| C019 | Westgate College Catering | INV-4224 | 2026-10-18 | 3037.99 | 15 | 7 days | Friendly reminder, Credit Controller |
| C019 | Westgate College Catering | INV-4231 | 2026-10-24 | 941.00 | 9 | 7 days | Friendly reminder, Credit Controller |
| C025 | Fig & Honey Patisserie | INV-4234 | 2026-10-25 | 187.61 | 8 | 7 days | Friendly reminder, Credit Controller |

Where one customer has several rows, a person decides whether to send one letter for the highest stage with all overdue invoices listed, as the Step 05 pack does, or follow each invoice separately.

## Skipped by the AI (not reminded)

| Customer no. | Customer | Invoice | Amount open | Days overdue | Why skipped |
| --- | --- | --- | --- | --- | --- |
| C004 | Brickyard Bistro | INV-4199 | 1084.06 | 33 | In dispute (`age_band` is "Disputed"). Policy 5.2 and 6.2: reminders stop until the dispute is settled. |
| C005 | Morning Tide Coffee | INV-4237 | 202.72 | 5 | Under 7 days overdue, so no stage reached yet |
| C001 | Harbourline Hotels Group | INV-4238 | 2245.74 | 5 | Under 7 days overdue, so no stage reached yet |
| C025 | Fig & Honey Patisserie | INV-4245 | 521.27 | 2 | Under 7 days overdue, so no stage reached yet |

Not yet due and not listed: all other open invoices in `figures.csv`. Reminders already sent: not recorded in `figures.csv`.

## For the human check

- **Compare against the source.** Check every row's invoice number, due date, amount open and days overdue against `figures.csv`, and every stage against policy 5.1.
- **Nothing in the files shows which reminders have already gone out.** A person should check before sending, so that no customer gets the same stage twice.
- **No invoice in `figures.csv` is recorded as paid or credited.** Policy 5.2 says to check against the ledger first, and I haven't seen the ledger.
- **High-risk decisions stay with people:** the hold proposal on C001, the phone calls, and every send.
- **Rows by stage:** 7 days, 6 invoices; 21 days, 2; 35 days, 2 (calls); 45 days, 1; 60 days, 1.
- Where I wasn't sure: the plan says the AI "will skip it" without saying what, so I read it as disputed invoices and those not yet at a stage. I also read "reminder list" as one row per invoice. Please correct me if the plan meant something else.
