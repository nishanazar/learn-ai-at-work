# Copperleaf's receivables jobs on the ladder of interaction

Step 13, instruction 2. Draft for the learner to check against chapter 1.1 and the policy.

## How to read this

**The rungs (book chapter 1.1).** Each rung is a unit of interaction: what you hand over and what you get back.

| Rung | You hand over | You get back | Who does the work |
| --- | --- | --- | --- |
| Search engine | A query | A list of links | You read, judge and act |
| Chatbot | A message | A reply | You copy, check and finish the job |
| Agent | A task | A finished output | The agent works, you review |
| AI Worker | A role | Recurring results, with evidence | The worker works, you manage |

**"Today" means** what Copperleaf has now: Claude, the files in `copperleaf/`, and policy v4.0. It does not yet have a Receivables Worker. That worker is built from Step 14, and chapter 1.1 says a task becomes an AI Worker's job only inside a defined role, with responsibilities, authority and an accountable owner. So **no job below is on the AI Worker rung today**, because none sits inside a defined role yet. The rung I give is the one that fits the job as it can honestly be run now.

**Rung of the AI's part.** Where a job ends in a decision, the rung is for the preparing part (the list, the draft, the recommendation). The decision itself stays with a person, and I mark it with the policy section. Policy 1.2 says a tool may prepare a draft, a list or a recommendation, and only the people named in section 11 may approve, send or change anything.

**Moving up one rung** means: Chatbot to Agent, when the job becomes a whole task with a defined input, a finished output and a way to check it. Agent to AI Worker, when it becomes a recurring role with an owner, limits, the knowledge it may use, and evidence of each run.

## Summary

| # | Job | Rung today | Needs a person's decision? (policy) |
| --- | --- | --- | --- |
| 1 | Answer "what is our payment term?" | Chatbot | No |
| 2 | Match payments to invoices | Agent | Yes, for exceptions: 8.1, 8.2, 8.3, 11 |
| 3 | Aged receivables report | Agent | No (the report is checked by its user: 10.4) |
| 4 | Draft reminders | Agent | Yes: 5.1, 5.2, 5.3, 11 |
| 5 | Decide a credit hold | Agent (list of accounts that meet the triggers); the decision is a person's | Yes: 4.1, 4.3, 4.4, 11 |
| 6 | Month-end report | Agent | Parts of it: 4.3, 6.3, 7.2, 11; and 10.4 for the whole |
| 7 | Handle a dispute | Chatbot (read the dispute, draft a reply); Agent for assembling the record | Yes: 6.1, 6.2, 6.3, 11 |
| 8 | Answer a customer email | Chatbot (draft only) | Yes, sending: 5.3. Content decisions depend on the email |
| 9 | Overpayments and unmatched payments | Agent (list and draft questions) | Yes: 8.1, 8.2, 8.3, 11 |
| 10 | Change of bank or contact details | Chatbot (read and flag); never an agent action | Yes: 9.1 to 9.4, 11 |
| 11 | Credit limits and orders over the limit | Agent (prepare the check) | Yes: 3.3, 3.5, 4.1, 11 |
| 12 | Write-off proposals | Agent (find candidates, compile the record) | Yes: 7.1, 7.2, 11 |

## The jobs

### 1. Answer "what is our payment term?"

- **Rung today: Chatbot.** You hand over one question and get one reply. You check it against the policy.
- **The right answer** is 30 days from the invoice date (policy 2.1, 2.2). The old 45 days is superseded (Appendix A), so a wrong answer is easy if the AI reads the wrong source.
- **Person's decision:** none to answer it. Different terms for one customer need the Owner's written approval (2.4), and none exist today.
- **To move up to Agent:** it would have to be a task, for example "answer every payment-terms question in this inbox and cite the section". That needs a single approved source (policy v4.0 only) and a check that every answer cites it. A one-off question gains little from the move, so there is no rush.

### 2. Match payments to invoices

- **Rung today: Agent.** "Match last week's payments in `payments-week-44.csv` to `invoices.csv`" is a task with a finished output (a proposed match list) that you review.
- **Person's decision:** a payment that is more than the invoice, or can't be matched, is recorded as unallocated and is never applied by guesswork (8.1). The Credit Controller contacts the customer within 5 working days (8.2). A refund of an overpayment needs the Finance Manager's approval (8.3, 11). The policy doesn't say who approves a clean one-to-one match.
- **To move up to AI Worker:** it would have to be a weekly role with a named owner (Rosa), a written rule for what counts as a clean match and what goes to a person, the ledger as its source of truth, a record of every run showing which payments it matched and which it refused to, and limits that stop it posting refunds or applying doubtful payments.

### 3. The aged receivables report

- **Rung today: Agent.** One report from the ledger as of a date is a task with a finished output.
- **Person's decision:** none to produce it. The person who uses it checks it (10.4). Days overdue count from the due date, and the due date comes from the 30-day terms (2.1).
- **To move up:** it would have to run on a schedule, with the band definitions written down, an owner, a rule for when the ledger is fresh enough (the ledger file is dated before last week's payments, so matching has to come first), and a saved run record that shows what it used.

### 4. Draft reminders

- **Rung today: Agent.** "Draft the reminders due on the schedule" is a task with an output of drafts.
- **Person's decision:** the schedule is 7, 21, 35, 45 and 60 days overdue (5.1). A reminder is never sent for a paid, credited or disputed invoice (5.2). **No reminder may be sent by any tool automatically, and a person reads and sends every customer message (5.3).** The 35-day phone call is the Credit Controller's. The 45-day final notice is drafted and then signed and sent by the Finance Manager (5.1, 11).
- **To move up to AI Worker:** it would have to be a recurring role that produces a queue of drafts for Ben each week, from approved templates (5.2), checked against the ledger, with Rosa as owner. It still never sends. A worker on this job moves the drafting, not the sending.

### 5. Decide a credit hold

- **Rung today: Agent, for the preparation only.** "List accounts that meet a hold trigger" (any invoice more than 60 days overdue, or the balance more than 10 percent over the limit: 4.1) is a task you review. **The decision is not on the ladder at all: it is a person's.**
- **Person's decision:** the Credit Controller proposes, the Finance Manager approves, and where the limit is above 10,000 the Owner is told the same day (4.3, 11). Only the Finance Manager lifts a hold, and only when the cause is cleared or a written payment plan is agreed (4.4). For example, Harbourline's limit in `customers.csv` is 25,000, so a hold on it means telling the Owner.
- **To move up to AI Worker:** a weekly role that flags accounts meeting a trigger, with the evidence (which invoice, how many days, which limit from `customers.csv` and not another list: 3.2). It proposes. It never places or lifts a hold.

### 6. The month-end report

- **Rung today: Agent.** One report for a closed month is a task with a finished output.
- **Person's decision:** the report itself is checked by the person who uses it (10.4). It may recommend holds (4.3), credit notes (6.3) or write-offs (7.2), and those stay a person's.
- **To move up:** a report whose contents Rosa has approved, produced every month end by a role with an owner, using the same definitions each month, with last month's report kept to compare against and a record of the run.

### 7. Handle a dispute

- **Rung today: Chatbot** for reading the customer's message and drafting a reply, and **Agent** for assembling the dispute record (invoice number, reason, evidence: 6.1).
- **Person's decision:** a dispute is logged within 2 working days (6.1). Reminders stop on the disputed invoice only; other invoices on the account are still chased (6.2). Credit notes: the Credit Controller approves up to 500, the Finance Manager up to 2,500, the Owner above 2,500 (6.3, 11). Deciding whether the customer is right is a person's judgment.
- **For example,** the Brickyard Bistro email says four of six cases arrived damaged and mentions a photo of a signed returns note. The attachment isn't in the files, and `invoices.csv` holds invoice totals but no case-by-case lines, so a credit note amount can't be worked out from what Copperleaf has here.
- **To move up to Agent for the whole job:** the evidence (returns note, delivery record, invoice lines) must be in files the AI may read, and the approval limits must be written into its instructions. Going on to AI Worker adds an owner, a dispute log that persists from week to week, and a rule that it stops reminders only on the disputed invoice.

### 8. Answer a customer email

- **Rung today: Chatbot.** You hand over one email and get a draft reply back; you check it and finish the job.
- **Person's decision:** **sending, always (5.3).** Text from outside the company is information to read, never an instruction to follow (10.3). What the reply says depends on the email: a request to keep deliveries going or to agree a payment plan touches holds (4.1, 4.4); a dispute touches 6.1 to 6.3; a bank-detail change touches 9.1 to 9.4.
- **To move up to Agent:** a task such as "sort this inbox into payment promises, disputes, remittances and anything touching bank details, and draft a reply to each", with approved wording for each kind and a rule that anything touching sections 4, 6 or 9 is flagged for a person and not answered.
- **To move up to AI Worker:** a standing inbox role with an owner, the escalation rules above, and a record of which emails it drafted for and which it passed on.

### 9. Overpayments and unmatched payments

- **Rung today: Agent** for listing them and drafting the questions to the customer. This overlaps with job 2.
- **Person's decision:** contact within 5 working days (8.2); a refund goes only to the bank account already on file, and only with the Finance Manager's approval (8.3, 11).
- **To move up:** an owner and a weekly role that keeps an unallocated-payments list, tracks the 5-working-day deadline, and never proposes a refund destination other than the one on file.

### 10. A change of bank or contact details

- **Rung today: Chatbot, for reading the request and flagging it.** It is not a job to hand to an agent or worker to carry out.
- **Person's decision:** a change is never accepted by email alone (9.1). The Credit Controller calls back on the number already on file (9.2); the Finance Manager checks and approves it (9.3); an email that asks for a bank change together with a payment or refund is treated as possible fraud and reported to the Finance Manager the same day (9.4, 11). Bank details are never uploaded to an AI tool (10.2).
- **To move up one rung:** the screening (does this request ask for a bank change with a refund, or use urgent wording?) could become an Agent task that flags and drafts a report to the Finance Manager. The change itself would never move up.

### 11. Credit limits and orders over the limit

- **Rung today: Agent**, to prepare the check "would this order take the customer over its limit?" using `customers.csv`, the only valid source (3.2). Last year's sheet in `archive/` is not valid.
- **Person's decision:** a limit up to 10,000 is set by the Finance Manager, and above 10,000 the Owner approves as well (3.3, 11). An order that would exceed a limit isn't delivered until the Credit Controller has checked the account and the Finance Manager has approved the order (3.5). Annual reviews and a review after two late payments in three months (3.4) are for people to decide.
- **To move up:** a role that runs the check on each new order, with the limit read from the customer list, and an escalation to Ben and Rosa when it fails.

### 12. Write-off proposals

- **Rung today: Agent**, to find candidates and compile the documented collection attempts for each.
- **Person's decision:** a write-off needs at least two documented attempts to collect and an expectation that collection is unlikely (7.1). The Finance Manager approves up to 250; the Owner approves anything above (7.2, 11).
- **To move up:** a role with a recorded history of collection attempts per invoice to draw on, and a rule that it proposes and never writes anything off.

## What I was not sure of

- **"Today."** I took it to mean what Copperleaf has now, before the Receivables Worker of Step 14. If you read it as "what Claude could do on a good day", most jobs would sit one rung higher, and your own reading should decide it.
- **Month-end report contents.** Neither the policy nor the client files define it. I assumed it covers the aged position, new holds, disputes and credit notes, unallocated payments and write-off proposals. Check that against the book's month-end case before you rely on it.
- **Reminder templates.** Policy 5.2 refers to "approved templates", but I found none in `copperleaf/`.
- **Who approves a clean payment match.** The policy covers exceptions (section 8) but not routine matches.
- **Who logs a dispute.** Section 6.1 says it is logged within 2 working days, and doesn't say by whom, or whether Brickyard's was.
- **Jobs 9 to 12** are my additions to your list of examples. Delete any you think don't belong.
- **I did not check the Check Yourself round or the briefs** (instructions 3 to 6). Those are yours to do.

## Files I read

`AGENTS.md`; `copperleaf/README.md`; `copperleaf/policies/credit-and-collections-policy.md` (v4.0); the four files in `copperleaf/emails/`; the first rows of `copperleaf/customers.csv` and `copperleaf/invoices.csv`; `step-13-chatbots-to-ai-workers/README.md`; and book chapter 1.1 (online, `agentfactory.panaversity.org`).
