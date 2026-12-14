# Business Requirements - full-atl105

Selection: **platform=BUYPASS, spec=ATL105**. A Business Requirement (BR) is one Platform x Spec x Network x Card Program inside the selection; every spec-evaluated original transaction category x entry mode under it is a Scenario. Follow-on categories are flow legs.

- Dimension mapping status: **candidate** (not SME-approved; built with --allow-unapproved)
- Mapping built from the current knowledge base: **True**
- Validation: **passed**
- Built: 2026-12-10T13:11:39.098404+00:00

| BR | Name | Spec | Scenarios | valid | valid (conditional) | requires SME | multi-leg | with gaps | excluded | supporting rules |
|---|---|---|---|---|---|---|---|---|---|---|
| BR39 | BUYPASS ATL105 Car Care Proprietary | ATL105 2026-5 | 28 | 0 | 0 | 28 | 0 | 0 | 110 | 163 |

## BR39. BUYPASS ATL105 Car Care Proprietary

`BR-158DD32A` - status **built**

Programs: Proprietary 28. Transaction categories: 6. Entry modes: 7. Scenarios with a pre-authorized variant: 7.

### Scenarios

| ID | Scenario | Status | SME | Kind | Txn type | Entry mode | Card type | Message | Rules | Gaps |
|---|---|---|---|---|---|---|---|---|---|---|
| BR39_TS1 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contact Chip | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 05, 95 | 061 (network_specific) | EMV Financial Transaction Request | 127 | 0 |
| BR39_TS2 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contactless Chip | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 07, 86 | 061 (network_specific) | EMV Financial Transaction Request | 100 | 0 |
| BR39_TS3 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 061 (network_specific) | Financial Transaction Request | 38 | 0 |
| BR39_TS4 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 061 (network_specific) | Financial Transaction Request | 34 | 0 |
| BR39_TS5 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 061 (network_specific) | Financial Transaction Request | 35 | 0 |
| BR39_TS6 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Chip Fallback | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 79, 80 | 061 (network_specific) | Financial Transaction Request | 50 | 0 |
| BR39_TS7 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 061 (network_specific) | Financial Transaction Request | 34 | 0 |
| BR39_TS8 | BUYPASS ATL105 Car Care Proprietary Mail/Phone Purchase – Manual / Keyed | unconfirmed | yes | single-leg | 6 | 01 | 061 (network_specific) | Financial Transaction Request | 32 | 0 |
| BR39_TS9 | BUYPASS ATL105 Car Care Proprietary Authorization Only – EMV Contact Chip | unconfirmed | yes | single-leg | 3, 5 | 05, 95 | 061 (network_specific) | EMV Financial Transaction Request | 130 | 0 |
| BR39_TS10 | BUYPASS ATL105 Car Care Proprietary Authorization Only – EMV Contactless Chip | unconfirmed | yes | single-leg | 3, 5 | 07, 86 | 061 (network_specific) | EMV Financial Transaction Request | 105 | 0 |
| BR39_TS11 | BUYPASS ATL105 Car Care Proprietary Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 061 (network_specific) | Financial Transaction Request | 42 | 0 |
| BR39_TS12 | BUYPASS ATL105 Car Care Proprietary Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 061 (network_specific) | Financial Transaction Request | 38 | 0 |
| BR39_TS13 | BUYPASS ATL105 Car Care Proprietary Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 | 061 (network_specific) | Financial Transaction Request | 40 | 0 |
| BR39_TS14 | BUYPASS ATL105 Car Care Proprietary Authorization Only – Chip Fallback | unconfirmed | yes | single-leg | 3, 5 | 79, 80 | 061 (network_specific) | Financial Transaction Request | 54 | 0 |
| BR39_TS15 | BUYPASS ATL105 Car Care Proprietary Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 061 (network_specific) | Financial Transaction Request | 38 | 0 |
| BR39_TS16 | BUYPASS ATL105 Car Care Proprietary Mail/Phone Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | B | 01 | 061 (network_specific) | Financial Transaction Request | 33 | 0 |
| BR39_TS17 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – EMV Contact Chip | unconfirmed | yes | single-leg | 7 | 05, 95 | 061 (network_specific) | EMV Financial Transaction Request | 125 | 0 |
| BR39_TS18 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – EMV Contactless Chip | unconfirmed | yes | single-leg | 7 | 07, 86 | 061 (network_specific) | EMV Financial Transaction Request | 101 | 0 |
| BR39_TS19 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 061 (network_specific) | Financial Transaction Request | 37 | 0 |
| BR39_TS20 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 061 (network_specific) | Financial Transaction Request | 33 | 0 |
| BR39_TS21 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – Manual / Keyed | unconfirmed | yes | single-leg | 7 | 01 | 061 (network_specific) | Financial Transaction Request | 34 | 0 |
| BR39_TS22 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – Chip Fallback | unconfirmed | yes | single-leg | 7 | 79, 80 | 061 (network_specific) | Financial Transaction Request | 49 | 0 |
| BR39_TS23 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 061 (network_specific) | Financial Transaction Request | 33 | 0 |
| BR39_TS24 | BUYPASS ATL105 Car Care Proprietary Account Verification – Magnetic Stripe | unconfirmed | yes | single-leg | A | 02, 90 | 061 (network_specific) | Financial Transaction Request | 35 | 0 |
| BR39_TS25 | BUYPASS ATL105 Car Care Proprietary Account Verification – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | A | 91 | 061 (network_specific) | Financial Transaction Request | 31 | 0 |
| BR39_TS26 | BUYPASS ATL105 Car Care Proprietary Account Verification – Manual / Keyed | unconfirmed | yes | single-leg | A | 01 | 061 (network_specific) | Financial Transaction Request | 32 | 0 |
| BR39_TS27 | BUYPASS ATL105 Car Care Proprietary Account Verification – Chip Fallback | unconfirmed | yes | single-leg | A | 79, 80 | 061 (network_specific) | Financial Transaction Request | 47 | 0 |
| BR39_TS28 | BUYPASS ATL105 Car Care Proprietary Account Verification – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | A | 82 | 061 (network_specific) | Financial Transaction Request | 31 | 0 |
| BR39_TS29 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contact Chip | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 05, 95 | 061 (network_specific) | EMV Financial Transaction Request | 127 | 0 |
| BR39_TS30 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contactless Chip | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 07, 86 | 061 (network_specific) | EMV Financial Transaction Request | 100 | 0 |
| BR39_TS31 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 061 (network_specific) | Financial Transaction Request | 38 | 0 |
| BR39_TS32 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 061 (network_specific) | Financial Transaction Request | 34 | 0 |
| BR39_TS33 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 061 (network_specific) | Financial Transaction Request | 35 | 0 |
| BR39_TS34 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Chip Fallback | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 79, 80 | 061 (network_specific) | Financial Transaction Request | 50 | 0 |
| BR39_TS35 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 061 (network_specific) | Financial Transaction Request | 34 | 0 |
| BR39_TS36 | BUYPASS ATL105 Car Care Proprietary Authorization Only – EMV Contact Chip | unconfirmed | yes | single-leg | 3, 5 | 05, 95 | 061 (network_specific) | EMV Financial Transaction Request | 130 | 0 |
| BR39_TS37 | BUYPASS ATL105 Car Care Proprietary Authorization Only – EMV Contactless Chip | unconfirmed | yes | single-leg | 3, 5 | 07, 86 | 061 (network_specific) | EMV Financial Transaction Request | 105 | 0 |
| BR39_TS38 | BUYPASS ATL105 Car Care Proprietary Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 061 (network_specific) | Financial Transaction Request | 42 | 0 |
| BR39_TS39 | BUYPASS ATL105 Car Care Proprietary Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 061 (network_specific) | Financial Transaction Request | 38 | 0 |
| BR39_TS40 | BUYPASS ATL105 Car Care Proprietary Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 | 061 (network_specific) | Financial Transaction Request | 40 | 0 |
| BR39_TS41 | BUYPASS ATL105 Car Care Proprietary Authorization Only – Chip Fallback | unconfirmed | yes | single-leg | 3, 5 | 79, 80 | 061 (network_specific) | Financial Transaction Request | 54 | 0 |
| BR39_TS42 | BUYPASS ATL105 Car Care Proprietary Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 061 (network_specific) | Financial Transaction Request | 38 | 0 |
| BR39_TS43 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contact Chip | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 05, 95 | 061 (network_specific) | EMV Financial Transaction Request | 127 | 0 |
| BR39_TS44 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contactless Chip | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 07, 86 | 061 (network_specific) | EMV Financial Transaction Request | 100 | 0 |
| BR39_TS45 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 061 (network_specific) | Financial Transaction Request | 38 | 0 |
| BR39_TS46 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 061 (network_specific) | Financial Transaction Request | 34 | 0 |
| BR39_TS47 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 061 (network_specific) | Financial Transaction Request | 35 | 0 |
| BR39_TS48 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Chip Fallback | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 79, 80 | 061 (network_specific) | Financial Transaction Request | 50 | 0 |
| BR39_TS49 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 061 (network_specific) | Financial Transaction Request | 34 | 0 |
| BR39_TS50 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – EMV Contact Chip | unconfirmed | yes | single-leg | 7 | 05, 95 | 061 (network_specific) | EMV Financial Transaction Request | 125 | 0 |
| BR39_TS51 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – EMV Contactless Chip | unconfirmed | yes | single-leg | 7 | 07, 86 | 061 (network_specific) | EMV Financial Transaction Request | 101 | 0 |
| BR39_TS52 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 061 (network_specific) | Financial Transaction Request | 37 | 0 |
| BR39_TS53 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 061 (network_specific) | Financial Transaction Request | 33 | 0 |
| BR39_TS54 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – Manual / Keyed | unconfirmed | yes | single-leg | 7 | 01 | 061 (network_specific) | Financial Transaction Request | 34 | 0 |
| BR39_TS55 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – Chip Fallback | unconfirmed | yes | single-leg | 7 | 79, 80 | 061 (network_specific) | Financial Transaction Request | 49 | 0 |
| BR39_TS56 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 061 (network_specific) | Financial Transaction Request | 33 | 0 |
| BR39_TS57 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contact Chip | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 05, 95 | 061 (network_specific) | EMV Financial Transaction Request | 127 | 0 |
| BR39_TS58 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contactless Chip | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 07, 86 | 061 (network_specific) | EMV Financial Transaction Request | 100 | 0 |
| BR39_TS59 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 061 (network_specific) | Financial Transaction Request | 38 | 0 |
| BR39_TS60 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 061 (network_specific) | Financial Transaction Request | 34 | 0 |
| BR39_TS61 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 061 (network_specific) | Financial Transaction Request | 35 | 0 |
| BR39_TS62 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Chip Fallback | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 79, 80 | 061 (network_specific) | Financial Transaction Request | 50 | 0 |
| BR39_TS63 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 061 (network_specific) | Financial Transaction Request | 34 | 0 |
| BR39_TS64 | BUYPASS ATL105 Car Care Proprietary Authorization Only – EMV Contact Chip | unconfirmed | yes | single-leg | 3, 5 | 05, 95 | 061 (network_specific) | EMV Financial Transaction Request | 130 | 0 |
| BR39_TS65 | BUYPASS ATL105 Car Care Proprietary Authorization Only – EMV Contactless Chip | unconfirmed | yes | single-leg | 3, 5 | 07, 86 | 061 (network_specific) | EMV Financial Transaction Request | 105 | 0 |
| BR39_TS66 | BUYPASS ATL105 Car Care Proprietary Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 061 (network_specific) | Financial Transaction Request | 42 | 0 |
| BR39_TS67 | BUYPASS ATL105 Car Care Proprietary Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 061 (network_specific) | Financial Transaction Request | 38 | 0 |
| BR39_TS68 | BUYPASS ATL105 Car Care Proprietary Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 | 061 (network_specific) | Financial Transaction Request | 40 | 0 |
| BR39_TS69 | BUYPASS ATL105 Car Care Proprietary Authorization Only – Chip Fallback | unconfirmed | yes | single-leg | 3, 5 | 79, 80 | 061 (network_specific) | Financial Transaction Request | 54 | 0 |
| BR39_TS70 | BUYPASS ATL105 Car Care Proprietary Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 061 (network_specific) | Financial Transaction Request | 38 | 0 |
| BR39_TS71 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – EMV Contact Chip | unconfirmed | yes | single-leg | 7 | 05, 95 | 061 (network_specific) | EMV Financial Transaction Request | 125 | 0 |
| BR39_TS72 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – EMV Contactless Chip | unconfirmed | yes | single-leg | 7 | 07, 86 | 061 (network_specific) | EMV Financial Transaction Request | 101 | 0 |
| BR39_TS73 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 061 (network_specific) | Financial Transaction Request | 37 | 0 |
| BR39_TS74 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 061 (network_specific) | Financial Transaction Request | 33 | 0 |
| BR39_TS75 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – Manual / Keyed | unconfirmed | yes | single-leg | 7 | 01 | 061 (network_specific) | Financial Transaction Request | 34 | 0 |
| BR39_TS76 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – Chip Fallback | unconfirmed | yes | single-leg | 7 | 79, 80 | 061 (network_specific) | Financial Transaction Request | 49 | 0 |
| BR39_TS77 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 061 (network_specific) | Financial Transaction Request | 33 | 0 |
| BR39_TS78 | BUYPASS ATL105 Car Care Proprietary Account Verification – Magnetic Stripe | unconfirmed | yes | single-leg | A | 02, 90 | 061 (network_specific) | Financial Transaction Request | 35 | 0 |
| BR39_TS79 | BUYPASS ATL105 Car Care Proprietary Account Verification – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | A | 91 | 061 (network_specific) | Financial Transaction Request | 31 | 0 |
| BR39_TS80 | BUYPASS ATL105 Car Care Proprietary Account Verification – Manual / Keyed | unconfirmed | yes | single-leg | A | 01 | 061 (network_specific) | Financial Transaction Request | 32 | 0 |
| BR39_TS81 | BUYPASS ATL105 Car Care Proprietary Account Verification – Chip Fallback | unconfirmed | yes | single-leg | A | 79, 80 | 061 (network_specific) | Financial Transaction Request | 47 | 0 |
| BR39_TS82 | BUYPASS ATL105 Car Care Proprietary Account Verification – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | A | 82 | 061 (network_specific) | Financial Transaction Request | 31 | 0 |
| BR39_TS83 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contact Chip | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 05, 95 | 061 (network_specific) | EMV Financial Transaction Request | 127 | 0 |
| BR39_TS84 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contactless Chip | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 07, 86 | 061 (network_specific) | EMV Financial Transaction Request | 100 | 0 |
| BR39_TS85 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 061 (network_specific) | Financial Transaction Request | 38 | 0 |
| BR39_TS86 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 061 (network_specific) | Financial Transaction Request | 34 | 0 |
| BR39_TS87 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 061 (network_specific) | Financial Transaction Request | 35 | 0 |
| BR39_TS88 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Chip Fallback | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 79, 80 | 061 (network_specific) | Financial Transaction Request | 50 | 0 |
| BR39_TS89 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 061 (network_specific) | Financial Transaction Request | 34 | 0 |
| BR39_TS90 | BUYPASS ATL105 Car Care Proprietary Authorization Only – EMV Contact Chip | unconfirmed | yes | single-leg | 3, 5 | 05, 95 | 061 (network_specific) | EMV Financial Transaction Request | 130 | 0 |
| BR39_TS91 | BUYPASS ATL105 Car Care Proprietary Authorization Only – EMV Contactless Chip | unconfirmed | yes | single-leg | 3, 5 | 07, 86 | 061 (network_specific) | EMV Financial Transaction Request | 105 | 0 |
| BR39_TS92 | BUYPASS ATL105 Car Care Proprietary Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 061 (network_specific) | Financial Transaction Request | 42 | 0 |
| BR39_TS93 | BUYPASS ATL105 Car Care Proprietary Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 061 (network_specific) | Financial Transaction Request | 38 | 0 |
| BR39_TS94 | BUYPASS ATL105 Car Care Proprietary Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 | 061 (network_specific) | Financial Transaction Request | 40 | 0 |
| BR39_TS95 | BUYPASS ATL105 Car Care Proprietary Authorization Only – Chip Fallback | unconfirmed | yes | single-leg | 3, 5 | 79, 80 | 061 (network_specific) | Financial Transaction Request | 54 | 0 |
| BR39_TS96 | BUYPASS ATL105 Car Care Proprietary Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 061 (network_specific) | Financial Transaction Request | 38 | 0 |
| BR39_TS97 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – EMV Contact Chip | unconfirmed | yes | single-leg | 7 | 05, 95 | 061 (network_specific) | EMV Financial Transaction Request | 125 | 0 |
| BR39_TS98 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – EMV Contactless Chip | unconfirmed | yes | single-leg | 7 | 07, 86 | 061 (network_specific) | EMV Financial Transaction Request | 101 | 0 |
| BR39_TS99 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 061 (network_specific) | Financial Transaction Request | 37 | 0 |
| BR39_TS100 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 061 (network_specific) | Financial Transaction Request | 33 | 0 |
| BR39_TS101 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – Manual / Keyed | unconfirmed | yes | single-leg | 7 | 01 | 061 (network_specific) | Financial Transaction Request | 34 | 0 |
| BR39_TS102 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – Chip Fallback | unconfirmed | yes | single-leg | 7 | 79, 80 | 061 (network_specific) | Financial Transaction Request | 49 | 0 |
| BR39_TS103 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 061 (network_specific) | Financial Transaction Request | 33 | 0 |
| BR39_TS104 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contact Chip | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 05, 95 | 061 (network_specific) | EMV Financial Transaction Request | 127 | 0 |
| BR39_TS105 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contactless Chip | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 07, 86 | 061 (network_specific) | EMV Financial Transaction Request | 100 | 0 |
| BR39_TS106 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 061 (network_specific) | Financial Transaction Request | 38 | 0 |
| BR39_TS107 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 061 (network_specific) | Financial Transaction Request | 34 | 0 |
| BR39_TS108 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 061 (network_specific) | Financial Transaction Request | 35 | 0 |
| BR39_TS109 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Chip Fallback | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 79, 80 | 061 (network_specific) | Financial Transaction Request | 50 | 0 |
| BR39_TS110 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 061 (network_specific) | Financial Transaction Request | 34 | 0 |
| BR39_TS111 | BUYPASS ATL105 Car Care Proprietary Authorization Only – EMV Contact Chip | unconfirmed | yes | single-leg | 3, 5 | 05, 95 | 061 (network_specific) | EMV Financial Transaction Request | 130 | 0 |
| BR39_TS112 | BUYPASS ATL105 Car Care Proprietary Authorization Only – EMV Contactless Chip | unconfirmed | yes | single-leg | 3, 5 | 07, 86 | 061 (network_specific) | EMV Financial Transaction Request | 105 | 0 |
| BR39_TS113 | BUYPASS ATL105 Car Care Proprietary Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 061 (network_specific) | Financial Transaction Request | 42 | 0 |
| BR39_TS114 | BUYPASS ATL105 Car Care Proprietary Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 061 (network_specific) | Financial Transaction Request | 38 | 0 |
| BR39_TS115 | BUYPASS ATL105 Car Care Proprietary Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 | 061 (network_specific) | Financial Transaction Request | 40 | 0 |
| BR39_TS116 | BUYPASS ATL105 Car Care Proprietary Authorization Only – Chip Fallback | unconfirmed | yes | single-leg | 3, 5 | 79, 80 | 061 (network_specific) | Financial Transaction Request | 54 | 0 |
| BR39_TS117 | BUYPASS ATL105 Car Care Proprietary Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 061 (network_specific) | Financial Transaction Request | 38 | 0 |
| BR39_TS118 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – EMV Contact Chip | unconfirmed | yes | single-leg | 7 | 05, 95 | 061 (network_specific) | EMV Financial Transaction Request | 125 | 0 |
| BR39_TS119 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – EMV Contactless Chip | unconfirmed | yes | single-leg | 7 | 07, 86 | 061 (network_specific) | EMV Financial Transaction Request | 101 | 0 |
| BR39_TS120 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 061 (network_specific) | Financial Transaction Request | 37 | 0 |
| BR39_TS121 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 061 (network_specific) | Financial Transaction Request | 33 | 0 |
| BR39_TS122 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – Manual / Keyed | unconfirmed | yes | single-leg | 7 | 01 | 061 (network_specific) | Financial Transaction Request | 34 | 0 |
| BR39_TS123 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – Chip Fallback | unconfirmed | yes | single-leg | 7 | 79, 80 | 061 (network_specific) | Financial Transaction Request | 49 | 0 |
| BR39_TS124 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 061 (network_specific) | Financial Transaction Request | 33 | 0 |
| BR39_TS125 | BUYPASS ATL105 Car Care Proprietary Account Verification – Magnetic Stripe | unconfirmed | yes | single-leg | A | 02, 90 | 061 (network_specific) | Financial Transaction Request | 35 | 0 |
| BR39_TS126 | BUYPASS ATL105 Car Care Proprietary Account Verification – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | A | 91 | 061 (network_specific) | Financial Transaction Request | 31 | 0 |
| BR39_TS127 | BUYPASS ATL105 Car Care Proprietary Account Verification – Manual / Keyed | unconfirmed | yes | single-leg | A | 01 | 061 (network_specific) | Financial Transaction Request | 32 | 0 |
| BR39_TS128 | BUYPASS ATL105 Car Care Proprietary Account Verification – Chip Fallback | unconfirmed | yes | single-leg | A | 79, 80 | 061 (network_specific) | Financial Transaction Request | 47 | 0 |
| BR39_TS129 | BUYPASS ATL105 Car Care Proprietary Account Verification – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | A | 82 | 061 (network_specific) | Financial Transaction Request | 31 | 0 |
| BR39_TS130 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contact Chip | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 05, 95 | 061 (network_specific) | EMV Financial Transaction Request | 127 | 0 |
| BR39_TS131 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contactless Chip | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 07, 86 | 061 (network_specific) | EMV Financial Transaction Request | 100 | 0 |
| BR39_TS132 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 061 (network_specific) | Financial Transaction Request | 38 | 0 |
| BR39_TS133 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 061 (network_specific) | Financial Transaction Request | 34 | 0 |
| BR39_TS134 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 061 (network_specific) | Financial Transaction Request | 35 | 0 |
| BR39_TS135 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Chip Fallback | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 79, 80 | 061 (network_specific) | Financial Transaction Request | 50 | 0 |
| BR39_TS136 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 061 (network_specific) | Financial Transaction Request | 34 | 0 |
| BR39_TS137 | BUYPASS ATL105 Car Care Proprietary Authorization Only – EMV Contact Chip | unconfirmed | yes | single-leg | 3, 5 | 05, 95 | 061 (network_specific) | EMV Financial Transaction Request | 130 | 0 |
| BR39_TS138 | BUYPASS ATL105 Car Care Proprietary Authorization Only – EMV Contactless Chip | unconfirmed | yes | single-leg | 3, 5 | 07, 86 | 061 (network_specific) | EMV Financial Transaction Request | 105 | 0 |
| BR39_TS139 | BUYPASS ATL105 Car Care Proprietary Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 061 (network_specific) | Financial Transaction Request | 42 | 0 |
| BR39_TS140 | BUYPASS ATL105 Car Care Proprietary Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 061 (network_specific) | Financial Transaction Request | 38 | 0 |
| BR39_TS141 | BUYPASS ATL105 Car Care Proprietary Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 | 061 (network_specific) | Financial Transaction Request | 40 | 0 |
| BR39_TS142 | BUYPASS ATL105 Car Care Proprietary Authorization Only – Chip Fallback | unconfirmed | yes | single-leg | 3, 5 | 79, 80 | 061 (network_specific) | Financial Transaction Request | 54 | 0 |
| BR39_TS143 | BUYPASS ATL105 Car Care Proprietary Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 061 (network_specific) | Financial Transaction Request | 38 | 0 |
| BR39_TS144 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – EMV Contact Chip | unconfirmed | yes | single-leg | 7 | 05, 95 | 061 (network_specific) | EMV Financial Transaction Request | 125 | 0 |
| BR39_TS145 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – EMV Contactless Chip | unconfirmed | yes | single-leg | 7 | 07, 86 | 061 (network_specific) | EMV Financial Transaction Request | 101 | 0 |
| BR39_TS146 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 061 (network_specific) | Financial Transaction Request | 37 | 0 |
| BR39_TS147 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 061 (network_specific) | Financial Transaction Request | 33 | 0 |
| BR39_TS148 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – Manual / Keyed | unconfirmed | yes | single-leg | 7 | 01 | 061 (network_specific) | Financial Transaction Request | 34 | 0 |
| BR39_TS149 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – Chip Fallback | unconfirmed | yes | single-leg | 7 | 79, 80 | 061 (network_specific) | Financial Transaction Request | 49 | 0 |
| BR39_TS150 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 061 (network_specific) | Financial Transaction Request | 33 | 0 |
| BR39_TS151 | BUYPASS ATL105 Car Care Proprietary Account Verification – Magnetic Stripe | unconfirmed | yes | single-leg | A | 02, 90 | 061 (network_specific) | Financial Transaction Request | 35 | 0 |
| BR39_TS152 | BUYPASS ATL105 Car Care Proprietary Account Verification – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | A | 91 | 061 (network_specific) | Financial Transaction Request | 31 | 0 |
| BR39_TS153 | BUYPASS ATL105 Car Care Proprietary Account Verification – Manual / Keyed | unconfirmed | yes | single-leg | A | 01 | 061 (network_specific) | Financial Transaction Request | 32 | 0 |
| BR39_TS154 | BUYPASS ATL105 Car Care Proprietary Account Verification – Chip Fallback | unconfirmed | yes | single-leg | A | 79, 80 | 061 (network_specific) | Financial Transaction Request | 47 | 0 |
| BR39_TS155 | BUYPASS ATL105 Car Care Proprietary Account Verification – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | A | 82 | 061 (network_specific) | Financial Transaction Request | 31 | 0 |

### Multi-leg flows (follow-on scenarios and pre-authorized variants)

Each leg sends its own category's Transaction Type code for the merchant's terminal (attended POS / customer-activated). Flows the spec does not back are listed separately as BLOCKED.

**BR39_TS1 BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contact Chip** (unconfirmed)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 05/95, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 05/95, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR39_TS2 BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contactless Chip** (unconfirmed)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 07/86, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 07/86, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR39_TS3 BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR39_TS4 BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR39_TS5 BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR39_TS6 BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Chip Fallback** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 79/80, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 79/80, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR39_TS7 BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR39_TS29 BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contact Chip** (unconfirmed)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 05/95, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 05/95, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR39_TS30 BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contactless Chip** (unconfirmed)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 07/86, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 07/86, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR39_TS31 BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR39_TS32 BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR39_TS33 BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR39_TS34 BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Chip Fallback** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 79/80, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 79/80, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR39_TS35 BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR39_TS43 BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contact Chip** (unconfirmed)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 05/95, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 05/95, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR39_TS44 BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contactless Chip** (unconfirmed)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 07/86, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 07/86, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR39_TS45 BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR39_TS46 BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR39_TS47 BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR39_TS48 BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Chip Fallback** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 79/80, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 79/80, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR39_TS49 BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR39_TS57 BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contact Chip** (unconfirmed)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 05/95, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 05/95, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR39_TS58 BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contactless Chip** (unconfirmed)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 07/86, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 07/86, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR39_TS59 BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR39_TS60 BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR39_TS61 BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR39_TS62 BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Chip Fallback** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 79/80, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 79/80, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR39_TS63 BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR39_TS83 BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contact Chip** (unconfirmed)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 05/95, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 05/95, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR39_TS84 BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contactless Chip** (unconfirmed)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 07/86, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 07/86, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR39_TS85 BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR39_TS86 BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR39_TS87 BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR39_TS88 BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Chip Fallback** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 79/80, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 79/80, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR39_TS89 BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR39_TS104 BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contact Chip** (unconfirmed)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 05/95, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 05/95, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR39_TS105 BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contactless Chip** (unconfirmed)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 07/86, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 07/86, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR39_TS106 BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR39_TS107 BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR39_TS108 BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR39_TS109 BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Chip Fallback** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 79/80, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 79/80, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR39_TS110 BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR39_TS130 BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contact Chip** (unconfirmed)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 05/95, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 05/95, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR39_TS131 BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contactless Chip** (unconfirmed)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 07/86, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 07/86, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR39_TS132 BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR39_TS133 BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR39_TS134 BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR39_TS135 BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Chip Fallback** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 79/80, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 79/80, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR39_TS136 BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

### Follow-on combinations (flow legs, not scenarios)

Reversal, time-out reversal, cancellation, void of a return and mail/phone reversal are steps of the original transaction's flow test cases (follow_on_leg_combinations.csv).

| Leg | Combination | Status | Usable flows | Blocked |
|---|---|---|---|---|
| BR39_LEG1 | Void of a Merchandise Return – EMV Contact Chip | unconfirmed | 1 | 0 |
| BR39_LEG2 | Void of a Merchandise Return – EMV Contactless Chip | unconfirmed | 1 | 0 |
| BR39_LEG3 | Void of a Merchandise Return – Magnetic Stripe | unconfirmed | 1 | 0 |
| BR39_LEG4 | Void of a Merchandise Return – Contactless Magnetic Stripe | unconfirmed | 1 | 0 |
| BR39_LEG5 | Void of a Merchandise Return – Manual / Keyed | unconfirmed | 1 | 0 |
| BR39_LEG6 | Void of a Merchandise Return – Chip Fallback | unconfirmed | 1 | 0 |
| BR39_LEG7 | Void of a Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | 1 | 0 |
| BR39_LEG8 | Purchase Reversal – EMV Contact Chip | unconfirmed | 1 | 0 |
| BR39_LEG9 | Purchase Reversal – EMV Contactless Chip | unconfirmed | 1 | 0 |
| BR39_LEG10 | Purchase Reversal – Magnetic Stripe | unconfirmed | 1 | 0 |
| BR39_LEG11 | Purchase Reversal – Contactless Magnetic Stripe | unconfirmed | 1 | 0 |
| BR39_LEG12 | Purchase Reversal – Manual / Keyed | unconfirmed | 1 | 0 |
| BR39_LEG13 | Purchase Reversal – Chip Fallback | unconfirmed | 1 | 0 |
| BR39_LEG14 | Purchase Reversal – Contactless Mobile Commerce Device | unconfirmed | 1 | 0 |
| BR39_LEG15 | Mail/Phone Reversal – Manual / Keyed | unconfirmed | 1 | 0 |
| BR39_LEG16 | Time-out Reversal – EMV Contact Chip | unconfirmed | 1 | 0 |
| BR39_LEG17 | Time-out Reversal – EMV Contactless Chip | unconfirmed | 1 | 0 |
| BR39_LEG18 | Time-out Reversal – Magnetic Stripe | unconfirmed | 1 | 0 |
| BR39_LEG19 | Time-out Reversal – Contactless Magnetic Stripe | unconfirmed | 1 | 0 |
| BR39_LEG20 | Time-out Reversal – Manual / Keyed | unconfirmed | 2 | 0 |
| BR39_LEG21 | Time-out Reversal – Chip Fallback | unconfirmed | 1 | 0 |
| BR39_LEG22 | Time-out Reversal – Contactless Mobile Commerce Device | unconfirmed | 1 | 0 |

### Scenarios requiring SME confirmation

The spec neither states nor rules out these pairs; the scenario is kept and flagged.

| ID | Scenario | Open pair(s) |
|---|---|---|
| BR39_TS1 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contact Chip | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR39_TS2 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contactless Chip | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR39_TS3 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR39_TS4 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS5 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS6 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Chip Fallback | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS7 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS8 | BUYPASS ATL105 Car Care Proprietary Mail/Phone Purchase – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS9 | BUYPASS ATL105 Car Care Proprietary Authorization Only – EMV Contact Chip | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR39_TS10 | BUYPASS ATL105 Car Care Proprietary Authorization Only – EMV Contactless Chip | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR39_TS11 | BUYPASS ATL105 Car Care Proprietary Authorization Only – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR39_TS12 | BUYPASS ATL105 Car Care Proprietary Authorization Only – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS13 | BUYPASS ATL105 Car Care Proprietary Authorization Only – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS14 | BUYPASS ATL105 Car Care Proprietary Authorization Only – Chip Fallback | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS15 | BUYPASS ATL105 Car Care Proprietary Authorization Only – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS16 | BUYPASS ATL105 Car Care Proprietary Mail/Phone Authorization Only – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS17 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – EMV Contact Chip | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR39_TS18 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – EMV Contactless Chip | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR39_TS19 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS20 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS21 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS22 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – Chip Fallback | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS23 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS24 | BUYPASS ATL105 Car Care Proprietary Account Verification – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS25 | BUYPASS ATL105 Car Care Proprietary Account Verification – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS26 | BUYPASS ATL105 Car Care Proprietary Account Verification – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS27 | BUYPASS ATL105 Car Care Proprietary Account Verification – Chip Fallback | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS28 | BUYPASS ATL105 Car Care Proprietary Account Verification – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS29 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contact Chip | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR39_TS30 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contactless Chip | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR39_TS31 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR39_TS32 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS33 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS34 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Chip Fallback | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS35 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS36 | BUYPASS ATL105 Car Care Proprietary Authorization Only – EMV Contact Chip | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR39_TS37 | BUYPASS ATL105 Car Care Proprietary Authorization Only – EMV Contactless Chip | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR39_TS38 | BUYPASS ATL105 Car Care Proprietary Authorization Only – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR39_TS39 | BUYPASS ATL105 Car Care Proprietary Authorization Only – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS40 | BUYPASS ATL105 Car Care Proprietary Authorization Only – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS41 | BUYPASS ATL105 Car Care Proprietary Authorization Only – Chip Fallback | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS42 | BUYPASS ATL105 Car Care Proprietary Authorization Only – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS43 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contact Chip | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR39_TS44 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contactless Chip | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR39_TS45 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR39_TS46 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS47 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS48 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Chip Fallback | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS49 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS50 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – EMV Contact Chip | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR39_TS51 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – EMV Contactless Chip | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR39_TS52 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS53 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS54 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS55 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – Chip Fallback | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS56 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS57 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contact Chip | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR39_TS58 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contactless Chip | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR39_TS59 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR39_TS60 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS61 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS62 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Chip Fallback | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS63 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS64 | BUYPASS ATL105 Car Care Proprietary Authorization Only – EMV Contact Chip | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR39_TS65 | BUYPASS ATL105 Car Care Proprietary Authorization Only – EMV Contactless Chip | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR39_TS66 | BUYPASS ATL105 Car Care Proprietary Authorization Only – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR39_TS67 | BUYPASS ATL105 Car Care Proprietary Authorization Only – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS68 | BUYPASS ATL105 Car Care Proprietary Authorization Only – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS69 | BUYPASS ATL105 Car Care Proprietary Authorization Only – Chip Fallback | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS70 | BUYPASS ATL105 Car Care Proprietary Authorization Only – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS71 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – EMV Contact Chip | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR39_TS72 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – EMV Contactless Chip | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR39_TS73 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS74 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS75 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS76 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – Chip Fallback | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS77 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS78 | BUYPASS ATL105 Car Care Proprietary Account Verification – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS79 | BUYPASS ATL105 Car Care Proprietary Account Verification – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS80 | BUYPASS ATL105 Car Care Proprietary Account Verification – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS81 | BUYPASS ATL105 Car Care Proprietary Account Verification – Chip Fallback | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS82 | BUYPASS ATL105 Car Care Proprietary Account Verification – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS83 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contact Chip | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR39_TS84 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contactless Chip | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR39_TS85 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR39_TS86 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS87 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS88 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Chip Fallback | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS89 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS90 | BUYPASS ATL105 Car Care Proprietary Authorization Only – EMV Contact Chip | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR39_TS91 | BUYPASS ATL105 Car Care Proprietary Authorization Only – EMV Contactless Chip | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR39_TS92 | BUYPASS ATL105 Car Care Proprietary Authorization Only – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR39_TS93 | BUYPASS ATL105 Car Care Proprietary Authorization Only – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS94 | BUYPASS ATL105 Car Care Proprietary Authorization Only – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS95 | BUYPASS ATL105 Car Care Proprietary Authorization Only – Chip Fallback | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS96 | BUYPASS ATL105 Car Care Proprietary Authorization Only – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS97 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – EMV Contact Chip | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR39_TS98 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – EMV Contactless Chip | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR39_TS99 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS100 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS101 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS102 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – Chip Fallback | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS103 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS104 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contact Chip | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR39_TS105 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contactless Chip | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR39_TS106 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR39_TS107 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS108 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS109 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Chip Fallback | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS110 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS111 | BUYPASS ATL105 Car Care Proprietary Authorization Only – EMV Contact Chip | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR39_TS112 | BUYPASS ATL105 Car Care Proprietary Authorization Only – EMV Contactless Chip | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR39_TS113 | BUYPASS ATL105 Car Care Proprietary Authorization Only – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR39_TS114 | BUYPASS ATL105 Car Care Proprietary Authorization Only – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS115 | BUYPASS ATL105 Car Care Proprietary Authorization Only – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS116 | BUYPASS ATL105 Car Care Proprietary Authorization Only – Chip Fallback | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS117 | BUYPASS ATL105 Car Care Proprietary Authorization Only – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS118 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – EMV Contact Chip | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR39_TS119 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – EMV Contactless Chip | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR39_TS120 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS121 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS122 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS123 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – Chip Fallback | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS124 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS125 | BUYPASS ATL105 Car Care Proprietary Account Verification – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS126 | BUYPASS ATL105 Car Care Proprietary Account Verification – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS127 | BUYPASS ATL105 Car Care Proprietary Account Verification – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS128 | BUYPASS ATL105 Car Care Proprietary Account Verification – Chip Fallback | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS129 | BUYPASS ATL105 Car Care Proprietary Account Verification – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS130 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contact Chip | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR39_TS131 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – EMV Contactless Chip | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR39_TS132 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR39_TS133 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS134 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS135 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Chip Fallback | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS136 | BUYPASS ATL105 Car Care Proprietary Purchase/Capture – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS137 | BUYPASS ATL105 Car Care Proprietary Authorization Only – EMV Contact Chip | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR39_TS138 | BUYPASS ATL105 Car Care Proprietary Authorization Only – EMV Contactless Chip | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR39_TS139 | BUYPASS ATL105 Car Care Proprietary Authorization Only – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR39_TS140 | BUYPASS ATL105 Car Care Proprietary Authorization Only – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS141 | BUYPASS ATL105 Car Care Proprietary Authorization Only – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS142 | BUYPASS ATL105 Car Care Proprietary Authorization Only – Chip Fallback | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS143 | BUYPASS ATL105 Car Care Proprietary Authorization Only – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS144 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – EMV Contact Chip | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR39_TS145 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – EMV Contactless Chip | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR39_TS146 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS147 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS148 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS149 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – Chip Fallback | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS150 | BUYPASS ATL105 Car Care Proprietary Merchandise Return – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS151 | BUYPASS ATL105 Car Care Proprietary Account Verification – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS152 | BUYPASS ATL105 Car Care Proprietary Account Verification – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS153 | BUYPASS ATL105 Car Care Proprietary Account Verification – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS154 | BUYPASS ATL105 Car Care Proprietary Account Verification – Chip Fallback | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR39_TS155 | BUYPASS ATL105 Car Care Proprietary Account Verification – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |

### Excluded combinations (not scenarios)

| Combination | Blocking pair | Evidence |
|---|---|---|
| ATL105 Car Care Proprietary Credential on File Purchase/Capture | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 Car Care Proprietary EMV Contact Chip Mail/Phone Purchase | Mail/Phone Purchase x EMV Contact Chip | p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Car Care Proprietary EMV Contactless Chip Mail/Phone Purchase | Mail/Phone Purchase x EMV Contactless Chip | p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Car Care Proprietary Magnetic Stripe Mail/Phone Purchase | Mail/Phone Purchase x Magnetic Stripe | p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Car Care Proprietary Contactless Magnetic Stripe Mail/Phone Purchase | Mail/Phone Purchase x Contactless Magnetic Stripe | p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Car Care Proprietary Chip Fallback Mail/Phone Purchase | Mail/Phone Purchase x Chip Fallback | p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Car Care Proprietary Credential on File Mail/Phone Purchase | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 Car Care Proprietary Contactless Mobile Commerce Device Mail/Phone Purchase | Mail/Phone Purchase x Contactless Mobile Commerce Device | p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Car Care Proprietary Credential on File Authorization Only | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 Car Care Proprietary EMV Contact Chip Mail/Phone Authorization Only | Mail/Phone Authorization Only x EMV Contact Chip | p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Car Care Proprietary EMV Contactless Chip Mail/Phone Authorization Only | Mail/Phone Authorization Only x EMV Contactless Chip | p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Car Care Proprietary Magnetic Stripe Mail/Phone Authorization Only | Mail/Phone Authorization Only x Magnetic Stripe | p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Car Care Proprietary Contactless Magnetic Stripe Mail/Phone Authorization Only | Mail/Phone Authorization Only x Contactless Magnetic Stripe | p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Car Care Proprietary Chip Fallback Mail/Phone Authorization Only | Mail/Phone Authorization Only x Chip Fallback | p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Car Care Proprietary Credential on File Mail/Phone Authorization Only | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 Car Care Proprietary Contactless Mobile Commerce Device Mail/Phone Authorization Only | Mail/Phone Authorization Only x Contactless Mobile Commerce Device | p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Car Care Proprietary Credential on File Merchandise Return | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 Car Care Proprietary Credential on File Void of a Merchandise Return | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 Car Care Proprietary Credential on File Purchase Reversal | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 Car Care Proprietary EMV Contact Chip Mail/Phone Reversal | Mail/Phone Reversal x EMV Contact Chip | p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Car Care Proprietary EMV Contactless Chip Mail/Phone Reversal | Mail/Phone Reversal x EMV Contactless Chip | p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Car Care Proprietary Magnetic Stripe Mail/Phone Reversal | Mail/Phone Reversal x Magnetic Stripe | p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Car Care Proprietary Contactless Magnetic Stripe Mail/Phone Reversal | Mail/Phone Reversal x Contactless Magnetic Stripe | p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Car Care Proprietary Chip Fallback Mail/Phone Reversal | Mail/Phone Reversal x Chip Fallback | p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Car Care Proprietary Credential on File Mail/Phone Reversal | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 Car Care Proprietary Contactless Mobile Commerce Device Mail/Phone Reversal | Mail/Phone Reversal x Contactless Mobile Commerce Device | p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Car Care Proprietary Credential on File Time-out Reversal | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 Car Care Proprietary EMV Contact Chip Cancellation | Proprietary x Cancellation | p.546 "S Cancellation Cancels a stored value card, credit Authorization Only transaction, and debit Authorization Only transaction" |
| ATL105 Car Care Proprietary EMV Contactless Chip Cancellation | Proprietary x Cancellation | p.546 "S Cancellation Cancels a stored value card, credit Authorization Only transaction, and debit Authorization Only transaction" |
| ATL105 Car Care Proprietary Magnetic Stripe Cancellation | Proprietary x Cancellation | p.546 "S Cancellation Cancels a stored value card, credit Authorization Only transaction, and debit Authorization Only transaction" |
| ATL105 Car Care Proprietary Contactless Magnetic Stripe Cancellation | Proprietary x Cancellation | p.546 "S Cancellation Cancels a stored value card, credit Authorization Only transaction, and debit Authorization Only transaction" |
| ATL105 Car Care Proprietary Manual / Keyed Cancellation | Proprietary x Cancellation | p.546 "S Cancellation Cancels a stored value card, credit Authorization Only transaction, and debit Authorization Only transaction" |
| ATL105 Car Care Proprietary Chip Fallback Cancellation | Proprietary x Cancellation | p.546 "S Cancellation Cancels a stored value card, credit Authorization Only transaction, and debit Authorization Only transaction" |
| ATL105 Car Care Proprietary Credential on File Cancellation | Proprietary x Cancellation | p.546 "S Cancellation Cancels a stored value card, credit Authorization Only transaction, and debit Authorization Only transaction" |
| ATL105 Car Care Proprietary Contactless Mobile Commerce Device Cancellation | Proprietary x Cancellation | p.546 "S Cancellation Cancels a stored value card, credit Authorization Only transaction, and debit Authorization Only transaction" |
| ATL105 Car Care Proprietary EMV Contact Chip Balance Inquiry | Proprietary x Balance Inquiry | p.546 "E Balance Inquiry Balance Inquiry-Credit, EBT cash benefits and stored value card" |
| ATL105 Car Care Proprietary EMV Contactless Chip Balance Inquiry | Proprietary x Balance Inquiry | p.546 "E Balance Inquiry Balance Inquiry-Credit, EBT cash benefits and stored value card" |
| ATL105 Car Care Proprietary Magnetic Stripe Balance Inquiry | Proprietary x Balance Inquiry | p.546 "E Balance Inquiry Balance Inquiry-Credit, EBT cash benefits and stored value card" |
| ATL105 Car Care Proprietary Contactless Magnetic Stripe Balance Inquiry | Proprietary x Balance Inquiry | p.546 "E Balance Inquiry Balance Inquiry-Credit, EBT cash benefits and stored value card" |
| ATL105 Car Care Proprietary Manual / Keyed Balance Inquiry | Proprietary x Balance Inquiry | p.546 "E Balance Inquiry Balance Inquiry-Credit, EBT cash benefits and stored value card" |
| ATL105 Car Care Proprietary Chip Fallback Balance Inquiry | Proprietary x Balance Inquiry | p.546 "E Balance Inquiry Balance Inquiry-Credit, EBT cash benefits and stored value card" |
| ATL105 Car Care Proprietary Credential on File Balance Inquiry | Proprietary x Balance Inquiry | p.546 "E Balance Inquiry Balance Inquiry-Credit, EBT cash benefits and stored value card" |
| ATL105 Car Care Proprietary Contactless Mobile Commerce Device Balance Inquiry | Proprietary x Balance Inquiry | p.546 "E Balance Inquiry Balance Inquiry-Credit, EBT cash benefits and stored value card" |
| ATL105 Car Care Proprietary EMV Contact Chip Account Verification | Account Verification x EMV Contact Chip | p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Car Care Proprietary EMV Contactless Chip Account Verification | Account Verification x EMV Contactless Chip | p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Car Care Proprietary Credential on File Account Verification | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 Car Care Proprietary EMV Contact Chip Token Registration | Proprietary x Token Registration; Token Registration x EMV Contact Chip | p.20 "The following card types are supported for both processing methods: Credit Debit Electronic Benefits Transfer (EBT)"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Car Care Proprietary EMV Contactless Chip Token Registration | Proprietary x Token Registration; Token Registration x EMV Contactless Chip | p.20 "The following card types are supported for both processing methods: Credit Debit Electronic Benefits Transfer (EBT)"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Car Care Proprietary Magnetic Stripe Token Registration | Proprietary x Token Registration | p.20 "The following card types are supported for both processing methods: Credit Debit Electronic Benefits Transfer (EBT)" |
| ATL105 Car Care Proprietary Contactless Magnetic Stripe Token Registration | Proprietary x Token Registration | p.20 "The following card types are supported for both processing methods: Credit Debit Electronic Benefits Transfer (EBT)" |
| ATL105 Car Care Proprietary Manual / Keyed Token Registration | Proprietary x Token Registration | p.20 "The following card types are supported for both processing methods: Credit Debit Electronic Benefits Transfer (EBT)" |
| ATL105 Car Care Proprietary Chip Fallback Token Registration | Proprietary x Token Registration | p.20 "The following card types are supported for both processing methods: Credit Debit Electronic Benefits Transfer (EBT)" |
| ATL105 Car Care Proprietary Credential on File Token Registration | Proprietary x Token Registration | p.20 "The following card types are supported for both processing methods: Credit Debit Electronic Benefits Transfer (EBT)" |
| ATL105 Car Care Proprietary Contactless Mobile Commerce Device Token Registration | Proprietary x Token Registration | p.20 "The following card types are supported for both processing methods: Credit Debit Electronic Benefits Transfer (EBT)" |
| ATL105 Car Care Proprietary EMV Contact Chip Activate | Proprietary x Activate; Activate x EMV Contact Chip | p.546 "K Activate Activate a stored value card"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Car Care Proprietary EMV Contactless Chip Activate | Proprietary x Activate; Activate x EMV Contactless Chip | p.546 "K Activate Activate a stored value card"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Car Care Proprietary Magnetic Stripe Activate | Proprietary x Activate | p.546 "K Activate Activate a stored value card" |
| ATL105 Car Care Proprietary Contactless Magnetic Stripe Activate | Proprietary x Activate | p.546 "K Activate Activate a stored value card" |
| ATL105 Car Care Proprietary Manual / Keyed Activate | Proprietary x Activate | p.546 "K Activate Activate a stored value card" |
| ATL105 Car Care Proprietary Chip Fallback Activate | Proprietary x Activate | p.546 "K Activate Activate a stored value card" |
| ATL105 Car Care Proprietary Credential on File Activate | Proprietary x Activate | p.546 "K Activate Activate a stored value card" |
| ATL105 Car Care Proprietary Contactless Mobile Commerce Device Activate | Proprietary x Activate | p.546 "K Activate Activate a stored value card" |
| ATL105 Car Care Proprietary EMV Contact Chip Deactivate | Proprietary x Deactivate; Deactivate x EMV Contact Chip | p.546 "L Deactivate Deactivate a stored value card"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Car Care Proprietary EMV Contactless Chip Deactivate | Proprietary x Deactivate; Deactivate x EMV Contactless Chip | p.546 "L Deactivate Deactivate a stored value card"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Car Care Proprietary Magnetic Stripe Deactivate | Proprietary x Deactivate | p.546 "L Deactivate Deactivate a stored value card" |
| ATL105 Car Care Proprietary Contactless Magnetic Stripe Deactivate | Proprietary x Deactivate | p.546 "L Deactivate Deactivate a stored value card" |
| ATL105 Car Care Proprietary Manual / Keyed Deactivate | Proprietary x Deactivate | p.546 "L Deactivate Deactivate a stored value card" |
| ATL105 Car Care Proprietary Chip Fallback Deactivate | Proprietary x Deactivate | p.546 "L Deactivate Deactivate a stored value card" |
| ATL105 Car Care Proprietary Credential on File Deactivate | Proprietary x Deactivate | p.546 "L Deactivate Deactivate a stored value card" |
| ATL105 Car Care Proprietary Contactless Mobile Commerce Device Deactivate | Proprietary x Deactivate | p.546 "L Deactivate Deactivate a stored value card" |
| ATL105 Car Care Proprietary EMV Contact Chip Balance Merge | Proprietary x Balance Merge; Balance Merge x EMV Contact Chip | p.546 "M Balance Merge Merge the balances of two stored value cards"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Car Care Proprietary EMV Contactless Chip Balance Merge | Proprietary x Balance Merge; Balance Merge x EMV Contactless Chip | p.546 "M Balance Merge Merge the balances of two stored value cards"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Car Care Proprietary Magnetic Stripe Balance Merge | Proprietary x Balance Merge | p.546 "M Balance Merge Merge the balances of two stored value cards" |
| ATL105 Car Care Proprietary Contactless Magnetic Stripe Balance Merge | Proprietary x Balance Merge | p.546 "M Balance Merge Merge the balances of two stored value cards" |
| ATL105 Car Care Proprietary Manual / Keyed Balance Merge | Proprietary x Balance Merge | p.546 "M Balance Merge Merge the balances of two stored value cards" |
| ATL105 Car Care Proprietary Chip Fallback Balance Merge | Proprietary x Balance Merge | p.546 "M Balance Merge Merge the balances of two stored value cards" |
| ATL105 Car Care Proprietary Credential on File Balance Merge | Proprietary x Balance Merge | p.546 "M Balance Merge Merge the balances of two stored value cards" |
| ATL105 Car Care Proprietary Contactless Mobile Commerce Device Balance Merge | Proprietary x Balance Merge | p.546 "M Balance Merge Merge the balances of two stored value cards" |
| ATL105 Car Care Proprietary EMV Contact Chip Replace Card | Proprietary x Replace Card; Replace Card x EMV Contact Chip | p.546 "N Replace Card Replace a stored value card"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Car Care Proprietary EMV Contactless Chip Replace Card | Proprietary x Replace Card; Replace Card x EMV Contactless Chip | p.546 "N Replace Card Replace a stored value card"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Car Care Proprietary Magnetic Stripe Replace Card | Proprietary x Replace Card | p.546 "N Replace Card Replace a stored value card" |
| ATL105 Car Care Proprietary Contactless Magnetic Stripe Replace Card | Proprietary x Replace Card | p.546 "N Replace Card Replace a stored value card" |
| ATL105 Car Care Proprietary Manual / Keyed Replace Card | Proprietary x Replace Card | p.546 "N Replace Card Replace a stored value card" |
| ATL105 Car Care Proprietary Chip Fallback Replace Card | Proprietary x Replace Card | p.546 "N Replace Card Replace a stored value card" |
| ATL105 Car Care Proprietary Credential on File Replace Card | Proprietary x Replace Card | p.546 "N Replace Card Replace a stored value card" |
| ATL105 Car Care Proprietary Contactless Mobile Commerce Device Replace Card | Proprietary x Replace Card | p.546 "N Replace Card Replace a stored value card" |
| ATL105 Car Care Proprietary EMV Contact Chip Recharge Card | Proprietary x Recharge Card; Recharge Card x EMV Contact Chip | p.546 "Q Recharge Card Recharge a stored value card"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Car Care Proprietary EMV Contactless Chip Recharge Card | Proprietary x Recharge Card; Recharge Card x EMV Contactless Chip | p.546 "Q Recharge Card Recharge a stored value card"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Car Care Proprietary Magnetic Stripe Recharge Card | Proprietary x Recharge Card | p.546 "Q Recharge Card Recharge a stored value card" |
| ATL105 Car Care Proprietary Contactless Magnetic Stripe Recharge Card | Proprietary x Recharge Card | p.546 "Q Recharge Card Recharge a stored value card" |
| ATL105 Car Care Proprietary Manual / Keyed Recharge Card | Proprietary x Recharge Card | p.546 "Q Recharge Card Recharge a stored value card" |
| ATL105 Car Care Proprietary Chip Fallback Recharge Card | Proprietary x Recharge Card | p.546 "Q Recharge Card Recharge a stored value card" |
| ATL105 Car Care Proprietary Credential on File Recharge Card | Proprietary x Recharge Card | p.546 "Q Recharge Card Recharge a stored value card" |
| ATL105 Car Care Proprietary Contactless Mobile Commerce Device Recharge Card | Proprietary x Recharge Card | p.546 "Q Recharge Card Recharge a stored value card" |
| ATL105 Car Care Proprietary EMV Contact Chip RBC Loyalty Lookup | Proprietary x RBC Loyalty Lookup; RBC Loyalty Lookup x EMV Contact Chip | p.546 "D RBC Loyalty Lookup Identify the loyalty number associated with an RBC card"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Car Care Proprietary EMV Contactless Chip RBC Loyalty Lookup | Proprietary x RBC Loyalty Lookup; RBC Loyalty Lookup x EMV Contactless Chip | p.546 "D RBC Loyalty Lookup Identify the loyalty number associated with an RBC card"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Car Care Proprietary Magnetic Stripe RBC Loyalty Lookup | Proprietary x RBC Loyalty Lookup | p.546 "D RBC Loyalty Lookup Identify the loyalty number associated with an RBC card" |
| ATL105 Car Care Proprietary Contactless Magnetic Stripe RBC Loyalty Lookup | Proprietary x RBC Loyalty Lookup | p.546 "D RBC Loyalty Lookup Identify the loyalty number associated with an RBC card" |
| ATL105 Car Care Proprietary Manual / Keyed RBC Loyalty Lookup | Proprietary x RBC Loyalty Lookup | p.546 "D RBC Loyalty Lookup Identify the loyalty number associated with an RBC card" |
| ATL105 Car Care Proprietary Chip Fallback RBC Loyalty Lookup | Proprietary x RBC Loyalty Lookup | p.546 "D RBC Loyalty Lookup Identify the loyalty number associated with an RBC card" |
| ATL105 Car Care Proprietary Credential on File RBC Loyalty Lookup | Proprietary x RBC Loyalty Lookup | p.546 "D RBC Loyalty Lookup Identify the loyalty number associated with an RBC card" |
| ATL105 Car Care Proprietary Contactless Mobile Commerce Device RBC Loyalty Lookup | Proprietary x RBC Loyalty Lookup | p.546 "D RBC Loyalty Lookup Identify the loyalty number associated with an RBC card" |
| ATL105 Car Care Proprietary EMV Contact Chip Loyalty Advice Function | Proprietary x Loyalty Advice Function; Loyalty Advice Function x EMV Contact Chip | p.136 "The following loyalty advice functions are supported for loyalty card processing"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Car Care Proprietary EMV Contactless Chip Loyalty Advice Function | Proprietary x Loyalty Advice Function; Loyalty Advice Function x EMV Contactless Chip | p.136 "The following loyalty advice functions are supported for loyalty card processing"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Car Care Proprietary Magnetic Stripe Loyalty Advice Function | Proprietary x Loyalty Advice Function | p.136 "The following loyalty advice functions are supported for loyalty card processing" |
| ATL105 Car Care Proprietary Contactless Magnetic Stripe Loyalty Advice Function | Proprietary x Loyalty Advice Function | p.136 "The following loyalty advice functions are supported for loyalty card processing" |
| ATL105 Car Care Proprietary Manual / Keyed Loyalty Advice Function | Proprietary x Loyalty Advice Function | p.136 "The following loyalty advice functions are supported for loyalty card processing" |
| ATL105 Car Care Proprietary Chip Fallback Loyalty Advice Function | Proprietary x Loyalty Advice Function | p.136 "The following loyalty advice functions are supported for loyalty card processing" |
| ATL105 Car Care Proprietary Credential on File Loyalty Advice Function | Proprietary x Loyalty Advice Function | p.136 "The following loyalty advice functions are supported for loyalty card processing" |
| ATL105 Car Care Proprietary Contactless Mobile Commerce Device Loyalty Advice Function | Proprietary x Loyalty Advice Function | p.136 "The following loyalty advice functions are supported for loyalty card processing" |

### Spec citations behind these scenarios

-  p.512 (Appendix C): "39 Car Care Proprietary"
- SRC-ATL105-PDF-001 p.81 (anchored:A-SALE-PREAUTH-TRACK): "If a Pre-Auth transaction is approved offline, the full track data must be sent. Also if a Sale transaction is approved offline, the full track data must be sent"
- SRC-ATL105-PDF-001 p.161 (10.14.2.4 Supported Transaction Types): "The following point-of-sale transactions are supported for EMV card processing: ... Authorization Only"
- SRC-ATL105-PDF-001 p.161 (10.14.2.4 Supported Transaction Types): "The following point-of-sale transactions are supported for EMV card processing: ... Merchandise Return"
- SRC-ATL105-PDF-001 p.161 (10.14.2.4 Supported Transaction Types): "The following point-of-sale transactions are supported for EMV card processing: ... Purchase"

