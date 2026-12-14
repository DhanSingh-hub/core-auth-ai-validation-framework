# Business Requirements - full-atl105

Selection: **platform=BUYPASS, spec=ATL105**. A Business Requirement (BR) is one Platform x Spec x Network x Card Program inside the selection; every spec-evaluated original transaction category x entry mode under it is a Scenario. Follow-on categories are flow legs.

- Dimension mapping status: **candidate** (not SME-approved; built with --allow-unapproved)
- Mapping built from the current knowledge base: **True**
- Validation: **passed**
- Built: 2026-12-10T13:07:03.226411+00:00

| BR | Name | Spec | Scenarios | valid | valid (conditional) | requires SME | multi-leg | with gaps | excluded | supporting rules |
|---|---|---|---|---|---|---|---|---|---|---|
| BR36 | BUYPASS ATL105 A Toda Hora Banco Popular Debit | ATL105 2026-5 | 12 | 0 | 0 | 12 | 0 | 0 | 136 | 75 |

## BR36. BUYPASS ATL105 A Toda Hora Banco Popular Debit

`BR-CD625EFC` - status **built**

Programs: Debit 12. Transaction categories: 4. Entry modes: 3. Scenarios with a pre-authorized variant: 3.

### Scenarios

| ID | Scenario | Status | SME | Kind | Txn type | Entry mode | Card type | Message | Rules | Gaps |
|---|---|---|---|---|---|---|---|---|---|---|
| BR36_TS1 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 59 | 0 |
| BR36_TS2 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 52 | 0 |
| BR36_TS3 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 52 | 0 |
| BR36_TS4 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 66 | 0 |
| BR36_TS5 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 59 | 0 |
| BR36_TS6 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 59 | 0 |
| BR36_TS7 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 60 | 0 |
| BR36_TS8 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 53 | 0 |
| BR36_TS9 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 53 | 0 |
| BR36_TS10 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Balance Inquiry – Magnetic Stripe | unconfirmed | yes | single-leg | E | 02, 90 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 56 | 0 |
| BR36_TS11 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Balance Inquiry – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | E | 91 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 49 | 0 |
| BR36_TS12 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Balance Inquiry – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | E | 82 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 49 | 0 |
| BR36_TS13 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 59 | 0 |
| BR36_TS14 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 52 | 0 |
| BR36_TS15 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 52 | 0 |
| BR36_TS16 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 66 | 0 |
| BR36_TS17 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 59 | 0 |
| BR36_TS18 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 59 | 0 |
| BR36_TS19 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 59 | 0 |
| BR36_TS20 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 52 | 0 |
| BR36_TS21 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 52 | 0 |
| BR36_TS22 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 60 | 0 |
| BR36_TS23 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 53 | 0 |
| BR36_TS24 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 53 | 0 |
| BR36_TS25 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Balance Inquiry – Magnetic Stripe | unconfirmed | yes | single-leg | E | 02, 90 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 56 | 0 |
| BR36_TS26 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Balance Inquiry – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | E | 91 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 49 | 0 |
| BR36_TS27 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Balance Inquiry – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | E | 82 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 49 | 0 |
| BR36_TS28 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 59 | 0 |
| BR36_TS29 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 52 | 0 |
| BR36_TS30 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 52 | 0 |
| BR36_TS31 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 66 | 0 |
| BR36_TS32 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 59 | 0 |
| BR36_TS33 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 59 | 0 |
| BR36_TS34 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 60 | 0 |
| BR36_TS35 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 53 | 0 |
| BR36_TS36 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 53 | 0 |
| BR36_TS37 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Balance Inquiry – Magnetic Stripe | unconfirmed | yes | single-leg | E | 02, 90 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 56 | 0 |
| BR36_TS38 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Balance Inquiry – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | E | 91 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 49 | 0 |
| BR36_TS39 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Balance Inquiry – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | E | 82 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 49 | 0 |
| BR36_TS40 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 59 | 0 |
| BR36_TS41 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 52 | 0 |
| BR36_TS42 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 52 | 0 |
| BR36_TS43 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 66 | 0 |
| BR36_TS44 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 59 | 0 |
| BR36_TS45 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 59 | 0 |
| BR36_TS46 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 60 | 0 |
| BR36_TS47 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 53 | 0 |
| BR36_TS48 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 53 | 0 |
| BR36_TS49 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Balance Inquiry – Magnetic Stripe | unconfirmed | yes | single-leg | E | 02, 90 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 56 | 0 |
| BR36_TS50 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Balance Inquiry – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | E | 91 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 49 | 0 |
| BR36_TS51 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Balance Inquiry – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | E | 82 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 49 | 0 |
| BR36_TS52 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 59 | 0 |
| BR36_TS53 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 52 | 0 |
| BR36_TS54 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 52 | 0 |
| BR36_TS55 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 66 | 0 |
| BR36_TS56 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 59 | 0 |
| BR36_TS57 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 59 | 0 |
| BR36_TS58 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 60 | 0 |
| BR36_TS59 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 53 | 0 |
| BR36_TS60 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 53 | 0 |
| BR36_TS61 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 59 | 0 |
| BR36_TS62 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 52 | 0 |
| BR36_TS63 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 52 | 0 |
| BR36_TS64 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 59 | 0 |
| BR36_TS65 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 52 | 0 |
| BR36_TS66 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 52 | 0 |
| BR36_TS67 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 66 | 0 |
| BR36_TS68 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 59 | 0 |
| BR36_TS69 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 59 | 0 |
| BR36_TS70 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 60 | 0 |
| BR36_TS71 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 53 | 0 |
| BR36_TS72 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 53 | 0 |
| BR36_TS73 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Balance Inquiry – Magnetic Stripe | unconfirmed | yes | single-leg | E | 02, 90 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 56 | 0 |
| BR36_TS74 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Balance Inquiry – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | E | 91 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 49 | 0 |
| BR36_TS75 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Balance Inquiry – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | E | 82 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 49 | 0 |
| BR36_TS76 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 59 | 0 |
| BR36_TS77 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 52 | 0 |
| BR36_TS78 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 52 | 0 |
| BR36_TS79 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 66 | 0 |
| BR36_TS80 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 59 | 0 |
| BR36_TS81 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 59 | 0 |
| BR36_TS82 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 60 | 0 |
| BR36_TS83 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 53 | 0 |
| BR36_TS84 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 53 | 0 |
| BR36_TS85 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Balance Inquiry – Magnetic Stripe | unconfirmed | yes | single-leg | E | 02, 90 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 56 | 0 |
| BR36_TS86 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Balance Inquiry – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | E | 91 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 49 | 0 |
| BR36_TS87 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Balance Inquiry – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | E | 82 | 011, 012, 013 (own_code_variants) | Financial Transaction Request | 49 | 0 |

### Multi-leg flows (follow-on scenarios and pre-authorized variants)

Each leg sends its own category's Transaction Type code for the merchant's terminal (attended POS / customer-activated). Flows the spec does not back are listed separately as BLOCKED.

**BR36_TS1 BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR36_TS2 BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR36_TS3 BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR36_TS13 BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR36_TS14 BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR36_TS15 BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR36_TS19 BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR36_TS20 BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR36_TS21 BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR36_TS28 BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR36_TS29 BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR36_TS30 BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR36_TS40 BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR36_TS41 BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR36_TS42 BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR36_TS52 BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR36_TS53 BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR36_TS54 BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR36_TS61 BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR36_TS62 BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR36_TS63 BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR36_TS64 BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR36_TS65 BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR36_TS66 BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR36_TS76 BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR36_TS77 BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR36_TS78 BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

### Follow-on combinations (flow legs, not scenarios)

Reversal, time-out reversal, cancellation, void of a return and mail/phone reversal are steps of the original transaction's flow test cases (follow_on_leg_combinations.csv).

| Leg | Combination | Status | Usable flows | Blocked |
|---|---|---|---|---|
| BR36_LEG1 | Void of a Merchandise Return – Magnetic Stripe | unconfirmed | 1 | 0 |
| BR36_LEG2 | Void of a Merchandise Return – Contactless Magnetic Stripe | unconfirmed | 1 | 0 |
| BR36_LEG3 | Void of a Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | 1 | 0 |
| BR36_LEG4 | Purchase Reversal – Magnetic Stripe | unconfirmed | 1 | 0 |
| BR36_LEG5 | Purchase Reversal – Contactless Magnetic Stripe | unconfirmed | 1 | 0 |
| BR36_LEG6 | Purchase Reversal – Contactless Mobile Commerce Device | unconfirmed | 1 | 0 |
| BR36_LEG7 | Time-out Reversal – Magnetic Stripe | unconfirmed | 1 | 0 |
| BR36_LEG8 | Time-out Reversal – Contactless Magnetic Stripe | unconfirmed | 1 | 0 |
| BR36_LEG9 | Time-out Reversal – Contactless Mobile Commerce Device | unconfirmed | 1 | 0 |
| BR36_LEG10 | Cancellation – Magnetic Stripe | unconfirmed | 1 | 0 |
| BR36_LEG11 | Cancellation – Contactless Magnetic Stripe | unconfirmed | 1 | 0 |
| BR36_LEG12 | Cancellation – Contactless Mobile Commerce Device | unconfirmed | 1 | 0 |

### Scenarios requiring SME confirmation

The spec neither states nor rules out these pairs; the scenario is kept and flagged.

| ID | Scenario | Open pair(s) |
|---|---|---|
| BR36_TS1 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR36_TS2 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS3 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS4 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR36_TS5 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS6 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS7 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS8 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS9 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS10 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Balance Inquiry – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS11 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Balance Inquiry – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS12 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Balance Inquiry – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS13 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR36_TS14 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS15 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS16 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR36_TS17 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS18 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS19 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR36_TS20 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS21 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS22 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS23 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS24 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS25 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Balance Inquiry – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS26 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Balance Inquiry – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS27 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Balance Inquiry – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS28 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR36_TS29 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS30 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS31 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR36_TS32 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS33 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS34 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS35 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS36 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS37 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Balance Inquiry – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS38 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Balance Inquiry – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS39 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Balance Inquiry – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS40 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR36_TS41 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS42 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS43 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR36_TS44 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS45 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS46 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS47 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS48 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS49 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Balance Inquiry – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS50 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Balance Inquiry – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS51 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Balance Inquiry – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS52 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR36_TS53 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS54 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS55 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR36_TS56 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS57 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS58 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS59 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS60 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS61 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR36_TS62 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS63 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS64 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR36_TS65 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS66 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS67 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR36_TS68 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS69 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS70 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS71 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS72 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS73 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Balance Inquiry – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS74 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Balance Inquiry – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS75 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Balance Inquiry – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS76 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR36_TS77 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS78 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS79 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR36_TS80 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS81 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Authorization Only – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS82 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS83 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS84 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Merchandise Return – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS85 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Balance Inquiry – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS86 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Balance Inquiry – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR36_TS87 | BUYPASS ATL105 A Toda Hora Banco Popular Debit Balance Inquiry – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |

### Excluded combinations (not scenarios)

| Combination | Blocking pair | Evidence |
|---|---|---|
| ATL105 A Toda Hora Banco Popular Debit EMV Contact Chip Purchase/Capture | entry_mode EMV_CONTACT (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 A Toda Hora Banco Popular Debit EMV Contactless Chip Purchase/Capture | entry_mode EMV_CONTACTLESS (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 A Toda Hora Banco Popular Debit Manual / Keyed Purchase/Capture | Debit x Manual / Keyed | p.96 "Manual entry is not allowed on a debit card transaction" |
| ATL105 A Toda Hora Banco Popular Debit Chip Fallback Purchase/Capture | entry_mode EMV_FALLBACK (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 A Toda Hora Banco Popular Debit Credential on File Purchase/Capture | Debit x Credential on File | p.638 "also applicable to the subsequent Debit Completions and Debit Reversals when the original transaction was initiated as a Credit COF transaction" |
| ATL105 A Toda Hora Banco Popular Debit EMV Contact Chip Mail/Phone Purchase | Debit x Mail/Phone Purchase; Mail/Phone Purchase x EMV Contact Chip | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 A Toda Hora Banco Popular Debit EMV Contactless Chip Mail/Phone Purchase | Debit x Mail/Phone Purchase; Mail/Phone Purchase x EMV Contactless Chip | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 A Toda Hora Banco Popular Debit Magnetic Stripe Mail/Phone Purchase | Debit x Mail/Phone Purchase; Mail/Phone Purchase x Magnetic Stripe | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 A Toda Hora Banco Popular Debit Contactless Magnetic Stripe Mail/Phone Purchase | Debit x Mail/Phone Purchase; Mail/Phone Purchase x Contactless Magnetic Stripe | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 A Toda Hora Banco Popular Debit Manual / Keyed Mail/Phone Purchase | Debit x Manual / Keyed; Debit x Mail/Phone Purchase | p.96 "Manual entry is not allowed on a debit card transaction"; p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:" |
| ATL105 A Toda Hora Banco Popular Debit Chip Fallback Mail/Phone Purchase | Debit x Mail/Phone Purchase; Mail/Phone Purchase x Chip Fallback | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 A Toda Hora Banco Popular Debit Credential on File Mail/Phone Purchase | Debit x Credential on File; Debit x Mail/Phone Purchase | p.638 "also applicable to the subsequent Debit Completions and Debit Reversals when the original transaction was initiated as a Credit COF transaction"; p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:" |
| ATL105 A Toda Hora Banco Popular Debit Contactless Mobile Commerce Device Mail/Phone Purchase | Debit x Mail/Phone Purchase; Mail/Phone Purchase x Contactless Mobile Commerce Device | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 A Toda Hora Banco Popular Debit EMV Contact Chip Authorization Only | entry_mode EMV_CONTACT (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 A Toda Hora Banco Popular Debit EMV Contactless Chip Authorization Only | entry_mode EMV_CONTACTLESS (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 A Toda Hora Banco Popular Debit Manual / Keyed Authorization Only | Debit x Manual / Keyed | p.96 "Manual entry is not allowed on a debit card transaction" |
| ATL105 A Toda Hora Banco Popular Debit Chip Fallback Authorization Only | entry_mode EMV_FALLBACK (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 A Toda Hora Banco Popular Debit Credential on File Authorization Only | Debit x Credential on File | p.638 "also applicable to the subsequent Debit Completions and Debit Reversals when the original transaction was initiated as a Credit COF transaction" |
| ATL105 A Toda Hora Banco Popular Debit EMV Contact Chip Mail/Phone Authorization Only | Debit x Mail/Phone Authorization Only; Mail/Phone Authorization Only x EMV Contact Chip | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 A Toda Hora Banco Popular Debit EMV Contactless Chip Mail/Phone Authorization Only | Debit x Mail/Phone Authorization Only; Mail/Phone Authorization Only x EMV Contactless Chip | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 A Toda Hora Banco Popular Debit Magnetic Stripe Mail/Phone Authorization Only | Debit x Mail/Phone Authorization Only; Mail/Phone Authorization Only x Magnetic Stripe | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 A Toda Hora Banco Popular Debit Contactless Magnetic Stripe Mail/Phone Authorization Only | Debit x Mail/Phone Authorization Only; Mail/Phone Authorization Only x Contactless Magnetic Stripe | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 A Toda Hora Banco Popular Debit Manual / Keyed Mail/Phone Authorization Only | Debit x Manual / Keyed; Debit x Mail/Phone Authorization Only | p.96 "Manual entry is not allowed on a debit card transaction"; p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:" |
| ATL105 A Toda Hora Banco Popular Debit Chip Fallback Mail/Phone Authorization Only | Debit x Mail/Phone Authorization Only; Mail/Phone Authorization Only x Chip Fallback | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 A Toda Hora Banco Popular Debit Credential on File Mail/Phone Authorization Only | Debit x Credential on File; Debit x Mail/Phone Authorization Only | p.638 "also applicable to the subsequent Debit Completions and Debit Reversals when the original transaction was initiated as a Credit COF transaction"; p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:" |
| ATL105 A Toda Hora Banco Popular Debit Contactless Mobile Commerce Device Mail/Phone Authorization Only | Debit x Mail/Phone Authorization Only; Mail/Phone Authorization Only x Contactless Mobile Commerce Device | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 A Toda Hora Banco Popular Debit EMV Contact Chip Merchandise Return | entry_mode EMV_CONTACT (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 A Toda Hora Banco Popular Debit EMV Contactless Chip Merchandise Return | entry_mode EMV_CONTACTLESS (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 A Toda Hora Banco Popular Debit Manual / Keyed Merchandise Return | Debit x Manual / Keyed | p.96 "Manual entry is not allowed on a debit card transaction" |
| ATL105 A Toda Hora Banco Popular Debit Chip Fallback Merchandise Return | entry_mode EMV_FALLBACK (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 A Toda Hora Banco Popular Debit Credential on File Merchandise Return | Debit x Credential on File | p.638 "also applicable to the subsequent Debit Completions and Debit Reversals when the original transaction was initiated as a Credit COF transaction" |
| ATL105 A Toda Hora Banco Popular Debit EMV Contact Chip Void of a Merchandise Return | entry_mode EMV_CONTACT (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 A Toda Hora Banco Popular Debit EMV Contactless Chip Void of a Merchandise Return | entry_mode EMV_CONTACTLESS (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 A Toda Hora Banco Popular Debit Manual / Keyed Void of a Merchandise Return | Debit x Manual / Keyed | p.96 "Manual entry is not allowed on a debit card transaction" |
| ATL105 A Toda Hora Banco Popular Debit Chip Fallback Void of a Merchandise Return | entry_mode EMV_FALLBACK (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 A Toda Hora Banco Popular Debit Credential on File Void of a Merchandise Return | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 A Toda Hora Banco Popular Debit EMV Contact Chip Purchase Reversal | entry_mode EMV_CONTACT (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 A Toda Hora Banco Popular Debit EMV Contactless Chip Purchase Reversal | entry_mode EMV_CONTACTLESS (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 A Toda Hora Banco Popular Debit Manual / Keyed Purchase Reversal | Debit x Manual / Keyed | p.96 "Manual entry is not allowed on a debit card transaction" |
| ATL105 A Toda Hora Banco Popular Debit Chip Fallback Purchase Reversal | entry_mode EMV_FALLBACK (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 A Toda Hora Banco Popular Debit Credential on File Purchase Reversal | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 A Toda Hora Banco Popular Debit EMV Contact Chip Mail/Phone Reversal | Debit x Mail/Phone Reversal; Mail/Phone Reversal x EMV Contact Chip | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 A Toda Hora Banco Popular Debit EMV Contactless Chip Mail/Phone Reversal | Debit x Mail/Phone Reversal; Mail/Phone Reversal x EMV Contactless Chip | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 A Toda Hora Banco Popular Debit Magnetic Stripe Mail/Phone Reversal | Debit x Mail/Phone Reversal; Mail/Phone Reversal x Magnetic Stripe | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 A Toda Hora Banco Popular Debit Contactless Magnetic Stripe Mail/Phone Reversal | Debit x Mail/Phone Reversal; Mail/Phone Reversal x Contactless Magnetic Stripe | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 A Toda Hora Banco Popular Debit Manual / Keyed Mail/Phone Reversal | Debit x Manual / Keyed; Debit x Mail/Phone Reversal | p.96 "Manual entry is not allowed on a debit card transaction"; p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:" |
| ATL105 A Toda Hora Banco Popular Debit Chip Fallback Mail/Phone Reversal | Debit x Mail/Phone Reversal; Mail/Phone Reversal x Chip Fallback | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 A Toda Hora Banco Popular Debit Credential on File Mail/Phone Reversal | Debit x Mail/Phone Reversal | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:" |
| ATL105 A Toda Hora Banco Popular Debit Contactless Mobile Commerce Device Mail/Phone Reversal | Debit x Mail/Phone Reversal; Mail/Phone Reversal x Contactless Mobile Commerce Device | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 A Toda Hora Banco Popular Debit EMV Contact Chip Time-out Reversal | entry_mode EMV_CONTACT (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 A Toda Hora Banco Popular Debit EMV Contactless Chip Time-out Reversal | entry_mode EMV_CONTACTLESS (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 A Toda Hora Banco Popular Debit Manual / Keyed Time-out Reversal | Debit x Manual / Keyed | p.96 "Manual entry is not allowed on a debit card transaction" |
| ATL105 A Toda Hora Banco Popular Debit Chip Fallback Time-out Reversal | entry_mode EMV_FALLBACK (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 A Toda Hora Banco Popular Debit Credential on File Time-out Reversal | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 A Toda Hora Banco Popular Debit EMV Contact Chip Cancellation | entry_mode EMV_CONTACT (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 A Toda Hora Banco Popular Debit EMV Contactless Chip Cancellation | entry_mode EMV_CONTACTLESS (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 A Toda Hora Banco Popular Debit Manual / Keyed Cancellation | Debit x Manual / Keyed | p.96 "Manual entry is not allowed on a debit card transaction" |
| ATL105 A Toda Hora Banco Popular Debit Chip Fallback Cancellation | entry_mode EMV_FALLBACK (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 A Toda Hora Banco Popular Debit Credential on File Cancellation | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 A Toda Hora Banco Popular Debit EMV Contact Chip Balance Inquiry | entry_mode EMV_CONTACT (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 A Toda Hora Banco Popular Debit EMV Contactless Chip Balance Inquiry | entry_mode EMV_CONTACTLESS (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 A Toda Hora Banco Popular Debit Manual / Keyed Balance Inquiry | Debit x Manual / Keyed | p.96 "Manual entry is not allowed on a debit card transaction" |
| ATL105 A Toda Hora Banco Popular Debit Chip Fallback Balance Inquiry | entry_mode EMV_FALLBACK (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 A Toda Hora Banco Popular Debit Credential on File Balance Inquiry | Debit x Credential on File | p.638 "also applicable to the subsequent Debit Completions and Debit Reversals when the original transaction was initiated as a Credit COF transaction" |
| ATL105 A Toda Hora Banco Popular Debit EMV Contact Chip Account Verification | Debit x Account Verification; Account Verification x EMV Contact Chip | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 A Toda Hora Banco Popular Debit EMV Contactless Chip Account Verification | Debit x Account Verification; Account Verification x EMV Contactless Chip | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 A Toda Hora Banco Popular Debit Magnetic Stripe Account Verification | Debit x Account Verification | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:" |
| ATL105 A Toda Hora Banco Popular Debit Contactless Magnetic Stripe Account Verification | Debit x Account Verification | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:" |
| ATL105 A Toda Hora Banco Popular Debit Manual / Keyed Account Verification | Debit x Manual / Keyed; Debit x Account Verification | p.96 "Manual entry is not allowed on a debit card transaction"; p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:" |
| ATL105 A Toda Hora Banco Popular Debit Chip Fallback Account Verification | Debit x Account Verification | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:" |
| ATL105 A Toda Hora Banco Popular Debit Credential on File Account Verification | Debit x Credential on File; Debit x Account Verification | p.638 "also applicable to the subsequent Debit Completions and Debit Reversals when the original transaction was initiated as a Credit COF transaction"; p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:" |
| ATL105 A Toda Hora Banco Popular Debit Contactless Mobile Commerce Device Account Verification | Debit x Account Verification | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:" |
| ATL105 A Toda Hora Banco Popular Debit EMV Contact Chip Token Registration | Debit x Token Registration; Token Registration x EMV Contact Chip | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 A Toda Hora Banco Popular Debit EMV Contactless Chip Token Registration | Debit x Token Registration; Token Registration x EMV Contactless Chip | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 A Toda Hora Banco Popular Debit Magnetic Stripe Token Registration | Debit x Token Registration | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:" |
| ATL105 A Toda Hora Banco Popular Debit Contactless Magnetic Stripe Token Registration | Debit x Token Registration | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:" |
| ATL105 A Toda Hora Banco Popular Debit Manual / Keyed Token Registration | Debit x Manual / Keyed; Debit x Token Registration | p.96 "Manual entry is not allowed on a debit card transaction"; p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:" |
| ATL105 A Toda Hora Banco Popular Debit Chip Fallback Token Registration | Debit x Token Registration | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:" |
| ATL105 A Toda Hora Banco Popular Debit Credential on File Token Registration | Debit x Credential on File; Debit x Token Registration | p.638 "also applicable to the subsequent Debit Completions and Debit Reversals when the original transaction was initiated as a Credit COF transaction"; p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:" |
| ATL105 A Toda Hora Banco Popular Debit Contactless Mobile Commerce Device Token Registration | Debit x Token Registration | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:" |
| ATL105 A Toda Hora Banco Popular Debit EMV Contact Chip Activate | Debit x Activate; Activate x EMV Contact Chip | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 A Toda Hora Banco Popular Debit EMV Contactless Chip Activate | Debit x Activate; Activate x EMV Contactless Chip | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 A Toda Hora Banco Popular Debit Magnetic Stripe Activate | Debit x Activate | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:" |
| ATL105 A Toda Hora Banco Popular Debit Contactless Magnetic Stripe Activate | Debit x Activate | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:" |
| ATL105 A Toda Hora Banco Popular Debit Manual / Keyed Activate | Debit x Manual / Keyed; Debit x Activate | p.96 "Manual entry is not allowed on a debit card transaction"; p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:" |
| ATL105 A Toda Hora Banco Popular Debit Chip Fallback Activate | Debit x Activate | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:" |
| ATL105 A Toda Hora Banco Popular Debit Credential on File Activate | Debit x Credential on File; Debit x Activate | p.638 "also applicable to the subsequent Debit Completions and Debit Reversals when the original transaction was initiated as a Credit COF transaction"; p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:" |
| ATL105 A Toda Hora Banco Popular Debit Contactless Mobile Commerce Device Activate | Debit x Activate | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:" |
| ATL105 A Toda Hora Banco Popular Debit EMV Contact Chip Deactivate | Debit x Deactivate; Deactivate x EMV Contact Chip | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 A Toda Hora Banco Popular Debit EMV Contactless Chip Deactivate | Debit x Deactivate; Deactivate x EMV Contactless Chip | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 A Toda Hora Banco Popular Debit Magnetic Stripe Deactivate | Debit x Deactivate | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:" |
| ATL105 A Toda Hora Banco Popular Debit Contactless Magnetic Stripe Deactivate | Debit x Deactivate | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:" |
| ATL105 A Toda Hora Banco Popular Debit Manual / Keyed Deactivate | Debit x Manual / Keyed; Debit x Deactivate | p.96 "Manual entry is not allowed on a debit card transaction"; p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:" |
| ATL105 A Toda Hora Banco Popular Debit Chip Fallback Deactivate | Debit x Deactivate | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:" |
| ATL105 A Toda Hora Banco Popular Debit Credential on File Deactivate | Debit x Credential on File; Debit x Deactivate | p.638 "also applicable to the subsequent Debit Completions and Debit Reversals when the original transaction was initiated as a Credit COF transaction"; p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:" |
| ATL105 A Toda Hora Banco Popular Debit Contactless Mobile Commerce Device Deactivate | Debit x Deactivate | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:" |
| ATL105 A Toda Hora Banco Popular Debit EMV Contact Chip Balance Merge | Debit x Balance Merge; Balance Merge x EMV Contact Chip | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 A Toda Hora Banco Popular Debit EMV Contactless Chip Balance Merge | Debit x Balance Merge; Balance Merge x EMV Contactless Chip | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 A Toda Hora Banco Popular Debit Magnetic Stripe Balance Merge | Debit x Balance Merge | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:" |
| ATL105 A Toda Hora Banco Popular Debit Contactless Magnetic Stripe Balance Merge | Debit x Balance Merge | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:" |
| ATL105 A Toda Hora Banco Popular Debit Manual / Keyed Balance Merge | Debit x Manual / Keyed; Debit x Balance Merge | p.96 "Manual entry is not allowed on a debit card transaction"; p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:" |
| ATL105 A Toda Hora Banco Popular Debit Chip Fallback Balance Merge | Debit x Balance Merge | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:" |
| ATL105 A Toda Hora Banco Popular Debit Credential on File Balance Merge | Debit x Credential on File; Debit x Balance Merge | p.638 "also applicable to the subsequent Debit Completions and Debit Reversals when the original transaction was initiated as a Credit COF transaction"; p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:" |
| ATL105 A Toda Hora Banco Popular Debit Contactless Mobile Commerce Device Balance Merge | Debit x Balance Merge | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:" |
| ATL105 A Toda Hora Banco Popular Debit EMV Contact Chip Replace Card | Debit x Replace Card; Replace Card x EMV Contact Chip | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 A Toda Hora Banco Popular Debit EMV Contactless Chip Replace Card | Debit x Replace Card; Replace Card x EMV Contactless Chip | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 A Toda Hora Banco Popular Debit Magnetic Stripe Replace Card | Debit x Replace Card | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:" |
| ATL105 A Toda Hora Banco Popular Debit Contactless Magnetic Stripe Replace Card | Debit x Replace Card | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:" |
| ATL105 A Toda Hora Banco Popular Debit Manual / Keyed Replace Card | Debit x Manual / Keyed; Debit x Replace Card | p.96 "Manual entry is not allowed on a debit card transaction"; p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:" |
| ATL105 A Toda Hora Banco Popular Debit Chip Fallback Replace Card | Debit x Replace Card | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:" |
| ATL105 A Toda Hora Banco Popular Debit Credential on File Replace Card | Debit x Credential on File; Debit x Replace Card | p.638 "also applicable to the subsequent Debit Completions and Debit Reversals when the original transaction was initiated as a Credit COF transaction"; p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:" |
| ATL105 A Toda Hora Banco Popular Debit Contactless Mobile Commerce Device Replace Card | Debit x Replace Card | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:" |
| ATL105 A Toda Hora Banco Popular Debit EMV Contact Chip Recharge Card | Debit x Recharge Card; Recharge Card x EMV Contact Chip | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 A Toda Hora Banco Popular Debit EMV Contactless Chip Recharge Card | Debit x Recharge Card; Recharge Card x EMV Contactless Chip | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 A Toda Hora Banco Popular Debit Magnetic Stripe Recharge Card | Debit x Recharge Card | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:" |
| ATL105 A Toda Hora Banco Popular Debit Contactless Magnetic Stripe Recharge Card | Debit x Recharge Card | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:" |
| ATL105 A Toda Hora Banco Popular Debit Manual / Keyed Recharge Card | Debit x Manual / Keyed; Debit x Recharge Card | p.96 "Manual entry is not allowed on a debit card transaction"; p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:" |
| ATL105 A Toda Hora Banco Popular Debit Chip Fallback Recharge Card | Debit x Recharge Card | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:" |
| ATL105 A Toda Hora Banco Popular Debit Credential on File Recharge Card | Debit x Credential on File; Debit x Recharge Card | p.638 "also applicable to the subsequent Debit Completions and Debit Reversals when the original transaction was initiated as a Credit COF transaction"; p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:" |
| ATL105 A Toda Hora Banco Popular Debit Contactless Mobile Commerce Device Recharge Card | Debit x Recharge Card | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:" |
| ATL105 A Toda Hora Banco Popular Debit EMV Contact Chip RBC Loyalty Lookup | Debit x RBC Loyalty Lookup; RBC Loyalty Lookup x EMV Contact Chip | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 A Toda Hora Banco Popular Debit EMV Contactless Chip RBC Loyalty Lookup | Debit x RBC Loyalty Lookup; RBC Loyalty Lookup x EMV Contactless Chip | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 A Toda Hora Banco Popular Debit Magnetic Stripe RBC Loyalty Lookup | Debit x RBC Loyalty Lookup | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:" |
| ATL105 A Toda Hora Banco Popular Debit Contactless Magnetic Stripe RBC Loyalty Lookup | Debit x RBC Loyalty Lookup | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:" |
| ATL105 A Toda Hora Banco Popular Debit Manual / Keyed RBC Loyalty Lookup | Debit x Manual / Keyed; Debit x RBC Loyalty Lookup | p.96 "Manual entry is not allowed on a debit card transaction"; p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:" |
| ATL105 A Toda Hora Banco Popular Debit Chip Fallback RBC Loyalty Lookup | Debit x RBC Loyalty Lookup | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:" |
| ATL105 A Toda Hora Banco Popular Debit Credential on File RBC Loyalty Lookup | Debit x Credential on File; Debit x RBC Loyalty Lookup | p.638 "also applicable to the subsequent Debit Completions and Debit Reversals when the original transaction was initiated as a Credit COF transaction"; p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:" |
| ATL105 A Toda Hora Banco Popular Debit Contactless Mobile Commerce Device RBC Loyalty Lookup | Debit x RBC Loyalty Lookup | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:" |
| ATL105 A Toda Hora Banco Popular Debit EMV Contact Chip Loyalty Advice Function | Debit x Loyalty Advice Function; Loyalty Advice Function x EMV Contact Chip | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 A Toda Hora Banco Popular Debit EMV Contactless Chip Loyalty Advice Function | Debit x Loyalty Advice Function; Loyalty Advice Function x EMV Contactless Chip | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 A Toda Hora Banco Popular Debit Magnetic Stripe Loyalty Advice Function | Debit x Loyalty Advice Function | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:" |
| ATL105 A Toda Hora Banco Popular Debit Contactless Magnetic Stripe Loyalty Advice Function | Debit x Loyalty Advice Function | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:" |
| ATL105 A Toda Hora Banco Popular Debit Manual / Keyed Loyalty Advice Function | Debit x Manual / Keyed; Debit x Loyalty Advice Function | p.96 "Manual entry is not allowed on a debit card transaction"; p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:" |
| ATL105 A Toda Hora Banco Popular Debit Chip Fallback Loyalty Advice Function | Debit x Loyalty Advice Function | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:" |
| ATL105 A Toda Hora Banco Popular Debit Credential on File Loyalty Advice Function | Debit x Credential on File; Debit x Loyalty Advice Function | p.638 "also applicable to the subsequent Debit Completions and Debit Reversals when the original transaction was initiated as a Credit COF transaction"; p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:" |
| ATL105 A Toda Hora Banco Popular Debit Contactless Mobile Commerce Device Loyalty Advice Function | Debit x Loyalty Advice Function | p.97 "Not in the list: The following point-of-sale transactions are supported for debit card processing:" |

### Spec citations behind these scenarios

-  p.512 (Appendix C): "70 A Toda Hora Banco Popular Debit"
- SRC-ATL105-PDF-001 p.81 (anchored:A-SALE-PREAUTH-TRACK): "If a Pre-Auth transaction is approved offline, the full track data must be sent. Also if a Sale transaction is approved offline, the full track data must be sent"
- SRC-ATL105-PDF-001 p.97 (10.2.2 Supported Transaction Types): "The following point-of-sale transactions are supported for debit card processing: ... Authorization Only"
- SRC-ATL105-PDF-001 p.97 (10.2.2 Supported Transaction Types): "The following point-of-sale transactions are supported for debit card processing: ... Balance Inquiry"
- SRC-ATL105-PDF-001 p.97 (10.2.2 Supported Transaction Types): "The following point-of-sale transactions are supported for debit card processing: ... Merchandise Return"
- SRC-ATL105-PDF-001 p.97 (10.2.2 Supported Transaction Types): "The following point-of-sale transactions are supported for debit card processing: ... Purchase/Capture"

