Simulated manual run — Claude Free does not support scheduled tasks.

**Files and policy used:** `step-02-three-deliverables/work/claude/figures.csv` (for what is still open) and `copperleaf/policies/credit-and-collections-policy.md`, Version 4.0 (approved 20 February 2026, effective 1 March 2026), section 5 for the schedule and section 6.2 for disputes. Position as of Monday 2 November 2026.

This was run by hand in an ordinary chat. No scheduled task ran. It is a **draft**: nothing has been sent, no customer has been contacted, no invoice was changed, and nothing was committed or pushed. A person reads and sends every customer message (policy 5.3).

## Overdue invoices

Sorted by days overdue, most overdue first. "Highest stage" is the highest of the 7, 21, 35, 45 and 60 day stages the invoice has reached (policy 5.1).

| Customer | Invoice | Amount still open | Days overdue | Highest stage reached | Action | Who | Verification |
| --- | --- | ---: | ---: | --- | --- | --- | --- |
| Harbourline Hotels Group | INV-4141 | 1,414.76 | 72 | 60 days | Account placed on hold (section 4) | Finance Manager (Rosa); Credit Controller proposes (4.3) | Needs my check: Rosa decides the hold. Confirm the hold is not already in place |
| Harbourline Hotels Group | INV-4161 | 1,115.12 | 58 | 45 days | Final notice, signed by the Finance Manager | Finance Manager (Rosa); Credit Controller drafts (section 11) | Needs my check: Rosa signs and sends |
| Harbourline Hotels Group | INV-4193 | 2,583.78 | 38 | 35 days | Phone call to the customer's accounts contact | Credit Controller (Ben) | |
| Pocket Espresso Bar | INV-4196 | 210.07 | 37 | 35 days | Phone call to the customer's accounts contact | Credit Controller (Ben) | |
| Harbourline Hotels Group | INV-4207 | 2,852.39 | 29 | 21 days | Second reminder, with a statement of the account | Credit Controller (Ben) | |
| Pocket Espresso Bar | INV-4206 | 129.15 | 29 | 21 days | Second reminder, with a statement of the account | Credit Controller (Ben) | |
| Seven Bridges Hostel | INV-4217 | 341.14 | 19 | 7 days | Friendly reminder email | Credit Controller (Ben) | |
| Riverside Deli | INV-4220 | 495.46 | 17 | 7 days | Friendly reminder email. **Do not send until checked** | Credit Controller (Ben) | **Needs my check:** a payment of 495.46 from Riverside Deli (PAY-9037, received 28 October, reference "OCT STATEMENT") is the same amount but names no invoice. If it is for this invoice, drop it from the list (policy 8.1: never apply it by guesswork; Ben asks the customer) |
| Maple Court Care Home | INV-4221 | 1,487.44 | 16 | 7 days | Friendly reminder email | Credit Controller (Ben) | |
| Westgate College Catering | INV-4224 | 3,037.99 | 15 | 7 days | Friendly reminder email | Credit Controller (Ben) | |
| Westgate College Catering | INV-4231 | 941.00 | 9 | 7 days | Friendly reminder email | Credit Controller (Ben) | |
| Fig & Honey Patisserie | INV-4234 | 187.61 | 8 | 7 days | Friendly reminder email | Credit Controller (Ben) | |
| Morning Tide Coffee | INV-4237 | 202.72 | 5 | None yet | No action yet. First reminder is due at 7 days overdue (4 November) | n/a | |
| Harbourline Hotels Group | INV-4238 | 2,245.74 | 5 | None yet | No action yet. First reminder is due at 7 days overdue (4 November) | n/a | |
| Fig & Honey Patisserie | INV-4245 | 521.27 | 2 | None yet | No action yet. First reminder is due at 7 days overdue (7 November) | n/a | |

15 overdue invoices, 17,765.64 still open in total. 12 have reached a stage and 3 have not reached 7 days yet.

## Left out

- **INV-4199, Brickyard Bistro, 1,084.06 open, 33 days overdue.** Marked "Disputed" in `figures.csv`, so reminders stop until the dispute is settled (6.2). Brickyard's other open invoice, INV-4283, is not yet due, so nothing else on that account is chased. **Needs my check:** confirm the dispute is still open.
- **25 invoices not yet due** (due date after 2 November), including the part-paid INV-4247 (Bluebell Tea House, 50.50 open).

## Needs my check

1. **INV-4220 (Riverside Deli):** see the table. This is the one invoice that may already be paid.
2. **Harbourline Hotels Group:** four of its five invoices are overdue, and the account has invoices at the 60, 45, 35 and 21 day stages at once. Whether to place the hold and how to contact them is Rosa's call. Nothing is drafted for Harbourline.
3. **Second hold trigger (balance more than 10 percent over the credit limit, 4.1):** not tested. It needs the credit limit in `customers.csv` (3.2), which this run did not use. Other accounts may qualify for a hold that is not shown here.
4. **Earlier stages:** the list shows the highest stage reached, not what was already done. Check whether the 7, 21 and 35 day contacts for the older invoices were already made, so nothing is sent twice.
5. **Check against the ledger before anything is sent (5.2):** this list comes from `figures.csv`, not the live ledger. Confirm each invoice is still unpaid, uncredited and undisputed.
