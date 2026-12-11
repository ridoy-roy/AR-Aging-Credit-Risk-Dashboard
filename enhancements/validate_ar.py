"""Recompute point-in-time AR independently with integer cents (Python 3, no dependencies)."""
import csv
from collections import defaultdict
from datetime import date
from decimal import Decimal
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
AS_OF = date(2026, 12, 3)

def rows(name):
    with (ROOT / name).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))

def cents(value):
    return int(Decimal(value) * 100)

def unique(records, key):
    ids = [r[key] for r in records]
    assert len(ids) == len(set(ids)), f"Duplicate {key}"
    return {r[key]: r for r in records}

def main():
    customers = unique(rows("dim_customer.csv"), "Customer ID")
    invoices = unique(rows("fact_invoice.csv"), "Invoice Number")
    payments = unique(rows("fact_payment.csv"), "Payment ID")
    credits = unique(rows("fact_credit_note.csv"), "Credit Note Number")
    assert (len(customers), len(invoices), len(payments), len(credits)) == (150, 12382, 12592, 641)
    balances = {}
    for k, r in invoices.items():
        assert r["Customer ID"] in customers
        issued = date.fromisoformat(r["Invoice Date"])
        due = date.fromisoformat(r["Due Date"])
        assert due >= issued
        if issued <= AS_OF:
            balances[k] = cents(r["Invoice Amount"])
    for records, amount, day, sign in [(payments, "Payment Amount", "Payment Date", -1), (credits, "Credit Note Amount", "Credit Note Date", 1)]:
        for r in records.values():
            k = r["Invoice Number"]
            assert k in invoices
            posted = date.fromisoformat(r[day])
            assert posted >= date.fromisoformat(invoices[k]["Invoice Date"])
            if posted <= AS_OF:
                balances[k] += sign * cents(r[amount])
    exposure, overdue, oldest = defaultdict(int), defaultdict(int), defaultdict(int)
    writeoff = 0
    for k, balance in balances.items():
        assert balance >= 0, f"Negative balance: {k}"
        r = invoices[k]
        customer = r["Customer ID"]
        exposure[customer] += balance
        days = (AS_OF - date.fromisoformat(r["Due Date"])).days
        if balance > 0 and days > 0:
            overdue[customer] += balance
            oldest[customer] = max(oldest[customer], days)
            if days > 365:
                writeoff += balance
    over_limit = [k for k in customers if exposure[k] > cents(customers[k]["Credit Limit"])]
    escalate = [k for k in customers if overdue[k] >= 5_000_000 and oldest[k] > 60]
    net, past = sum(exposure.values()), sum(overdue.values())
    assert (net, past, writeoff, len(over_limit), len(escalate)) == (458623850, 166345710, 27295257, 18, 8)
    print(f"Net AR: CAD {net/100:,.2f}")
    print(f"Overdue: CAD {past/100:,.2f} ({past/net:.2%})")
    print(f"Write-off candidates: CAD {writeoff/100:,.2f}")
    print(f"Over limit: {len(over_limit)}")
    print(f"Escalate: {len(escalate)} ({sum(overdue[k] for k in escalate)/past:.2%} of overdue)")
    print("PASS: reference totals, unique keys, relationships and balances")

if __name__ == "__main__":
    main()
