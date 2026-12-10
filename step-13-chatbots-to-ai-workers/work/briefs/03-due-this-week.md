# Brief 3: What falls due this week

## Brief

```
From figures.csv, list every open invoice that falls due from Monday 2 to Friday 6 November 2026, with customer, amount and due date, and the total.
```

## Result

Two open invoices fall due between Monday 2 and Friday 6 November 2026. The total is **869.02**.

| Invoice | Customer | Due date | Amount open |
| --- | --- | --- | --- |
| INV-4247 | Bluebell Tea House | Wed 4 Nov 2026 | 50.50 |
| INV-4251 | Corner Cup Coffee Co. | Fri 6 Nov 2026 | 818.52 |
| **Total** | | | **869.02** |

- INV-4247 was invoiced at 100.99. 50.49 has been paid, so 50.50 is the balance still open.
- No other invoice in `figures.csv` is due that week. The next due dates are 12 November and later.

## Check prompt

```
Check what you just did. Did you use only the files I named? Name each figure's source. Is anything a guess? Did you change
```

The check prompt was cut off after "Did you change". I read the last question as "Did you change any file, or send or delete anything?"

## Check

- **Only the files named?** Yes. I used `figures.csv` only, the one in `step-02-three-deliverables/work/claude/`.
- **Source of each figure:** the invoice numbers, customers and due dates are from the `invoice_no`, `customer` and `due_date` columns (due 2026-11-04 and 2026-11-06). The amounts are from `amount_open`. The total, 869.02, is my own addition of 50.50 and 818.52.
- **Anything a guess?** No figure is a guess. I treated "open" as an amount open above zero. The weekdays are as you stated them, and 4 November 2026 is a Wednesday and 6 November a Friday.
- **One thing I found later, outside the file named:** when I opened `copperleaf/invoices.csv` for brief 4, I saw three more invoices due that week that `figures.csv` leaves out: INV-4248 (due 4 Nov, 1,946.95), INV-4249 (5 Nov, 696.54) and INV-4252 (6 Nov, 1,075.65). `invoices.csv` still shows them as Open. `payments-week-44.csv` holds a payment of the same amount for each (PAY-9011, PAY-9018, PAY-9008). So `figures.csv` appears to have treated them as paid. That fits the answer above, but I have not checked how `figures.csv` was built.
- **Did I change anything?** No. I only read the file.
