# Business Requirements - full-atl105

Selection: **platform=BUYPASS, spec=ATL105**. A Business Requirement (BR) is one Platform x Spec x Network x Card Program inside the selection; every spec-evaluated original transaction category x entry mode under it is a Scenario. Follow-on categories are flow legs.

- Dimension mapping status: **candidate** (not SME-approved; built with --allow-unapproved)
- Mapping built from the current knowledge base: **True**
- Validation: **passed**
- Built: 2026-12-10T14:39:30.798545+00:00

| BR | Name | Spec | Scenarios | valid | valid (conditional) | requires SME | multi-leg | with gaps | excluded | supporting rules |
|---|---|---|---|---|---|---|---|---|---|---|
| BR61 | BUYPASS ATL105 First Data Standard Gift Card Stored Value | ATL105 2026-5 | 36 | 0 | 0 | 36 | 0 | 0 | 112 | 82 |

## BR61. BUYPASS ATL105 First Data Standard Gift Card Stored Value

`BR-DA5861CF` - status **built**

Programs: Stored Value 36. Transaction categories: 9. Entry modes: 4. Scenarios with a pre-authorized variant: 4.

### Scenarios

| ID | Scenario | Status | SME | Kind | Txn type | Entry mode | Card type | Message | Rules | Gaps |
|---|---|---|---|---|---|---|---|---|---|---|
| BR61_TS1 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 079 (program_domain) | Financial Transaction Request | 51 | 0 |
| BR61_TS2 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 079 (program_domain) | Financial Transaction Request | 45 | 0 |
| BR61_TS3 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 079 (program_domain) | Financial Transaction Request | 49 | 0 |
| BR61_TS4 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 079 (program_domain) | Financial Transaction Request | 45 | 0 |
| BR61_TS5 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 079 (program_domain) | Financial Transaction Request | 56 | 0 |
| BR61_TS6 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 079 (program_domain) | Financial Transaction Request | 50 | 0 |
| BR61_TS7 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 | 079 (program_domain) | Financial Transaction Request | 55 | 0 |
| BR61_TS8 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 079 (program_domain) | Financial Transaction Request | 50 | 0 |
| BR61_TS9 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 079 (program_domain) | Financial Transaction Request | 50 | 0 |
| BR61_TS10 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 079 (program_domain) | Financial Transaction Request | 44 | 0 |
| BR61_TS11 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Merchandise Return – Manual / Keyed | unconfirmed | yes | single-leg | 7 | 01 | 079 (program_domain) | Financial Transaction Request | 48 | 0 |
| BR61_TS12 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 079 (program_domain) | Financial Transaction Request | 44 | 0 |
| BR61_TS13 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Inquiry – Magnetic Stripe | unconfirmed | yes | single-leg | E | 02, 90 | 079 (program_domain) | Financial Transaction Request | 47 | 0 |
| BR61_TS14 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Inquiry – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | E | 91 | 079 (program_domain) | Financial Transaction Request | 41 | 0 |
| BR61_TS15 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Inquiry – Manual / Keyed | unconfirmed | yes | single-leg | E | 01 | 079 (program_domain) | Financial Transaction Request | 45 | 0 |
| BR61_TS16 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Inquiry – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | E | 82 | 079 (program_domain) | Financial Transaction Request | 41 | 0 |
| BR61_TS17 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Activate – Magnetic Stripe | unconfirmed | yes | single-leg | K | 02, 90 | 079 (program_domain) | Financial Transaction Request | 49 | 0 |
| BR61_TS18 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Activate – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | K | 91 | 079 (program_domain) | Financial Transaction Request | 43 | 0 |
| BR61_TS19 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Activate – Manual / Keyed | unconfirmed | yes | single-leg | K | 01 | 079 (program_domain) | Financial Transaction Request | 47 | 0 |
| BR61_TS20 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Activate – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | K | 82 | 079 (program_domain) | Financial Transaction Request | 43 | 0 |
| BR61_TS21 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Deactivate – Magnetic Stripe | unconfirmed | yes | single-leg | L | 02, 90 | 079 (program_domain) | Financial Transaction Request | 48 | 0 |
| BR61_TS22 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Deactivate – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | L | 91 | 079 (program_domain) | Financial Transaction Request | 42 | 0 |
| BR61_TS23 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Deactivate – Manual / Keyed | unconfirmed | yes | single-leg | L | 01 | 079 (program_domain) | Financial Transaction Request | 46 | 0 |
| BR61_TS24 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Deactivate – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | L | 82 | 079 (program_domain) | Financial Transaction Request | 42 | 0 |
| BR61_TS25 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Merge – Magnetic Stripe | unconfirmed | yes | single-leg | M | 02, 90 | 079 (program_domain) | Financial Transaction Request | 52 | 0 |
| BR61_TS26 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Merge – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | M | 91 | 079 (program_domain) | Financial Transaction Request | 46 | 0 |
| BR61_TS27 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Merge – Manual / Keyed | unconfirmed | yes | single-leg | M | 01 | 079 (program_domain) | Financial Transaction Request | 50 | 0 |
| BR61_TS28 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Merge – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | M | 82 | 079 (program_domain) | Financial Transaction Request | 46 | 0 |
| BR61_TS29 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Replace Card – Magnetic Stripe | unconfirmed | yes | single-leg | N | 02, 90 | 079 (program_domain) | Financial Transaction Request | 51 | 0 |
| BR61_TS30 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Replace Card – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | N | 91 | 079 (program_domain) | Financial Transaction Request | 45 | 0 |
| BR61_TS31 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Replace Card – Manual / Keyed | unconfirmed | yes | single-leg | N | 01 | 079 (program_domain) | Financial Transaction Request | 49 | 0 |
| BR61_TS32 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Replace Card – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | N | 82 | 079 (program_domain) | Financial Transaction Request | 45 | 0 |
| BR61_TS33 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Recharge Card – Magnetic Stripe | unconfirmed | yes | single-leg | Q | 02, 90 | 079 (program_domain) | Financial Transaction Request | 49 | 0 |
| BR61_TS34 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Recharge Card – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | Q | 91 | 079 (program_domain) | Financial Transaction Request | 43 | 0 |
| BR61_TS35 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Recharge Card – Manual / Keyed | unconfirmed | yes | single-leg | Q | 01 | 079 (program_domain) | Financial Transaction Request | 47 | 0 |
| BR61_TS36 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Recharge Card – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | Q | 82 | 079 (program_domain) | Financial Transaction Request | 43 | 0 |
| BR61_TS37 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 079 (program_domain) | Financial Transaction Request | 51 | 0 |
| BR61_TS38 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 079 (program_domain) | Financial Transaction Request | 45 | 0 |
| BR61_TS39 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 079 (program_domain) | Financial Transaction Request | 49 | 0 |
| BR61_TS40 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 079 (program_domain) | Financial Transaction Request | 45 | 0 |
| BR61_TS41 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 079 (program_domain) | Financial Transaction Request | 56 | 0 |
| BR61_TS42 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 079 (program_domain) | Financial Transaction Request | 50 | 0 |
| BR61_TS43 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 | 079 (program_domain) | Financial Transaction Request | 55 | 0 |
| BR61_TS44 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 079 (program_domain) | Financial Transaction Request | 50 | 0 |
| BR61_TS45 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 079 (program_domain) | Financial Transaction Request | 51 | 0 |
| BR61_TS46 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 079 (program_domain) | Financial Transaction Request | 45 | 0 |
| BR61_TS47 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 079 (program_domain) | Financial Transaction Request | 49 | 0 |
| BR61_TS48 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 079 (program_domain) | Financial Transaction Request | 45 | 0 |
| BR61_TS49 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 079 (program_domain) | Financial Transaction Request | 50 | 0 |
| BR61_TS50 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 079 (program_domain) | Financial Transaction Request | 44 | 0 |
| BR61_TS51 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Merchandise Return – Manual / Keyed | unconfirmed | yes | single-leg | 7 | 01 | 079 (program_domain) | Financial Transaction Request | 48 | 0 |
| BR61_TS52 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 079 (program_domain) | Financial Transaction Request | 44 | 0 |
| BR61_TS53 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Inquiry – Magnetic Stripe | unconfirmed | yes | single-leg | E | 02, 90 | 079 (program_domain) | Financial Transaction Request | 47 | 0 |
| BR61_TS54 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Inquiry – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | E | 91 | 079 (program_domain) | Financial Transaction Request | 41 | 0 |
| BR61_TS55 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Inquiry – Manual / Keyed | unconfirmed | yes | single-leg | E | 01 | 079 (program_domain) | Financial Transaction Request | 45 | 0 |
| BR61_TS56 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Inquiry – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | E | 82 | 079 (program_domain) | Financial Transaction Request | 41 | 0 |
| BR61_TS57 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 079 (program_domain) | Financial Transaction Request | 51 | 0 |
| BR61_TS58 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 079 (program_domain) | Financial Transaction Request | 45 | 0 |
| BR61_TS59 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 079 (program_domain) | Financial Transaction Request | 49 | 0 |
| BR61_TS60 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 079 (program_domain) | Financial Transaction Request | 45 | 0 |
| BR61_TS61 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 079 (program_domain) | Financial Transaction Request | 56 | 0 |
| BR61_TS62 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 079 (program_domain) | Financial Transaction Request | 50 | 0 |
| BR61_TS63 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 | 079 (program_domain) | Financial Transaction Request | 55 | 0 |
| BR61_TS64 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 079 (program_domain) | Financial Transaction Request | 50 | 0 |
| BR61_TS65 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 079 (program_domain) | Financial Transaction Request | 50 | 0 |
| BR61_TS66 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 079 (program_domain) | Financial Transaction Request | 44 | 0 |
| BR61_TS67 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Merchandise Return – Manual / Keyed | unconfirmed | yes | single-leg | 7 | 01 | 079 (program_domain) | Financial Transaction Request | 48 | 0 |
| BR61_TS68 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 079 (program_domain) | Financial Transaction Request | 44 | 0 |
| BR61_TS69 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Inquiry – Magnetic Stripe | unconfirmed | yes | single-leg | E | 02, 90 | 079 (program_domain) | Financial Transaction Request | 47 | 0 |
| BR61_TS70 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Inquiry – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | E | 91 | 079 (program_domain) | Financial Transaction Request | 41 | 0 |
| BR61_TS71 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Inquiry – Manual / Keyed | unconfirmed | yes | single-leg | E | 01 | 079 (program_domain) | Financial Transaction Request | 45 | 0 |
| BR61_TS72 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Inquiry – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | E | 82 | 079 (program_domain) | Financial Transaction Request | 41 | 0 |
| BR61_TS73 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Activate – Magnetic Stripe | unconfirmed | yes | single-leg | K | 02, 90 | 079 (program_domain) | Financial Transaction Request | 49 | 0 |
| BR61_TS74 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Activate – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | K | 91 | 079 (program_domain) | Financial Transaction Request | 43 | 0 |
| BR61_TS75 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Activate – Manual / Keyed | unconfirmed | yes | single-leg | K | 01 | 079 (program_domain) | Financial Transaction Request | 47 | 0 |
| BR61_TS76 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Activate – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | K | 82 | 079 (program_domain) | Financial Transaction Request | 43 | 0 |
| BR61_TS77 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Deactivate – Magnetic Stripe | unconfirmed | yes | single-leg | L | 02, 90 | 079 (program_domain) | Financial Transaction Request | 48 | 0 |
| BR61_TS78 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Deactivate – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | L | 91 | 079 (program_domain) | Financial Transaction Request | 42 | 0 |
| BR61_TS79 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Deactivate – Manual / Keyed | unconfirmed | yes | single-leg | L | 01 | 079 (program_domain) | Financial Transaction Request | 46 | 0 |
| BR61_TS80 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Deactivate – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | L | 82 | 079 (program_domain) | Financial Transaction Request | 42 | 0 |
| BR61_TS81 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Merge – Magnetic Stripe | unconfirmed | yes | single-leg | M | 02, 90 | 079 (program_domain) | Financial Transaction Request | 52 | 0 |
| BR61_TS82 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Merge – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | M | 91 | 079 (program_domain) | Financial Transaction Request | 46 | 0 |
| BR61_TS83 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Merge – Manual / Keyed | unconfirmed | yes | single-leg | M | 01 | 079 (program_domain) | Financial Transaction Request | 50 | 0 |
| BR61_TS84 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Merge – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | M | 82 | 079 (program_domain) | Financial Transaction Request | 46 | 0 |
| BR61_TS85 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Replace Card – Magnetic Stripe | unconfirmed | yes | single-leg | N | 02, 90 | 079 (program_domain) | Financial Transaction Request | 51 | 0 |
| BR61_TS86 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Replace Card – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | N | 91 | 079 (program_domain) | Financial Transaction Request | 45 | 0 |
| BR61_TS87 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Replace Card – Manual / Keyed | unconfirmed | yes | single-leg | N | 01 | 079 (program_domain) | Financial Transaction Request | 49 | 0 |
| BR61_TS88 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Replace Card – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | N | 82 | 079 (program_domain) | Financial Transaction Request | 45 | 0 |
| BR61_TS89 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Recharge Card – Magnetic Stripe | unconfirmed | yes | single-leg | Q | 02, 90 | 079 (program_domain) | Financial Transaction Request | 49 | 0 |
| BR61_TS90 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Recharge Card – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | Q | 91 | 079 (program_domain) | Financial Transaction Request | 43 | 0 |
| BR61_TS91 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Recharge Card – Manual / Keyed | unconfirmed | yes | single-leg | Q | 01 | 079 (program_domain) | Financial Transaction Request | 47 | 0 |
| BR61_TS92 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Recharge Card – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | Q | 82 | 079 (program_domain) | Financial Transaction Request | 43 | 0 |
| BR61_TS93 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 079 (program_domain) | Financial Transaction Request | 51 | 0 |
| BR61_TS94 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 079 (program_domain) | Financial Transaction Request | 45 | 0 |
| BR61_TS95 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 079 (program_domain) | Financial Transaction Request | 49 | 0 |
| BR61_TS96 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 079 (program_domain) | Financial Transaction Request | 45 | 0 |
| BR61_TS97 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 079 (program_domain) | Financial Transaction Request | 56 | 0 |
| BR61_TS98 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 079 (program_domain) | Financial Transaction Request | 50 | 0 |
| BR61_TS99 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 | 079 (program_domain) | Financial Transaction Request | 55 | 0 |
| BR61_TS100 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 079 (program_domain) | Financial Transaction Request | 50 | 0 |
| BR61_TS101 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 079 (program_domain) | Financial Transaction Request | 50 | 0 |
| BR61_TS102 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 079 (program_domain) | Financial Transaction Request | 44 | 0 |
| BR61_TS103 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Merchandise Return – Manual / Keyed | unconfirmed | yes | single-leg | 7 | 01 | 079 (program_domain) | Financial Transaction Request | 48 | 0 |
| BR61_TS104 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 079 (program_domain) | Financial Transaction Request | 44 | 0 |
| BR61_TS105 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Inquiry – Magnetic Stripe | unconfirmed | yes | single-leg | E | 02, 90 | 079 (program_domain) | Financial Transaction Request | 47 | 0 |
| BR61_TS106 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Inquiry – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | E | 91 | 079 (program_domain) | Financial Transaction Request | 41 | 0 |
| BR61_TS107 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Inquiry – Manual / Keyed | unconfirmed | yes | single-leg | E | 01 | 079 (program_domain) | Financial Transaction Request | 45 | 0 |
| BR61_TS108 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Inquiry – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | E | 82 | 079 (program_domain) | Financial Transaction Request | 41 | 0 |
| BR61_TS109 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Activate – Magnetic Stripe | unconfirmed | yes | single-leg | K | 02, 90 | 079 (program_domain) | Financial Transaction Request | 49 | 0 |
| BR61_TS110 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Activate – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | K | 91 | 079 (program_domain) | Financial Transaction Request | 43 | 0 |
| BR61_TS111 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Activate – Manual / Keyed | unconfirmed | yes | single-leg | K | 01 | 079 (program_domain) | Financial Transaction Request | 47 | 0 |
| BR61_TS112 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Activate – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | K | 82 | 079 (program_domain) | Financial Transaction Request | 43 | 0 |
| BR61_TS113 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Deactivate – Magnetic Stripe | unconfirmed | yes | single-leg | L | 02, 90 | 079 (program_domain) | Financial Transaction Request | 48 | 0 |
| BR61_TS114 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Deactivate – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | L | 91 | 079 (program_domain) | Financial Transaction Request | 42 | 0 |
| BR61_TS115 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Deactivate – Manual / Keyed | unconfirmed | yes | single-leg | L | 01 | 079 (program_domain) | Financial Transaction Request | 46 | 0 |
| BR61_TS116 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Deactivate – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | L | 82 | 079 (program_domain) | Financial Transaction Request | 42 | 0 |
| BR61_TS117 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Merge – Magnetic Stripe | unconfirmed | yes | single-leg | M | 02, 90 | 079 (program_domain) | Financial Transaction Request | 52 | 0 |
| BR61_TS118 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Merge – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | M | 91 | 079 (program_domain) | Financial Transaction Request | 46 | 0 |
| BR61_TS119 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Merge – Manual / Keyed | unconfirmed | yes | single-leg | M | 01 | 079 (program_domain) | Financial Transaction Request | 50 | 0 |
| BR61_TS120 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Merge – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | M | 82 | 079 (program_domain) | Financial Transaction Request | 46 | 0 |
| BR61_TS121 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Replace Card – Magnetic Stripe | unconfirmed | yes | single-leg | N | 02, 90 | 079 (program_domain) | Financial Transaction Request | 51 | 0 |
| BR61_TS122 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Replace Card – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | N | 91 | 079 (program_domain) | Financial Transaction Request | 45 | 0 |
| BR61_TS123 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Replace Card – Manual / Keyed | unconfirmed | yes | single-leg | N | 01 | 079 (program_domain) | Financial Transaction Request | 49 | 0 |
| BR61_TS124 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Replace Card – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | N | 82 | 079 (program_domain) | Financial Transaction Request | 45 | 0 |
| BR61_TS125 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Recharge Card – Magnetic Stripe | unconfirmed | yes | single-leg | Q | 02, 90 | 079 (program_domain) | Financial Transaction Request | 49 | 0 |
| BR61_TS126 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Recharge Card – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | Q | 91 | 079 (program_domain) | Financial Transaction Request | 43 | 0 |
| BR61_TS127 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Recharge Card – Manual / Keyed | unconfirmed | yes | single-leg | Q | 01 | 079 (program_domain) | Financial Transaction Request | 47 | 0 |
| BR61_TS128 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Recharge Card – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | Q | 82 | 079 (program_domain) | Financial Transaction Request | 43 | 0 |
| BR61_TS129 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 079 (program_domain) | Financial Transaction Request | 51 | 0 |
| BR61_TS130 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 079 (program_domain) | Financial Transaction Request | 45 | 0 |
| BR61_TS131 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 079 (program_domain) | Financial Transaction Request | 49 | 0 |
| BR61_TS132 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 079 (program_domain) | Financial Transaction Request | 45 | 0 |
| BR61_TS133 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 079 (program_domain) | Financial Transaction Request | 56 | 0 |
| BR61_TS134 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 079 (program_domain) | Financial Transaction Request | 50 | 0 |
| BR61_TS135 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 | 079 (program_domain) | Financial Transaction Request | 55 | 0 |
| BR61_TS136 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 079 (program_domain) | Financial Transaction Request | 50 | 0 |
| BR61_TS137 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 079 (program_domain) | Financial Transaction Request | 50 | 0 |
| BR61_TS138 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 079 (program_domain) | Financial Transaction Request | 44 | 0 |
| BR61_TS139 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Merchandise Return – Manual / Keyed | unconfirmed | yes | single-leg | 7 | 01 | 079 (program_domain) | Financial Transaction Request | 48 | 0 |
| BR61_TS140 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 079 (program_domain) | Financial Transaction Request | 44 | 0 |
| BR61_TS141 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 079 (program_domain) | Financial Transaction Request | 51 | 0 |
| BR61_TS142 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 079 (program_domain) | Financial Transaction Request | 45 | 0 |
| BR61_TS143 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 079 (program_domain) | Financial Transaction Request | 49 | 0 |
| BR61_TS144 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 079 (program_domain) | Financial Transaction Request | 45 | 0 |
| BR61_TS145 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 079 (program_domain) | Financial Transaction Request | 56 | 0 |
| BR61_TS146 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 079 (program_domain) | Financial Transaction Request | 50 | 0 |
| BR61_TS147 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 | 079 (program_domain) | Financial Transaction Request | 55 | 0 |
| BR61_TS148 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 079 (program_domain) | Financial Transaction Request | 50 | 0 |
| BR61_TS149 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 079 (program_domain) | Financial Transaction Request | 50 | 0 |
| BR61_TS150 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 079 (program_domain) | Financial Transaction Request | 44 | 0 |
| BR61_TS151 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Merchandise Return – Manual / Keyed | unconfirmed | yes | single-leg | 7 | 01 | 079 (program_domain) | Financial Transaction Request | 48 | 0 |
| BR61_TS152 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 079 (program_domain) | Financial Transaction Request | 44 | 0 |
| BR61_TS153 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Inquiry – Magnetic Stripe | unconfirmed | yes | single-leg | E | 02, 90 | 079 (program_domain) | Financial Transaction Request | 47 | 0 |
| BR61_TS154 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Inquiry – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | E | 91 | 079 (program_domain) | Financial Transaction Request | 41 | 0 |
| BR61_TS155 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Inquiry – Manual / Keyed | unconfirmed | yes | single-leg | E | 01 | 079 (program_domain) | Financial Transaction Request | 45 | 0 |
| BR61_TS156 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Inquiry – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | E | 82 | 079 (program_domain) | Financial Transaction Request | 41 | 0 |
| BR61_TS157 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Activate – Magnetic Stripe | unconfirmed | yes | single-leg | K | 02, 90 | 079 (program_domain) | Financial Transaction Request | 49 | 0 |
| BR61_TS158 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Activate – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | K | 91 | 079 (program_domain) | Financial Transaction Request | 43 | 0 |
| BR61_TS159 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Activate – Manual / Keyed | unconfirmed | yes | single-leg | K | 01 | 079 (program_domain) | Financial Transaction Request | 47 | 0 |
| BR61_TS160 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Activate – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | K | 82 | 079 (program_domain) | Financial Transaction Request | 43 | 0 |
| BR61_TS161 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Deactivate – Magnetic Stripe | unconfirmed | yes | single-leg | L | 02, 90 | 079 (program_domain) | Financial Transaction Request | 48 | 0 |
| BR61_TS162 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Deactivate – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | L | 91 | 079 (program_domain) | Financial Transaction Request | 42 | 0 |
| BR61_TS163 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Deactivate – Manual / Keyed | unconfirmed | yes | single-leg | L | 01 | 079 (program_domain) | Financial Transaction Request | 46 | 0 |
| BR61_TS164 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Deactivate – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | L | 82 | 079 (program_domain) | Financial Transaction Request | 42 | 0 |
| BR61_TS165 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Merge – Magnetic Stripe | unconfirmed | yes | single-leg | M | 02, 90 | 079 (program_domain) | Financial Transaction Request | 52 | 0 |
| BR61_TS166 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Merge – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | M | 91 | 079 (program_domain) | Financial Transaction Request | 46 | 0 |
| BR61_TS167 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Merge – Manual / Keyed | unconfirmed | yes | single-leg | M | 01 | 079 (program_domain) | Financial Transaction Request | 50 | 0 |
| BR61_TS168 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Merge – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | M | 82 | 079 (program_domain) | Financial Transaction Request | 46 | 0 |
| BR61_TS169 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Replace Card – Magnetic Stripe | unconfirmed | yes | single-leg | N | 02, 90 | 079 (program_domain) | Financial Transaction Request | 51 | 0 |
| BR61_TS170 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Replace Card – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | N | 91 | 079 (program_domain) | Financial Transaction Request | 45 | 0 |
| BR61_TS171 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Replace Card – Manual / Keyed | unconfirmed | yes | single-leg | N | 01 | 079 (program_domain) | Financial Transaction Request | 49 | 0 |
| BR61_TS172 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Replace Card – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | N | 82 | 079 (program_domain) | Financial Transaction Request | 45 | 0 |
| BR61_TS173 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Recharge Card – Magnetic Stripe | unconfirmed | yes | single-leg | Q | 02, 90 | 079 (program_domain) | Financial Transaction Request | 49 | 0 |
| BR61_TS174 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Recharge Card – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | Q | 91 | 079 (program_domain) | Financial Transaction Request | 43 | 0 |
| BR61_TS175 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Recharge Card – Manual / Keyed | unconfirmed | yes | single-leg | Q | 01 | 079 (program_domain) | Financial Transaction Request | 47 | 0 |
| BR61_TS176 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Recharge Card – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | Q | 82 | 079 (program_domain) | Financial Transaction Request | 43 | 0 |
| BR61_TS177 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 079 (program_domain) | Financial Transaction Request | 51 | 0 |
| BR61_TS178 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 079 (program_domain) | Financial Transaction Request | 45 | 0 |
| BR61_TS179 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 079 (program_domain) | Financial Transaction Request | 49 | 0 |
| BR61_TS180 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 079 (program_domain) | Financial Transaction Request | 45 | 0 |
| BR61_TS181 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 079 (program_domain) | Financial Transaction Request | 56 | 0 |
| BR61_TS182 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 079 (program_domain) | Financial Transaction Request | 50 | 0 |
| BR61_TS183 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 | 079 (program_domain) | Financial Transaction Request | 55 | 0 |
| BR61_TS184 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 079 (program_domain) | Financial Transaction Request | 50 | 0 |
| BR61_TS185 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 079 (program_domain) | Financial Transaction Request | 50 | 0 |
| BR61_TS186 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 079 (program_domain) | Financial Transaction Request | 44 | 0 |
| BR61_TS187 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Merchandise Return – Manual / Keyed | unconfirmed | yes | single-leg | 7 | 01 | 079 (program_domain) | Financial Transaction Request | 48 | 0 |
| BR61_TS188 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 079 (program_domain) | Financial Transaction Request | 44 | 0 |
| BR61_TS189 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Inquiry – Magnetic Stripe | unconfirmed | yes | single-leg | E | 02, 90 | 079 (program_domain) | Financial Transaction Request | 47 | 0 |
| BR61_TS190 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Inquiry – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | E | 91 | 079 (program_domain) | Financial Transaction Request | 41 | 0 |
| BR61_TS191 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Inquiry – Manual / Keyed | unconfirmed | yes | single-leg | E | 01 | 079 (program_domain) | Financial Transaction Request | 45 | 0 |
| BR61_TS192 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Inquiry – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | E | 82 | 079 (program_domain) | Financial Transaction Request | 41 | 0 |
| BR61_TS193 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Activate – Magnetic Stripe | unconfirmed | yes | single-leg | K | 02, 90 | 079 (program_domain) | Financial Transaction Request | 49 | 0 |
| BR61_TS194 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Activate – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | K | 91 | 079 (program_domain) | Financial Transaction Request | 43 | 0 |
| BR61_TS195 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Activate – Manual / Keyed | unconfirmed | yes | single-leg | K | 01 | 079 (program_domain) | Financial Transaction Request | 47 | 0 |
| BR61_TS196 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Activate – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | K | 82 | 079 (program_domain) | Financial Transaction Request | 43 | 0 |
| BR61_TS197 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Deactivate – Magnetic Stripe | unconfirmed | yes | single-leg | L | 02, 90 | 079 (program_domain) | Financial Transaction Request | 48 | 0 |
| BR61_TS198 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Deactivate – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | L | 91 | 079 (program_domain) | Financial Transaction Request | 42 | 0 |
| BR61_TS199 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Deactivate – Manual / Keyed | unconfirmed | yes | single-leg | L | 01 | 079 (program_domain) | Financial Transaction Request | 46 | 0 |
| BR61_TS200 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Deactivate – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | L | 82 | 079 (program_domain) | Financial Transaction Request | 42 | 0 |
| BR61_TS201 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Merge – Magnetic Stripe | unconfirmed | yes | single-leg | M | 02, 90 | 079 (program_domain) | Financial Transaction Request | 52 | 0 |
| BR61_TS202 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Merge – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | M | 91 | 079 (program_domain) | Financial Transaction Request | 46 | 0 |
| BR61_TS203 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Merge – Manual / Keyed | unconfirmed | yes | single-leg | M | 01 | 079 (program_domain) | Financial Transaction Request | 50 | 0 |
| BR61_TS204 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Merge – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | M | 82 | 079 (program_domain) | Financial Transaction Request | 46 | 0 |
| BR61_TS205 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Replace Card – Magnetic Stripe | unconfirmed | yes | single-leg | N | 02, 90 | 079 (program_domain) | Financial Transaction Request | 51 | 0 |
| BR61_TS206 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Replace Card – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | N | 91 | 079 (program_domain) | Financial Transaction Request | 45 | 0 |
| BR61_TS207 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Replace Card – Manual / Keyed | unconfirmed | yes | single-leg | N | 01 | 079 (program_domain) | Financial Transaction Request | 49 | 0 |
| BR61_TS208 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Replace Card – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | N | 82 | 079 (program_domain) | Financial Transaction Request | 45 | 0 |
| BR61_TS209 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Recharge Card – Magnetic Stripe | unconfirmed | yes | single-leg | Q | 02, 90 | 079 (program_domain) | Financial Transaction Request | 49 | 0 |
| BR61_TS210 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Recharge Card – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | Q | 91 | 079 (program_domain) | Financial Transaction Request | 43 | 0 |
| BR61_TS211 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Recharge Card – Manual / Keyed | unconfirmed | yes | single-leg | Q | 01 | 079 (program_domain) | Financial Transaction Request | 47 | 0 |
| BR61_TS212 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Recharge Card – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | Q | 82 | 079 (program_domain) | Financial Transaction Request | 43 | 0 |

### Multi-leg flows (follow-on scenarios and pre-authorized variants)

Each leg sends its own category's Transaction Type code for the merchant's terminal (attended POS / customer-activated). Flows the spec does not back are listed separately as BLOCKED.

**BR61_TS1 BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR61_TS2 BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR61_TS3 BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR61_TS4 BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR61_TS37 BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR61_TS38 BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR61_TS39 BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR61_TS40 BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR61_TS45 BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR61_TS46 BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR61_TS47 BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR61_TS48 BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR61_TS57 BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR61_TS58 BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR61_TS59 BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR61_TS60 BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR61_TS93 BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR61_TS94 BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR61_TS95 BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR61_TS96 BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR61_TS129 BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR61_TS130 BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR61_TS131 BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR61_TS132 BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR61_TS141 BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR61_TS142 BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR61_TS143 BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR61_TS144 BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR61_TS177 BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR61_TS178 BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR61_TS179 BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR61_TS180 BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

### Follow-on combinations (flow legs, not scenarios)

Reversal, time-out reversal, cancellation, void of a return and mail/phone reversal are steps of the original transaction's flow test cases (follow_on_leg_combinations.csv).

| Leg | Combination | Status | Usable flows | Blocked |
|---|---|---|---|---|
| BR61_LEG1 | Purchase Reversal – Magnetic Stripe | unconfirmed | 1 | 0 |
| BR61_LEG2 | Purchase Reversal – Contactless Magnetic Stripe | unconfirmed | 1 | 0 |
| BR61_LEG3 | Purchase Reversal – Manual / Keyed | unconfirmed | 1 | 0 |
| BR61_LEG4 | Purchase Reversal – Contactless Mobile Commerce Device | unconfirmed | 1 | 0 |
| BR61_LEG5 | Time-out Reversal – Magnetic Stripe | unconfirmed | 1 | 0 |
| BR61_LEG6 | Time-out Reversal – Contactless Magnetic Stripe | unconfirmed | 1 | 0 |
| BR61_LEG7 | Time-out Reversal – Manual / Keyed | unconfirmed | 1 | 0 |
| BR61_LEG8 | Time-out Reversal – Contactless Mobile Commerce Device | unconfirmed | 1 | 0 |
| BR61_LEG9 | Cancellation – Magnetic Stripe | unconfirmed | 1 | 0 |
| BR61_LEG10 | Cancellation – Contactless Magnetic Stripe | unconfirmed | 1 | 0 |
| BR61_LEG11 | Cancellation – Manual / Keyed | unconfirmed | 1 | 0 |
| BR61_LEG12 | Cancellation – Contactless Mobile Commerce Device | unconfirmed | 1 | 0 |

### Scenarios requiring SME confirmation

The spec neither states nor rules out these pairs; the scenario is kept and flagged.

| ID | Scenario | Open pair(s) |
|---|---|---|
| BR61_TS1 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR61_TS2 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS3 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS4 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS5 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Authorization Only – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR61_TS6 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Authorization Only – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS7 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Authorization Only – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS8 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Authorization Only – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS9 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Merchandise Return – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS10 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Merchandise Return – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS11 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Merchandise Return – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS12 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Merchandise Return – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS13 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Inquiry – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS14 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Inquiry – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS15 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Inquiry – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS16 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Inquiry – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS17 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Activate – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS18 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Activate – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS19 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Activate – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS20 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Activate – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS21 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Deactivate – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS22 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Deactivate – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS23 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Deactivate – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS24 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Deactivate – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS25 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Merge – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS26 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Merge – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS27 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Merge – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS28 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Merge – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS29 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Replace Card – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS30 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Replace Card – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS31 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Replace Card – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS32 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Replace Card – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS33 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Recharge Card – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS34 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Recharge Card – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS35 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Recharge Card – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS36 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Recharge Card – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS37 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR61_TS38 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS39 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS40 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS41 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Authorization Only – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR61_TS42 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Authorization Only – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS43 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Authorization Only – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS44 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Authorization Only – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS45 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR61_TS46 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS47 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS48 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS49 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Merchandise Return – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS50 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Merchandise Return – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS51 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Merchandise Return – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS52 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Merchandise Return – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS53 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Inquiry – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS54 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Inquiry – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS55 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Inquiry – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS56 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Inquiry – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS57 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR61_TS58 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS59 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS60 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS61 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Authorization Only – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR61_TS62 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Authorization Only – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS63 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Authorization Only – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS64 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Authorization Only – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS65 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Merchandise Return – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS66 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Merchandise Return – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS67 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Merchandise Return – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS68 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Merchandise Return – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS69 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Inquiry – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS70 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Inquiry – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS71 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Inquiry – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS72 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Inquiry – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS73 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Activate – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS74 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Activate – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS75 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Activate – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS76 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Activate – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS77 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Deactivate – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS78 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Deactivate – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS79 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Deactivate – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS80 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Deactivate – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS81 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Merge – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS82 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Merge – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS83 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Merge – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS84 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Merge – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS85 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Replace Card – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS86 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Replace Card – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS87 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Replace Card – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS88 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Replace Card – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS89 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Recharge Card – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS90 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Recharge Card – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS91 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Recharge Card – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS92 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Recharge Card – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS93 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR61_TS94 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS95 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS96 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS97 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Authorization Only – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR61_TS98 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Authorization Only – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS99 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Authorization Only – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS100 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Authorization Only – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS101 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Merchandise Return – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS102 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Merchandise Return – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS103 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Merchandise Return – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS104 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Merchandise Return – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS105 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Inquiry – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS106 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Inquiry – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS107 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Inquiry – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS108 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Inquiry – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS109 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Activate – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS110 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Activate – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS111 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Activate – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS112 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Activate – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS113 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Deactivate – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS114 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Deactivate – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS115 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Deactivate – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS116 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Deactivate – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS117 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Merge – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS118 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Merge – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS119 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Merge – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS120 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Merge – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS121 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Replace Card – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS122 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Replace Card – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS123 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Replace Card – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS124 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Replace Card – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS125 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Recharge Card – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS126 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Recharge Card – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS127 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Recharge Card – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS128 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Recharge Card – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS129 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR61_TS130 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS131 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS132 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS133 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Authorization Only – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR61_TS134 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Authorization Only – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS135 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Authorization Only – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS136 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Authorization Only – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS137 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Merchandise Return – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS138 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Merchandise Return – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS139 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Merchandise Return – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS140 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Merchandise Return – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS141 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR61_TS142 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS143 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS144 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS145 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Authorization Only – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR61_TS146 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Authorization Only – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS147 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Authorization Only – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS148 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Authorization Only – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS149 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Merchandise Return – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS150 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Merchandise Return – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS151 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Merchandise Return – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS152 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Merchandise Return – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS153 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Inquiry – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS154 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Inquiry – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS155 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Inquiry – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS156 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Inquiry – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS157 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Activate – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS158 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Activate – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS159 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Activate – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS160 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Activate – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS161 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Deactivate – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS162 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Deactivate – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS163 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Deactivate – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS164 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Deactivate – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS165 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Merge – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS166 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Merge – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS167 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Merge – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS168 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Merge – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS169 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Replace Card – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS170 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Replace Card – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS171 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Replace Card – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS172 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Replace Card – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS173 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Recharge Card – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS174 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Recharge Card – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS175 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Recharge Card – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS176 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Recharge Card – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS177 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR61_TS178 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS179 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS180 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS181 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Authorization Only – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR61_TS182 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Authorization Only – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS183 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Authorization Only – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS184 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Authorization Only – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS185 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Merchandise Return – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS186 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Merchandise Return – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS187 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Merchandise Return – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS188 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Merchandise Return – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS189 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Inquiry – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS190 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Inquiry – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS191 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Inquiry – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS192 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Inquiry – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS193 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Activate – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS194 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Activate – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS195 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Activate – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS196 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Activate – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS197 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Deactivate – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS198 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Deactivate – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS199 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Deactivate – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS200 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Deactivate – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS201 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Merge – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS202 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Merge – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS203 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Merge – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS204 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Balance Merge – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS205 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Replace Card – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS206 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Replace Card – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS207 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Replace Card – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS208 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Replace Card – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS209 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Recharge Card – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS210 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Recharge Card – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS211 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Recharge Card – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR61_TS212 | BUYPASS ATL105 First Data Standard Gift Card Stored Value Recharge Card – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |

### Excluded combinations (not scenarios)

| Combination | Blocking pair | Evidence |
|---|---|---|
| ATL105 First Data Standard Gift Card Stored Value EMV Contact Chip Purchase/Capture | entry_mode EMV_CONTACT (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 First Data Standard Gift Card Stored Value EMV Contactless Chip Purchase/Capture | entry_mode EMV_CONTACTLESS (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 First Data Standard Gift Card Stored Value Chip Fallback Purchase/Capture | entry_mode EMV_FALLBACK (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 First Data Standard Gift Card Stored Value Credential on File Purchase/Capture | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 First Data Standard Gift Card Stored Value EMV Contact Chip Mail/Phone Purchase | Stored Value x Mail/Phone Purchase; Mail/Phone Purchase x EMV Contact Chip | p.128 "Not in the list: The following point-of-sale transactions are supported for SVC processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 First Data Standard Gift Card Stored Value EMV Contactless Chip Mail/Phone Purchase | Stored Value x Mail/Phone Purchase; Mail/Phone Purchase x EMV Contactless Chip | p.128 "Not in the list: The following point-of-sale transactions are supported for SVC processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 First Data Standard Gift Card Stored Value Magnetic Stripe Mail/Phone Purchase | Stored Value x Mail/Phone Purchase; Mail/Phone Purchase x Magnetic Stripe | p.128 "Not in the list: The following point-of-sale transactions are supported for SVC processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 First Data Standard Gift Card Stored Value Contactless Magnetic Stripe Mail/Phone Purchase | Stored Value x Mail/Phone Purchase; Mail/Phone Purchase x Contactless Magnetic Stripe | p.128 "Not in the list: The following point-of-sale transactions are supported for SVC processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 First Data Standard Gift Card Stored Value Manual / Keyed Mail/Phone Purchase | Stored Value x Mail/Phone Purchase | p.128 "Not in the list: The following point-of-sale transactions are supported for SVC processing:" |
| ATL105 First Data Standard Gift Card Stored Value Chip Fallback Mail/Phone Purchase | Stored Value x Mail/Phone Purchase; Mail/Phone Purchase x Chip Fallback | p.128 "Not in the list: The following point-of-sale transactions are supported for SVC processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 First Data Standard Gift Card Stored Value Credential on File Mail/Phone Purchase | Stored Value x Mail/Phone Purchase | p.128 "Not in the list: The following point-of-sale transactions are supported for SVC processing:" |
| ATL105 First Data Standard Gift Card Stored Value Contactless Mobile Commerce Device Mail/Phone Purchase | Stored Value x Mail/Phone Purchase; Mail/Phone Purchase x Contactless Mobile Commerce Device | p.128 "Not in the list: The following point-of-sale transactions are supported for SVC processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 First Data Standard Gift Card Stored Value EMV Contact Chip Authorization Only | entry_mode EMV_CONTACT (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 First Data Standard Gift Card Stored Value EMV Contactless Chip Authorization Only | entry_mode EMV_CONTACTLESS (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 First Data Standard Gift Card Stored Value Chip Fallback Authorization Only | entry_mode EMV_FALLBACK (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 First Data Standard Gift Card Stored Value Credential on File Authorization Only | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 First Data Standard Gift Card Stored Value EMV Contact Chip Mail/Phone Authorization Only | Stored Value x Mail/Phone Authorization Only; Mail/Phone Authorization Only x EMV Contact Chip | p.128 "Not in the list: The following point-of-sale transactions are supported for SVC processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 First Data Standard Gift Card Stored Value EMV Contactless Chip Mail/Phone Authorization Only | Stored Value x Mail/Phone Authorization Only; Mail/Phone Authorization Only x EMV Contactless Chip | p.128 "Not in the list: The following point-of-sale transactions are supported for SVC processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 First Data Standard Gift Card Stored Value Magnetic Stripe Mail/Phone Authorization Only | Stored Value x Mail/Phone Authorization Only; Mail/Phone Authorization Only x Magnetic Stripe | p.128 "Not in the list: The following point-of-sale transactions are supported for SVC processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 First Data Standard Gift Card Stored Value Contactless Magnetic Stripe Mail/Phone Authorization Only | Stored Value x Mail/Phone Authorization Only; Mail/Phone Authorization Only x Contactless Magnetic Stripe | p.128 "Not in the list: The following point-of-sale transactions are supported for SVC processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 First Data Standard Gift Card Stored Value Manual / Keyed Mail/Phone Authorization Only | Stored Value x Mail/Phone Authorization Only | p.128 "Not in the list: The following point-of-sale transactions are supported for SVC processing:" |
| ATL105 First Data Standard Gift Card Stored Value Chip Fallback Mail/Phone Authorization Only | Stored Value x Mail/Phone Authorization Only; Mail/Phone Authorization Only x Chip Fallback | p.128 "Not in the list: The following point-of-sale transactions are supported for SVC processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 First Data Standard Gift Card Stored Value Credential on File Mail/Phone Authorization Only | Stored Value x Mail/Phone Authorization Only | p.128 "Not in the list: The following point-of-sale transactions are supported for SVC processing:" |
| ATL105 First Data Standard Gift Card Stored Value Contactless Mobile Commerce Device Mail/Phone Authorization Only | Stored Value x Mail/Phone Authorization Only; Mail/Phone Authorization Only x Contactless Mobile Commerce Device | p.128 "Not in the list: The following point-of-sale transactions are supported for SVC processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 First Data Standard Gift Card Stored Value EMV Contact Chip Merchandise Return | entry_mode EMV_CONTACT (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 First Data Standard Gift Card Stored Value EMV Contactless Chip Merchandise Return | entry_mode EMV_CONTACTLESS (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 First Data Standard Gift Card Stored Value Chip Fallback Merchandise Return | entry_mode EMV_FALLBACK (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 First Data Standard Gift Card Stored Value Credential on File Merchandise Return | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 First Data Standard Gift Card Stored Value EMV Contact Chip Void of a Merchandise Return | Stored Value x Void of a Merchandise Return | p.128 "Not in the list: The following point-of-sale transactions are supported for SVC processing:" |
| ATL105 First Data Standard Gift Card Stored Value EMV Contactless Chip Void of a Merchandise Return | Stored Value x Void of a Merchandise Return | p.128 "Not in the list: The following point-of-sale transactions are supported for SVC processing:" |
| ATL105 First Data Standard Gift Card Stored Value Magnetic Stripe Void of a Merchandise Return | Stored Value x Void of a Merchandise Return | p.128 "Not in the list: The following point-of-sale transactions are supported for SVC processing:" |
| ATL105 First Data Standard Gift Card Stored Value Contactless Magnetic Stripe Void of a Merchandise Return | Stored Value x Void of a Merchandise Return | p.128 "Not in the list: The following point-of-sale transactions are supported for SVC processing:" |
| ATL105 First Data Standard Gift Card Stored Value Manual / Keyed Void of a Merchandise Return | Stored Value x Void of a Merchandise Return | p.128 "Not in the list: The following point-of-sale transactions are supported for SVC processing:" |
| ATL105 First Data Standard Gift Card Stored Value Chip Fallback Void of a Merchandise Return | Stored Value x Void of a Merchandise Return | p.128 "Not in the list: The following point-of-sale transactions are supported for SVC processing:" |
| ATL105 First Data Standard Gift Card Stored Value Credential on File Void of a Merchandise Return | Stored Value x Void of a Merchandise Return | p.128 "Not in the list: The following point-of-sale transactions are supported for SVC processing:" |
| ATL105 First Data Standard Gift Card Stored Value Contactless Mobile Commerce Device Void of a Merchandise Return | Stored Value x Void of a Merchandise Return | p.128 "Not in the list: The following point-of-sale transactions are supported for SVC processing:" |
| ATL105 First Data Standard Gift Card Stored Value EMV Contact Chip Purchase Reversal | entry_mode EMV_CONTACT (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 First Data Standard Gift Card Stored Value EMV Contactless Chip Purchase Reversal | entry_mode EMV_CONTACTLESS (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 First Data Standard Gift Card Stored Value Chip Fallback Purchase Reversal | entry_mode EMV_FALLBACK (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 First Data Standard Gift Card Stored Value Credential on File Purchase Reversal | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 First Data Standard Gift Card Stored Value EMV Contact Chip Mail/Phone Reversal | Stored Value x Mail/Phone Reversal; Mail/Phone Reversal x EMV Contact Chip | p.128 "Not in the list: The following point-of-sale transactions are supported for SVC processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 First Data Standard Gift Card Stored Value EMV Contactless Chip Mail/Phone Reversal | Stored Value x Mail/Phone Reversal; Mail/Phone Reversal x EMV Contactless Chip | p.128 "Not in the list: The following point-of-sale transactions are supported for SVC processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 First Data Standard Gift Card Stored Value Magnetic Stripe Mail/Phone Reversal | Stored Value x Mail/Phone Reversal; Mail/Phone Reversal x Magnetic Stripe | p.128 "Not in the list: The following point-of-sale transactions are supported for SVC processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 First Data Standard Gift Card Stored Value Contactless Magnetic Stripe Mail/Phone Reversal | Stored Value x Mail/Phone Reversal; Mail/Phone Reversal x Contactless Magnetic Stripe | p.128 "Not in the list: The following point-of-sale transactions are supported for SVC processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 First Data Standard Gift Card Stored Value Manual / Keyed Mail/Phone Reversal | Stored Value x Mail/Phone Reversal | p.128 "Not in the list: The following point-of-sale transactions are supported for SVC processing:" |
| ATL105 First Data Standard Gift Card Stored Value Chip Fallback Mail/Phone Reversal | Stored Value x Mail/Phone Reversal; Mail/Phone Reversal x Chip Fallback | p.128 "Not in the list: The following point-of-sale transactions are supported for SVC processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 First Data Standard Gift Card Stored Value Credential on File Mail/Phone Reversal | Stored Value x Mail/Phone Reversal | p.128 "Not in the list: The following point-of-sale transactions are supported for SVC processing:" |
| ATL105 First Data Standard Gift Card Stored Value Contactless Mobile Commerce Device Mail/Phone Reversal | Stored Value x Mail/Phone Reversal; Mail/Phone Reversal x Contactless Mobile Commerce Device | p.128 "Not in the list: The following point-of-sale transactions are supported for SVC processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 First Data Standard Gift Card Stored Value EMV Contact Chip Time-out Reversal | entry_mode EMV_CONTACT (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 First Data Standard Gift Card Stored Value EMV Contactless Chip Time-out Reversal | entry_mode EMV_CONTACTLESS (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 First Data Standard Gift Card Stored Value Chip Fallback Time-out Reversal | entry_mode EMV_FALLBACK (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 First Data Standard Gift Card Stored Value Credential on File Time-out Reversal | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 First Data Standard Gift Card Stored Value EMV Contact Chip Cancellation | entry_mode EMV_CONTACT (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 First Data Standard Gift Card Stored Value EMV Contactless Chip Cancellation | entry_mode EMV_CONTACTLESS (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 First Data Standard Gift Card Stored Value Chip Fallback Cancellation | entry_mode EMV_FALLBACK (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 First Data Standard Gift Card Stored Value Credential on File Cancellation | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 First Data Standard Gift Card Stored Value EMV Contact Chip Balance Inquiry | entry_mode EMV_CONTACT (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 First Data Standard Gift Card Stored Value EMV Contactless Chip Balance Inquiry | entry_mode EMV_CONTACTLESS (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 First Data Standard Gift Card Stored Value Chip Fallback Balance Inquiry | entry_mode EMV_FALLBACK (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 First Data Standard Gift Card Stored Value Credential on File Balance Inquiry | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 First Data Standard Gift Card Stored Value EMV Contact Chip Account Verification | Stored Value x Account Verification; Account Verification x EMV Contact Chip | p.128 "Not in the list: The following point-of-sale transactions are supported for SVC processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 First Data Standard Gift Card Stored Value EMV Contactless Chip Account Verification | Stored Value x Account Verification; Account Verification x EMV Contactless Chip | p.128 "Not in the list: The following point-of-sale transactions are supported for SVC processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 First Data Standard Gift Card Stored Value Magnetic Stripe Account Verification | Stored Value x Account Verification | p.128 "Not in the list: The following point-of-sale transactions are supported for SVC processing:" |
| ATL105 First Data Standard Gift Card Stored Value Contactless Magnetic Stripe Account Verification | Stored Value x Account Verification | p.128 "Not in the list: The following point-of-sale transactions are supported for SVC processing:" |
| ATL105 First Data Standard Gift Card Stored Value Manual / Keyed Account Verification | Stored Value x Account Verification | p.128 "Not in the list: The following point-of-sale transactions are supported for SVC processing:" |
| ATL105 First Data Standard Gift Card Stored Value Chip Fallback Account Verification | Stored Value x Account Verification | p.128 "Not in the list: The following point-of-sale transactions are supported for SVC processing:" |
| ATL105 First Data Standard Gift Card Stored Value Credential on File Account Verification | Stored Value x Account Verification | p.128 "Not in the list: The following point-of-sale transactions are supported for SVC processing:" |
| ATL105 First Data Standard Gift Card Stored Value Contactless Mobile Commerce Device Account Verification | Stored Value x Account Verification | p.128 "Not in the list: The following point-of-sale transactions are supported for SVC processing:" |
| ATL105 First Data Standard Gift Card Stored Value EMV Contact Chip Token Registration | Stored Value x Token Registration; Token Registration x EMV Contact Chip | p.128 "Not in the list: The following point-of-sale transactions are supported for SVC processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 First Data Standard Gift Card Stored Value EMV Contactless Chip Token Registration | Stored Value x Token Registration; Token Registration x EMV Contactless Chip | p.128 "Not in the list: The following point-of-sale transactions are supported for SVC processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 First Data Standard Gift Card Stored Value Magnetic Stripe Token Registration | Stored Value x Token Registration | p.128 "Not in the list: The following point-of-sale transactions are supported for SVC processing:" |
| ATL105 First Data Standard Gift Card Stored Value Contactless Magnetic Stripe Token Registration | Stored Value x Token Registration | p.128 "Not in the list: The following point-of-sale transactions are supported for SVC processing:" |
| ATL105 First Data Standard Gift Card Stored Value Manual / Keyed Token Registration | Stored Value x Token Registration | p.128 "Not in the list: The following point-of-sale transactions are supported for SVC processing:" |
| ATL105 First Data Standard Gift Card Stored Value Chip Fallback Token Registration | Stored Value x Token Registration | p.128 "Not in the list: The following point-of-sale transactions are supported for SVC processing:" |
| ATL105 First Data Standard Gift Card Stored Value Credential on File Token Registration | Stored Value x Token Registration | p.128 "Not in the list: The following point-of-sale transactions are supported for SVC processing:" |
| ATL105 First Data Standard Gift Card Stored Value Contactless Mobile Commerce Device Token Registration | Stored Value x Token Registration | p.128 "Not in the list: The following point-of-sale transactions are supported for SVC processing:" |
| ATL105 First Data Standard Gift Card Stored Value EMV Contact Chip Activate | Activate x EMV Contact Chip | p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 First Data Standard Gift Card Stored Value EMV Contactless Chip Activate | Activate x EMV Contactless Chip | p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 First Data Standard Gift Card Stored Value Chip Fallback Activate | entry_mode EMV_FALLBACK (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 First Data Standard Gift Card Stored Value Credential on File Activate | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 First Data Standard Gift Card Stored Value EMV Contact Chip Deactivate | Deactivate x EMV Contact Chip | p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 First Data Standard Gift Card Stored Value EMV Contactless Chip Deactivate | Deactivate x EMV Contactless Chip | p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 First Data Standard Gift Card Stored Value Chip Fallback Deactivate | entry_mode EMV_FALLBACK (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 First Data Standard Gift Card Stored Value Credential on File Deactivate | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 First Data Standard Gift Card Stored Value EMV Contact Chip Balance Merge | Balance Merge x EMV Contact Chip | p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 First Data Standard Gift Card Stored Value EMV Contactless Chip Balance Merge | Balance Merge x EMV Contactless Chip | p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 First Data Standard Gift Card Stored Value Chip Fallback Balance Merge | entry_mode EMV_FALLBACK (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 First Data Standard Gift Card Stored Value Credential on File Balance Merge | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 First Data Standard Gift Card Stored Value EMV Contact Chip Replace Card | Replace Card x EMV Contact Chip | p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 First Data Standard Gift Card Stored Value EMV Contactless Chip Replace Card | Replace Card x EMV Contactless Chip | p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 First Data Standard Gift Card Stored Value Chip Fallback Replace Card | entry_mode EMV_FALLBACK (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 First Data Standard Gift Card Stored Value Credential on File Replace Card | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 First Data Standard Gift Card Stored Value EMV Contact Chip Recharge Card | Recharge Card x EMV Contact Chip | p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 First Data Standard Gift Card Stored Value EMV Contactless Chip Recharge Card | Recharge Card x EMV Contactless Chip | p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 First Data Standard Gift Card Stored Value Chip Fallback Recharge Card | entry_mode EMV_FALLBACK (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 First Data Standard Gift Card Stored Value Credential on File Recharge Card | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 First Data Standard Gift Card Stored Value EMV Contact Chip RBC Loyalty Lookup | Stored Value x RBC Loyalty Lookup; RBC Loyalty Lookup x EMV Contact Chip | p.128 "Not in the list: The following point-of-sale transactions are supported for SVC processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 First Data Standard Gift Card Stored Value EMV Contactless Chip RBC Loyalty Lookup | Stored Value x RBC Loyalty Lookup; RBC Loyalty Lookup x EMV Contactless Chip | p.128 "Not in the list: The following point-of-sale transactions are supported for SVC processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 First Data Standard Gift Card Stored Value Magnetic Stripe RBC Loyalty Lookup | Stored Value x RBC Loyalty Lookup | p.128 "Not in the list: The following point-of-sale transactions are supported for SVC processing:" |
| ATL105 First Data Standard Gift Card Stored Value Contactless Magnetic Stripe RBC Loyalty Lookup | Stored Value x RBC Loyalty Lookup | p.128 "Not in the list: The following point-of-sale transactions are supported for SVC processing:" |
| ATL105 First Data Standard Gift Card Stored Value Manual / Keyed RBC Loyalty Lookup | Stored Value x RBC Loyalty Lookup | p.128 "Not in the list: The following point-of-sale transactions are supported for SVC processing:" |
| ATL105 First Data Standard Gift Card Stored Value Chip Fallback RBC Loyalty Lookup | Stored Value x RBC Loyalty Lookup | p.128 "Not in the list: The following point-of-sale transactions are supported for SVC processing:" |
| ATL105 First Data Standard Gift Card Stored Value Credential on File RBC Loyalty Lookup | Stored Value x RBC Loyalty Lookup | p.128 "Not in the list: The following point-of-sale transactions are supported for SVC processing:" |
| ATL105 First Data Standard Gift Card Stored Value Contactless Mobile Commerce Device RBC Loyalty Lookup | Stored Value x RBC Loyalty Lookup | p.128 "Not in the list: The following point-of-sale transactions are supported for SVC processing:" |
| ATL105 First Data Standard Gift Card Stored Value EMV Contact Chip Loyalty Advice Function | Stored Value x Loyalty Advice Function; Loyalty Advice Function x EMV Contact Chip | p.128 "Not in the list: The following point-of-sale transactions are supported for SVC processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 First Data Standard Gift Card Stored Value EMV Contactless Chip Loyalty Advice Function | Stored Value x Loyalty Advice Function; Loyalty Advice Function x EMV Contactless Chip | p.128 "Not in the list: The following point-of-sale transactions are supported for SVC processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 First Data Standard Gift Card Stored Value Magnetic Stripe Loyalty Advice Function | Stored Value x Loyalty Advice Function | p.128 "Not in the list: The following point-of-sale transactions are supported for SVC processing:" |
| ATL105 First Data Standard Gift Card Stored Value Contactless Magnetic Stripe Loyalty Advice Function | Stored Value x Loyalty Advice Function | p.128 "Not in the list: The following point-of-sale transactions are supported for SVC processing:" |
| ATL105 First Data Standard Gift Card Stored Value Manual / Keyed Loyalty Advice Function | Stored Value x Loyalty Advice Function | p.128 "Not in the list: The following point-of-sale transactions are supported for SVC processing:" |
| ATL105 First Data Standard Gift Card Stored Value Chip Fallback Loyalty Advice Function | Stored Value x Loyalty Advice Function | p.128 "Not in the list: The following point-of-sale transactions are supported for SVC processing:" |
| ATL105 First Data Standard Gift Card Stored Value Credential on File Loyalty Advice Function | Stored Value x Loyalty Advice Function | p.128 "Not in the list: The following point-of-sale transactions are supported for SVC processing:" |
| ATL105 First Data Standard Gift Card Stored Value Contactless Mobile Commerce Device Loyalty Advice Function | Stored Value x Loyalty Advice Function | p.128 "Not in the list: The following point-of-sale transactions are supported for SVC processing:" |

### Spec citations behind these scenarios

-  p.512 (Appendix C): "55 First Data Standard Gift Card Stored value/Gift"
- SRC-ATL105-PDF-001 p.81 (anchored:A-SALE-PREAUTH-TRACK): "If a Pre-Auth transaction is approved offline, the full track data must be sent. Also if a Sale transaction is approved offline, the full track data must be sent"
- SRC-ATL105-PDF-001 p.128 (10.7.3 Supported Transaction Types): "The following point-of-sale transactions are supported for SVC processing: ... Activation"
- SRC-ATL105-PDF-001 p.128 (10.7.3 Supported Transaction Types): "The following point-of-sale transactions are supported for SVC processing: ... Authorization Only"
- SRC-ATL105-PDF-001 p.128 (10.7.3 Supported Transaction Types): "The following point-of-sale transactions are supported for SVC processing: ... Balance Inquiry"
- SRC-ATL105-PDF-001 p.128 (10.7.3 Supported Transaction Types): "The following point-of-sale transactions are supported for SVC processing: ... Balance Merge"
- SRC-ATL105-PDF-001 p.128 (10.7.3 Supported Transaction Types): "The following point-of-sale transactions are supported for SVC processing: ... Deactivation"
- SRC-ATL105-PDF-001 p.128 (10.7.3 Supported Transaction Types): "The following point-of-sale transactions are supported for SVC processing: ... Merchandise Return"
- SRC-ATL105-PDF-001 p.128 (10.7.3 Supported Transaction Types): "The following point-of-sale transactions are supported for SVC processing: ... Purchase/Capture"
- SRC-ATL105-PDF-001 p.128 (10.7.3 Supported Transaction Types): "The following point-of-sale transactions are supported for SVC processing: ... Recharge/Issue Card"
- SRC-ATL105-PDF-001 p.128 (10.7.3 Supported Transaction Types): "The following point-of-sale transactions are supported for SVC processing: ... Replace Card"

