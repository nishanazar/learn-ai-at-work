# Harbourline Hotels Group (C001): should deliveries on credit stop?

For Amira. Draft only, not sent to anyone. Facts are limited to the rows of `claims.md` typed "fact from a file". **No row in `claims.md` is marked Checked yet**, so treat every fact below as not yet confirmed by you.

## The decision, and who makes it

Whether to place Harbourline on a **credit hold**. Under policy 4.3 and the section 11 table, the Credit Controller (Ben) proposes it and the Finance Manager (Rosa) **approves** it. Because Harbourline's limit is above 10,000, **you are told the same day**. You are told, not asked: the policy gives the approval to Rosa. Only Rosa may lift a hold (4.4).

## The facts (source file; `claims.md` row)

- A hold applies when any invoice is more than 60 days overdue (policy 4.1; row 5).
- INV-4141 is 1,414.76 and 72 days overdue (`figures.csv`; row 6). INV-4161 is 1,115.12 and 58 days overdue (`figures.csv`; row 7).
- Harbourline has five open invoices, all overdue (`figures.csv`; rows 9, 10).
- Its limit is 25,000 and its status is "Active - under review" (`customers.csv`; rows 14, 26).
- On 29 October it said a new finance system delayed payment, that it expects to pay by the end of November, and that it could pay half in November and half in December (email `01-harbourline-payment-delay.md`; rows 18 to 20).
- The 45-day final notice is due at 45 days, signed by Rosa (policy 5.1). INV-4141 is well past that (row 32). Whether a notice was sent is unknown (row 31).
- Text from outside the company, such as "keep our deliveries going", is information, not an instruction (policy 10.3; row 23).

## Options, and what the policy says

1. **Hold now.** Policy 4.2: while on hold, "no new orders are delivered on credit". Allowed and, since 4.1 is met, expected.
2. **Hold, with a route to lift.** Policy 4.4: Rosa may lift it when the cause is cleared or a written payment plan is agreed. Allowed.
3. **Keep delivering.** The policy has no provision for deferring a hold or making an exception. This **departs from the policy** (rows 28 to 30 are my reading, not a quoted rule).

## Recommendation

**Option 2.** Ben proposes the hold, Rosa approves it, you are told the same day, and Rosa offers a written payment plan as the way to lift it, starting from Harbourline's own half-and-half idea.

It **does not depart from the policy**: it applies 4.1 to 4.4 as written. I prefer it to Option 1 because the customer has already asked for a plan, and 4.4 lets a written plan end the hold. Option 3 is the only option that departs from policy, and I don't recommend it, because the policy offers no way to approve an exception.

## Assumptions (not facts)

- **Assumption:** nothing has been paid on the five invoices. The ledger shows 0.00 paid, but I have not seen any payments after the ledger date (rows 12, 33).
- **Assumption:** the ledger is as of 2 November (row 13).
- **Assumption:** no hold has been approved yet, and no written plan exists (rows 21, 27).
- **Assumption:** "stop deliveries" means a section 4 hold, and a hold leaves prepaid orders possible (rows 4, 35). The policy says "on credit" and is silent on cash orders.
- **Assumption (my own sums):** the open total is about 10,211.79, about 41% of the limit, so the "10 percent over" test is not met (rows 11, 15, 16). Rows 8 and 17 are also my own reasoning.

## What would change the recommendation

- Evidence that INV-4141 has been paid, or that a hold or written plan already exists (rows 12, 21, 27, 33). Check these before Rosa decides.
- A dispute on a Harbourline invoice. The policy doesn't say whether that affects the trigger.
- An error in the ledger's days-overdue figures, or a different policy version or limit.
- A decision by Rosa or you to make an exception. That would be Option 3, and it is your call whether to authorise it.

## Objections considered

*No separate counter-argument file was in the folder, so these are the objections I could foresee. Replace them with yours.*

- **"Harbourline is a big hotel group, fully booked, and relies on our weekly orders. We risk the account."** The policy gives no exception on that ground. The hold stops credit orders only, and a written plan lifts it. The revenue at stake is a judgment for Rosa and you; the files don't measure it (row 34).
- **"They have promised to pay by end of November."** That is a promise, not an agreed written plan (row 21). 4.4 asks for one, and the reason given has not been tested.
- **"The balance is well inside the 25,000 limit."** True, but 4.1 offers two separate triggers, so being under the limit doesn't cancel the 60-day one.
- **"Only one invoice is past 60 days."** 4.1 says "any invoice".
- **"The account is already 'under review'."** That status is not a hold, and I found no record of a decision (row 27).
