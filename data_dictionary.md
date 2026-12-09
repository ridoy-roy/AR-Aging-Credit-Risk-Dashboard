# Data Dictionary (all data is synthetic)

## dim_customer.csv
| Column | Description |
|---|---|
| Customer ID | Unique customer key (C001-C150) |
| Customer Name | Fictional company name |
| Industry | Customer's industry |
| City, Province | Customer location (Canada) |
| Sales Rep | Assigned account manager (fictional) |
| Risk Rating | Low, Medium or High internal credit risk |
| Payment Terms (Days) | Net 15, 30, 45 or 60 |
| Credit Limit | Approved credit limit in CAD (current) |
| Onboarding Date | Date the customer account was opened |

## fact_invoice.csv
| Column | Description |
|---|---|
| Invoice Number | Unique key (INV-######) |
| Customer ID | Links to dim_customer |
| Invoice Date, Due Date | Invoice date and invoice date + payment terms |
| Service Type | Customs Brokerage Fee, Freight Charges, Duties & Taxes Disbursement, Warehouse & Handling, Documentation & Compliance |
| Shipment Mode | Air, Ocean, Truck or Rail |
| Invoice Amount | Invoice total in CAD |

## fact_payment.csv
| Column | Description |
|---|---|
| Payment ID | Unique key (PAY-######) |
| Invoice Number | Invoice the payment is applied to |
| Payment Date | Date received |
| Payment Method | EFT, Wire, Cheque, Credit Card, Pre-Authorized Debit |
| Payment Amount | Amount applied (can be a part payment) |
| Payment Reference | Remittance reference; shared when a customer pays several invoices on the same day |

## fact_credit_note.csv
| Column | Description |
|---|---|
| Credit Note Number | Unique key (CN-#####) |
| Invoice Number | Invoice being credited (at most one credit note per invoice) |
| Credit Note Date | Issue date |
| Reason | Billing Error, Rate Correction, Pricing Adjustment, Duplicate Charge, Service Claim, Duty Refund |
| Credit Note Amount | Negative amount in CAD |

## dim_calendar.csv
Date, Year, Quarter, Month Number, Month Name, Year-Month, Week of Year, Day of Week, Is Weekend, Is Month End (1 Jan 2024 - 31 Dec 2026).

## ar_combined.csv (flat file for quick use)
One row per invoice or credit note. Customer columns come first, then the document columns.
| Column | Description |
|---|---|
| Customer ID ... Credit Limit | Customer attributes repeated on each row |
| Invoice Number | INV- for invoices, CN- for credit notes |
| Invoice Date, Due Date | For credit notes: credit note date, and the due date of the invoice credited |
| Service Type, Shipment Mode | Copied from the related invoice for credit notes |
| Invoice Amount | Positive for invoices, negative for credit notes |
| Amount Paid | Total payments received (0 on credit note rows) |
| Open Balance | Invoice amount - credit notes - payments, already net of credits. Credit note rows show 0 so nothing is counted twice. Sum = Net AR |
| Last Payment Date | Blank if nothing has been paid |
