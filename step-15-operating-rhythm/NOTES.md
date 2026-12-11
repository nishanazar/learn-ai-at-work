# Step 15 notes

## The proof: the same one line (instruction 7)

### Attempt 1: ordinary chat (no project, no instructions)

**What I did:** In an ordinary Claude chat, outside my project, with no instructions and no files, I typed only `Do this week's reminders.`

**What came back:** The chat said it had no reminders to work from. It offered to connect a task app, or asked me to paste the reminders and say what "doing" them means (drafting messages, organizing them by day, something else). It produced no list and no drafts.

**What this shows:** It is the baseline, not the proof. With no setup, the one line gets a question back. The chat treated "reminders" as personal to-do items. It knew nothing about Copperleaf, the receivables files, the policy, the date or the draft-only limit.

### Attempt 2: a fresh thread in my project

**What I did:** In a fresh thread in my Claude project, I typed only `Do this week's reminders.` and attached nothing.

**What came back:** It did not ask what "reminders" meant and it did not start the job. It read the line as "run the Step 5 brief as written" and wrote a plan for my go-ahead. The plan:
- Read only three files: `step-02-three-deliverables/work/claude/figures.csv`, `copperleaf/customers.csv` and the credit and collections policy (v4.0).
- Work out which customers were overdue on Monday 2 November 2026, recomputing days overdue from `due_date`.
- Write a statement for each, and a draft reminder where policy 5.1 calls for one, marked DRAFT, NOT SENT. Disputed invoices never set the stage and are never chased. Stage 35 gets a "call due" note only. Stage 60 gets a final notice and a hold proposal in the index.
- Write an index with the customer table, "Needs a person" and "Left out"; check its own totals and stages; add the finish time, files read and anything it was unsure of.
- Write only inside the step's statement-pack folder; never commit, push, send, email, message, pay or delete; Rosa reads and signs every draft herself.

It also found existing files in the folder, asked how to name new ones without overwriting, and said openly that it had guessed my one line meant "run the brief as written".

**Comparison:**

| | One line, ordinary chat | One line + two files (`one-line-run.md`) | One line, in the project |
|---|---|---|---|
| Result | A question back | Seven drafts, two "not drafted" notes | A plan and three questions; nothing written yet |
| Date | None | Guessed from the data | 2 November 2026, from the brief |
| Policy | Not seen | Not seen | v4.0, with the stage rules |
| Draft-only limit | Not mentioned | Not mentioned | Stated: DRAFT, NOT SENT; nothing sent |
| Who signs | Nobody | Nobody | Rosa |

**Answer: what did the project's setup supply that the one line couldn't?**

(Written by Claude from the thread's reply. The owner should check it and put it in her own words.)

The setup told the worker what "reminders" meant at Copperleaf: the weekly overdue job. It supplied the exact files and the policy version, the date to work as of, the stage rules (disputed invoices never chased, stage 35 a call only, stage 60 a final notice and a hold proposal), the draft-only limit, the owner who signs (Rosa), and the habit of stopping to ask before a big job and before overwriting files. The one line carries none of that, so on its own it got a question back, or guesses.

**Caution:** the project thread read the line as "run the Step 5 brief", which is the setup's last job, not necessarily this week's reminder run in `first-10.md`. It said so itself. This is evidence that the project's setup carries context, and also that it can pull toward an older job.
