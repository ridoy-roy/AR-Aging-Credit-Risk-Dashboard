# Final financial and technical QA

## Independent source reconciliation (CAD, 3 Dec 2026)
| Metric | Reference |
|---|---:|
| Gross invoices | 60,889,040.88 |
| Cash received | 55,131,401.46 |
| Credit notes (signed) | -1,171,400.92 |
| Net AR | 4,586,238.50 |
| Overdue | 1,663,457.10 |
| Overdue % | 36.27% |
| DSO | 50.18 days |
| Excess above 45-day target | 5.18 days |
| Open invoices | 1,059 |
| Past-due invoices | 420 |
| Over-limit customers | 18 |
| Write-off review | 272,952.57 |
| Escalations | 8 accounts; 866,624.44 overdue; 52.10% share |

### Page 5: Exact common open-invoice population
| Measure | Expected |
|---|---:|
| Open invoice gross | 4,945,695.66 |
| Open invoice cash | 313,735.19 |
| Open invoice credits (signed) | -45,721.97 |
| Open invoice net | 4,586,238.50 |

### Page 6: Month-to-date control
| Movement | CAD |
|---|---:|
| Opening AR (30 Nov 2026) | 4,702,568.46 |
| Invoiced 1–3 Dec | 134,071.58 |
| Credit notes 1–3 Dec | -19,203.07 |
| Cash received 1–3 Dec | -231,198.47 |
| Closing AR | 4,586,238.50 |
| Difference | 0.00 |

## Passed outside Desktop
- Original six CSVs byte-for-byte unchanged; five embedded snapshots match original CSV bytes.
- Exact Decimal reconciliation at eight dates, 24 risk/date combinations, all industries, sales reps, and all 150 customer selections at the default date.
- Primary keys, foreign keys, transaction chronology, no negative balances at tested dates.
- All report JSON parsed and model field references resolved; all six pages fit the 1600x900 canvas; no visual overlaps.
- Source measures, open-invoice population, monthly movement equations and priority scope reviewed.
- ZIP integrity checked.

## Desktop acceptance (must be performed before declaring production-ready)
- Open and refresh; no errors on source or calculated tables.
- Confirm default date and all figures above; verify new six-page report.
- Change date to 2025-12-31 and 2026-11-30, compare with validation-final.json.
- Filter a risk rating, industry and sales rep; compare totals and confirm date sync.
- Page 3: priority grand-total cell blank; sort tier ascending and overdue descending.
- Page 5: exact open count 1,059, totals reconcile; select one customer and drill through from page 1/3/4. Check Back navigation.
- Page 6: waterfall shows opening, invoices, signed credits, signed cash and closing total; difference zero and status PASS.
- Review heatmap column order, chart/table legibility, horizontal scroll, date slicer and card formatting.
- Export fresh screenshots and PDF only after the above passes. Existing images show the previous edition.

## Limitations
Static checks are not the Power BI DAX or Power Query engine. The date range ends at the synthetic cutoff; credit limits/risk ratings are current master-data snapshots, not historical versions. DSO uses trailing 90-day gross billings and should be interpreted with caution near dataset start. Payment timeliness uses last payment date of invoices settled with cash as of the reporting date. Date slicer uses latest selected date. No opening balances are assumed before the available data starts. Disconnected aging bands are chart categories, not global transaction filters.
