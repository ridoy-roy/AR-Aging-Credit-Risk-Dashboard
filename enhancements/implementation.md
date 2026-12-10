# Power BI enhancement implementation guide

**Status:** proposed Desktop edits; the existing PBIX and screenshots remain unchanged. Save a copy of the PBIX before applying these changes. All figures are synthetic. Target and color thresholds are illustrative, not company policy.

## 1. Theme and layout
Import finance-theme.json using View > Themes > Browse for themes. Use a light neutral canvas, white visual backgrounds, navy headings, one teal accent and consistent 12–16 px spacing. Keep current report dimensions or use 16:9 where practical.

- Reconciliation: six KPI cards across the top; aging bar chart and over-limit matrix below. Use a consistent currency format (CAD); show credit notes as an absolute amount only if labeled clearly. Add risk and industry slicers in a single strip. For credit utilization, use green below 80%, amber 80–100%, red above 100%.
- Trends: use aligned AR and DSO trend charts, an illustrative 45-day target, risk-group bar chart and customer payment behavior matrix. Use full credit-note reason names and label credit note magnitude explicitly.
- Collections: sort by priority ascending, then overdue amount descending (multi-column sorting where supported). Add priority slicer and cards for overdue, escalation accounts, and write-off candidates. Use red for Escalate, amber for Call this week, gray/teal for Reminder. Color always accompanies a text label.
- Customer detail: new drill-through page using dim_customer[Customer ID]; add customer name, risk rating, approved limit, exposure, overdue, open invoices and an invoice-level table. Add a back button and test drill-through from customer rows.
- Add a matrix heatmap: Risk Rating rows, Industry columns, overdue amount values; format by amount and include a tooltip with net AR and overdue percentage.

## 2. Measures and formatting
Create these new measures only after confirming existing measure names in the PBIX; adjust bracketed references to match. Do not replace validated base calculations.

```dax
DSO Target (Illustrative) = 45

DSO Variance Days = [DSO] - [DSO Target (Illustrative)]

DSO Target Color = IF([DSO Variance Days] > 0, "#B91C1C", "#168364")

Credit Utilization Color =
VAR u = [Credit Utilization]
RETURN
    SWITCH(TRUE(), ISBLANK(u), "#94A3B8", u > 1, "#B91C1C",
        u >= 0.8, "#D97706", "#168364")

Overdue Share = DIVIDE([Overdue Amount], [Net AR])
```

Credit Utilization assumes a ratio (1 = 100%). For the DSO trend, add the target measure as a second line or use a constant line at 45 days. Format DSO and its variance to one decimal, overdue share as a percentage. Use field-value conditional formatting with the color measures.

## 3. Acceptance checks
- Run `python enhancements/validate_ar.py` from the repository root.
- With all slicers cleared and as-of 3 Dec 2026: $4,586,238.50 net AR; $1,663,457.10 overdue; $272,952.57 write-off candidates; 18 over-limit customers; eight escalation accounts.
- Confirm the DSO target is labeled illustrative and current DSO remains 50.18 in the original report.
- Test combinations of risk, industry and sales representative filters, including clearing selections.
- Confirm drill-through customer ID filters invoice, payments and credit-note visuals without double counting.
- Ensure sort order, conditional formatting, visual labels and contrast are clear at 100% zoom.
- Export the completed report to PDF and replace the three screenshots only after reviewing each page. Keep the current screenshots until the PBIX has actually been edited.
