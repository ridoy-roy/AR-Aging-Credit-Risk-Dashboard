# AR Aging & Credit Risk Dashboard

**Power BI portfolio project | Accounts receivable • Credit risk • Collections • Financial controls**

An interactive six-page report that helps finance teams monitor outstanding receivables, identify concentrated credit exposure, prioritize collections and reconcile balances back to transaction activity.

**Reporting snapshot:** 3 December 2026 · CAD · Synthetic data

![Executive dashboard showing receivables, aging distribution and customers above credit limit](screenshots/benchmark-verified/01-ar-overview.png)

*Dashboard preview: author-supplied Benchmark Edition screenshot. The final source includes minor subsequent label refinements.*

[Explore all six pages](#dashboard-gallery) · [Financial validation](#financial-validation) · [Open the project](#run-locally)

## Key findings

| Metric | Result |
|:--|--:|
| Net accounts receivable | **$4,586,238.50** |
| Overdue receivables | **$1,663,457.10 (36.27%)** |
| Severe aging (90+ days) | $544,334.47 |
| Days sales outstanding | 50.18 days |
| Customers above credit limit | 18 |
| Open invoices | 1,059 |
| Escalation accounts | 8 |
| Financial reconciliation difference | **$0.00** |

### Business implications

- **Prioritize collections:** Eight escalation accounts represent 52.10% of overdue balances.
- **Monitor concentration:** The five largest overdue customers account for 40.34% of overdue exposure ($671,002.99).
- **Investigate long-outstanding balances:** Severe aging represents 32.72% of overdue AR; $272,952.57 is flagged for write-off review, not an actual write-off.
- **Track collection efficiency:** DSO exceeds the illustrative 45-day target by 5.18 days.
- **Maintain financial control:** The month-to-date AR roll-forward reconciles to the cent.

These are analytical findings from synthetic data, not claimed real-world savings.

## Dashboard gallery

### 01 — AR overview and credit exposure

The executive view above shows portfolio KPIs, aging buckets and customers exceeding approved credit limits.

### 02 — Receivables and payment trends

Historical AR and severe aging, DSO against target, late-payment patterns and credit note reasons.

![Receivables and payment trends](screenshots/benchmark-verified/02-payment-trends.png)

### 03 — Collections action queue

Prioritized customer worklist with escalation tiers, overdue value, oldest days past due and credit utilization.

![Collections action queue](screenshots/benchmark-verified/03-collections-queue.png)

### 04 — Risk concentration by industry

Conditional-formatting heatmap and customer-level exposure rankings.

![Risk concentration heatmap](screenshots/benchmark-verified/04-risk-heatmap.png)

### 05 — Customer and invoice detail

Customer drill-through, exact open invoice count, dynamic aging and invoice-level financial breakdown.

![Customer and invoice detail](screenshots/benchmark-verified/05-invoice-detail.png)

### 06 — Financial reconciliation

Month-to-date opening AR, invoices, signed credits, cash collected and closing AR with an explicit reconciliation control.

![Financial reconciliation waterfall and control status](screenshots/benchmark-verified/06-financial-control.png)

## Financial validation

| Month-to-date movement (1–3 Dec 2026) | CAD |
|:--|--:|
| Opening AR | 4,702,568.46 |
| Add invoices | 134,071.58 |
| Add signed credit notes | -19,203.07 |
| Less cash received | -231,198.47 |
| **Closing AR** | **4,586,238.50** |
| **Control difference** | **0.00** |

Independent transaction-level checks cover eight reporting dates, risk segments and all 150 customers at the default date. The author confirmed Desktop functionality and tested customer drill-through and return navigation. The images document the pre-polish Benchmark Edition; a fresh post-polish screenshot set and independent native verification of date synchronization are not claimed.

See [financial QA](enhancements/QA-FINAL.md) and [release acceptance checks](enhancements/RELEASE-QA.md).

## Technical approach

| Technology / skill | Application |
|:--|:--|
| Power BI Desktop / PBIP | Six interactive report pages, slicers and drill-through |
| DAX | Point-in-time AR, aging, DSO, concentration, collections and reconciliation measures |
| Power Query / M | CSV ingestion and monetary data types |
| Semantic modeling / TMDL | Customer and calendar dimensions; invoice, payment and credit-note facts |
| Python | Independent transaction-level validation |
| Financial analysis | Aging, credit utilization, escalation prioritization and AR controls |

The reporting date defaults to 3 December 2026 when cleared. Transactions are evaluated through the selected cutoff; credit limits and risk ratings use static synthetic master data. Thresholds and DSO targets are illustrative. The cash recovery proxy is not a standard collection effectiveness index.

## Run locally

1. [Download the project ZIP](https://github.com/ridoy-roy/AR-Aging-Credit-Risk-Dashboard/archive/refs/heads/main.zip) and extract the entire archive.
2. Follow [START_HERE.md](START_HERE.md) to configure the CSV data folder for the GitHub source.
3. Open the PBIP project in Windows Power BI Desktop and refresh.
4. Explore the date and customer filters, collections worklist and invoice drill-through.

For independent financial checks, run `python enhancements/validate_final.py`.

## Documentation

- [Setup guide](START_HERE.md)
- [DAX and methodology](enhancements/DAX-FINAL.md)
- [Financial QA](enhancements/QA-FINAL.md)
- [Release QA](enhancements/RELEASE-QA.md)
- [Benchmark research](enhancements/BENCHMARK-RESEARCH.md)
- [Change log](enhancements/CHANGELOG-FINAL.md)

---

## About the author

**Ridoy Roy** · Accounting, Finance & Data Analytics

[LinkedIn](https://www.linkedin.com/in/royridoy/) · [GitHub](https://github.com/ridoy-roy) · [Upwork](https://www.upwork.com/freelancers/~019bbdcbb7845cbf1f?viewMode=1)

AI tools assisted with synthetic data generation, development, troubleshooting and validation documentation.

All customer names, invoices and financial amounts are synthetic. This project is for demonstration and learning; it does not recommend production credit decisions.
