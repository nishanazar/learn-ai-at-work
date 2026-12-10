# Where the work ran and where it lives

Step 13, the five briefs in `work/briefs/`.

## Two places the work happens

- **Somewhere else:** the thinking, reading and arithmetic all ran on Anthropic's computers, which is where Claude runs. Nothing runs on your computer except the tools that read and write your files.
- **This computer:** my file tools reached into your clone to read the Copperleaf files and to write the notes. The contents of any file I read were sent to Claude to be worked on.
- **A second computer, also somewhere else:** for the spreadsheet only, I used Claude's own temporary workspace on Anthropic's side. Files there are not in your folder, and the workspace is cleared between tasks.

## The five briefs

| # | Brief | Where it ran | Where the result is kept now |
| --- | --- | --- | --- |
| 1 | Total of credit limits | Somewhere else. I read `copperleaf/customers.csv` from your computer and added the numbers in Claude's own working, with no code. | A file in your folder: `work/briefs/01-credit-limit-total.md`. Also in this chat. |
| 2 | Overdue sheet for Ben | Somewhere else. I read `figures.csv` from your computer, then built the workbook in Claude's temporary workspace, with code, and recalculated it there. | A file in your folder: `work/briefs/02-overdue.xlsx` and `02-overdue.md`. Also a download card in this chat, and a copy in Claude's temporary workspace that will not last. |
| 3 | Due 2 to 6 November | Somewhere else. I read `figures.csv` from your computer and picked out the rows in Claude's own working. | A file in your folder: `work/briefs/03-due-this-week.md`. Also in this chat, where I repeated the answer twice. |
| 4 | Match the Westgate remittance | Somewhere else. I read the email, `payments-week-44.csv` and `invoices.csv` from your computer and checked the amounts in Claude's own working. | A file in your folder: `work/briefs/04-westgate-remittance.md`. Also in this chat, where I repeated the answer once. |
| 5 | Note for Rosa | Somewhere else. I wrote it from the results of briefs 1 to 4 and saved it to your computer. | A file in your folder: `work/briefs/05-note-for-rosa.md`. Also in this chat. |

All five result files are in your folder, so a download is only part of the story for brief 2, where you downloaded the `.xlsx` and saved it into the folder yourself. I moved it into `work/briefs/`. I haven't opened the saved copy since, so I can't confirm it is identical to the one I built.

## If you delete this thread

**What you would keep:** everything in the folder, because deleting a chat does not touch your files. That includes `01` to `05` in `work/briefs/`, `02-overdue.xlsx`, and `work/ladder.md`. The files are also not in git yet. They stay on your disk until you commit them in GitHub Desktop.

**What you would lose:**
- **The conversation itself:** the order I did things in, and the repeated answers to briefs 2, 3 and 4. The result files already hold the answers, so little is lost there.
- **My last check of the whole session:** the one on what I read, what I guessed and what I created. It is only in this chat, not in any file. Each brief file does have its own check section.
- **Claude's temporary workspace:** the copy of the workbook and the script that built it. The script isn't in your folder, so you could not regenerate the sheet from a file. You could ask a new chat to rebuild it, but the formulas in your saved copy would stay.
- **The download card for the spreadsheet.**
- **The explanation of the hand-checked sums:** the group-by-group addition for the credit-limit total is in `01-credit-limit-total.md`, but how I read the three-invoice gap between `figures.csv` and `invoices.csv` is only partly written down. It is in the notes in `03` and `05`.
- **Anything I said in this chat that is not in a file**, for example my explanation of the ladder choices, if you want to ask about them again.

**What you would not lose:** the Copperleaf source files, since I changed none of them.

**To be safe before deleting:** if you want the last check kept, ask me to save it as a file, for example `work/briefs/session-check.md`, and I will.
