#!/usr/bin/env python3
"""Copperleaf month-end receivables report. Follows work/month-end/instructions.md.

Usage:  python build_report.py YYYY-MM-DD
It only reads the input files and writes october-report.md next to this script.
It sends nothing and contacts no one.
"""
import csv
import re
import sys
from datetime import date
from decimal import Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]  # month-end -> work -> step-07-month-end-setup -> repo root
INPUTS = {
    "Invoices": ROOT / "copperleaf" / "invoices.csv",
    "Payments": ROOT / "copperleaf" / "payments-week-44.csv",
    "Customers": ROOT / "copperleaf" / "customers.csv",
    "Policy": ROOT / "copperleaf" / "policies" / "credit-and-collections-policy.md",
    "Corrections": HERE / "corrections.csv",
}
REPORT = HERE / "october-report.md"
BANDS = ["Not yet due", "1-30", "31-60", "61-90", "Over 90"]
NEEDS = {
    "Invoices": {"invoice_no", "customer_id", "due_date", "amount", "amount_paid", "status"},
    "Payments": {"payment_id", "date_received", "payer_name", "amount", "reference"},
    "Customers": {"customer_id", "name", "credit_limit"},
    "Corrections": {"payment_id", "invoice_no", "confirmed_by", "date", "note"},
}


def money(x):
    return f"{x:,.2f}"


def read_csv(label):
    # Stop on a missing file or column rather than guess (instructions.md, top).
    path = INPUTS[label]
    if not path.exists():
        sys.exit(f"Missing input: {path}")
    with open(path, newline="", encoding="utf-8-sig") as f:
        reader = csv.DictReader(f)
        missing = NEEDS[label] - set(reader.fieldnames or [])
        if missing:
            sys.exit(f"{path.name} is missing columns: {sorted(missing)}")
        return list(reader)


def band_of(days_overdue):
    if days_overdue <= 0:
        return BANDS[0]
    if days_overdue <= 30:
        return BANDS[1]
    if days_overdue <= 60:
        return BANDS[2]
    if days_overdue <= 90:
        return BANDS[3]
    return BANDS[4]


def main():
    if len(sys.argv) != 2:
        sys.exit("Usage: python build_report.py YYYY-MM-DD")
    run = date.fromisoformat(sys.argv[1])

    # The report must say which policy version it used, so read it from the policy itself.
    if not INPUTS["Policy"].exists():
        sys.exit(f"Missing input: {INPUTS['Policy']}")
    m = re.search(r"\|\s*Version\s*\|\s*([^|]+?)\s*\|", INPUTS["Policy"].read_text(encoding="utf-8"))
    policy_version = m.group(1) if m else "UNKNOWN (not found in policy file)"

    customers = {r["customer_id"]: r for r in read_csv("Customers")}
    invoices = {}
    for r in read_csv("Invoices"):
        r["balance"] = Decimal(r["amount"]) - Decimal(r["amount_paid"])
        invoices[r["invoice_no"]] = r
    payments = read_csv("Payments")

    def is_open(inv):
        return inv["status"].strip().lower() != "paid" and inv["balance"] > 0

    def is_disputed(inv):
        return inv["status"].strip().lower() == "disputed"

    # Only a row naming a confirmer counts as a confirmation (policy 8.1).
    corrections, notes = {}, []
    for r in read_csv("Corrections"):
        if r["payment_id"].strip() and r["invoice_no"].strip() and r["confirmed_by"].strip():
            corrections[r["payment_id"].strip()] = r
        else:
            notes.append(f"Ignored a corrections row with no confirmed_by or missing fields: {dict(r)}")
    known_ids = {p["payment_id"] for p in payments}
    for pid in corrections:
        if pid not in known_ids:
            notes.append(f"Corrections row for {pid} matches no payment in the payments file.")

    # Oldest first, so when two payments hit one invoice the later one is held, not double-applied.
    applied, unalloc = [], []
    for p in sorted(payments, key=lambda r: (r["date_received"], r["payment_id"])):
        pid, amt = p["payment_id"], Decimal(p["amount"])
        ref, payer = p["reference"].strip(), p["payer_name"].strip()
        corr = corrections.get(pid)
        if corr:
            inv = invoices.get(corr["invoice_no"].strip())
            if inv and is_open(inv):
                used = min(amt, inv["balance"])
                inv["balance"] -= used
                applied.append((pid, inv["invoice_no"], used, f"correction, confirmed by {corr['confirmed_by']} on {corr['date']}"))
                if amt > used:  # never push an overpayment onto an invoice (policy 8.1)
                    unalloc.append((p, amt - used, "excess over the invoice after a confirmed correction"))
            else:
                unalloc.append((p, amt, f"correction names {corr['invoice_no']}, which is not an open invoice"))
            continue
        inv = invoices.get(ref)
        if inv is None:
            why = "reference is not a single known invoice number"
        elif not is_open(inv):
            why = f"{ref} is not open (already paid, or settled earlier in this run)"
        elif is_disputed(inv):
            why = f"{ref} is disputed; a person must decide"
        elif customers[inv["customer_id"]]["name"].strip() != payer:
            why = f"payer does not match {ref}'s customer"
        elif amt != inv["balance"]:
            why = f"amount differs from the {money(inv['balance'])} owed on {ref}"
        else:
            inv["balance"] -= amt
            applied.append((pid, ref, amt, "exact match of payer, reference and amount"))
            continue
        unalloc.append((p, amt, why))

    open_inv = [i for i in invoices.values() if is_open(i)]
    for i in open_inv:
        i["days"] = (run - date.fromisoformat(i["due_date"])).days
    disputed = [i for i in open_inv if is_disputed(i)]
    banded = [i for i in open_inv if not is_disputed(i)]  # disputed stay out of the bands
    total_open = sum(i["balance"] for i in open_inv)
    band_tot = {b: sum(i["balance"] for i in banded if band_of(i["days"]) == b) for b in BANDS}
    disputed_tot = sum(i["balance"] for i in disputed)
    unalloc_tot = sum(u[1] for u in unalloc)

    # Credit limits count everything owed, due or not (policy 3.1).
    owed = {}
    for i in open_inv:
        owed[i["customer_id"]] = owed.get(i["customer_id"], Decimal(0)) + i["balance"]

    holds = []
    for cid, bal in owed.items():
        late = [i for i in open_inv if i["customer_id"] == cid and i["days"] > 60]
        limit = Decimal(customers[cid]["credit_limit"])
        why = []
        if late:
            why.append("invoice(s) over 60 days overdue: " + ", ".join(
                i["invoice_no"] + (" (disputed)" if is_disputed(i) else "") for i in late))
        if bal > limit * Decimal("1.10"):
            why.append(f"balance more than 10% over limit ({money(bal)} vs {money(limit)})")
        if why:
            holds.append((customers[cid]["name"], "; ".join(why)))

    # Disputed invoices never get reminders (policy 5.2), so they are left out here.
    final = sorted((i for i in banded if i["days"] >= 45), key=lambda i: -i["days"])

    checks = [
        ("Bands + disputed = total open", sum(band_tot.values()) + disputed_tot == total_open),
        ("Customer balances = total open", sum(owed.values()) == total_open),
        ("Payments received = applied + unallocated",
         sum(Decimal(p["amount"]) for p in payments) == sum(a[2] for a in applied) + unalloc_tot),
    ]

    L = ["# Month-end receivables report (DRAFT for Rosa; nothing has been sent)", "",
         f"**Run date:** {run.isoformat()}  ",
         f"**Policy version used:** {policy_version}  ",
         "**Files used:**"]
    L += [f"- {k}: `{v.relative_to(ROOT).as_posix()}`" for k, v in INPUTS.items()]
    L += ["", f"## Total open: {money(total_open)}", "",
          f"{len(open_inv)} open invoices after applying {len(applied)} payments.", "",
          "## Open invoices by age (disputed excluded)", "", "| Band (days overdue) | Total |", "| --- | ---: |"]
    L += [f"| {b} | {money(band_tot[b])} |" for b in BANDS]
    L += ["", f"## Disputed: {money(disputed_tot)}", ""]
    L += [f"- {i['invoice_no']} ({customers[i['customer_id']]['name']}): {money(i['balance'])}, {i['days']} days overdue"
          for i in disputed] or ["- None"]
    L += ["", f"## Unallocated payments: {money(unalloc_tot)}", "",
          "| Payment | Payer | Amount held | Reference | Why held |", "| --- | --- | ---: | --- | --- |"]
    L += [f"| {p['payment_id']} | {p['payer_name']} | {money(a)} | {p['reference']} | {w} |" for p, a, w in unalloc]
    L += ["", "## Five largest balances against credit limits", "",
          "| Customer | Balance | Limit | % of limit |", "| --- | ---: | ---: | ---: |"]
    for cid, bal in sorted(owed.items(), key=lambda kv: -kv[1])[:5]:
        lim = Decimal(customers[cid]["credit_limit"])
        L.append(f"| {customers[cid]['name']} | {money(bal)} | {money(lim)} | {bal / lim * 100:.0f}% |")
    L += ["", "## Accounts meeting the hold rule (policy 4.1)", ""]
    L += [f"- **{n}**: {w}" for n, w in holds] or ["- None"]
    L += ["", "## Invoices at the 45-day final-notice stage (policy 5.1)", ""]
    L += [f"- {i['invoice_no']} ({customers[i['customer_id']]['name']}): {money(i['balance'])}, {i['days']} days overdue"
          for i in final] or ["- None"]
    L += ["", "## Payments applied", "", "| Payment | Invoice | Amount | How |", "| --- | --- | ---: | --- |"]
    L += [f"| {a[0]} | {a[1]} | {money(a[2])} | {a[3]} |" for a in applied]
    L += ["", "## Checks", ""] + [f"- {'OK' if ok else 'MISMATCH'}: {name}" for name, ok in checks]
    L += ["", "## Needs a person", "",
          f"- Unallocated payments ({len(unalloc)}): the Credit Controller contacts each customer within 5 working days (policy 8.2).",
          f"- Accounts meeting the hold rule ({len(holds)}): the Finance Manager decides (policy 4.3).",
          f"- Disputed invoices ({len(disputed)}): settle before any reminder.",
          "- Final notices are drafted for the Finance Manager to sign; nothing is sent by this report."]
    L += [f"- {n}" for n in notes]
    REPORT.write_text("\n".join(L) + "\n", encoding="utf-8")
    print(f"Wrote {REPORT}")
    if not all(ok for _, ok in checks):
        sys.exit("A check failed: read the Checks section of the report.")


if __name__ == "__main__":
    main()
