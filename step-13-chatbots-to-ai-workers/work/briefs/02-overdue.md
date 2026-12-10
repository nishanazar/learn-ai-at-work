# Brief 2: A sheet for Ben

## Brief

```
From step-02-three-deliverables/work/claude/figures.csv, make a spreadsheet of every customer with an overdue invoice, with balance, overdue amount and oldest days overdue, saved as step-13-chatbots-to-ai-workers/work/briefs/02-overdue.xlsx.
```

## Result

The spreadsheet is `02-overdue.xlsx`, in this folder. It has an "Overdue" sheet that calculates from a "Data" sheet holding a copy of `figures.csv`, so the formulas recalculate if the data changes. I recalculated it with no errors, and the figures match my own hand sums.

Nine customers have an overdue invoice (an invoice with days overdue above zero), sorted by overdue amount, largest first:

| Customer | Balance | Overdue | Oldest days overdue |
| --- | --- | --- | --- |
| Harbourline Hotels Group | 10,211.79 | 10,211.79 | 72 |
| Westgate College Catering | 4,699.53 | 3,978.99 | 15 |
| Maple Court Care Home | 2,417.84 | 1,487.44 | 16 |
| Brickyard Bistro | 1,880.25 | 1,084.06 | 33 |
| Fig & Honey Patisserie | 1,316.03 | 708.88 | 8 |
| Riverside Deli | 1,144.43 | 495.46 | 17 |
| Seven Bridges Hostel | 341.14 | 341.14 | 19 |
| Pocket Espresso Bar | 339.22 | 339.22 | 37 |
| Morning Tide Coffee | 1,539.89 | 202.72 | 5 |
| **Total** | **23,890.12** | **18,849.70** | |

Balance counts every open invoice for the customer, including ones not yet due. Brickyard Bistro's INV-4199 (1,084.06) is marked Disputed in `figures.csv` but is past its due date, so I counted it as overdue and flagged it in the sheet.

## Check prompt

```
Check what you just did. Did you use only the files I named? Name each figure's source. Is anything a guess? Did you change
```

The check prompt was cut off after "Did you change". I read the last question as "Did you change any file, or send or delete anything?"

## Check

- **Only the files named?** For the numbers, yes: every figure comes from `step-02-three-deliverables/work/claude/figures.csv`. Two notes I put in the sheet go beyond that file:
  - The disputed-invoice note refers to policy 6.2, which I knew from reading the policy earlier. The policy is not a file you named for this brief.
  - The sheet says days overdue are "as at 2 Nov 2026". That date is not written in `figures.csv`. I worked it out from the file (for example, due 22 Aug plus 72 days overdue is 2 Nov), so it is an inference.
- **Source of each figure:**
  - Balance is the sum of `amount_open` for all of a customer's rows.
  - Overdue amount is the sum of `amount_open` where `days_overdue` is above 0.
  - Oldest days overdue is the largest `days_overdue` among those rows.
  - The sheet computes all three with formulas over the copy of the data.
- **Anything a guess?** Two judgment calls of mine, not facts from the file: that "overdue" means days overdue above zero, and that a disputed invoice still counts as overdue. I also put a caveat in the sheet saying payments not yet matched aren't reflected. Later, in brief 4, I noticed that `figures.csv` leaves out invoices that have a matching payment in `payments-week-44.csv`, so it probably does reflect those payments. I haven't checked every one, so that caveat was probably too cautious.
- **Did I change anything?** I didn't change any existing file or send anything. I created the workbook in my own workspace, because my file tools can't write an `.xlsx` into your clone. You saved it to `step-13-chatbots-to-ai-workers/work/`, and I moved that copy into `work/briefs/` so it sits at the path the brief names.
