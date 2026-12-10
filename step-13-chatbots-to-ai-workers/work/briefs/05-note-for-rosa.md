# Brief 5: A note for Rosa

## Brief

```
Write a half-page note to Rosa on what the four briefs above found, citing each file. Save it as step-13-chatbots-to-ai-workers/work/briefs/05-note-for-rosa.md.
```

## Result

**To:** Rosa, Finance Manager
**Re:** Four receivables checks, as at 2 November 2026
**Status:** Draft for you to read. Nothing has been sent to anyone.

Rosa, here is what the four checks found.

1. **Credit limits.** The 30 customers' limits add up to 198,500 (`copperleaf/customers.csv`; brief 1, `01-credit-limit-total.md`).
2. **Overdue.** Nine customers have an overdue invoice: 18,849.70 overdue out of 23,890.12 owed in total. Harbourline Hotels Group is 10,211.79 of that, and its oldest invoice is 72 days overdue. Brickyard Bistro's 1,084.06 is disputed but counted as overdue. (`step-02-three-deliverables/work/claude/figures.csv`; brief 2, `02-overdue.xlsx` and `02-overdue.md`.)
3. **Due 2 to 6 November.** Two invoices, 869.02 in total: Bluebell Tea House 50.50 due Wed 4 Nov (part-paid) and Corner Cup Coffee Co. 818.52 due Fri 6 Nov (`figures.csv`; brief 3, `03-due-this-week.md`). `copperleaf/invoices.csv` lists three more due that week, but each has a same-amount payment in `copperleaf/payments-week-44.csv`, and `figures.csv` leaves them out.
4. **Westgate remittance.** PAY-9038 for 2,838.61 pays INV-4197 (1,395.69) and INV-4256 (1,442.92) exactly (`copperleaf/emails/04-westgate-remittance.md`, `payments-week-44.csv`, `invoices.csv`; brief 4, `04-westgate-remittance.md`). `invoices.csv` still shows both as open, so the payment is not yet recorded there.

**Please note:** the figures are only as good as `figures.csv`, which I did not check against `invoices.csv`. Nothing has been applied, changed or sent. Recording the Westgate payment and any customer message are for you.

## Check prompt

```
Check what you just did. Did you use only the files I named? Name each figure's source. Is anything a guess? Did you change
```

The check prompt was cut off after "Did you change". I read the last question as "Did you change any file, or send or delete anything?"

## Check

- **Only the files named?** The note rests on the four briefs and the files they used, and cites each of them. Those are `customers.csv`, `figures.csv`, `invoices.csv`, `payments-week-44.csv` and the Westgate email, plus the four brief files and `02-overdue.xlsx`. I read no other file for this note.
- **Source of each figure:** each number in the note is copied from the brief result it cites: 198,500 (brief 1); 18,849.70, 23,890.12, 10,211.79, 72 days and 1,084.06 (brief 2); 869.02, 50.50 and 818.52 (brief 3); 2,838.61, 1,395.69 and 1,442.92 (brief 4).
- **Anything a guess?** One line is my inference, not a stated fact: that `figures.csv` leaves out the three invoices because they have been paid. The three payments exist and match in amount, but I haven't checked how `figures.csv` was built. Also, "as at 2 November 2026" is my inference from the days-overdue figures. I did not take it from a stated date.
- **Did I change anything?** No existing file. I created the five files in `work/briefs/`, and moved `02-overdue.xlsx` there from `work/`. I sent and deleted nothing, and the note is a draft for Rosa to read.
