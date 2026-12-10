# Enhanced AR Aging & Credit Risk Dashboard

## Open the project
1. Extract the entire ZIP to a new folder; keep the PBIP, Report, SemanticModel and CSV files together.
2. Open **AR Aging and Credit Risk.pbip** in a current Windows Power BI Desktop (PBIP/PBIR support required).
3. The supplied original data cache is included in the ZIP for convenience. Before opening or refreshing, with Desktop closed, run `Set-DataFolder.ps1` in PowerShell from the project folder, using `.\Set-DataFolder.ps1`. This sets the five CSV sources to the extracted folder. Alternatively use the data source settings/Power Query source step to point each query to its CSV.
4. Reopen the PBIP, refresh, confirm the figures below, and save. To create a PBIX, use File > Save as and select PBIX.

The GitHub project excludes local cache and settings; when using the GitHub version, configure data paths before first opening/refreshing. The placeholder source path is C:\AR-Portfolio\Data. All source data is synthetic and the as-of date is 3 December 2026.

## Upgrades
- Consistent 1600 × 900 canvases with aligned KPI cards, filters and visuals.
- Reconciliation: DSO variance, credit utilization formatting and improved labels.
- Trends & Behavior: illustrative 45-day DSO target line and consistent segment filters.
- Collections: priority-first sorting, escalation count and overdue share, risk highlighting.
- Risk heatmap: overdue amount by industry and risk rating, with customer exposure table.
- Customer detail: customer-name drill-through and direct slicer, invoice-level open exposure, payments, credits and balance.
- Existing DAX preserved; three compatibility aliases and twelve additional measures added.

The 45-day DSO target, 80% utilization warning and heatmap thresholds ($75k/$150k) are illustrative, not a company policy. Write-off candidates are review flags, not actual write-offs.

## Independent source data checks (unfiltered)
| Measure | Expected |
| --- | ---: |
| Customers | 150 |
| Invoices | 12,382 |
| Payments | 12,592 |
| Credit notes | 641 |
| Net AR | 4,586,238.50 |
| Overdue | 1,663,457.10 |
| Overdue % | 36.27% |
| Write-off candidates | 272,952.57 |
| Over-limit customers | 18 |
| DSO | 50.18 days |
| DSO above illustrative target | 5.18 days |
| Escalation accounts | 8 |
| Escalation overdue share | 52.10% |

## Desktop acceptance checks
The JSON structure, field/measure references, layout and source data were checked statically; Desktop rendering and DAX evaluation were not available in the editing environment.
- Open all five pages; check layout, cards, color formatting, and filters.
- Right-click a customer name in the reconciliation, trends, collections, or risk table and check Customer detail drill-through; verify invoice rows and Back navigation. Direct customer selection is also available.
- Compare unfiltered KPIs with the independent figures above.
- Export fresh screenshots or a PDF from Desktop after confirming the report. The supplied original screenshots are historical, not evidence of the enhanced layout.
