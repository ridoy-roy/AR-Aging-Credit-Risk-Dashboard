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

## Previous portfolio screenshots

These are **historical previews of the prior populated five-page edition**, not screenshots of the revised six-page source. Updated screenshots and PDF require native Power BI refresh and acceptance.

![page1-reconciliation](screenshots/page1-reconciliation.png)

![page2-trends-behavior](screenshots/page2-trends-behavior.png)

![page3-collections](screenshots/page3-collections.png)

![page4-risk-heatmap](screenshots/page4-risk-heatmap.png)

![page5-customer-detail](screenshots/page5-customer-detail.png)

## Validation and documentation
- [QA and expected balances](enhancements/QA-FINAL.md)
- [DAX and methodology](enhancements/DAX-FINAL.md)
- [Change log](enhancements/CHANGELOG-FINAL.md)
- Run `python enhancements/validate_final.py` for independent transaction-level checks.

The reference arithmetic passed at eight dates, all risk categories, industries, sales representatives and all 150 customers at the default date. Report definitions and model references were statically checked. Native Power BI refresh, slicer synchronization, drill-through and rendering remain acceptance steps, not verified results.

All thresholds are illustrative and no production credit decisions are implied.
