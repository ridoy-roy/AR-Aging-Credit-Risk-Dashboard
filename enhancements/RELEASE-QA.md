# Release QA
## Verified in supplied Benchmark Edition screenshots
Six pages; total AR 4.59M; overdue 1.66M; severe 544.33K; top-five share 40.3%; open invoice count 1,059; open population gross 4,945,695.66 less cash 313,735.19 plus signed credits -45,721.97 = net 4,586,238.50; financial waterfall and PASS status; zero difference; cash recovery proxy 4.8%; 3 December 2026 effective date; no priority grand total; no clipped key table columns.

## Release changes
Shorter actual semantic measure names (rather than projection aliases alone), trend legends, explicit default date in overview footer and slicers, Back arrow label. Native button action retained. Existing readable table sizing retained; no speculative column-width properties introduced. Model expressions unchanged except references to renamed measures.

## Reproducible acceptance
Run python enhancements/validate_final.py. It calculates independent reference totals at eight dates, 24 risk/date combinations, all industries, sales reps and 150 customers at default date. Compare Desktop values to enhancements/validation-final.json. Test selecting 30 Nov 2026, confirm date synchronizes across all pages and control difference is 0.00. Then select a customer from the collections table, right-click > Drill through > 05 Invoice detail and compare that customer with the underlying transactions. Use Ctrl+click Back in Desktop edit mode. Clear selections and capture all six release pages. Native post-polish rendering and interaction testing remain pending. Do not use pre-polish images as proof of post-polish rendering.
