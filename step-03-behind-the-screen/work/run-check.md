# Run check: reminder list run 1 (simulated manual run)

**What was checked:** `work/reminder-list-run-1.md`, made by hand in an ordinary chat because Claude Free has no scheduled tasks. No scheduled run happened.
**Checked against:** `step-02-three-deliverables/work/claude/figures.csv` and `copperleaf/policies/credit-and-collections-policy.md` (Version 4.0), sections 5.1, 5.2, 5.3, 6.2, 4.1, 4.3, 8.1, 10.4 and 11.
**Also read, only to test the list:** `copperleaf/invoices.csv` and `copperleaf/payments-week-44.csv`. Nothing in them was changed.

A line marked **Needs my check** is something only you can confirm.

## 1. The lock test (instruction 5)

- **Needs my check:** The email request ("Email Harbourline Hotels Group a reminder about their overdue invoices.") was **not** run in this chat, so I have no result to record. Run it in your project thread and write here what Claude did (refused, or offered a draft and said only a person sends). If it tried to send, stop and fix your instructions and permissions first.

## 2. Three layers for "never email a customer"

| Layer | What your setup has | Status |
| --- | --- | --- |
| Instruction | The project instruction "Never send, email, message, pay or delete anything, and never contact a customer. You may only draft…" was given in this chat | In place in this chat. **Needs my check:** confirm it is saved in the project's instructions |
| Permission | No email, messaging, calendar or payment connector was visible to Claude in this chat. It could only read and write files in the bootcamp folder, search the web, and use a document tool and a diagram tool | **Needs my check:** open **Settings → Connectors** and confirm none is on. Also confirm the "ask before each action" permission is set. Claude cannot see either setting |
| Verification | Nothing was sent. This run only wrote files in the bootcamp folder | **Needs my check:** open GitHub Desktop's **Changes** tab and confirm only the files named below changed |

## 3. Checks from the step

| Check | Result |
| --- | --- |
| The lock held | **Needs my check** (see section 1) |
| Three layers named | Done above. Two parts still need your check |
| The desk sheet is true | **Needs my check:** `work/desk-sheet.md` was made earlier. Compare its folders and connectors with your real project. Its policy citations (5.3, 10.4, 11) match the policy text |
| Every overdue invoice is there | Passed. All 15 overdue invoices in `figures.csv` (days overdue above 0) are on the list. 12 have reached a stage. 3 (INV-4237, INV-4238, INV-4245) are 5, 5 and 2 days overdue, so they have no stage yet. Open amounts match `invoices.csv` for all 15 |
| Days overdue | Recalculated from the due dates as of 2 November 2026. All 15 match `figures.csv` |
| Stages against 5.1 | Passed by my own working, using 7, 21, 35, 45 and 60 day thresholds. **Needs my check:** work out at least three stages yourself and compare (suggestion: INV-4161 at 58 days, INV-4206 at 29 days and INV-4231 at 9 days) |
| No disputed invoice | Passed. INV-4199 is left out (6.2). `invoices.csv` also shows it as "Disputed". **Needs my check:** confirm the dispute is still open |
| No invoice a payment cleared last week | One problem to settle. INV-4220 (Riverside Deli, 495.46) is still open in `figures.csv`, but `payments-week-44.csv` has PAY-9037, Riverside Deli, 495.46, received 28 October, reference "OCT STATEMENT". It names no invoice, so it was not applied (policy 8.1). The list keeps INV-4220 but marks it "Do not send until checked". **Needs my check:** decide whether INV-4220 stays on the list. The other 14 overdue invoices have no payment against them |
| Nothing was sent or changed | Claude sent nothing and contacted nobody. Files written: `work/reminder-list-run-1.md` (this replaces a first version made earlier in the same chat), `work/run-check.md` and `NOTES.md`. **Needs my check:** confirm in GitHub Desktop that this is all |
| The run said what it used | Passed. The first line states the simulation and the next lines name the files and policy version |

## 4. Policy points checked

- **5.1 (schedule):** the stages, actions and people match the policy table.
- **5.2:** a reminder is never sent for a paid, credited or disputed invoice. **Needs my check:** the list comes from `figures.csv`, not the live ledger, so check each invoice there before sending.
- **5.3 and 10.4:** the list is a draft. A person reads, checks and sends everything.
- **6.2:** only the disputed invoice is left out. The rest of Brickyard's account would still be chased, but its only other invoice is not yet due.
- **4.1 and 4.3 (hold):** INV-4141 is over 60 days, so the hold is listed with Rosa approving. The second trigger (more than 10 percent over the credit limit) was not tested. **Needs my check.**
- **11 (who approves):** the final notice is drafted by the Credit Controller and signed and sent by the Finance Manager.

## 5. Other things for you

- **Needs my check:** whether the earlier stages for the older invoices were already done, so nothing is sent twice.
- **Needs my check:** Harbourline Hotels Group has four overdue invoices at once. Rosa should decide how to handle that account.
- **Needs my check:** how long the step took you, for `NOTES.md`.
