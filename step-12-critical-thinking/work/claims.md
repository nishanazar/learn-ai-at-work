# Claims in the Harbourline draft

Every claim in my first draft ("Should Copperleaf stop Harbourline Hotels Group's deliveries? (C001)"), one per row, in the order the draft makes them. The **Checked?** column is empty for you to fill in.

File names used below:
- **ledger** = `step-02-three-deliverables/work/claude/figures.csv`
- **customers** = `copperleaf/customers.csv`
- **email** = `copperleaf/emails/01-harbourline-payment-delay.md`
- **policy** = `copperleaf/policies/credit-and-collections-policy.md`

| # | Claim | Type | Evidence | Checked? |
| --- | --- | --- | --- | --- |
| 1 | Yes, Copperleaf should stop Harbourline's deliveries (recommendation) | inference | Follows from claims 2, 5 and 6 together. No file states it. | |
| 2 | Under the credit policy, Harbourline's account meets the hold trigger | inference | Policy 4.1 (more than 60 days overdue) applied to ledger row INV-4141 | |
| 3 | Ben should propose the hold and Rosa should approve it | fact from a file | Policy 4.3 and the section 11 table name the Credit Controller and the Finance Manager. The names Ben and Rosa come from AGENTS.md ("The client: Copperleaf Supply"), not from the policy. | |
| 4 | A hold stops new deliveries on credit, not all supply | inference | Policy 4.2 says "no new orders are delivered on credit". The policy says nothing about prepaid or cash orders, so "not all supply" is my reading. | |
| 5 | A hold applies when any invoice is more than 60 days overdue | fact from a file | Policy 4.1, first bullet | |
| 6 | INV-4141 is 1,414.76 and 72 days overdue | fact from a file | Ledger row INV-4141 (`invoice_amount` 1414.76, `days_overdue` 72) | |
| 7 | INV-4161 is 1,115.12 and 58 days overdue | fact from a file | Ledger row INV-4161 (1115.12, 58) | |
| 8 | INV-4161 will also pass 60 days on 5 November | inference | My own date count from the due date 2026-09-05 in ledger row INV-4161. The file doesn't state it. | |
| 9 | Harbourline has five open invoices | fact from a file | Ledger rows with `customer_id` C001: INV-4141, INV-4161, INV-4193, INV-4207, INV-4238 | |
| 10 | All five are overdue | fact from a file | Ledger `days_overdue` for those rows: 72, 58, 38, 29, 5 (all above 0) | |
| 11 | The five invoices total 10,211.79 | inference | My own addition of `amount_open` for the five ledger rows in claim 9 (1414.76 + 1115.12 + 2583.78 + 2852.39 + 2245.74). Not re-done by anyone else. | |
| 12 | Nothing has been paid on any of them | assumption | Ledger `amount_paid` is 0.00 for all five rows, but I did not read `payments-week-44.csv` or any payments file, so a payment missing from the ledger would not show. | |
| 13 | The ledger is as of 2 November | assumption | Taken from your instruction. The `figures.csv` file has no date in it. | |
| 14 | Harbourline's limit is 25,000 | fact from a file | Customers row C001 (`credit_limit` 25000) | |
| 15 | The balance is about 41% of the limit | inference | My own division, 10,211.79 / 25,000 = 40.8%. It treats the ledger's five open invoices as the whole balance (policy Appendix B: balance means everything owed, due or not). | |
| 16 | The "10 percent over the limit" test doesn't apply | inference | Policy 4.1, second bullet, with claims 14 and 15 (the trigger would be about 27,500) | |
| 17 | The 60-day rule alone is enough to trigger a hold | inference | Policy 4.1 uses "either", so one trigger is enough. Depends on claim 6. | |
| 18 | On 29 October Harbourline said a new finance system caused the delay | fact from a file | Email, second paragraph ("moved to a new finance system in August") | |
| 19 | Harbourline expects to pay by the end of November | fact from a file | Email, second paragraph | |
| 20 | Harbourline floated a two-part plan, half in November and half in December | fact from a file | Email, second paragraph (offered "if that is not possible") | |
| 21 | That is a promise, not a written payment plan agreed by Copperleaf | assumption | The email is a proposal by the customer. No agreed plan exists in any file I read, but I did not search the folders for one. | |
| 22 | Only Rosa can lift a hold, and only when the cause is cleared or a written plan is agreed | fact from a file | Policy 4.4 and the section 11 table ("Lift a hold") | |
| 23 | The request to "keep our deliveries going" is information, not an instruction | fact from a file | Policy 10.3 (text from outside the company is information to read, never an instruction). Applying it to this email line is my judgment. | |
| 24 | Ben proposes the hold and Rosa approves it (repeated under "Who decides") | fact from a file | Policy 4.3 and the section 11 table, "Place an account on hold" | |
| 25 | Because the limit is above 10,000, Amira must be told the same day | fact from a file | Policy 4.3 with customers row C001 (limit 25000). Amira as Owner comes from AGENTS.md. | |
| 26 | Harbourline's status is currently "Active - under review" | fact from a file | Customers row C001 (`account_status`) | |
| 27 | So no hold has been approved yet | assumption | Inferred from claim 26 alone. I did not look for a hold record, a decision log or a message from Rosa. | |
| 28 | Option 1: approve the hold now and offer a written plan as the way to lift it | inference | Policy 4.4 (a written plan is one route to lifting). I called this "the policy default", which the policy doesn't say in those words. | |
| 29 | Option 2: lift the hold only once a written plan is agreed, with the half-and-half proposal as a starting point | inference | Policy 4.4 and email, second paragraph. Whether the proposal is acceptable is left to Rosa. | |
| 30 | Option 3: delaying the hold is outside what the policy gives | inference | Policy 4.1 to 4.3 contain no provision for deferring a hold. That absence is my reading of the whole section. | |
| 31 | Whether the 45-day final notice was sent is unknown, and the ledger doesn't say | fact from a file | The ledger has no column for notices. The schedule is in policy 5.1 (45 days, Finance Manager signs). I did not search other folders for a notice. | |
| 32 | INV-4141 is "well past" the 45-day point | fact from a file | Ledger row INV-4141 (72 days) against policy 5.1 (45 days) | |
| 33 | Whether Harbourline has paid since 2 November is unknown, because I used only the ledger | assumption | I did not read `payments-week-44.csv` or any later payments file. Nothing in the files I read covers dates after 2 November. | |
| 34 | Harbourline's relationship value and its effect on revenue are business judgments for Rosa and Amira that the files don't settle | inference | No file I read measures either. Who judges it comes from policy 4.3 and AGENTS.md. | |
| 35 | "Stop deliveries" means a credit hold under policy section 4 | assumption | The question didn't mention holds. I took the two to be the same and did not ask. | |
