# Month-end receivables report (DRAFT for Rosa; nothing has been sent)

**Run date:** 2026-11-02  
**Policy version used:** 4.0  
**Files used:**
- Invoices: `copperleaf/invoices.csv`
- Payments: `copperleaf/payments-week-44.csv`
- Customers: `copperleaf/customers.csv`
- Policy: `copperleaf/policies/credit-and-collections-policy.md`
- Corrections: `step-07-month-end-setup/work/month-end/corrections.csv`

## Total open: 39,552.94

42 open invoices after applying 35 payments.

## Open invoices by age (disputed excluded)

| Band (days overdue) | Total |
| --- | ---: |
| Not yet due | 19,521.96 |
| 1-30 | 12,227.50 |
| 31-60 | 5,304.66 |
| 61-90 | 1,414.76 |
| Over 90 | 0.00 |

## Disputed: 1,084.06

- INV-4199 (Brickyard Bistro): 1,084.06, 33 days overdue

## Unallocated payments: 5,087.91

| Payment | Payer | Amount held | Reference | Why held |
| --- | --- | ---: | --- | --- |
| PAY-9040 | Quarry Lane Café | 152.91 | INV-4122 | INV-4122 is not open (already paid, or settled earlier in this run) |
| PAY-9035 | Bluebell Tea House | 50.49 | INV-4247 | amount differs from the 100.99 owed on INV-4247 |
| PAY-9041 | KESTREL EVENTS LTD | 640.00 | KESTREL 2211 | reference is not a single known invoice number |
| PAY-9036 | Station Square Kiosks | 401.05 | INV-4242 | amount differs from the 281.05 owed on INV-4242 |
| PAY-9038 | Westgate College Catering | 2,838.61 | INV-4256 INV-4197 | reference is not a single known invoice number |
| PAY-9042 | Little Fern Café | 212.40 | INV-9999 | reference is not a single known invoice number |
| PAY-9039 | Sunny Side Diner | 792.45 | INV-4215 | INV-4215 is not open (already paid, or settled earlier in this run) |

## Five largest balances against credit limits

| Customer | Balance | Limit | % of limit |
| --- | ---: | ---: | ---: |
| Harbourline Hotels Group | 10,211.79 | 25,000.00 | 41% |
| Westgate College Catering | 7,538.14 | 15,000.00 | 50% |
| The Lantern Room | 6,484.91 | 7,000.00 | 93% |
| Maple Court Care Home | 2,417.84 | 7,000.00 | 35% |
| Saltmarsh Inn | 2,157.01 | 10,000.00 | 22% |

## Accounts meeting the hold rule (policy 4.1)

- **Harbourline Hotels Group**: invoice(s) over 60 days overdue: INV-4141

## Invoices at the 45-day final-notice stage (policy 5.1)

- INV-4141 (Harbourline Hotels Group): 1,414.76, 72 days overdue
- INV-4161 (Harbourline Hotels Group): 1,115.12, 58 days overdue

## Payments applied

| Payment | Invoice | Amount | How |
| --- | --- | ---: | --- |
| PAY-9020 | INV-4240 | 259.83 | exact match of payer, reference and amount |
| PAY-9023 | INV-4227 | 186.25 | exact match of payer, reference and amount |
| PAY-9024 | INV-4239 | 174.97 | exact match of payer, reference and amount |
| PAY-9028 | INV-4264 | 1,318.72 | exact match of payer, reference and amount |
| PAY-9034 | INV-4181 | 221.09 | exact match of payer, reference and amount |
| PAY-9001 | INV-4215 | 792.45 | exact match of payer, reference and amount |
| PAY-9002 | INV-4258 | 401.77 | exact match of payer, reference and amount |
| PAY-9003 | INV-4216 | 520.91 | exact match of payer, reference and amount |
| PAY-9004 | INV-4255 | 1,637.58 | exact match of payer, reference and amount |
| PAY-9006 | INV-4260 | 467.51 | exact match of payer, reference and amount |
| PAY-9008 | INV-4252 | 1,075.65 | exact match of payer, reference and amount |
| PAY-9014 | INV-4243 | 852.14 | exact match of payer, reference and amount |
| PAY-9021 | INV-4257 | 1,224.34 | exact match of payer, reference and amount |
| PAY-9022 | INV-4200 | 1,271.27 | exact match of payer, reference and amount |
| PAY-9027 | INV-4187 | 1,467.27 | exact match of payer, reference and amount |
| PAY-9029 | INV-4244 | 615.76 | exact match of payer, reference and amount |
| PAY-9030 | INV-4254 | 734.17 | exact match of payer, reference and amount |
| PAY-9032 | INV-4228 | 156.56 | exact match of payer, reference and amount |
| PAY-9007 | INV-4235 | 270.69 | exact match of payer, reference and amount |
| PAY-9013 | INV-4210 | 186.43 | exact match of payer, reference and amount |
| PAY-9015 | INV-4232 | 218.28 | exact match of payer, reference and amount |
| PAY-9025 | INV-4236 | 773.06 | exact match of payer, reference and amount |
| PAY-9037 | INV-4220 | 495.46 | correction, confirmed by Ben on 2026-11-02 |
| PAY-9005 | INV-4259 | 1,678.28 | exact match of payer, reference and amount |
| PAY-9010 | INV-4226 | 1,536.39 | exact match of payer, reference and amount |
| PAY-9011 | INV-4248 | 1,946.95 | exact match of payer, reference and amount |
| PAY-9012 | INV-4253 | 941.76 | exact match of payer, reference and amount |
| PAY-9016 | INV-4118 | 511.09 | exact match of payer, reference and amount |
| PAY-9019 | INV-4246 | 765.27 | exact match of payer, reference and amount |
| PAY-9031 | INV-4230 | 566.42 | exact match of payer, reference and amount |
| PAY-9033 | INV-4267 | 542.52 | exact match of payer, reference and amount |
| PAY-9009 | INV-4241 | 881.14 | exact match of payer, reference and amount |
| PAY-9017 | INV-4229 | 469.86 | exact match of payer, reference and amount |
| PAY-9018 | INV-4249 | 696.54 | exact match of payer, reference and amount |
| PAY-9026 | INV-4263 | 421.62 | exact match of payer, reference and amount |

## Checks

- OK: Bands + disputed = total open
- OK: Customer balances = total open
- OK: Payments received = applied + unallocated

## Needs a person

- Unallocated payments (7): the Credit Controller contacts each customer within 5 working days (policy 8.2).
- Accounts meeting the hold rule (1): the Finance Manager decides (policy 4.3).
- Disputed invoices (1): settle before any reminder.
- Final notices are drafted for the Finance Manager to sign; nothing is sent by this report.
