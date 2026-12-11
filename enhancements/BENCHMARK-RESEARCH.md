# Benchmark research and design decisions

Research date: December 11, 2026. Reach figures are observed search-index snapshots, not global rankings.

| Reference | Evidence | Adaptation |
|---|---|---|
| [SQLBI AR aging](https://www.sqlbi.com/articles/account-receivable-aging-in-power-bi/) | Subject-matter technical reference | Point-in-time severe-aging trend; keep transaction grain, not copied implementation |
| [SQLBI video](https://www.youtube.com/watch?v=E5eQKOSdQ48) | 17,989 indexed views, 373 likes | Historical aging |
| [Visual Data AR tutorial](https://www.youtube.com/watch?v=Az-QtZM3UTU) | 21,143 indexed views, 392 likes | Executive metric hierarchy |
| [FP20 May 2025 competition winner](https://zoomcharts.com/en/microsoft-power-bi-custom-visuals/challenges/fp20-analytics-may-2025) | Winner Agbata Dickson Ukolojo | Executive-to-driver financial story; native visuals only |
| [Financial & Receivables Analytics](https://github.com/stangecarol/financial-receivables-analytics) | Relevant public portfolio | Severe aging and concentration |
| [Billing Analytics](https://github.com/FahimehFth/billing-analytics-dashboard-powerbi) | Relevant public portfolio | Customer concentration |
| [Microsoft report design](https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-tips-and-tricks-for-creating-reports) | Official guidance | Clear hierarchy and less clutter |
| [Microsoft accessibility](https://learn.microsoft.com/en-us/power-bi/create-reports/desktop-accessibility-creating-reports) | Official guidance | Meaningful labels; final accessibility testing pending |

## New measures and reference outcomes at 3 December 2026
- Severe aging (strictly more than 90 days overdue): CAD 544,334.47.
- Severe share of overdue AR: 32.7231%.
- Top five customers' overdue amount: CAD 671,002.99; concentration 40.3379%. Top five selected within current filter context, deterministic customer-ID tiebreak.
- MTD cash recovery proxy: 4.7992%, cash received divided by opening AR plus current-period invoices plus signed credits. This is NOT standard collection effectiveness index, nor a full-month target.
- Historical severe aging: evaluate each plotted month at the earlier of its last date and selected report date. Future periods blank. Partial final month included.
- MTD AR change: closing less opening = -116,329.96 (model measure, not currently surfaced).

## Decisions
Preserve all six pages, financial control, existing DAX, original CSV data, and source grain. Substitute severe-aging and concentration KPIs for two credit-note cards and DSO variance on overview; credit-note reasons and DSO target remain on trends. No fabricated promises to pay, dispute reasons or collector contact history. No custom visuals or paid licenses. No new screenshots or data published. The benchmark version requires refresh because the model changed; stale cache omitted.

## Acceptance
Independent Decimal test extended for severe aging, top-five exposure, cash recovery across existing dates and filters. JSON parsing and geometry checks performed. Native DAX execution, rendering, slicer interaction, actual chart series display and PDF export are not verified. Capture all six new screenshots in Desktop before public release.
