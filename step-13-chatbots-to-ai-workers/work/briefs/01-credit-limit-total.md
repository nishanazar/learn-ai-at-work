# Brief 1: A question

## Brief

```
From copperleaf/customers.csv, what is the total of all customers' credit limits? Show the sum.
```

## Result

The total of all customers' credit limits in `copperleaf/customers.csv` is **198,500** (30 customers, C001 to C030).

Added in groups of five as well as in order, with the same total both ways:

| Customers | Group sum | Running total |
| --- | --- | --- |
| C001 to C005 | 39,000 | 39,000 |
| C006 to C010 | 34,500 | 73,500 |
| C011 to C015 | 27,000 | 100,500 |
| C016 to C020 | 34,000 | 134,500 |
| C021 to C025 | 25,000 | 159,500 |
| C026 to C030 | 39,000 | 198,500 |

The limits, in order: 25,000; 2,500; 3,000; 6,000; 2,500; 8,000; 10,000; 12,000; 1,500; 3,000; 4,000; 9,000; 5,000; 2,000; 7,000; 2,000; 8,000; 6,000; 15,000; 3,000; 6,000; 4,000; 5,000; 7,000; 3,000; 10,000; 12,000; 4,000; 9,000; 4,000.

## Check prompt

```
Check what you just did. Did you use only the files I named? Name each figure's source. Is anything a guess? Did you change
```

The check prompt was cut off after "Did you change". I read the last question as "Did you change any file, or send or delete anything?"

## Check

- **Only the files named?** Yes. I used only `copperleaf/customers.csv`.
- **Source of each figure:** every number is from the `credit_limit` column of that file, one per customer row. The total, 198,500, is my own addition of those 30 numbers.
- **Anything a guess?** No. The one risk is that I added by hand, not with code, so I re-added in six groups of five. Both ways gave 198,500. A code check would remove that risk.
- **Did I change anything?** No. I only read the file.
