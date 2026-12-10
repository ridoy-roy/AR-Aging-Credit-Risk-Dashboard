# Semantic model

The original report uses a star-like invoice-centered model. Payments and credit notes are child facts of invoices, rather than independently joined to customers. Single-direction filters avoid ambiguous paths.

```mermaid
flowchart TD
    C["dim_customer · 150"] -->|Customer ID: 1 to many| I["fact_invoice · 12,382"]
    D["dim_calendar · 1,096"] -->|Invoice Date: 1 to many| I
    I -->|Invoice Number: 1 to many| P["fact_payment · 12,592"]
    I -->|Invoice Number: 1 to many| N["fact_credit_note · 641"]
```

The calendar relationship represents invoice date. Historical balances must explicitly use payment and credit-note posting dates as well as invoice date. Do not add active customer-to-payment or customer-to-credit-note relationships without redesigning the filter paths. The flat CSV is for exploration only.
