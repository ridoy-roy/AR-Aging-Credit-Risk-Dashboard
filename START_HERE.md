# Final portfolio edition — open and verify

## Local ZIP (recommended)
1. Extract the entire archive into a new folder; do not open the PBIP inside the ZIP.
2. Open `AR Aging and Credit Risk.pbip` in current Windows Power BI Desktop.
3. Click **Refresh now**, then wait for all source and calculated tables to load. The five original CSV tables are embedded as compressed snapshots. No file path or PowerShell setup is needed for the first refresh.
4. Use the As-of date dropdown on any page. Clearing the selection defaults to December 3, 2026; if multiple dates are selected, the latest selected date is used. Confirm it syncs across all pages.
5. Review the acceptance checks in `enhancements/QA-FINAL.md`, then save. Optionally File > Save as > PBIX.

## GitHub source (alternative)
The GitHub version contains the same report definitions and business logic, but the five import partitions read the existing CSV files instead of embedding their contents. Close Desktop and configure local paths using `Set-DataFolder.ps1` or Power Query. Run the script from the extracted folder with `.\Set-DataFolder.ps1` if permitted on your computer. Open the PBIP and refresh.

The original standalone PBIX is historical. Existing screenshots are from the previous populated portfolio edition; fresh screenshots (including page 6) and the final PDF must be exported from Desktop after acceptance.

## Important
The final project's data, calculations, field references and page geometry were independently/static checked, not evaluated by the native Power BI engine. The new visual and interaction behavior requires the Desktop acceptance test. No production credit decisions are implied: data and thresholds are synthetic.
