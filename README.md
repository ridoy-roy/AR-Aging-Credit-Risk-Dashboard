# AR Aging & Credit Risk Dashboard — Final portfolio edition

A six-page Power BI portfolio project for accounts receivable, credit risk, collections and financial reconciliation. All data is synthetic; amounts are CAD.

## Open the project
See [START_HERE.md](START_HERE.md). The downloadable edition embeds the original five CSV sources for straightforward refresh. The GitHub source uses the existing CSVs through configurable local paths. Open the PBIP in Power BI Desktop after extracting the whole project.

## Financial reference — 3 December 2026

| KPI | Reference |
|---|---:|
| Net AR | $4,586,238.50 |
| Overdue | $1,663,457.10 (36.27%) |
| DSO | 50.18 days |
| Open invoices | 1,059 |
| Customers above limit | 18 |
| Escalation accounts | 8 (52.10% of overdue AR) |
| Write-off review candidates | $272,952.57 |
| Month-to-date reconciliation difference | $0.00 |

## Report pages

1. AR overview and credit exposure — KPI cards, aging buckets and over-limit customers.
2. Receivables and payment trends — historical AR, DSO against an illustrative 45-day target, payment behavior and credit notes.
3. Collections action queue — prioritized customer worklist and escalation metrics.
4. Risk concentration by industry — heatmap and customer-level exposures.
5. Customer and invoice detail — drill-through and common open-invoice population for gross, payments, credits and net.
6. Financial reconciliation — opening AR, invoices, credits, cash, closing AR and control difference, with waterfall.

The As-of date selector is designed to synchronize across pages; clearing it defaults to the latest supported reporting date (3 December 2026). Invoice, payment and credit activity is evaluated at the cutoff; customer credit limits and risk classifications are the current synthetic master data, not historical snapshots.

## Final screenshots

Capture six new screenshots after refreshing in Desktop. Previous-edition screenshots are deliberately excluded from this archive to prevent confusion.

## Validation and documentation
- [QA and expected balances](enhancements/QA-FINAL.md)
- [DAX and methodology](enhancements/DAX-FINAL.md)
- [Change log](enhancements/CHANGELOG-FINAL.md)
- Run `python enhancements/validate_final.py` for independent transaction-level checks.

The reference arithmetic passed at eight dates, all risk categories, industries, sales representatives and all 150 customers at the default date. Report definitions and model references were statically checked. Native Power BI refresh, slicer synchronization, drill-through and rendering remain acceptance steps, not verified results.

All thresholds are illustrative and no production credit decisions are implied.

## Benchmark Edition — business case study

**Problem:** Finance staff need to identify collectible exposure, isolate severe delinquency and prioritize the highest-impact accounts.

**Approach:** Point-in-time transaction model, dynamic reporting date, customer risk segmentation, historical trends and a financial control waterfall. The six report pages move from executive exposure to collections, concentration, invoice evidence and reconciliation.

**Findings at 3 December 2026:** CAD 544,334.47 is more than 90 days overdue (32.72% of overdue exposure). Five customers represent CAD 671,002.99 (40.34% of overdue balances). The eight escalation accounts represent 52.10% of the overdue balance. Prioritize those accounts for review; investigate severe-aging exposure and monitor collection outcomes. These are synthetic observations, not demonstrated real-world savings.

**Cash recovery:** Month-to-date cash collected is CAD 231,198.47, or 4.80% of opening balance plus current invoices and signed credits. This is a period recovery proxy, not industry-standard CEI. The period covers just 1–3 December.

See [benchmark research and limitations](enhancements/BENCHMARK-RESEARCH.md).

## Release acceptance status

All six Benchmark Edition pages were observed in the supplied Power BI Desktop screenshots. Default-date KPI values, open-invoice detail and the zero reconciliation difference match the independent reference calculations. The release shortens measure names, clarifies the default date and labels the back control. These presentation-only changes require a fresh Desktop render; the supplied screenshots represent the pre-polish Benchmark Edition. Date changes, slicer synchronization and drill-through are not yet witnessed in Desktop. No real business outcomes are claimed.

See [release QA](enhancements/RELEASE-QA.md).

## Verified Benchmark Edition screenshots (pre-polish)

These are the six original Desktop screenshots supplied and approved by the author. The release source has minor label refinements not shown here.

### 01 ar overview

![Verified Benchmark Edition 01-ar-overview.png](screenshots/benchmark-verified/01-ar-overview.png)

### 02 payment trends

![Verified Benchmark Edition 02-payment-trends.png](screenshots/benchmark-verified/02-payment-trends.png)

### 03 collections queue

![Verified Benchmark Edition 03-collections-queue.png](screenshots/benchmark-verified/03-collections-queue.png)

### 04 risk heatmap

![Verified Benchmark Edition 04-risk-heatmap.png](screenshots/benchmark-verified/04-risk-heatmap.png)

### 05 invoice detail

![Verified Benchmark Edition 05-invoice-detail.png](screenshots/benchmark-verified/05-invoice-detail.png)

### 06 financial control

![Verified Benchmark Edition 06-financial-control.png](screenshots/benchmark-verified/06-financial-control.png)

