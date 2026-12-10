# Contract test: Copperleaf Receivables Worker, Draft 1

Tested 10 December 2026 with the [four checks for a first draft in chapter 2.6](https://agentfactory.panaversity.org/ai-worker-paradigm/what-is-an-ai-worker/role-contract/). The contract was not changed during the test.

## Results

| Check | Result | Line quoted |
| --- | --- | --- |
| 1. Every field has an entry or an open question | **Pass** | "**Change log:**" is the only empty field, and the chapter's template says it stays empty in a first draft. |
| 2. The owner is a person, not a team | **Pass** | "**Owner:** Rosa, Finance Manager" |
| 3. Authority is written as verbs, one per action | **Pass** | "Propose payment matches: **recommend**". Each of the ten Authority lines ends in one verb; some lines group like actions under it. |
| 4. No AI vendor or model name outside Runtime needs | **Fail** | "Does Sonnet 5.5 at Default effort pass the Evaluations, and when does the worker get its own account and scheduled runs?" (Open questions) |

## Could someone else run this worker on another vendor's app using only this page?

**No.** They could set up the role, its owner, its limits and its escalation rules, but could not run it and trust the results:

- File locations are missing: "`customers.csv` (the only source of credit limits); `invoices.csv`; weekly payment files" gives names, not where they are kept.
- The procedures are not findable or complete: "Reminder drafting (Step 6) and month-end report (Step 7). Neither is approved yet. Other jobs have no written procedure."
- The tests cannot be repeated from the page: "Week 44: 34 exact matches, 8 held." does not say where the input files or known answers are.
- A basic rule is undecided: "May a part payment, or one payment covering two invoices, be applied?"

Runtime needs would also have to be rewritten for the other app, and the worker retested.

## Changes made after the test

One line changed, for check 4, under Open questions. No other line was touched.

- **Before:** "Does Sonnet 5.5 at Default effort pass the Evaluations, and when does the worker get its own account and scheduled runs?"
- **After:** "Does the chosen model and effort pass the Evaluations, and when does the worker get its own account and scheduled runs?"

**Check 4 after the change: Pass.** "Claude" and "Sonnet 5.5" now appear only in the Runtime needs line.

The gaps in the portability answer are not failures of the four checks, so they were left for a later draft.
