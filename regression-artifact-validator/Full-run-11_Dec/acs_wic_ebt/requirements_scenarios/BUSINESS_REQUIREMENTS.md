# Business Requirements - full-atl105

Selection: **platform=BUYPASS, spec=ATL105**. A Business Requirement (BR) is one Platform x Spec x Network x Card Program inside the selection; every spec-evaluated original transaction category x entry mode under it is a Scenario. Follow-on categories are flow legs.

- Dimension mapping status: **candidate** (not SME-approved; built with --allow-unapproved)
- Mapping built from the current knowledge base: **True**
- Validation: **passed**
- Built: 2026-12-10T15:25:09.252984+00:00

| BR | Name | Spec | Scenarios | valid | valid (conditional) | requires SME | multi-leg | with gaps | excluded | supporting rules |
|---|---|---|---|---|---|---|---|---|---|---|
| BR87 | BUYPASS ATL105 ACS WIC EBT | ATL105 2026-5 | 16 | 0 | 0 | 16 | 0 | 0 | 128 | 73 |

## BR87. BUYPASS ATL105 ACS WIC EBT

`BR-8BE43F6B` - status **built**

Programs: EBT 16. Transaction categories: 4. Entry modes: 4. Scenarios with a pre-authorized variant: 4.

### Scenarios

| ID | Scenario | Status | SME | Kind | Txn type | Entry mode | Card type | Message | Rules | Gaps |
|---|---|---|---|---|---|---|---|---|---|---|
| BR87_TS1 | BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 086 (capability_identity) | Financial Transaction Request | 59 | 0 |
| BR87_TS2 | BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 086 (capability_identity) | Financial Transaction Request | 55 | 0 |
| BR87_TS3 | BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 086 (capability_identity) | Financial Transaction Request | 56 | 0 |
| BR87_TS4 | BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 086 (capability_identity) | Financial Transaction Request | 55 | 0 |
| BR87_TS5 | BUYPASS ATL105 ACS WIC EBT Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 086 (capability_identity) | Financial Transaction Request | 63 | 0 |
| BR87_TS6 | BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 086 (capability_identity) | Financial Transaction Request | 59 | 0 |
| BR87_TS7 | BUYPASS ATL105 ACS WIC EBT Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 | 086 (capability_identity) | Financial Transaction Request | 61 | 0 |
| BR87_TS8 | BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 086 (capability_identity) | Financial Transaction Request | 59 | 0 |
| BR87_TS9 | BUYPASS ATL105 ACS WIC EBT Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 086 (capability_identity) | Financial Transaction Request | 58 | 0 |
| BR87_TS10 | BUYPASS ATL105 ACS WIC EBT Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 086 (capability_identity) | Financial Transaction Request | 54 | 0 |
| BR87_TS11 | BUYPASS ATL105 ACS WIC EBT Merchandise Return – Manual / Keyed | unconfirmed | yes | single-leg | 7 | 01 | 086 (capability_identity) | Financial Transaction Request | 55 | 0 |
| BR87_TS12 | BUYPASS ATL105 ACS WIC EBT Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 086 (capability_identity) | Financial Transaction Request | 54 | 0 |
| BR87_TS13 | BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Magnetic Stripe | unconfirmed | yes | single-leg | E | 02, 90 | 086 (capability_identity) | Financial Transaction Request | 56 | 0 |
| BR87_TS14 | BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | E | 91 | 086 (capability_identity) | Financial Transaction Request | 52 | 0 |
| BR87_TS15 | BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Manual / Keyed | unconfirmed | yes | single-leg | E | 01 | 086 (capability_identity) | Financial Transaction Request | 53 | 0 |
| BR87_TS16 | BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | E | 82 | 086 (capability_identity) | Financial Transaction Request | 52 | 0 |
| BR87_TS17 | BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 086 (capability_identity) | Financial Transaction Request | 59 | 0 |
| BR87_TS18 | BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 086 (capability_identity) | Financial Transaction Request | 55 | 0 |
| BR87_TS19 | BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 086 (capability_identity) | Financial Transaction Request | 56 | 0 |
| BR87_TS20 | BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 086 (capability_identity) | Financial Transaction Request | 55 | 0 |
| BR87_TS21 | BUYPASS ATL105 ACS WIC EBT Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 086 (capability_identity) | Financial Transaction Request | 63 | 0 |
| BR87_TS22 | BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 086 (capability_identity) | Financial Transaction Request | 59 | 0 |
| BR87_TS23 | BUYPASS ATL105 ACS WIC EBT Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 | 086 (capability_identity) | Financial Transaction Request | 61 | 0 |
| BR87_TS24 | BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 086 (capability_identity) | Financial Transaction Request | 59 | 0 |
| BR87_TS25 | BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 086 (capability_identity) | Financial Transaction Request | 59 | 0 |
| BR87_TS26 | BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 086 (capability_identity) | Financial Transaction Request | 55 | 0 |
| BR87_TS27 | BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 086 (capability_identity) | Financial Transaction Request | 56 | 0 |
| BR87_TS28 | BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 086 (capability_identity) | Financial Transaction Request | 55 | 0 |
| BR87_TS29 | BUYPASS ATL105 ACS WIC EBT Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 086 (capability_identity) | Financial Transaction Request | 58 | 0 |
| BR87_TS30 | BUYPASS ATL105 ACS WIC EBT Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 086 (capability_identity) | Financial Transaction Request | 54 | 0 |
| BR87_TS31 | BUYPASS ATL105 ACS WIC EBT Merchandise Return – Manual / Keyed | unconfirmed | yes | single-leg | 7 | 01 | 086 (capability_identity) | Financial Transaction Request | 55 | 0 |
| BR87_TS32 | BUYPASS ATL105 ACS WIC EBT Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 086 (capability_identity) | Financial Transaction Request | 54 | 0 |
| BR87_TS33 | BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Magnetic Stripe | unconfirmed | yes | single-leg | E | 02, 90 | 086 (capability_identity) | Financial Transaction Request | 56 | 0 |
| BR87_TS34 | BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | E | 91 | 086 (capability_identity) | Financial Transaction Request | 52 | 0 |
| BR87_TS35 | BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Manual / Keyed | unconfirmed | yes | single-leg | E | 01 | 086 (capability_identity) | Financial Transaction Request | 53 | 0 |
| BR87_TS36 | BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | E | 82 | 086 (capability_identity) | Financial Transaction Request | 52 | 0 |
| BR87_TS37 | BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 086 (capability_identity) | Financial Transaction Request | 59 | 0 |
| BR87_TS38 | BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 086 (capability_identity) | Financial Transaction Request | 55 | 0 |
| BR87_TS39 | BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 086 (capability_identity) | Financial Transaction Request | 56 | 0 |
| BR87_TS40 | BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 086 (capability_identity) | Financial Transaction Request | 55 | 0 |
| BR87_TS41 | BUYPASS ATL105 ACS WIC EBT Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 086 (capability_identity) | Financial Transaction Request | 63 | 0 |
| BR87_TS42 | BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 086 (capability_identity) | Financial Transaction Request | 59 | 0 |
| BR87_TS43 | BUYPASS ATL105 ACS WIC EBT Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 | 086 (capability_identity) | Financial Transaction Request | 61 | 0 |
| BR87_TS44 | BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 086 (capability_identity) | Financial Transaction Request | 59 | 0 |
| BR87_TS45 | BUYPASS ATL105 ACS WIC EBT Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 086 (capability_identity) | Financial Transaction Request | 58 | 0 |
| BR87_TS46 | BUYPASS ATL105 ACS WIC EBT Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 086 (capability_identity) | Financial Transaction Request | 54 | 0 |
| BR87_TS47 | BUYPASS ATL105 ACS WIC EBT Merchandise Return – Manual / Keyed | unconfirmed | yes | single-leg | 7 | 01 | 086 (capability_identity) | Financial Transaction Request | 55 | 0 |
| BR87_TS48 | BUYPASS ATL105 ACS WIC EBT Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 086 (capability_identity) | Financial Transaction Request | 54 | 0 |
| BR87_TS49 | BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Magnetic Stripe | unconfirmed | yes | single-leg | E | 02, 90 | 086 (capability_identity) | Financial Transaction Request | 56 | 0 |
| BR87_TS50 | BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | E | 91 | 086 (capability_identity) | Financial Transaction Request | 52 | 0 |
| BR87_TS51 | BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Manual / Keyed | unconfirmed | yes | single-leg | E | 01 | 086 (capability_identity) | Financial Transaction Request | 53 | 0 |
| BR87_TS52 | BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | E | 82 | 086 (capability_identity) | Financial Transaction Request | 52 | 0 |
| BR87_TS53 | BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 086 (capability_identity) | Financial Transaction Request | 59 | 0 |
| BR87_TS54 | BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 086 (capability_identity) | Financial Transaction Request | 55 | 0 |
| BR87_TS55 | BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 086 (capability_identity) | Financial Transaction Request | 56 | 0 |
| BR87_TS56 | BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 086 (capability_identity) | Financial Transaction Request | 55 | 0 |
| BR87_TS57 | BUYPASS ATL105 ACS WIC EBT Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 086 (capability_identity) | Financial Transaction Request | 63 | 0 |
| BR87_TS58 | BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 086 (capability_identity) | Financial Transaction Request | 59 | 0 |
| BR87_TS59 | BUYPASS ATL105 ACS WIC EBT Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 | 086 (capability_identity) | Financial Transaction Request | 61 | 0 |
| BR87_TS60 | BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 086 (capability_identity) | Financial Transaction Request | 59 | 0 |
| BR87_TS61 | BUYPASS ATL105 ACS WIC EBT Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 086 (capability_identity) | Financial Transaction Request | 58 | 0 |
| BR87_TS62 | BUYPASS ATL105 ACS WIC EBT Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 086 (capability_identity) | Financial Transaction Request | 54 | 0 |
| BR87_TS63 | BUYPASS ATL105 ACS WIC EBT Merchandise Return – Manual / Keyed | unconfirmed | yes | single-leg | 7 | 01 | 086 (capability_identity) | Financial Transaction Request | 55 | 0 |
| BR87_TS64 | BUYPASS ATL105 ACS WIC EBT Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 086 (capability_identity) | Financial Transaction Request | 54 | 0 |
| BR87_TS65 | BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Magnetic Stripe | unconfirmed | yes | single-leg | E | 02, 90 | 086 (capability_identity) | Financial Transaction Request | 56 | 0 |
| BR87_TS66 | BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | E | 91 | 086 (capability_identity) | Financial Transaction Request | 52 | 0 |
| BR87_TS67 | BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Manual / Keyed | unconfirmed | yes | single-leg | E | 01 | 086 (capability_identity) | Financial Transaction Request | 53 | 0 |
| BR87_TS68 | BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | E | 82 | 086 (capability_identity) | Financial Transaction Request | 52 | 0 |
| BR87_TS69 | BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 086 (capability_identity) | Financial Transaction Request | 59 | 0 |
| BR87_TS70 | BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 086 (capability_identity) | Financial Transaction Request | 55 | 0 |
| BR87_TS71 | BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 086 (capability_identity) | Financial Transaction Request | 56 | 0 |
| BR87_TS72 | BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 086 (capability_identity) | Financial Transaction Request | 55 | 0 |
| BR87_TS73 | BUYPASS ATL105 ACS WIC EBT Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 086 (capability_identity) | Financial Transaction Request | 63 | 0 |
| BR87_TS74 | BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 086 (capability_identity) | Financial Transaction Request | 59 | 0 |
| BR87_TS75 | BUYPASS ATL105 ACS WIC EBT Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 | 086 (capability_identity) | Financial Transaction Request | 61 | 0 |
| BR87_TS76 | BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 086 (capability_identity) | Financial Transaction Request | 59 | 0 |
| BR87_TS77 | BUYPASS ATL105 ACS WIC EBT Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 086 (capability_identity) | Financial Transaction Request | 58 | 0 |
| BR87_TS78 | BUYPASS ATL105 ACS WIC EBT Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 086 (capability_identity) | Financial Transaction Request | 54 | 0 |
| BR87_TS79 | BUYPASS ATL105 ACS WIC EBT Merchandise Return – Manual / Keyed | unconfirmed | yes | single-leg | 7 | 01 | 086 (capability_identity) | Financial Transaction Request | 55 | 0 |
| BR87_TS80 | BUYPASS ATL105 ACS WIC EBT Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 086 (capability_identity) | Financial Transaction Request | 54 | 0 |
| BR87_TS81 | BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 086 (capability_identity) | Financial Transaction Request | 59 | 0 |
| BR87_TS82 | BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 086 (capability_identity) | Financial Transaction Request | 55 | 0 |
| BR87_TS83 | BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 086 (capability_identity) | Financial Transaction Request | 56 | 0 |
| BR87_TS84 | BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 086 (capability_identity) | Financial Transaction Request | 55 | 0 |
| BR87_TS85 | BUYPASS ATL105 ACS WIC EBT Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 086 (capability_identity) | Financial Transaction Request | 63 | 0 |
| BR87_TS86 | BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 086 (capability_identity) | Financial Transaction Request | 59 | 0 |
| BR87_TS87 | BUYPASS ATL105 ACS WIC EBT Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 | 086 (capability_identity) | Financial Transaction Request | 61 | 0 |
| BR87_TS88 | BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 086 (capability_identity) | Financial Transaction Request | 59 | 0 |
| BR87_TS89 | BUYPASS ATL105 ACS WIC EBT Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 086 (capability_identity) | Financial Transaction Request | 58 | 0 |
| BR87_TS90 | BUYPASS ATL105 ACS WIC EBT Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 086 (capability_identity) | Financial Transaction Request | 54 | 0 |
| BR87_TS91 | BUYPASS ATL105 ACS WIC EBT Merchandise Return – Manual / Keyed | unconfirmed | yes | single-leg | 7 | 01 | 086 (capability_identity) | Financial Transaction Request | 55 | 0 |
| BR87_TS92 | BUYPASS ATL105 ACS WIC EBT Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 086 (capability_identity) | Financial Transaction Request | 54 | 0 |
| BR87_TS93 | BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Magnetic Stripe | unconfirmed | yes | single-leg | E | 02, 90 | 086 (capability_identity) | Financial Transaction Request | 56 | 0 |
| BR87_TS94 | BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | E | 91 | 086 (capability_identity) | Financial Transaction Request | 52 | 0 |
| BR87_TS95 | BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Manual / Keyed | unconfirmed | yes | single-leg | E | 01 | 086 (capability_identity) | Financial Transaction Request | 53 | 0 |
| BR87_TS96 | BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | E | 82 | 086 (capability_identity) | Financial Transaction Request | 52 | 0 |
| BR87_TS97 | BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 086 (capability_identity) | Financial Transaction Request | 59 | 0 |
| BR87_TS98 | BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 086 (capability_identity) | Financial Transaction Request | 55 | 0 |
| BR87_TS99 | BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 086 (capability_identity) | Financial Transaction Request | 56 | 0 |
| BR87_TS100 | BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 086 (capability_identity) | Financial Transaction Request | 55 | 0 |
| BR87_TS101 | BUYPASS ATL105 ACS WIC EBT Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 086 (capability_identity) | Financial Transaction Request | 63 | 0 |
| BR87_TS102 | BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 086 (capability_identity) | Financial Transaction Request | 59 | 0 |
| BR87_TS103 | BUYPASS ATL105 ACS WIC EBT Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 | 086 (capability_identity) | Financial Transaction Request | 61 | 0 |
| BR87_TS104 | BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 086 (capability_identity) | Financial Transaction Request | 59 | 0 |
| BR87_TS105 | BUYPASS ATL105 ACS WIC EBT Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 086 (capability_identity) | Financial Transaction Request | 58 | 0 |
| BR87_TS106 | BUYPASS ATL105 ACS WIC EBT Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 086 (capability_identity) | Financial Transaction Request | 54 | 0 |
| BR87_TS107 | BUYPASS ATL105 ACS WIC EBT Merchandise Return – Manual / Keyed | unconfirmed | yes | single-leg | 7 | 01 | 086 (capability_identity) | Financial Transaction Request | 55 | 0 |
| BR87_TS108 | BUYPASS ATL105 ACS WIC EBT Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 086 (capability_identity) | Financial Transaction Request | 54 | 0 |
| BR87_TS109 | BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Magnetic Stripe | unconfirmed | yes | single-leg | E | 02, 90 | 086 (capability_identity) | Financial Transaction Request | 56 | 0 |
| BR87_TS110 | BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | E | 91 | 086 (capability_identity) | Financial Transaction Request | 52 | 0 |
| BR87_TS111 | BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Manual / Keyed | unconfirmed | yes | single-leg | E | 01 | 086 (capability_identity) | Financial Transaction Request | 53 | 0 |
| BR87_TS112 | BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | E | 82 | 086 (capability_identity) | Financial Transaction Request | 52 | 0 |

### Multi-leg flows (follow-on scenarios and pre-authorized variants)

Each leg sends its own category's Transaction Type code for the merchant's terminal (attended POS / customer-activated). Flows the spec does not back are listed separately as BLOCKED.

**BR87_TS1 BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR87_TS2 BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR87_TS3 BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR87_TS4 BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR87_TS17 BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR87_TS18 BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR87_TS19 BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR87_TS20 BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR87_TS25 BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR87_TS26 BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR87_TS27 BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR87_TS28 BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR87_TS37 BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR87_TS38 BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR87_TS39 BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR87_TS40 BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR87_TS53 BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR87_TS54 BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR87_TS55 BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR87_TS56 BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR87_TS69 BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR87_TS70 BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR87_TS71 BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR87_TS72 BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR87_TS81 BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR87_TS82 BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR87_TS83 BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR87_TS84 BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR87_TS97 BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR87_TS98 BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR87_TS99 BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR87_TS100 BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

### Follow-on combinations (flow legs, not scenarios)

Reversal, time-out reversal, cancellation, void of a return and mail/phone reversal are steps of the original transaction's flow test cases (follow_on_leg_combinations.csv).

| Leg | Combination | Status | Usable flows | Blocked |
|---|---|---|---|---|
| BR87_LEG1 | Void of a Merchandise Return – Magnetic Stripe | unconfirmed | 1 | 0 |
| BR87_LEG2 | Void of a Merchandise Return – Contactless Magnetic Stripe | unconfirmed | 1 | 0 |
| BR87_LEG3 | Void of a Merchandise Return – Manual / Keyed | unconfirmed | 1 | 0 |
| BR87_LEG4 | Void of a Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | 1 | 0 |
| BR87_LEG5 | Purchase Reversal – Magnetic Stripe | unconfirmed | 1 | 0 |
| BR87_LEG6 | Purchase Reversal – Contactless Magnetic Stripe | unconfirmed | 1 | 0 |
| BR87_LEG7 | Purchase Reversal – Manual / Keyed | unconfirmed | 1 | 0 |
| BR87_LEG8 | Purchase Reversal – Contactless Mobile Commerce Device | unconfirmed | 1 | 0 |
| BR87_LEG9 | Time-out Reversal – Magnetic Stripe | unconfirmed | 1 | 0 |
| BR87_LEG10 | Time-out Reversal – Contactless Magnetic Stripe | unconfirmed | 1 | 0 |
| BR87_LEG11 | Time-out Reversal – Manual / Keyed | unconfirmed | 1 | 0 |
| BR87_LEG12 | Time-out Reversal – Contactless Mobile Commerce Device | unconfirmed | 1 | 0 |
| BR87_LEG13 | Cancellation – Magnetic Stripe | unconfirmed | 1 | 0 |
| BR87_LEG14 | Cancellation – Contactless Magnetic Stripe | unconfirmed | 1 | 0 |
| BR87_LEG15 | Cancellation – Manual / Keyed | unconfirmed | 1 | 0 |
| BR87_LEG16 | Cancellation – Contactless Mobile Commerce Device | unconfirmed | 1 | 0 |

### Scenarios requiring SME confirmation

The spec neither states nor rules out these pairs; the scenario is kept and flagged.

| ID | Scenario | Open pair(s) |
|---|---|---|
| BR87_TS1 | BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR87_TS2 | BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR87_TS3 | BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR87_TS4 | BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR87_TS5 | BUYPASS ATL105 ACS WIC EBT Authorization Only – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR87_TS6 | BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR87_TS7 | BUYPASS ATL105 ACS WIC EBT Authorization Only – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR87_TS8 | BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR87_TS9 | BUYPASS ATL105 ACS WIC EBT Merchandise Return – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR87_TS10 | BUYPASS ATL105 ACS WIC EBT Merchandise Return – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR87_TS11 | BUYPASS ATL105 ACS WIC EBT Merchandise Return – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR87_TS12 | BUYPASS ATL105 ACS WIC EBT Merchandise Return – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR87_TS13 | BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR87_TS14 | BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR87_TS15 | BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR87_TS16 | BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR87_TS17 | BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR87_TS18 | BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR87_TS19 | BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR87_TS20 | BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR87_TS21 | BUYPASS ATL105 ACS WIC EBT Authorization Only – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR87_TS22 | BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR87_TS23 | BUYPASS ATL105 ACS WIC EBT Authorization Only – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR87_TS24 | BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR87_TS25 | BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR87_TS26 | BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR87_TS27 | BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR87_TS28 | BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR87_TS29 | BUYPASS ATL105 ACS WIC EBT Merchandise Return – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR87_TS30 | BUYPASS ATL105 ACS WIC EBT Merchandise Return – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR87_TS31 | BUYPASS ATL105 ACS WIC EBT Merchandise Return – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR87_TS32 | BUYPASS ATL105 ACS WIC EBT Merchandise Return – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR87_TS33 | BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR87_TS34 | BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR87_TS35 | BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR87_TS36 | BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR87_TS37 | BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR87_TS38 | BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR87_TS39 | BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR87_TS40 | BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR87_TS41 | BUYPASS ATL105 ACS WIC EBT Authorization Only – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR87_TS42 | BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR87_TS43 | BUYPASS ATL105 ACS WIC EBT Authorization Only – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR87_TS44 | BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR87_TS45 | BUYPASS ATL105 ACS WIC EBT Merchandise Return – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR87_TS46 | BUYPASS ATL105 ACS WIC EBT Merchandise Return – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR87_TS47 | BUYPASS ATL105 ACS WIC EBT Merchandise Return – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR87_TS48 | BUYPASS ATL105 ACS WIC EBT Merchandise Return – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR87_TS49 | BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR87_TS50 | BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR87_TS51 | BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR87_TS52 | BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR87_TS53 | BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR87_TS54 | BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR87_TS55 | BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR87_TS56 | BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR87_TS57 | BUYPASS ATL105 ACS WIC EBT Authorization Only – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR87_TS58 | BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR87_TS59 | BUYPASS ATL105 ACS WIC EBT Authorization Only – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR87_TS60 | BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR87_TS61 | BUYPASS ATL105 ACS WIC EBT Merchandise Return – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR87_TS62 | BUYPASS ATL105 ACS WIC EBT Merchandise Return – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR87_TS63 | BUYPASS ATL105 ACS WIC EBT Merchandise Return – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR87_TS64 | BUYPASS ATL105 ACS WIC EBT Merchandise Return – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR87_TS65 | BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR87_TS66 | BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR87_TS67 | BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR87_TS68 | BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR87_TS69 | BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR87_TS70 | BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR87_TS71 | BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR87_TS72 | BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR87_TS73 | BUYPASS ATL105 ACS WIC EBT Authorization Only – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR87_TS74 | BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR87_TS75 | BUYPASS ATL105 ACS WIC EBT Authorization Only – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR87_TS76 | BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR87_TS77 | BUYPASS ATL105 ACS WIC EBT Merchandise Return – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR87_TS78 | BUYPASS ATL105 ACS WIC EBT Merchandise Return – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR87_TS79 | BUYPASS ATL105 ACS WIC EBT Merchandise Return – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR87_TS80 | BUYPASS ATL105 ACS WIC EBT Merchandise Return – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR87_TS81 | BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR87_TS82 | BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR87_TS83 | BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR87_TS84 | BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR87_TS85 | BUYPASS ATL105 ACS WIC EBT Authorization Only – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR87_TS86 | BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR87_TS87 | BUYPASS ATL105 ACS WIC EBT Authorization Only – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR87_TS88 | BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR87_TS89 | BUYPASS ATL105 ACS WIC EBT Merchandise Return – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR87_TS90 | BUYPASS ATL105 ACS WIC EBT Merchandise Return – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR87_TS91 | BUYPASS ATL105 ACS WIC EBT Merchandise Return – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR87_TS92 | BUYPASS ATL105 ACS WIC EBT Merchandise Return – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR87_TS93 | BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR87_TS94 | BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR87_TS95 | BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR87_TS96 | BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR87_TS97 | BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR87_TS98 | BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR87_TS99 | BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR87_TS100 | BUYPASS ATL105 ACS WIC EBT Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR87_TS101 | BUYPASS ATL105 ACS WIC EBT Authorization Only – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR87_TS102 | BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR87_TS103 | BUYPASS ATL105 ACS WIC EBT Authorization Only – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR87_TS104 | BUYPASS ATL105 ACS WIC EBT Authorization Only – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR87_TS105 | BUYPASS ATL105 ACS WIC EBT Merchandise Return – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR87_TS106 | BUYPASS ATL105 ACS WIC EBT Merchandise Return – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR87_TS107 | BUYPASS ATL105 ACS WIC EBT Merchandise Return – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR87_TS108 | BUYPASS ATL105 ACS WIC EBT Merchandise Return – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR87_TS109 | BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR87_TS110 | BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR87_TS111 | BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR87_TS112 | BUYPASS ATL105 ACS WIC EBT Balance Inquiry – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |

### Excluded combinations (not scenarios)

| Combination | Blocking pair | Evidence |
|---|---|---|
| ATL105 ACS WIC EBT EMV Contact Chip Purchase/Capture | entry_mode EMV_CONTACT (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 ACS WIC EBT EMV Contactless Chip Purchase/Capture | entry_mode EMV_CONTACTLESS (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 ACS WIC EBT Chip Fallback Purchase/Capture | entry_mode EMV_FALLBACK (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 ACS WIC EBT Credential on File Purchase/Capture | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 ACS WIC EBT EMV Contact Chip Mail/Phone Purchase | ACS WIC x Mail/Phone Purchase; Mail/Phone Purchase x EMV Contact Chip | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 ACS WIC EBT EMV Contactless Chip Mail/Phone Purchase | ACS WIC x Mail/Phone Purchase; Mail/Phone Purchase x EMV Contactless Chip | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 ACS WIC EBT Magnetic Stripe Mail/Phone Purchase | ACS WIC x Mail/Phone Purchase; Mail/Phone Purchase x Magnetic Stripe | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 ACS WIC EBT Contactless Magnetic Stripe Mail/Phone Purchase | ACS WIC x Mail/Phone Purchase; Mail/Phone Purchase x Contactless Magnetic Stripe | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 ACS WIC EBT Manual / Keyed Mail/Phone Purchase | ACS WIC x Mail/Phone Purchase | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes" |
| ATL105 ACS WIC EBT Chip Fallback Mail/Phone Purchase | ACS WIC x Mail/Phone Purchase; Mail/Phone Purchase x Chip Fallback | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 ACS WIC EBT Credential on File Mail/Phone Purchase | ACS WIC x Mail/Phone Purchase | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes" |
| ATL105 ACS WIC EBT Contactless Mobile Commerce Device Mail/Phone Purchase | ACS WIC x Mail/Phone Purchase; Mail/Phone Purchase x Contactless Mobile Commerce Device | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 ACS WIC EBT EMV Contact Chip Authorization Only | entry_mode EMV_CONTACT (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 ACS WIC EBT EMV Contactless Chip Authorization Only | entry_mode EMV_CONTACTLESS (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 ACS WIC EBT Chip Fallback Authorization Only | entry_mode EMV_FALLBACK (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 ACS WIC EBT Credential on File Authorization Only | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 ACS WIC EBT EMV Contact Chip Mail/Phone Authorization Only | ACS WIC x Mail/Phone Authorization Only; Mail/Phone Authorization Only x EMV Contact Chip | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 ACS WIC EBT EMV Contactless Chip Mail/Phone Authorization Only | ACS WIC x Mail/Phone Authorization Only; Mail/Phone Authorization Only x EMV Contactless Chip | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 ACS WIC EBT Magnetic Stripe Mail/Phone Authorization Only | ACS WIC x Mail/Phone Authorization Only; Mail/Phone Authorization Only x Magnetic Stripe | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 ACS WIC EBT Contactless Magnetic Stripe Mail/Phone Authorization Only | ACS WIC x Mail/Phone Authorization Only; Mail/Phone Authorization Only x Contactless Magnetic Stripe | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 ACS WIC EBT Manual / Keyed Mail/Phone Authorization Only | ACS WIC x Mail/Phone Authorization Only | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes" |
| ATL105 ACS WIC EBT Chip Fallback Mail/Phone Authorization Only | ACS WIC x Mail/Phone Authorization Only; Mail/Phone Authorization Only x Chip Fallback | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 ACS WIC EBT Credential on File Mail/Phone Authorization Only | ACS WIC x Mail/Phone Authorization Only | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes" |
| ATL105 ACS WIC EBT Contactless Mobile Commerce Device Mail/Phone Authorization Only | ACS WIC x Mail/Phone Authorization Only; Mail/Phone Authorization Only x Contactless Mobile Commerce Device | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 ACS WIC EBT EMV Contact Chip Merchandise Return | entry_mode EMV_CONTACT (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 ACS WIC EBT EMV Contactless Chip Merchandise Return | entry_mode EMV_CONTACTLESS (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 ACS WIC EBT Chip Fallback Merchandise Return | entry_mode EMV_FALLBACK (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 ACS WIC EBT Credential on File Merchandise Return | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 ACS WIC EBT EMV Contact Chip Void of a Merchandise Return | entry_mode EMV_CONTACT (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 ACS WIC EBT EMV Contactless Chip Void of a Merchandise Return | entry_mode EMV_CONTACTLESS (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 ACS WIC EBT Chip Fallback Void of a Merchandise Return | entry_mode EMV_FALLBACK (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 ACS WIC EBT Credential on File Void of a Merchandise Return | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 ACS WIC EBT EMV Contact Chip Purchase Reversal | entry_mode EMV_CONTACT (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 ACS WIC EBT EMV Contactless Chip Purchase Reversal | entry_mode EMV_CONTACTLESS (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 ACS WIC EBT Chip Fallback Purchase Reversal | entry_mode EMV_FALLBACK (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 ACS WIC EBT Credential on File Purchase Reversal | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 ACS WIC EBT EMV Contact Chip Mail/Phone Reversal | ACS WIC x Mail/Phone Reversal; Mail/Phone Reversal x EMV Contact Chip | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 ACS WIC EBT EMV Contactless Chip Mail/Phone Reversal | ACS WIC x Mail/Phone Reversal; Mail/Phone Reversal x EMV Contactless Chip | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 ACS WIC EBT Magnetic Stripe Mail/Phone Reversal | ACS WIC x Mail/Phone Reversal; Mail/Phone Reversal x Magnetic Stripe | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 ACS WIC EBT Contactless Magnetic Stripe Mail/Phone Reversal | ACS WIC x Mail/Phone Reversal; Mail/Phone Reversal x Contactless Magnetic Stripe | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 ACS WIC EBT Manual / Keyed Mail/Phone Reversal | ACS WIC x Mail/Phone Reversal | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes" |
| ATL105 ACS WIC EBT Chip Fallback Mail/Phone Reversal | ACS WIC x Mail/Phone Reversal; Mail/Phone Reversal x Chip Fallback | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 ACS WIC EBT Credential on File Mail/Phone Reversal | ACS WIC x Mail/Phone Reversal | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes" |
| ATL105 ACS WIC EBT Contactless Mobile Commerce Device Mail/Phone Reversal | ACS WIC x Mail/Phone Reversal; Mail/Phone Reversal x Contactless Mobile Commerce Device | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 ACS WIC EBT EMV Contact Chip Time-out Reversal | entry_mode EMV_CONTACT (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 ACS WIC EBT EMV Contactless Chip Time-out Reversal | entry_mode EMV_CONTACTLESS (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 ACS WIC EBT Chip Fallback Time-out Reversal | entry_mode EMV_FALLBACK (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 ACS WIC EBT Credential on File Time-out Reversal | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 ACS WIC EBT EMV Contact Chip Cancellation | entry_mode EMV_CONTACT (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 ACS WIC EBT EMV Contactless Chip Cancellation | entry_mode EMV_CONTACTLESS (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 ACS WIC EBT Chip Fallback Cancellation | entry_mode EMV_FALLBACK (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 ACS WIC EBT Credential on File Cancellation | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 ACS WIC EBT EMV Contact Chip Balance Inquiry | entry_mode EMV_CONTACT (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 ACS WIC EBT EMV Contactless Chip Balance Inquiry | entry_mode EMV_CONTACTLESS (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 ACS WIC EBT Chip Fallback Balance Inquiry | entry_mode EMV_FALLBACK (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 ACS WIC EBT Credential on File Balance Inquiry | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 ACS WIC EBT EMV Contact Chip Account Verification | ACS WIC x Account Verification; Account Verification x EMV Contact Chip | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 ACS WIC EBT EMV Contactless Chip Account Verification | ACS WIC x Account Verification; Account Verification x EMV Contactless Chip | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 ACS WIC EBT Magnetic Stripe Account Verification | ACS WIC x Account Verification | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes" |
| ATL105 ACS WIC EBT Contactless Magnetic Stripe Account Verification | ACS WIC x Account Verification | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes" |
| ATL105 ACS WIC EBT Manual / Keyed Account Verification | ACS WIC x Account Verification | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes" |
| ATL105 ACS WIC EBT Chip Fallback Account Verification | ACS WIC x Account Verification | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes" |
| ATL105 ACS WIC EBT Credential on File Account Verification | ACS WIC x Account Verification | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes" |
| ATL105 ACS WIC EBT Contactless Mobile Commerce Device Account Verification | ACS WIC x Account Verification | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes" |
| ATL105 ACS WIC EBT EMV Contact Chip Token Registration | ACS WIC x Token Registration; Token Registration x EMV Contact Chip | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 ACS WIC EBT EMV Contactless Chip Token Registration | ACS WIC x Token Registration; Token Registration x EMV Contactless Chip | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 ACS WIC EBT Magnetic Stripe Token Registration | ACS WIC x Token Registration | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes" |
| ATL105 ACS WIC EBT Contactless Magnetic Stripe Token Registration | ACS WIC x Token Registration | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes" |
| ATL105 ACS WIC EBT Manual / Keyed Token Registration | ACS WIC x Token Registration | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes" |
| ATL105 ACS WIC EBT Chip Fallback Token Registration | ACS WIC x Token Registration | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes" |
| ATL105 ACS WIC EBT Credential on File Token Registration | ACS WIC x Token Registration | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes" |
| ATL105 ACS WIC EBT Contactless Mobile Commerce Device Token Registration | ACS WIC x Token Registration | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes" |
| ATL105 ACS WIC EBT EMV Contact Chip Activate | ACS WIC x Activate; Activate x EMV Contact Chip | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 ACS WIC EBT EMV Contactless Chip Activate | ACS WIC x Activate; Activate x EMV Contactless Chip | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 ACS WIC EBT Magnetic Stripe Activate | ACS WIC x Activate | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes" |
| ATL105 ACS WIC EBT Contactless Magnetic Stripe Activate | ACS WIC x Activate | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes" |
| ATL105 ACS WIC EBT Manual / Keyed Activate | ACS WIC x Activate | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes" |
| ATL105 ACS WIC EBT Chip Fallback Activate | ACS WIC x Activate | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes" |
| ATL105 ACS WIC EBT Credential on File Activate | ACS WIC x Activate | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes" |
| ATL105 ACS WIC EBT Contactless Mobile Commerce Device Activate | ACS WIC x Activate | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes" |
| ATL105 ACS WIC EBT EMV Contact Chip Deactivate | ACS WIC x Deactivate; Deactivate x EMV Contact Chip | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 ACS WIC EBT EMV Contactless Chip Deactivate | ACS WIC x Deactivate; Deactivate x EMV Contactless Chip | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 ACS WIC EBT Magnetic Stripe Deactivate | ACS WIC x Deactivate | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes" |
| ATL105 ACS WIC EBT Contactless Magnetic Stripe Deactivate | ACS WIC x Deactivate | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes" |
| ATL105 ACS WIC EBT Manual / Keyed Deactivate | ACS WIC x Deactivate | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes" |
| ATL105 ACS WIC EBT Chip Fallback Deactivate | ACS WIC x Deactivate | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes" |
| ATL105 ACS WIC EBT Credential on File Deactivate | ACS WIC x Deactivate | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes" |
| ATL105 ACS WIC EBT Contactless Mobile Commerce Device Deactivate | ACS WIC x Deactivate | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes" |
| ATL105 ACS WIC EBT EMV Contact Chip Balance Merge | ACS WIC x Balance Merge; Balance Merge x EMV Contact Chip | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 ACS WIC EBT EMV Contactless Chip Balance Merge | ACS WIC x Balance Merge; Balance Merge x EMV Contactless Chip | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 ACS WIC EBT Magnetic Stripe Balance Merge | ACS WIC x Balance Merge | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes" |
| ATL105 ACS WIC EBT Contactless Magnetic Stripe Balance Merge | ACS WIC x Balance Merge | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes" |
| ATL105 ACS WIC EBT Manual / Keyed Balance Merge | ACS WIC x Balance Merge | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes" |
| ATL105 ACS WIC EBT Chip Fallback Balance Merge | ACS WIC x Balance Merge | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes" |
| ATL105 ACS WIC EBT Credential on File Balance Merge | ACS WIC x Balance Merge | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes" |
| ATL105 ACS WIC EBT Contactless Mobile Commerce Device Balance Merge | ACS WIC x Balance Merge | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes" |
| ATL105 ACS WIC EBT EMV Contact Chip Replace Card | ACS WIC x Replace Card; Replace Card x EMV Contact Chip | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 ACS WIC EBT EMV Contactless Chip Replace Card | ACS WIC x Replace Card; Replace Card x EMV Contactless Chip | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 ACS WIC EBT Magnetic Stripe Replace Card | ACS WIC x Replace Card | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes" |
| ATL105 ACS WIC EBT Contactless Magnetic Stripe Replace Card | ACS WIC x Replace Card | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes" |
| ATL105 ACS WIC EBT Manual / Keyed Replace Card | ACS WIC x Replace Card | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes" |
| ATL105 ACS WIC EBT Chip Fallback Replace Card | ACS WIC x Replace Card | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes" |
| ATL105 ACS WIC EBT Credential on File Replace Card | ACS WIC x Replace Card | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes" |
| ATL105 ACS WIC EBT Contactless Mobile Commerce Device Replace Card | ACS WIC x Replace Card | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes" |
| ATL105 ACS WIC EBT EMV Contact Chip Recharge Card | ACS WIC x Recharge Card; Recharge Card x EMV Contact Chip | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 ACS WIC EBT EMV Contactless Chip Recharge Card | ACS WIC x Recharge Card; Recharge Card x EMV Contactless Chip | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 ACS WIC EBT Magnetic Stripe Recharge Card | ACS WIC x Recharge Card | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes" |
| ATL105 ACS WIC EBT Contactless Magnetic Stripe Recharge Card | ACS WIC x Recharge Card | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes" |
| ATL105 ACS WIC EBT Manual / Keyed Recharge Card | ACS WIC x Recharge Card | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes" |
| ATL105 ACS WIC EBT Chip Fallback Recharge Card | ACS WIC x Recharge Card | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes" |
| ATL105 ACS WIC EBT Credential on File Recharge Card | ACS WIC x Recharge Card | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes" |
| ATL105 ACS WIC EBT Contactless Mobile Commerce Device Recharge Card | ACS WIC x Recharge Card | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes" |
| ATL105 ACS WIC EBT EMV Contact Chip RBC Loyalty Lookup | ACS WIC x RBC Loyalty Lookup; RBC Loyalty Lookup x EMV Contact Chip | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 ACS WIC EBT EMV Contactless Chip RBC Loyalty Lookup | ACS WIC x RBC Loyalty Lookup; RBC Loyalty Lookup x EMV Contactless Chip | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 ACS WIC EBT Magnetic Stripe RBC Loyalty Lookup | ACS WIC x RBC Loyalty Lookup | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes" |
| ATL105 ACS WIC EBT Contactless Magnetic Stripe RBC Loyalty Lookup | ACS WIC x RBC Loyalty Lookup | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes" |
| ATL105 ACS WIC EBT Manual / Keyed RBC Loyalty Lookup | ACS WIC x RBC Loyalty Lookup | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes" |
| ATL105 ACS WIC EBT Chip Fallback RBC Loyalty Lookup | ACS WIC x RBC Loyalty Lookup | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes" |
| ATL105 ACS WIC EBT Credential on File RBC Loyalty Lookup | ACS WIC x RBC Loyalty Lookup | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes" |
| ATL105 ACS WIC EBT Contactless Mobile Commerce Device RBC Loyalty Lookup | ACS WIC x RBC Loyalty Lookup | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes" |
| ATL105 ACS WIC EBT EMV Contact Chip Loyalty Advice Function | ACS WIC x Loyalty Advice Function; Loyalty Advice Function x EMV Contact Chip | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 ACS WIC EBT EMV Contactless Chip Loyalty Advice Function | ACS WIC x Loyalty Advice Function; Loyalty Advice Function x EMV Contactless Chip | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 ACS WIC EBT Magnetic Stripe Loyalty Advice Function | ACS WIC x Loyalty Advice Function | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes" |
| ATL105 ACS WIC EBT Contactless Magnetic Stripe Loyalty Advice Function | ACS WIC x Loyalty Advice Function | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes" |
| ATL105 ACS WIC EBT Manual / Keyed Loyalty Advice Function | ACS WIC x Loyalty Advice Function | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes" |
| ATL105 ACS WIC EBT Chip Fallback Loyalty Advice Function | ACS WIC x Loyalty Advice Function | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes" |
| ATL105 ACS WIC EBT Credential on File Loyalty Advice Function | ACS WIC x Loyalty Advice Function | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes" |
| ATL105 ACS WIC EBT Contactless Mobile Commerce Device Loyalty Advice Function | ACS WIC x Loyalty Advice Function | p.120 "Not in the list: 10.5.5.2 eWIC Prompt Codes" |

### Spec citations behind these scenarios

-  p.513 (Appendix C): "83 ACS WIC WIC"
- SRC-ATL105-PDF-001 p.81 (anchored:A-SALE-PREAUTH-TRACK): "If a Pre-Auth transaction is approved offline, the full track data must be sent. Also if a Sale transaction is approved offline, the full track data must be sent"
- SRC-ATL105-PDF-001 p.120 (10.5.5.2 eWIC Prompt Codes): "10.5.5.2 eWIC Prompt Codes ... 0086 eWIC Purchase Completion"
- SRC-ATL105-PDF-001 p.120 (10.5.5.2 eWIC Prompt Codes): "10.5.5.2 eWIC Prompt Codes ... E086 eWIC Balance Inquiry"

