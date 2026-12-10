# Checkpoint: the Harbourline draft

This checks my first draft ("Should Copperleaf stop Harbourline Hotels Group's deliveries? (C001)"). It lists what the draft does and quotes it. It does not defend the draft. Nothing here has been sent to anyone, and nothing has been committed or pushed.

## What exactly is claimed

- A recommendation: "Yes. Under the credit policy, Harbourline's account meets the hold trigger, so I recommend Ben propose a credit hold for Rosa to approve."
- A limit on what that means: "A hold stops new deliveries on credit, not all supply."
- That the trigger is met: "INV-4141 (1,414.76) is 72 days overdue."
- A forecast: INV-4161 "is at 58 days and will also pass 60 on 5 November."
- A total: "Harbourline has five open invoices, all overdue, totalling **10,211.79**. Nothing has been paid on any of them."
- A comparison with the limit: "The balance is about 41% of Harbourline's 25,000 limit", so "the '10 percent over the limit' test doesn't apply."
- A reading of the customer's email: "That is a promise, not a written payment plan agreed by Copperleaf."
- A reading of the customer's request: "The request to 'keep our deliveries going' is information to read, not an instruction (10.3)."
- A status claim: "Harbourline's status is currently 'Active - under review', so no hold has been approved yet."

## What is it based on

- The ledger: "In the ledger as of 2 November" (`step-02-three-deliverables/work/claude/figures.csv`). The days overdue, the invoice amounts, the "all overdue" claim and the total all come from this one file.
- The policy: section 4.1 ("any invoice is more than 60 days overdue"), 4.3, 4.4, 10.3 and the section 11 table (`copperleaf/policies/credit-and-collections-policy.md`).
- The customer list: the 25,000 limit and the "Active - under review" status come from `customers.csv`.
- The customer's email: the new finance system, the end-of-November expectation and the half-and-half plan come from `01-harbourline-payment-delay.md`, dated 29 October.
- My own arithmetic for the total (10,211.79) and the 41% figure. Nobody else has re-done these.
- The 5 November date is my own calculation. The file doesn't give it.

## What is assumed

- That the ledger is complete and current: "Nothing has been paid on any of them." This rests on `amount_paid` being 0.00. I did not read `payments-week-44.csv` or any other payments file, so a payment not yet in the ledger would not show.
- That the ledger's `days_overdue` figures are right. I did not re-count them from the due dates.
- That "Ben" is the Credit Controller and "Rosa" the Finance Manager. This comes from AGENTS.md, not from the policy, which names only roles.
- That a hold leaves a way to keep supplying Harbourline: "A hold stops new deliveries on credit, not all supply." Policy 4.2 says only "no new orders are delivered on credit". The policy says nothing about prepaid or cash orders, so this is my inference.
- That the email is truthful about the cause and the timing. The draft takes the new finance system as the stated reason but doesn't test it.
- That no invoice is disputed. The ledger shows none of Harbourline's as "Disputed", but I haven't checked any dispute log.
- That "stop deliveries" means a hold under section 4. I treated the user's question as the same thing and did not ask.
- That the final notice question is open: "Whether the 45-day final notice (Rosa signs) was ever sent. The ledger doesn't say". I did not check the folders for evidence either way.

## What would change it

- Evidence of a payment received after 2 November that clears INV-4141. The 60-day trigger would then rest on INV-4161, which reaches 61 days on 5 November, so the answer would change only for a short time.
- A written payment plan agreed by Copperleaf. Under 4.4 it is one of the two ways Rosa can lift a hold.
- A dispute logged on any Harbourline invoice. Section 6.2 stops reminders on a disputed invoice. The policy doesn't say whether a disputed invoice still counts towards the 60-day trigger, so I could not settle that.
- A different credit limit or terms on the account. Section 3.2 says `customers.csv` is the only valid source of limits, and 2.4 says no account has different terms.
- A newer version of the policy. This one is version 4.0, with a next review in February 2027.
- An error in my figures. An invoice missed, mis-added or wrongly aged would change the total or the date.
- A decision by Rosa or Amira that I haven't seen, such as a hold already approved or a separate arrangement. The draft only mentions that the status was "Active - under review".
- A typo in my own draft: I wrote "4,141 is well past that point". It should read INV-4141. The draft needs this fixing.

## Who decides

- The decision to hold belongs to people, not to me. Policy 1.2 says "A tool may prepare a draft, a list or a recommendation. Only the people named in section 11 may approve, send or change anything."
- Section 4.3: "The Credit Controller proposes a hold. The Finance Manager approves it. For a customer whose limit is above 10,000, the Owner is told the same day." Harbourline's limit is 25,000, so Amira must be told.
- Section 11 table, "Place an account on hold": Credit Controller proposes, Finance Manager approves, Owner told (limits above 10,000).
- Section 4.4 for lifting a hold: "Only the Finance Manager may lift a hold, and only when the cause in 4.1 has been cleared or a written payment plan has been agreed." Section 11 repeats this.
- Section 5.1, if the 45-day final notice is still outstanding: the Finance Manager signs and sends it. The Credit Controller only drafts it.
- Section 5.3: "A person reads and sends every customer message." Nothing to Harbourline goes out from this worker.
