
# Step 01 — My Verification Notes

## Payment file review

I compared the original payment list with the matching file.

- 42 payments were in the source file.
- 42 payments were in the output file.
- I checked the payment IDs and confirmed each source payment was listed once.

**Check complete: PASS**

## Amount total

I used the spreadsheet sum to check the payment amounts.

| Compared figure | Total |
|---|---:|
| My spreadsheet total | 31,367.91 |
| `summary-for-rosa.md` | 31,367.91 |
| Step instruction figure | 31,367.91 |

The totals are the same.

**Check complete: PASS**

## Sample of matched payments

I chose five payments marked as matched and checked their invoice, payer/customer, and outstanding amount.

| Payment ID | Invoice | Payer/customer | Payment / open balance |
|---|---|---|---:|
| PAY-9001 | INV-4215 | Sunny Side Diner / C022 | 792.45 / 792.45 |
| PAY-9002 | INV-4258 | Bluebell Tea House / C016 | 401.77 / 401.77 |
| PAY-9004 | INV-4255 | Greenway Office Cafés / C029 | 1,637.58 / 1,637.58 |
| PAY-9006 | INV-4260 | Corner Cup Coffee Co. / C026 | 467.51 / 467.51 |
| PAY-9011 | INV-4248 | Northfield Canteen Services / C008 | 1,946.95 / 1,946.95 |

All five details agreed with the invoice records.

**Check complete: PASS**

## Items sent for review

I reviewed the eight payments marked “needs a person” and checked the reason against the policy.

| Payment | Why it needs review |
|---|---|
| PAY-9035 | 50.49 is a part payment; 100.99 remains open. |
| PAY-9036 | Payment is 120.00 more than the 281.05 open balance. |
| PAY-9037 | “OCT STATEMENT” is not an invoice number; confirm before applying. |
| PAY-9038 | Payment covers INV-4256 and INV-4197; the remittance email supports the split. |
| PAY-9039 | Same payment details as PAY-9001; treat as a duplicate and hold. |
| PAY-9040 | INV-4122 was already paid in July. |
| PAY-9041 | KESTREL EVENTS LTD is not listed in `customers.csv`. |
| PAY-9042 | INV-9999 is not in `invoices.csv`. |

The reasons and proposed actions follow the policy.

**Check complete: PASS**

## Match quality

I reviewed the 34 matched rows. Each had an invoice reference, payer/customer match, and amount equal to the open balance. I did not find a match made by guessing.

**Check complete: PASS**

## Repository review

In GitHub Desktop, I looked at the **Changes** tab. The changed files were only inside `step-01-first-whole-job/work/`. I did not see changes in `copperleaf/`, the main `README.md`, or other step folders.

**Check complete: PASS**

## Final result

All six checks are complete and passed.
