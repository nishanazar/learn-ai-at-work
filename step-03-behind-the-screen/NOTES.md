# Step 03 notes: Behind the Screen

## What I did on the free route

I use Claude Free, which has no scheduled tasks. Following the step's free route, the reminder list was made by hand in an ordinary chat. **No scheduled run happened.** `work/reminder-list-run-1.md` says so in its first line ("Simulated manual run — Claude Free does not support scheduled tasks."). The work is labelled **simulated** and may earn fewer points (SUBMITTING section 9).

The list was made from my Step 2 `figures.csv` and the credit and collections policy (Version 4.0), section 5 for the schedule and section 6.2 for disputes. Nothing was sent, no invoice was changed, and nothing was committed or pushed.

## What a real scheduled run would and wouldn't remember

*Based on the step's "Work that runs while you sleep" lesson. Compare it with the book's own words when you reread the lesson.*

**What a real scheduled run would know:**
- Its saved instruction, word for word. The instruction in the step is written to say everything, because the run has nothing else.
- Whatever files it can read in the project folder when it starts: `figures.csv`, the policy, and any file saved by an earlier run.

**What it wouldn't remember:**
- This chat, or any earlier chat. Each run starts fresh.
- That an earlier run (or a person) already made, sent or cancelled a reminder, unless that was written to a file the run reads. A reminder cancelled by phone would be repeated.
- Anything decided since the instruction was written, such as a dispute settled or a payment matched.
- Anything it saved on a temporary cloud workspace that was cleared when the job ended. Results must go in the `work/` folder.

**How my manual run was different:** the chat could see everything said earlier in the conversation, including a first version of the list made before this one, and I could ask follow-up questions. A scheduled run could do neither. A real run also happens at its set time, with my computer awake and Claude Desktop open, which a chat doesn't need.

**What this run showed:** `figures.csv` still lists INV-4220 (Riverside Deli, 495.46) as open, but a same-amount payment (PAY-9037) with no invoice number was received on 28 October. A scheduled run reading only `figures.csv` would draft a reminder for it with no sign of the payment. That is why the list marks it "Do not send until checked" and why a person checks against the ledger before sending (policy 5.2).

## ChatGPT comparison

Not done. The ChatGPT part is optional and earns no extra points.

## Things I still need to do myself

- Run the lock test (instruction 5) and record the result in `work/run-check.md`.
- Check the "Needs my check" lines in `work/reminder-list-run-1.md` and `work/run-check.md`, including INV-4220, and work out three stages against policy 5.1 on my own.
- Check `work/desk-sheet.md` against my real project settings.
- Read the changed files in GitHub Desktop, then commit and tag (Keep it).

## Hours this step took me

Needs my input: ______ hours

## Check yourself (book round, done on my own without AI)

Needs my input: my score in each exam domain, and the book sections I will re-read for any domain under 70 percent.

## Reflection (my own words)

Needs my input. Three lines: what I learned, what was hard and how I got past it, and what I will learn next on my own.
