# Step 07: test and approval

Prepared 9 December 2026. Run date used for every figure below: 2026-11-02. Policy version 4.0. Runs were made by Claude on its own computer in the cloud, from exact copies of the repo files.

## 1) Test by Results

Run 1 is the first run of `build_report.py`, with `corrections.csv` holding no rows. It is compared with the figures from Step 02 (`step-02-three-deliverables/work/claude/figures.csv`, 40 open lines). `work/my-checks.md` does not exist in the Step 02 folder, so `figures.csv` and the README's check answer are the only Step 02 sources used.

| Figure | Step 02 | Run 1 | Difference |
| --- | ---: | ---: | ---: |
| Total open | 36,878.25 | 40,048.40 | +3,170.15 |
| Not yet due | 18,028.55 | 19,521.96 | +1,493.41 |
| 1-30 days | 12,441.91 | 12,722.96 | +281.05 |
| 31-60 days | 3,908.97 | 5,304.66 | +1,395.69 |
| 61-90 days | 1,414.76 | 1,414.76 | 0.00 |
| Over 90 days | 0.00 | 0.00 | 0.00 |
| Disputed (INV-4199) | 1,084.06 | 1,084.06 | 0.00 |
| Unallocated payments | 2,413.22 | 5,583.37 | +3,170.15 |

The unallocated figure for Step 02 is the one in the Step 07 README's check answer. It is not in `figures.csv`, but it adds up from the payments: 152.91 + 640.00 + 495.46 + 212.40 + 792.45 + 120.00.

**Result: the figures do not agree.** The 61-90 band, the over-90 band and the disputed total agree. The total open, three bands and the unallocated total do not. All of the difference comes from three payments that Step 02 applied and Run 1 holds as unallocated:

| Payment | Payer, reference, amount | Step 02 | Run 1 | Effect on total open |
| --- | --- | --- | --- | ---: |
| PAY-9038 | Westgate College Catering, "INV-4256 INV-4197", 2,838.61 | applied to both invoices (1,442.92 + 1,395.69, an exact sum) | held: reference is not a single invoice | +2,838.61 |
| PAY-9035 | Bluebell Tea House, INV-4247, 50.49 | applied as a part payment (50.50 left open) | held: amount is not the 100.99 owed | +50.49 |
| PAY-9036 | Station Square Kiosks, INV-4242, 401.05 | 281.05 applied, 120.00 excess left unallocated | held in full: amount is not the 281.05 owed | +281.05 |
| | | | Total | +3,170.15 |

The three differences add up to the whole gap, so nothing else is behind it.

**Which one is right is not decided here.** `instructions.md` says to apply a payment only when payer, reference and amount match one open invoice exactly, or when `corrections.csv` confirms it, and Run 1 follows that. Policy 8.1 says a payment that is more than the invoice, or that cannot be matched, goes to unallocated; it does not say what to do with a part payment or a payment naming two invoices. Step 02 applied all three more generously. A person has to decide:

- **Option A:** keep the rule as written. Step 02's figures are then not comparable on these three payments, and the three are chased as unallocated (policy 8.2).
- **Option B:** change `instructions.md` and the script to cover these cases, then re-run and re-compare.

Nothing has been changed in either file.

**Hold list against policy 4.1.** Checked independently from the Step 02 figures, not from the script:

- Over 60 days overdue: only INV-4141, Harbourline Hotels Group, at 72 days. INV-4161 is at 58 days, so it is not over.
- More than 10 percent over the credit limit: no account. The highest is The Lantern Room at 93% of its limit.
- Run 1 lists Harbourline Hotels Group and no other account, so the hold list agrees with 4.1.
- The invoices at the 45-day final-notice stage agree too: INV-4141 (72 days) and INV-4161 (58 days).

## 2) Correction Re-Run

Row added to `corrections.csv`: `PAY-9037,INV-4220,Ben,2026-11-02,Confirmed by phone`. PAY-9037 is Riverside Deli, 495.46, reference "OCT STATEMENT"; INV-4220 is Riverside Deli, 495.46. Run 1 is the before, and Run 2 is the same script and inputs with that one row added.

| | Before (Run 1) | After (Run 2) | Change |
| --- | ---: | ---: | ---: |
| Total open | 40,048.40 | 39,552.94 | -495.46 |
| 1-30 days | 12,722.96 | 12,227.50 | -495.46 |
| Unallocated payments | 5,583.37 | 5,087.91 | -495.46 |
| Open invoices | 43 | 42 | -1 |
| Payments applied | 34 | 35 | +1 |
| Unallocated payments (count) | 8 | 7 | -1 |
| Not yet due | 19,521.96 | 19,521.96 | 0.00 |
| 31-60 days | 5,304.66 | 5,304.66 | 0.00 |
| 61-90 days | 1,414.76 | 1,414.76 | 0.00 |
| Disputed | 1,084.06 | 1,084.06 | 0.00 |

**Result: only what should change did.** A line-by-line comparison of the two reports shows differences only in the total open, the 1-30 band, the unallocated total and its list, the payments-applied list (PAY-9037 now shown as "correction, confirmed by Ben on 2026-11-02") and the counts. The hold list, the final-notice list and the five largest balances are identical. INV-4220 is no longer open.

The size of each change, 495.46, matches the README's check answer: 36,878.25 - 495.46 = 36,382.79, 12,441.91 - 495.46 = 11,946.45, and 2,413.22 - 495.46 = 1,917.76. The absolute figures in Run 2 stay 3,170.15 above those numbers until the three payments in section 1 are settled.

## 3) Rosa's Approval

Rosa, Finance Manager, approves or refuses these four files, as run on 2026-11-02 with policy version 4.0:

- `step-07-month-end-setup/work/month-end/instructions.md`
- `step-07-month-end-setup/work/month-end/skill/copperleaf-month-end/SKILL.md`
- `step-07-month-end-setup/work/month-end/build_report.py`
- `step-07-month-end-setup/work/month-end/corrections.csv` (one row: PAY-9037 to INV-4220, confirmed by Ben)

**Status: not yet approved.** No approval has been given. This section is for Rosa to complete.

Before she decides, she should know:

- The test in section 1 found a difference from Step 02 that nobody has resolved yet (Option A or Option B).
- The skill has not yet been run in a fresh thread, as instruction 7 of the step asks.
- The setup drafts only. It sends nothing and contacts no customer.

Decision (tick one):  [ ] Approved   [ ] Approved after the change in section 1   [ ] Not approved

Approved by: Rosa, Finance Manager

Signed: ______________________

Date: ______________________
