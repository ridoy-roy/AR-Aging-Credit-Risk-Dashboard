# AR Aging & Credit Risk Dashboard

**A Power BI analysis of accounts receivable, customer payment behavior and credit risk for a freight and customs brokerage.**

| | |
|---|---|
| **Tools** | Power BI Desktop, DAX, Power Query |
| **Data** | Synthetic: 150 customers, 12,382 invoices, 12,592 payments, 641 credit notes |
| **Period** | January 2024 to 3 December 2026 (as-of date) |
| **Model** | Star schema: 2 dimension tables, 3 fact tables |

> **Disclaimer:** All data in this project is synthetic. It was generated for portfolio purposes and contains no information from any real company, employer or customer. Any resemblance to real businesses is coincidental. Tax and customs treatment is simplified and is not tax advice.

## Contents
1. [Overview](#overview)
2. [Dashboard](#dashboard)
3. [Key findings and suggested actions](#key-findings-and-suggested-actions)
4. [Data model](#data-model)
5. [Methodology and KPI definitions](#methodology-and-kpi-definitions)
6. [Data quality and validation](#data-quality-and-validation)
7. [Assumptions and limitations](#assumptions-and-limitations)
8. [Repository contents](#repository-contents)
9. [Skills demonstrated](#skills-demonstrated)
10. [Disclosure](#disclosure)

## Executive summary

As of 3 December 2026, the synthetic portfolio has **CAD 4.59M net receivables**, **36.27% overdue**, and **50.18 days DSO**. Eight escalation accounts concentrate 52.10% of overdue exposure. The primary recommendation is to focus collections on those accounts while reviewing credit limits and aged balances.

 > **Enhancement branch:** The editable five-page PBIP is now included. Start with [opening and refresh instructions](START_HERE.md). The three screenshots and standalone PBIX remain the original version; fresh screenshots require a Desktop rendering check. The [implementation guide](enhancements/implementation.md), [theme](enhancements/finance-theme.json), [validation results](enhancements/validation-results.md) and [validation script](enhancements/validate_ar.py) document the earlier design and validation work.

## Overview
A standard AR aging report shows what is overdue at a point in time. This project extends that view to answer the questions a credit and collections team needs answered:

- How much is outstanding, and how much of it is overdue?
- Which customers exceed their approved credit limit?
- Is collection performance, measured by AR and DSO, improving or deteriorating?
- Do customers pay in line with their assigned risk rating?
- Which accounts should collections prioritize?
- What drives credit notes?

## Dashboard
The enhanced PBIP contains five pages. Risk, industry and sales representative slicers support segmentation. The original three pages are shown in the historical screenshots below.

| Page | Purpose | Contents |
|---|---|---|
| **1. Reconciliation** | Control view that ties to a standard AR aging report | KPI cards (Net AR, % overdue, credit notes, customers over limit, DSO, credit note %), aging buckets, customers over credit limit |
| **2. Trends & Behavior** | Performance over time and payment behavior | AR at month end, DSO by month, average days late by risk rating, payment behavior by customer, credit notes by reason |
| **3. Collections** | Prioritized action list | Customers ranked by overdue amount with priority tier, age of oldest invoice, open invoice count, write-off candidates |

| **4. Risk heatmap** | Risk concentration | Overdue exposure by industry and risk rating; customer exposure table |
| **5. Customer detail** | Invoice-level follow-up | Customer drill-through, balances, payments, credits and credit utilization |

**Original screenshots (before enhancement)**

**Page 1: Reconciliation**

![Page 1: Reconciliation](screenshots/page1-reconciliation.png)

**Page 2: Trends & Behavior**

![Page 2: Trends and Behavior](screenshots/page2-trends-behavior.png)

**Page 3: Collections**

![Page 3: Collections](screenshots/page3-collections.png)

## Key findings and suggested actions
Figures are as of 3 December 2026 and are based on synthetic data. Actions are illustrative.

| # | Finding | Evidence | Suggested action |
|---|---|---|---|
| 1 | Overdue balances are concentrated | Net AR is $4.59M, of which $1.66M (36%) is overdue. Eight customers in the Escalate tier hold about 52% of the overdue amount. | Prioritize the Escalate tier for senior-level follow-up. |
| 2 | Risk ratings predict behavior on average | High-risk customers pay about 23 days late and are on time 9% of the time. Low-risk customers pay about 1 day late and are on time 63% of the time. DSO is about 85 days (High), 49 (Medium) and 31 (Low). | Keep rating-based credit terms and apply tighter terms to High-risk accounts. |
| 3 | Some customers are mis-rated | Redwood Machinery Co (rated Medium) pays 17.7 days late on average, is on time 8% of the time, and has about $217K open. Pinecrest Home Goods Co and Rideau Pharma Distribution Inc (rated Low) also pay late. | Review ratings for accounts whose behavior differs from their rating. |
| 4 | Credit limits need review | 18 customers exceed their limit, owing $592K against $490K of approved limits. Fifteen are rated Medium or Low. | Review limits and exposure controls across all risk tiers, not only High risk. |
| 5 | Aged balances may be uncollectible | $273K across 107 invoices is more than 365 days past due. This is 6% of AR and half of the 90+ bucket. | Assess for write-off or an allowance for doubtful accounts. |
| 6 | DSO has drifted upward | DSO rose from about 35 days (end of 2024) to a peak near 59 (September 2026), then eased to about 50. AR grew from about $1.3M (early 2024) to about $4.6M. | Monitor DSO monthly against a target and investigate the September 2026 peak. |
| 7 | Billing errors drive credit notes | Credit notes total about $1.17M (1.9% of billings). Billing errors account for about 55% of that value. | Improve invoice accuracy checks before billing. |

## Data model

[View the relationship diagram and filter-path notes](enhancements/model.md).

The model is a star schema with single-direction, one-to-many relationships.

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

Report outputs were reconciled to independently calculated reference figures: Net AR $4,586,238.50, overdue amount $1,663,457, and 18 customers over their credit limit.

## Assumptions and limitations
- Data is synthetic. Findings demonstrate the analytical method and are not real business results.
- Credit notes are applied when issued, so customers pay the reduced amount. Unapplied credit balances are not modeled.
- Each payment is applied to a single invoice. Remittances covering multiple invoices are not modeled.
- No write-offs are recorded, so unpaid invoices remain open indefinitely. This is why some items are over 1,000 days past due and why they are flagged as write-off candidates.
- The as-of date (3 December 2026) is fixed in the DAX logic so that results are stable.
- Collections tier thresholds are illustrative and would be set by policy in practice.

## Repository contents
```
ar-aging-credit-risk-dashboard/
  README.md
  data_dictionary.md
  dim_customer.csv
  dim_calendar.csv
  fact_invoice.csv
  fact_payment.csv
  fact_credit_note.csv
  ar_combined.csv
  AR Aging and Credit Risk.pbix
  enhancements/  # theme, implementation guide, validation, model diagram
  screenshots/
```

**To open the report:** download the repository, open the `.pbix` file in Power BI Desktop, and, if prompted, point the data sources to the CSV files in the same folder. See `data_dictionary.md` for column definitions.

## Skills demonstrated
- Data modeling: star schema, relationships, date table
- DAX: calculated columns, time-based measures, `REMOVEFILTERS`, iterators
- Power Query: data typing and preparation
- Finance analytics: AR aging, DSO, credit limit monitoring, collections prioritization, credit note analysis
- Reporting: dashboard design, slicers, interaction control, documentation

## Disclosure
The synthetic dataset was generated with the assistance of AI tools, which also helped with troubleshooting during development. The author built the Power BI model, measures and report pages, and reconciled the report outputs to the reference figures above.

---

**Author:** Ridoy Roy | **GitHub:** [github.com/ridoy-roy](https://github.com/ridoy-roy) | **LinkedIn:** [linkedin.com/in/royridoy](https://www.linkedin.com/in/royridoy/)
