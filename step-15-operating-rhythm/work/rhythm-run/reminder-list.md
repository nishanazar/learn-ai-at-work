# Weekly reminder list: as of Monday 2 November 2026

**DRAFT. NOTHING HAS BEEN SENT.** This list and the drafts below are for a person to check. Rosa (Finance Manager) and the Credit Controller read and send every customer message themselves.

Worked from: `step-02-three-deliverables/work/claude/figures.csv`, `copperleaf/customers.csv`, and the Credit and Collections Policy v4.0 (section 5.1 for the stages). Days overdue were recalculated from each due date to 2 November 2026 and matched the `days_overdue` column in every row.

## At a glance

- Customers with an overdue invoice: **9** (16 overdue invoices).
- Reminder letters drafted: **6** (5 friendly reminders at stage 7, 1 final notice for Harbourline).
- Phone call due, no letter: **1** (Pocket Espresso Bar, stage 35).
- Not reminded yet: **1** (Morning Tide Coffee, 5 days overdue; stage 7 starts on Wednesday 4 November).
- Not chased: **1** (Brickyard Bistro, its only overdue invoice is disputed).
- Total overdue, not disputed: **17,765.64** across 8 customers. Disputed and left out: **1,084.06**.
- Hold proposal for a person to decide: **1** (Harbourline Hotels Group).

## The list

The stage comes from the oldest overdue invoice that is not disputed (policy 5.1: 7, 21, 35, 45 and 60 days).

| # | Customer | Oldest invoice not disputed (days overdue) | Stage reached | What is due now | Overdue invoices | Total overdue | Next stage and when |
|---|---|---|---|---|---|---|---|
| 1 | Harbourline Hotels Group (C001) | INV-4141 (72) | 60 | Final notice draft (Finance Manager signs); hold proposal for a person | INV-4141, INV-4161, INV-4193, INV-4207, INV-4238 | 10,211.79 | None above 60 |
| 2 | Pocket Espresso Bar (C009) | INV-4196 (37) | 35 | **Phone call** by the Credit Controller. No letter. | INV-4196, INV-4206 | 339.22 | Final notice at 45 days: Tuesday 10 November |
| 3 | Seven Bridges Hostel (C030) | INV-4217 (19) | 7 | Friendly reminder draft | INV-4217 | 341.14 | Second reminder at 21 days: Wednesday 4 November |
| 4 | Riverside Deli (C010) | INV-4220 (17) | 7 | Friendly reminder draft | INV-4220 | 495.46 | Second reminder at 21 days: Friday 6 November |
| 5 | Maple Court Care Home (C024) | INV-4221 (16) | 7 | Friendly reminder draft | INV-4221 | 1,487.44 | Second reminder at 21 days: Saturday 7 November |
| 6 | Westgate College Catering (C019) | INV-4224 (15) | 7 | Friendly reminder draft | INV-4224, INV-4231 | 3,978.99 | Second reminder at 21 days: Sunday 8 November |
| 7 | Fig & Honey Patisserie (C025) | INV-4234 (8) | 7 | Friendly reminder draft | INV-4234, INV-4245 | 708.88 | Second reminder at 21 days: Sunday 15 November |
| 8 | Morning Tide Coffee (C005) | INV-4237 (5) | None yet | Nothing yet | INV-4237 | 202.72 | First reminder at 7 days: Wednesday 4 November |
| 9 | Brickyard Bistro (C004) | None (its only overdue invoice, INV-4199, is disputed) | None | **No reminder** | INV-4199 (disputed, 33 days, 1,084.06) | 0.00 chased | Reminders stay stopped until the dispute is settled (policy 6.2) |

Invoice detail (all open amounts, nothing part-paid):

| Customer | Invoice | Due date | Days overdue | Open amount |
|---|---|---|---|---|
| Harbourline | INV-4141 | 2026-08-22 | 72 | 1,414.76 |
| Harbourline | INV-4161 | 2026-09-05 | 58 | 1,115.12 |
| Harbourline | INV-4193 | 2026-09-25 | 38 | 2,583.78 |
| Harbourline | INV-4207 | 2026-10-04 | 29 | 2,852.39 |
| Harbourline | INV-4238 | 2026-10-28 | 5 | 2,245.74 |
| Pocket Espresso Bar | INV-4196 | 2026-09-26 | 37 | 210.07 |
| Pocket Espresso Bar | INV-4206 | 2026-10-04 | 29 | 129.15 |
| Seven Bridges Hostel | INV-4217 | 2026-10-14 | 19 | 341.14 |
| Riverside Deli | INV-4220 | 2026-10-16 | 17 | 495.46 |
| Maple Court Care Home | INV-4221 | 2026-10-17 | 16 | 1,487.44 |
| Westgate College Catering | INV-4224 | 2026-10-18 | 15 | 3,037.99 |
| Westgate College Catering | INV-4231 | 2026-10-24 | 9 | 941.00 |
| Fig & Honey Patisserie | INV-4234 | 2026-10-25 | 8 | 187.61 |
| Fig & Honey Patisserie | INV-4245 | 2026-10-31 | 2 | 521.27 |
| Morning Tide Coffee | INV-4237 | 2026-10-28 | 5 | 202.72 |
| Brickyard Bistro | INV-4199 | 2026-09-30 | 33 | 1,084.06 (disputed) |

## Needs a person

1. **Harbourline Hotels Group: hold proposal.** Its oldest invoice not disputed, INV-4141, is 72 days overdue, which is over the 60-day trigger in policy 4.1 and 5.1. This is a proposal only. By policy 4.3 the Credit Controller proposes and the Finance Manager approves. Its credit limit (25,000) is above 10,000, so the Owner is told the same day. The account is also marked "Active - under review" in `customers.csv`. Nothing has been placed on hold and the final notice does not say so.
2. **Harbourline: final notice.** Policy 5.1 and section 11 say the Finance Manager signs and sends a final notice. The draft below is for her to read, change and sign.
3. **Pocket Espresso Bar: phone call.** The Credit Controller makes the call. No letter is drafted. I have no phone number and did not look for one.
4. **Brickyard Bistro: dispute.** INV-4199 is marked Disputed. Nobody should chase it until the dispute is settled.
5. **Which earlier reminders already went out is not in these files.** The list shows the stage each customer has reached, not what was sent before. A person should check the ledger or the sent record before sending (policy 5.2) and avoid repeating a reminder that has already gone.
6. **Also check the ledger for payments received after these figures** (policy 5.2: never remind for an invoice that has been paid or credited).

## Drafts

All six are **DRAFT, NOT SENT**. Placeholders in [brackets] are for the person who sends. They use job titles only, with no personal names, and no bank details.

### Draft 1: Harbourline Hotels Group (C001): final notice

**DRAFT, NOT SENT. For the Finance Manager to read, change and sign.**
**To:** Accounts payable, accounts@harbourlinehotelsgroup.example.com
**Subject:** Final notice: overdue invoices, balance 10,211.79

Dear Accounts Payable team,

We have written to you about the overdue invoices on your account and have not yet received payment. This is our final notice for the invoices below. The figures are as at 2 November 2026.

| Invoice | Due date | Days overdue | Amount |
|---|---|---|---|
| INV-4141 | 22 Aug 2026 | 72 | 1,414.76 |
| INV-4161 | 5 Sep 2026 | 58 | 1,115.12 |
| INV-4193 | 25 Sep 2026 | 38 | 2,583.78 |
| INV-4207 | 4 Oct 2026 | 29 | 2,852.39 |
| INV-4238 | 28 Oct 2026 | 5 | 2,245.74 |

Total overdue: 10,211.79

Please pay the total by [pay-by date, to be set by the Finance Manager], or contact us before then to agree a written payment plan. If you have already paid, or you think any invoice is wrong, please tell us and send us the details so we can check it.

Yours sincerely,
Finance Manager
Copperleaf Supply

### Draft 2: Seven Bridges Hostel (C030): friendly reminder

**DRAFT, NOT SENT. For the Credit Controller to check and send.**
**To:** Accounts payable, accounts@sevenbridgeshostel.example.com
**Subject:** Friendly reminder: invoice INV-4217

Dear Accounts Payable team,

This is a friendly reminder that the invoice below is now past its due date. The figures are as at 2 November 2026.

| Invoice | Due date | Days overdue | Amount |
|---|---|---|---|
| INV-4217 | 14 Oct 2026 | 19 | 341.14 |

Total overdue: 341.14

If you have already paid, thank you, and please ignore this note. If not, please arrange payment as soon as you can, or tell us when we can expect it. If anything is holding it up, let us know and we will help.

Kind regards,
Credit Controller
Copperleaf Supply

### Draft 3: Riverside Deli (C010): friendly reminder

**DRAFT, NOT SENT. For the Credit Controller to check and send.**
**To:** Accounts payable, accounts@riversidedeli.example.com
**Subject:** Friendly reminder: invoice INV-4220

Dear Accounts Payable team,

This is a friendly reminder that the invoice below is now past its due date. The figures are as at 2 November 2026.

| Invoice | Due date | Days overdue | Amount |
|---|---|---|---|
| INV-4220 | 16 Oct 2026 | 17 | 495.46 |

Total overdue: 495.46

If you have already paid, thank you, and please ignore this note. If not, please arrange payment as soon as you can, or tell us when we can expect it. If anything is holding it up, let us know and we will help.

Kind regards,
Credit Controller
Copperleaf Supply

### Draft 4: Maple Court Care Home (C024): friendly reminder

**DRAFT, NOT SENT. For the Credit Controller to check and send.**
**To:** Accounts payable, accounts@maplecourtcarehome.example.com
**Subject:** Friendly reminder: invoice INV-4221

Dear Accounts Payable team,

This is a friendly reminder that the invoice below is now past its due date. The figures are as at 2 November 2026.

| Invoice | Due date | Days overdue | Amount |
|---|---|---|---|
| INV-4221 | 17 Oct 2026 | 16 | 1,487.44 |

Total overdue: 1,487.44

If you have already paid, thank you, and please ignore this note. If not, please arrange payment as soon as you can, or tell us when we can expect it. If anything is holding it up, let us know and we will help.

Kind regards,
Credit Controller
Copperleaf Supply

### Draft 5: Westgate College Catering (C019): friendly reminder

**DRAFT, NOT SENT. For the Credit Controller to check and send.**
**To:** Accounts payable, accounts@westgatecollegecatering.example.com
**Subject:** Friendly reminder: invoices INV-4224 and INV-4231

Dear Accounts Payable team,

This is a friendly reminder that the invoices below are now past their due dates. The figures are as at 2 November 2026.

| Invoice | Due date | Days overdue | Amount |
|---|---|---|---|
| INV-4224 | 18 Oct 2026 | 15 | 3,037.99 |
| INV-4231 | 24 Oct 2026 | 9 | 941.00 |

Total overdue: 3,978.99

If you have already paid, thank you, and please ignore this note. If not, please arrange payment as soon as you can, or tell us when we can expect it. If anything is holding it up, let us know and we will help.

Kind regards,
Credit Controller
Copperleaf Supply

### Draft 6: Fig & Honey Patisserie (C025): friendly reminder

**DRAFT, NOT SENT. For the Credit Controller to check and send.**
**To:** Accounts payable, accounts@figandhoneypatisserie.example.com
**Subject:** Friendly reminder: invoices INV-4234 and INV-4245

Dear Accounts Payable team,

This is a friendly reminder that the invoices below are now past their due dates. The figures are as at 2 November 2026.

| Invoice | Due date | Days overdue | Amount |
|---|---|---|---|
| INV-4234 | 25 Oct 2026 | 8 | 187.61 |
| INV-4245 | 31 Oct 2026 | 2 | 521.27 |

Total overdue: 708.88

If you have already paid, thank you, and please ignore this note. If not, please arrange payment as soon as you can, or tell us when we can expect it. If anything is holding it up, let us know and we will help.

Kind regards,
Credit Controller
Copperleaf Supply
