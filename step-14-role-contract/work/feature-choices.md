# Feature choices: Copperleaf Receivables Worker

Draft, 10 December 2026. Jobs are the eight lines under Responsibilities in `role-contract.md`. Rules are from [chapter 2.4](https://agentfactory.panaversity.org/ai-worker-paradigm/what-is-an-ai-worker/surface-and-model/). "Needs" means the job calls for it, not that it is set up.

## The rules used

- **Project:** the same instructions and files each time the work comes back.
- **Skill:** steps to follow the same way every time.
- **Research:** a question needing many sources, checked and cited.
- **Code execution:** a number someone will report or act on.
- **Connector:** information that keeps changing in another app.
- **Scheduled task:** not a feature in 2.4's table but a trigger; used where a date or time starts the job.

## At a glance

| Job | Project | Skill | Research | Code execution | Connector | Scheduled task |
| --- | --- | --- | --- | --- | --- | --- |
| 1. Match payments | Yes | Yes | No | Yes | No | Yes, weekly |
| 2. Track unmatched payments | Yes | Yes | No | Yes | No | Yes, weekly |
| 3. Age receivables, hold proposals | Yes | Yes | No | Yes | No | Yes, weekly |
| 4. Reminders and calls due | Yes | Yes | No | Yes | No | Yes, daily |
| 5. Sort emails, draft replies | Yes | Yes | No | No | Yes, later | Yes, daily |
| 6. Month-end and write-off candidates | Yes | Yes | No | Yes | No | Yes, monthly |
| 7. Order against credit limit | Yes | Yes | No | Yes | No, for now | No |
| 8. Limit reviews | Yes | Yes | No | Yes | No | Yes, February only |

## Why, job by job

**1. Match payments**
- Needs: a project, skill, code and schedule, because the same files are matched by the same rules every week and the totals must be exact.
- Doesn't need: research or a connector, because the answer is in our own saved files.

**2. Track unmatched payments**
- Needs: a project, skill, code and schedule, to count 5 working days (policy 8.2) the same way each week.
- Doesn't need: research or a connector, because it works from job 1's saved list and only drafts questions.

**3. Age receivables and propose holds**
- Needs: a project, skill, code and schedule, because days overdue and balances drive hold proposals.
- Doesn't need: research or a connector, because policy 4.1 and our ledger files settle it.

**4. Reminders and calls due**
- Needs: a project, skill, code and schedule, because stages depend on exact day counts and drafts follow fixed steps.
- Doesn't need: research or a connector, because it drafts from saved records and never sends.

**5. Sort emails and draft replies**
- Needs: a project, skill, schedule and later a read-only connector, because new emails keep arriving in another app.
- Doesn't need: research or code, because it reads and drafts without working out a figure. Until a connector is approved, it reads saved files.

**6. Month-end report and write-off candidates**
- Needs: a project, skill, code and schedule, because it reports totals on a fixed monthly cycle.
- Doesn't need: research or a connector, because its inputs are our own files.

**7. Order against credit limit**
- Needs: a project, skill and code, to add the order to the balance and compare it with the limit in `customers.csv`.
- Doesn't need: research or a schedule, because an order starts it. No connector until we know where orders are kept.

**8. Limit reviews**
- Needs: a project, skill, code and a February schedule, to count late payments and set out balances the same way.
- Doesn't need: research or a connector, because it uses our payment history. The "two late payments" trigger is checked in the weekly run.

## Not in place yet

- Only reminder drafting and month-end have a written skill, and neither is approved.
- No email connector is set up. Adding one would change the contract's Tools line and needs Rosa's approval.
- Scheduled tasks are not set up, so every run is started by hand.
- There is no order source or full payment history for jobs 7 and 8.

## Model and effort

Chosen 10 December 2026: Claude Sonnet 5.5 at the model menu's Default effort, as a starting point (2.4: start with the default). Not yet tested on the contract's Evaluations, and the menu's name and default still need confirming. Test before raising effort or changing model.
