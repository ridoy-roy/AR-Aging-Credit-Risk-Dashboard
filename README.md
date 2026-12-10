# AR Aging & Credit Risk Dashboard

**Power BI portfolio project | Accounts Receivable · Credit Risk · Collections Analytics**

A five-page financial analytics dashboard for a synthetic freight and customs brokerage, designed to help finance teams identify overdue exposure, monitor credit limits and prioritize collections.

| Project snapshot | Details |
|---|---|
| Tools | Power BI Desktop, Power Query (M), DAX |
| Data | 150 customers, 12,382 invoices, 12,592 payments, 641 credit notes |
| Reporting date | 3 December 2026 |
| Currency | CAD |

> **Data disclosure:** All customer names, transactions and financial figures are synthetic. Findings and policy thresholds are illustrative; they do not represent real business results.

## Executive summary

| Metric | Result |
|---|---:|
| Net receivables | $4,586,238.50 |
| Overdue balance | $1,663,457.10 (36.27%) |
| Days sales outstanding (DSO) | 50.18 days (5.18 above the illustrative 45-day target) |
| Customers above approved credit limit | 18 |
| Write-off review candidates | $272,952.57 |
| Escalation accounts | 8, representing 52.10% of overdue balance |

**Recommended actions:** Prioritize the eight escalation accounts, assess severely aged balances for potential write-off review, and monitor credit exposure and DSO against illustrative targets.

## Dashboard walkthrough

The five screenshots below are from the populated portfolio edition in Power BI Desktop.

### 01 — AR overview and credit exposure
Monitor portfolio KPIs, aging balances and customers above their approved credit limit.

![AR overview and credit exposure](screenshots/page1-reconciliation.png)

### 02 — Receivables and payment trends
Track month-end AR, DSO versus the illustrative 45-day target and customer payment patterns.

![Receivables and payment trends](screenshots/page2-trends-behavior.png)

### 03 — Collections action queue
Prioritize accounts by escalation tier, overdue balance and age of the oldest unpaid item.

![Collections action queue](screenshots/page3-collections.png)

### 04 — Risk concentration by industry
Identify overdue exposure by industry and risk rating, with customer-level credit utilization.

![Risk concentration heatmap](screenshots/page4-risk-heatmap.png)

### 05 — Customer and invoice detail
Investigate individual invoices, payments, credits and outstanding balances.

![Customer and invoice detail](screenshots/page5-customer-detail.png)

## Key findings and suggested actions

| Finding | Suggested action |
|---|---|
| Eight customers concentrate 52.10% of overdue exposure. | Prioritize senior-level collections follow-up. |
| 18 accounts exceed approved credit limits. | Review credit policies and exceptions. |
| DSO exceeds the illustrative 45-day target. | Track monthly DSO and investigate payment delays. |
| Furniture & Home has approximately $559.2K overdue. | Evaluate sector-level concentration and payment performance. |
| $273K is flagged for write-off review. | Assess recoverability before making an accounting decision. |

## Data model

[View the relationship diagram and filter-path notes](enhancements/model.md).

The model uses single-direction, one-to-many relationships, with invoice-level payment and credit note facts.

| Table | Type | Rows | Description |
|---|---|---|---|
| `dim_customer` | Dimension | 150 | Industry, location, sales rep, risk rating, payment terms, credit limit |
| `dim_calendar` | Dimension | 1,096 | Date table, marked as the model's date table |
| `fact_invoice` | Fact | 12,382 | Invoices by service type and shipment mode |
| `fact_payment` | Fact | 12,592 | Payments, including part payments and short pays |
| `fact_credit_note` | Fact | 641 | Credit notes (negative amounts) with reason codes |

**Relationships**
- `dim_customer[Customer ID]` to `fact_invoice[Customer ID]`
- `fact_invoice[Invoice Number]` to `fact_payment[Invoice Number]`
- `fact_invoice[Invoice Number]` to `fact_credit_note[Invoice Number]`
- `dim_calendar[Date]` to `fact_invoice[Invoice Date]`

Payments and credit notes do not carry a Customer ID by design, which avoids ambiguous filter paths. `ar_combined.csv` is a flat version of the same data for quick exploration and is not used by the report.

## Methodology and KPI definitions
**Open Balance** is the base calculation: invoice amount plus credit notes (negative values) minus payments. Aging, overdue amounts, DSO and collections tiers are built on it.

Month-end AR uses `REMOVEFILTERS` so that the balance is measured as of each month end, rather than only on invoices dated in that month:

```
AR at Month End =
VAR d = MIN(MAX(dim_calendar[Date]), DATE(2026,12,3))
RETURN
    CALCULATE(SUM(fact_invoice[Invoice Amount]), REMOVEFILTERS(dim_calendar), fact_invoice[Invoice Date] <= d)
    + CALCULATE(SUM(fact_credit_note[Credit Note Amount]), REMOVEFILTERS(dim_calendar), fact_credit_note[Credit Note Date] <= d)
    - CALCULATE(SUM(fact_payment[Payment Amount]), REMOVEFILTERS(dim_calendar), fact_payment[Payment Date] <= d)
```

| KPI | Definition |
|---|---|
| Net AR | Sum of open balances |
| % overdue | Open balance past due date / Net AR |
| Aging buckets | Days past due: Current, 1-30, 31-60, 61-90, 90+ |
| DSO | Net AR / billings of the last 90 days x 90 |
| Average days late | Last payment date minus due date, for fully paid invoices |
| On-time payment % | Share of fully paid invoices settled on or before the due date |
| Credit utilization | Customer open balance / credit limit (above 100% means over limit) |
| Collections priority | Escalate: overdue of $50K or more and oldest item over 60 days. Call this week: overdue of $25K or more, or oldest item over 90 days. Reminder: any other overdue balance. Thresholds are illustrative. |
| Write-off candidates | Open balance more than 365 days past due |

## Data quality and validation
Before analysis, the dataset was checked for unique identifiers, valid foreign keys, due dates on or after invoice dates, payments dated after the invoice and on or before the as-of date, no negative open balances, and reconciliation between the flat file and the star schema.

Report outputs were reconciled to independently calculated reference figures: Net AR $4,586,238.50, overdue amount $1,663,457.10, and 18 customers over their credit limit. The five populated portfolio-edition pages were visually reviewed in Power BI Desktop; interactive filter and drill-through testing is not yet independently verified.

## Assumptions and limitations
- Data is synthetic. Findings demonstrate the analytical method and are not real business results.
- Credit notes are applied when issued, so customers pay the reduced amount. Unapplied credit balances are not modeled.
- Each payment is applied to a single invoice. Remittances covering multiple invoices are not modeled.
- No write-offs are recorded, so unpaid invoices remain open indefinitely. This is why some items are over 1,000 days past due and why they are flagged as write-off candidates.
- The as-of date (3 December 2026) is fixed in the DAX logic so that results are stable.
- Collections tier thresholds are illustrative and would be set by policy in practice.

## Reproduce the report

1. Download the enhancement branch and extract the entire repository.
2. Keep the CSV files, PBIP, Report and SemanticModel folders together.
3. Follow [START_HERE.md](START_HERE.md) to set the five CSV paths using the optional setup script or Power Query.
4. Open the editable `AR Aging and Credit Risk.pbip` in Power BI Desktop and refresh.

**Version note:** The screenshots demonstrate the latest portfolio edition. The repository PBIP contains the earlier five-page enhancement source and uses local CSV paths; the standalone PBIX is the original version. The self-contained portfolio edition with embedded synthetic source tables is not included in this publication.

- [Data dictionary](data_dictionary.md)
- [Relationship diagram](enhancements/model.md)
- [Independent validation results](enhancements/validation-results.md)
- [Reproducible validation script](enhancements/validate_ar.py)

## Skills demonstrated

Financial analysis · Accounts receivable · Credit risk · Power BI visualization · DAX · Power Query · Data modeling · Data reconciliation · Documentation

## Disclosure

AI-assisted development was used for the synthetic dataset, troubleshooting, layout enhancements and documentation. All analytical outputs are from the synthetic project data.

---

**Author:** Ridoy Roy · [GitHub](https://github.com/ridoy-roy) · [LinkedIn](https://www.linkedin.com/in/royridoy/)
