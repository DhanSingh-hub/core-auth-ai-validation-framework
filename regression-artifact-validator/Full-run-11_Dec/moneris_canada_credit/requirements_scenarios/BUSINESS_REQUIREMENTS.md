# Business Requirements - full-atl105

Selection: **platform=BUYPASS, spec=ATL105**. A Business Requirement (BR) is one Platform x Spec x Network x Card Program inside the selection; every spec-evaluated original transaction category x entry mode under it is a Scenario. Follow-on categories are flow legs.

- Dimension mapping status: **candidate** (not SME-approved; built with --allow-unapproved)
- Mapping built from the current knowledge base: **True**
- Validation: **passed**
- Built: 2026-12-10T12:24:47.811992+00:00

| BR | Name | Spec | Scenarios | valid | valid (conditional) | requires SME | multi-leg | with gaps | excluded | supporting rules |
|---|---|---|---|---|---|---|---|---|---|---|
| BR14 | BUYPASS ATL105 Moneris (Canada) Credit | ATL105 2026-5 | 30 | 16 | 0 | 12 | 0 | 0 | 101 | 218 |

## BR14. BUYPASS ATL105 Moneris (Canada) Credit

`BR-FA511A0A` - status **built**

Programs: Credit 30. Transaction categories: 6. Entry modes: 7. Scenarios with a pre-authorized variant: 7.

### Scenarios

| ID | Scenario | Status | SME | Kind | Txn type | Entry mode | Card type | Message | Rules | Gaps |
|---|---|---|---|---|---|---|---|---|---|---|
| BR14_TS1 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 05, 95 | 020 (program_domain) | EMV Financial Transaction Request | 177 | 0 |
| BR14_TS2 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 07, 86 | 020 (program_domain) | EMV Financial Transaction Request | 148 | 0 |
| BR14_TS3 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe | valid |  | single-leg +pre-auth | 0, 4 | 02, 90 | 020 (program_domain) | Financial Transaction Request | 85 | 0 |
| BR14_TS4 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe | valid |  | single-leg +pre-auth | 0, 4 | 91 | 020 (program_domain) | Financial Transaction Request | 79 | 0 |
| BR14_TS5 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Manual / Keyed | valid |  | single-leg +pre-auth | 0, 4 | 01 | 020 (program_domain) | Financial Transaction Request | 81 | 0 |
| BR14_TS6 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Chip Fallback | valid |  | single-leg +pre-auth | 0, 4 | 79, 80 | 020 (program_domain) | Financial Transaction Request | 95 | 0 |
| BR14_TS7 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 020 (program_domain) | Financial Transaction Request | 79 | 0 |
| BR14_TS8 | BUYPASS ATL105 Moneris (Canada) Credit Mail/Phone Purchase – Manual / Keyed | valid |  | single-leg | 6 | 01 | 020 (program_domain) | Financial Transaction Request | 77 | 0 |
| BR14_TS9 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip | unconfirmed | yes | single-leg | 3, 5 | 05, 95 | 020 (program_domain) | EMV Financial Transaction Request | 183 | 0 |
| BR14_TS10 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip | unconfirmed | yes | single-leg | 3, 5 | 07, 86 | 020 (program_domain) | EMV Financial Transaction Request | 156 | 0 |
| BR14_TS11 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Magnetic Stripe | valid |  | single-leg | 3, 5 | 02, 90 | 020 (program_domain) | Financial Transaction Request | 92 | 0 |
| BR14_TS12 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Magnetic Stripe | valid |  | single-leg | 3, 5 | 91 | 020 (program_domain) | Financial Transaction Request | 86 | 0 |
| BR14_TS13 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Manual / Keyed | valid |  | single-leg | 3, 5 | 01 | 020 (program_domain) | Financial Transaction Request | 89 | 0 |
| BR14_TS14 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Chip Fallback | valid |  | single-leg | 3, 5 | 79, 80 | 020 (program_domain) | Financial Transaction Request | 102 | 0 |
| BR14_TS15 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 020 (program_domain) | Financial Transaction Request | 86 | 0 |
| BR14_TS16 | BUYPASS ATL105 Moneris (Canada) Credit Mail/Phone Authorization Only – Manual / Keyed | valid |  | single-leg | B | 01 | 020 (program_domain) | Financial Transaction Request | 78 | 0 |
| BR14_TS17 | BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – EMV Contact Chip | unconfirmed | yes | single-leg | 7 | 05, 95 | 020 (program_domain) | EMV Financial Transaction Request | 174 | 0 |
| BR14_TS18 | BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – EMV Contactless Chip | unconfirmed | yes | single-leg | 7 | 07, 86 | 020 (program_domain) | EMV Financial Transaction Request | 148 | 0 |
| BR14_TS19 | BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Magnetic Stripe | spec_implied |  | single-leg | 7 | 02, 90 | 020 (program_domain) | Financial Transaction Request | 83 | 0 |
| BR14_TS20 | BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Contactless Magnetic Stripe | valid |  | single-leg | 7 | 91 | 020 (program_domain) | Financial Transaction Request | 77 | 0 |
| BR14_TS21 | BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Manual / Keyed | valid |  | single-leg | 7 | 01 | 020 (program_domain) | Financial Transaction Request | 79 | 0 |
| BR14_TS22 | BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Chip Fallback | valid |  | single-leg | 7 | 79, 80 | 020 (program_domain) | Financial Transaction Request | 93 | 0 |
| BR14_TS23 | BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 020 (program_domain) | Financial Transaction Request | 77 | 0 |
| BR14_TS24 | BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – EMV Contact Chip | unconfirmed | yes | single-leg | E | 05, 95 | 020 (program_domain) | EMV Financial Transaction Request | 170 | 0 |
| BR14_TS25 | BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – EMV Contactless Chip | unconfirmed | yes | single-leg | E | 07, 86 | 020 (program_domain) | EMV Financial Transaction Request | 144 | 0 |
| BR14_TS26 | BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Magnetic Stripe | spec_implied |  | single-leg | E | 02, 90 | 020 (program_domain) | Financial Transaction Request | 81 | 0 |
| BR14_TS27 | BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Contactless Magnetic Stripe | valid |  | single-leg | E | 91 | 020 (program_domain) | Financial Transaction Request | 75 | 0 |
| BR14_TS28 | BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Manual / Keyed | valid |  | single-leg | E | 01 | 020 (program_domain) | Financial Transaction Request | 77 | 0 |
| BR14_TS29 | BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Chip Fallback | valid |  | single-leg | E | 79, 80 | 020 (program_domain) | Financial Transaction Request | 91 | 0 |
| BR14_TS30 | BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | E | 82 | 020 (program_domain) | Financial Transaction Request | 75 | 0 |
| BR14_TS31 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 05, 95 | 020 (program_domain) | EMV Financial Transaction Request | 177 | 0 |
| BR14_TS32 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 07, 86 | 020 (program_domain) | EMV Financial Transaction Request | 148 | 0 |
| BR14_TS33 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe | valid |  | single-leg +pre-auth | 0, 4 | 02, 90 | 020 (program_domain) | Financial Transaction Request | 85 | 0 |
| BR14_TS34 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe | valid |  | single-leg +pre-auth | 0, 4 | 91 | 020 (program_domain) | Financial Transaction Request | 79 | 0 |
| BR14_TS35 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 020 (program_domain) | Financial Transaction Request | 79 | 0 |
| BR14_TS36 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip | unconfirmed | yes | single-leg | 3, 5 | 05, 95 | 020 (program_domain) | EMV Financial Transaction Request | 183 | 0 |
| BR14_TS37 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip | unconfirmed | yes | single-leg | 3, 5 | 07, 86 | 020 (program_domain) | EMV Financial Transaction Request | 156 | 0 |
| BR14_TS38 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Magnetic Stripe | valid |  | single-leg | 3, 5 | 02, 90 | 020 (program_domain) | Financial Transaction Request | 92 | 0 |
| BR14_TS39 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Magnetic Stripe | valid |  | single-leg | 3, 5 | 91 | 020 (program_domain) | Financial Transaction Request | 86 | 0 |
| BR14_TS40 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 020 (program_domain) | Financial Transaction Request | 86 | 0 |
| BR14_TS41 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 05, 95 | 020 (program_domain) | EMV Financial Transaction Request | 177 | 0 |
| BR14_TS42 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 07, 86 | 020 (program_domain) | EMV Financial Transaction Request | 148 | 0 |
| BR14_TS43 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe | valid |  | single-leg +pre-auth | 0, 4 | 02, 90 | 020 (program_domain) | Financial Transaction Request | 85 | 0 |
| BR14_TS44 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe | valid |  | single-leg +pre-auth | 0, 4 | 91 | 020 (program_domain) | Financial Transaction Request | 79 | 0 |
| BR14_TS45 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Manual / Keyed | valid |  | single-leg +pre-auth | 0, 4 | 01 | 020 (program_domain) | Financial Transaction Request | 81 | 0 |
| BR14_TS46 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Chip Fallback | valid |  | single-leg +pre-auth | 0, 4 | 79, 80 | 020 (program_domain) | Financial Transaction Request | 95 | 0 |
| BR14_TS47 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 020 (program_domain) | Financial Transaction Request | 79 | 0 |
| BR14_TS48 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip | unconfirmed | yes | single-leg | 3, 5 | 05, 95 | 020 (program_domain) | EMV Financial Transaction Request | 183 | 0 |
| BR14_TS49 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip | unconfirmed | yes | single-leg | 3, 5 | 07, 86 | 020 (program_domain) | EMV Financial Transaction Request | 156 | 0 |
| BR14_TS50 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Magnetic Stripe | valid |  | single-leg | 3, 5 | 02, 90 | 020 (program_domain) | Financial Transaction Request | 92 | 0 |
| BR14_TS51 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Magnetic Stripe | valid |  | single-leg | 3, 5 | 91 | 020 (program_domain) | Financial Transaction Request | 86 | 0 |
| BR14_TS52 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Manual / Keyed | valid |  | single-leg | 3, 5 | 01 | 020 (program_domain) | Financial Transaction Request | 89 | 0 |
| BR14_TS53 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Chip Fallback | valid |  | single-leg | 3, 5 | 79, 80 | 020 (program_domain) | Financial Transaction Request | 102 | 0 |
| BR14_TS54 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 020 (program_domain) | Financial Transaction Request | 86 | 0 |
| BR14_TS55 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 05, 95 | 020 (program_domain) | EMV Financial Transaction Request | 177 | 0 |
| BR14_TS56 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 07, 86 | 020 (program_domain) | EMV Financial Transaction Request | 148 | 0 |
| BR14_TS57 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe | valid |  | single-leg +pre-auth | 0, 4 | 02, 90 | 020 (program_domain) | Financial Transaction Request | 85 | 0 |
| BR14_TS58 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe | valid |  | single-leg +pre-auth | 0, 4 | 91 | 020 (program_domain) | Financial Transaction Request | 79 | 0 |
| BR14_TS59 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 020 (program_domain) | Financial Transaction Request | 79 | 0 |
| BR14_TS60 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip | unconfirmed | yes | single-leg | 3, 5 | 05, 95 | 020 (program_domain) | EMV Financial Transaction Request | 183 | 0 |
| BR14_TS61 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip | unconfirmed | yes | single-leg | 3, 5 | 07, 86 | 020 (program_domain) | EMV Financial Transaction Request | 156 | 0 |
| BR14_TS62 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Magnetic Stripe | valid |  | single-leg | 3, 5 | 02, 90 | 020 (program_domain) | Financial Transaction Request | 92 | 0 |
| BR14_TS63 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Magnetic Stripe | valid |  | single-leg | 3, 5 | 91 | 020 (program_domain) | Financial Transaction Request | 86 | 0 |
| BR14_TS64 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 020 (program_domain) | Financial Transaction Request | 86 | 0 |
| BR14_TS65 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 05, 95 | 020 (program_domain) | EMV Financial Transaction Request | 177 | 0 |
| BR14_TS66 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 07, 86 | 020 (program_domain) | EMV Financial Transaction Request | 148 | 0 |
| BR14_TS67 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe | valid |  | single-leg +pre-auth | 0, 4 | 02, 90 | 020 (program_domain) | Financial Transaction Request | 85 | 0 |
| BR14_TS68 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe | valid |  | single-leg +pre-auth | 0, 4 | 91 | 020 (program_domain) | Financial Transaction Request | 79 | 0 |
| BR14_TS69 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Manual / Keyed | valid |  | single-leg +pre-auth | 0, 4 | 01 | 020 (program_domain) | Financial Transaction Request | 81 | 0 |
| BR14_TS70 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Chip Fallback | valid |  | single-leg +pre-auth | 0, 4 | 79, 80 | 020 (program_domain) | Financial Transaction Request | 95 | 0 |
| BR14_TS71 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 020 (program_domain) | Financial Transaction Request | 79 | 0 |
| BR14_TS72 | BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – EMV Contact Chip | unconfirmed | yes | single-leg | 7 | 05, 95 | 020 (program_domain) | EMV Financial Transaction Request | 174 | 0 |
| BR14_TS73 | BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – EMV Contactless Chip | unconfirmed | yes | single-leg | 7 | 07, 86 | 020 (program_domain) | EMV Financial Transaction Request | 148 | 0 |
| BR14_TS74 | BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Magnetic Stripe | spec_implied |  | single-leg | 7 | 02, 90 | 020 (program_domain) | Financial Transaction Request | 83 | 0 |
| BR14_TS75 | BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Contactless Magnetic Stripe | valid |  | single-leg | 7 | 91 | 020 (program_domain) | Financial Transaction Request | 77 | 0 |
| BR14_TS76 | BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Manual / Keyed | valid |  | single-leg | 7 | 01 | 020 (program_domain) | Financial Transaction Request | 79 | 0 |
| BR14_TS77 | BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Chip Fallback | valid |  | single-leg | 7 | 79, 80 | 020 (program_domain) | Financial Transaction Request | 93 | 0 |
| BR14_TS78 | BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 020 (program_domain) | Financial Transaction Request | 77 | 0 |
| BR14_TS79 | BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – EMV Contact Chip | unconfirmed | yes | single-leg | E | 05, 95 | 020 (program_domain) | EMV Financial Transaction Request | 170 | 0 |
| BR14_TS80 | BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – EMV Contactless Chip | unconfirmed | yes | single-leg | E | 07, 86 | 020 (program_domain) | EMV Financial Transaction Request | 144 | 0 |
| BR14_TS81 | BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Magnetic Stripe | spec_implied |  | single-leg | E | 02, 90 | 020 (program_domain) | Financial Transaction Request | 81 | 0 |
| BR14_TS82 | BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Contactless Magnetic Stripe | valid |  | single-leg | E | 91 | 020 (program_domain) | Financial Transaction Request | 75 | 0 |
| BR14_TS83 | BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Manual / Keyed | valid |  | single-leg | E | 01 | 020 (program_domain) | Financial Transaction Request | 77 | 0 |
| BR14_TS84 | BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Chip Fallback | valid |  | single-leg | E | 79, 80 | 020 (program_domain) | Financial Transaction Request | 91 | 0 |
| BR14_TS85 | BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | E | 82 | 020 (program_domain) | Financial Transaction Request | 75 | 0 |
| BR14_TS86 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 05, 95 | 020 (program_domain) | EMV Financial Transaction Request | 177 | 0 |
| BR14_TS87 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 07, 86 | 020 (program_domain) | EMV Financial Transaction Request | 148 | 0 |
| BR14_TS88 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe | valid |  | single-leg +pre-auth | 0, 4 | 02, 90 | 020 (program_domain) | Financial Transaction Request | 85 | 0 |
| BR14_TS89 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe | valid |  | single-leg +pre-auth | 0, 4 | 91 | 020 (program_domain) | Financial Transaction Request | 79 | 0 |
| BR14_TS90 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 020 (program_domain) | Financial Transaction Request | 79 | 0 |
| BR14_TS91 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip | unconfirmed | yes | single-leg | 3, 5 | 05, 95 | 020 (program_domain) | EMV Financial Transaction Request | 183 | 0 |
| BR14_TS92 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip | unconfirmed | yes | single-leg | 3, 5 | 07, 86 | 020 (program_domain) | EMV Financial Transaction Request | 156 | 0 |
| BR14_TS93 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Magnetic Stripe | valid |  | single-leg | 3, 5 | 02, 90 | 020 (program_domain) | Financial Transaction Request | 92 | 0 |
| BR14_TS94 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Magnetic Stripe | valid |  | single-leg | 3, 5 | 91 | 020 (program_domain) | Financial Transaction Request | 86 | 0 |
| BR14_TS95 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 020 (program_domain) | Financial Transaction Request | 86 | 0 |
| BR14_TS96 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 05, 95 | 020 (program_domain) | EMV Financial Transaction Request | 177 | 0 |
| BR14_TS97 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 07, 86 | 020 (program_domain) | EMV Financial Transaction Request | 148 | 0 |
| BR14_TS98 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe | valid |  | single-leg +pre-auth | 0, 4 | 02, 90 | 020 (program_domain) | Financial Transaction Request | 85 | 0 |
| BR14_TS99 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe | valid |  | single-leg +pre-auth | 0, 4 | 91 | 020 (program_domain) | Financial Transaction Request | 79 | 0 |
| BR14_TS100 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Manual / Keyed | valid |  | single-leg +pre-auth | 0, 4 | 01 | 020 (program_domain) | Financial Transaction Request | 81 | 0 |
| BR14_TS101 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Chip Fallback | valid |  | single-leg +pre-auth | 0, 4 | 79, 80 | 020 (program_domain) | Financial Transaction Request | 95 | 0 |
| BR14_TS102 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 020 (program_domain) | Financial Transaction Request | 79 | 0 |
| BR14_TS103 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip | unconfirmed | yes | single-leg | 3, 5 | 05, 95 | 020 (program_domain) | EMV Financial Transaction Request | 183 | 0 |
| BR14_TS104 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip | unconfirmed | yes | single-leg | 3, 5 | 07, 86 | 020 (program_domain) | EMV Financial Transaction Request | 156 | 0 |
| BR14_TS105 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Magnetic Stripe | valid |  | single-leg | 3, 5 | 02, 90 | 020 (program_domain) | Financial Transaction Request | 92 | 0 |
| BR14_TS106 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Magnetic Stripe | valid |  | single-leg | 3, 5 | 91 | 020 (program_domain) | Financial Transaction Request | 86 | 0 |
| BR14_TS107 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Manual / Keyed | valid |  | single-leg | 3, 5 | 01 | 020 (program_domain) | Financial Transaction Request | 89 | 0 |
| BR14_TS108 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Chip Fallback | valid |  | single-leg | 3, 5 | 79, 80 | 020 (program_domain) | Financial Transaction Request | 102 | 0 |
| BR14_TS109 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 020 (program_domain) | Financial Transaction Request | 86 | 0 |
| BR14_TS110 | BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – EMV Contact Chip | unconfirmed | yes | single-leg | 7 | 05, 95 | 020 (program_domain) | EMV Financial Transaction Request | 174 | 0 |
| BR14_TS111 | BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – EMV Contactless Chip | unconfirmed | yes | single-leg | 7 | 07, 86 | 020 (program_domain) | EMV Financial Transaction Request | 148 | 0 |
| BR14_TS112 | BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Magnetic Stripe | spec_implied |  | single-leg | 7 | 02, 90 | 020 (program_domain) | Financial Transaction Request | 83 | 0 |
| BR14_TS113 | BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Contactless Magnetic Stripe | valid |  | single-leg | 7 | 91 | 020 (program_domain) | Financial Transaction Request | 77 | 0 |
| BR14_TS114 | BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Manual / Keyed | valid |  | single-leg | 7 | 01 | 020 (program_domain) | Financial Transaction Request | 79 | 0 |
| BR14_TS115 | BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Chip Fallback | valid |  | single-leg | 7 | 79, 80 | 020 (program_domain) | Financial Transaction Request | 93 | 0 |
| BR14_TS116 | BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 020 (program_domain) | Financial Transaction Request | 77 | 0 |
| BR14_TS117 | BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – EMV Contact Chip | unconfirmed | yes | single-leg | E | 05, 95 | 020 (program_domain) | EMV Financial Transaction Request | 170 | 0 |
| BR14_TS118 | BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – EMV Contactless Chip | unconfirmed | yes | single-leg | E | 07, 86 | 020 (program_domain) | EMV Financial Transaction Request | 144 | 0 |
| BR14_TS119 | BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Magnetic Stripe | spec_implied |  | single-leg | E | 02, 90 | 020 (program_domain) | Financial Transaction Request | 81 | 0 |
| BR14_TS120 | BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Contactless Magnetic Stripe | valid |  | single-leg | E | 91 | 020 (program_domain) | Financial Transaction Request | 75 | 0 |
| BR14_TS121 | BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Manual / Keyed | valid |  | single-leg | E | 01 | 020 (program_domain) | Financial Transaction Request | 77 | 0 |
| BR14_TS122 | BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Chip Fallback | valid |  | single-leg | E | 79, 80 | 020 (program_domain) | Financial Transaction Request | 91 | 0 |
| BR14_TS123 | BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | E | 82 | 020 (program_domain) | Financial Transaction Request | 75 | 0 |
| BR14_TS124 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 05, 95 | 020 (program_domain) | EMV Financial Transaction Request | 177 | 0 |
| BR14_TS125 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 07, 86 | 020 (program_domain) | EMV Financial Transaction Request | 148 | 0 |
| BR14_TS126 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe | valid |  | single-leg +pre-auth | 0, 4 | 02, 90 | 020 (program_domain) | Financial Transaction Request | 85 | 0 |
| BR14_TS127 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe | valid |  | single-leg +pre-auth | 0, 4 | 91 | 020 (program_domain) | Financial Transaction Request | 79 | 0 |
| BR14_TS128 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 020 (program_domain) | Financial Transaction Request | 79 | 0 |
| BR14_TS129 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip | unconfirmed | yes | single-leg | 3, 5 | 05, 95 | 020 (program_domain) | EMV Financial Transaction Request | 183 | 0 |
| BR14_TS130 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip | unconfirmed | yes | single-leg | 3, 5 | 07, 86 | 020 (program_domain) | EMV Financial Transaction Request | 156 | 0 |
| BR14_TS131 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Magnetic Stripe | valid |  | single-leg | 3, 5 | 02, 90 | 020 (program_domain) | Financial Transaction Request | 92 | 0 |
| BR14_TS132 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Magnetic Stripe | valid |  | single-leg | 3, 5 | 91 | 020 (program_domain) | Financial Transaction Request | 86 | 0 |
| BR14_TS133 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 020 (program_domain) | Financial Transaction Request | 86 | 0 |
| BR14_TS134 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 05, 95 | 020 (program_domain) | EMV Financial Transaction Request | 177 | 0 |
| BR14_TS135 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 07, 86 | 020 (program_domain) | EMV Financial Transaction Request | 148 | 0 |
| BR14_TS136 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe | valid |  | single-leg +pre-auth | 0, 4 | 02, 90 | 020 (program_domain) | Financial Transaction Request | 85 | 0 |
| BR14_TS137 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe | valid |  | single-leg +pre-auth | 0, 4 | 91 | 020 (program_domain) | Financial Transaction Request | 79 | 0 |
| BR14_TS138 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Manual / Keyed | valid |  | single-leg +pre-auth | 0, 4 | 01 | 020 (program_domain) | Financial Transaction Request | 81 | 0 |
| BR14_TS139 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Chip Fallback | valid |  | single-leg +pre-auth | 0, 4 | 79, 80 | 020 (program_domain) | Financial Transaction Request | 95 | 0 |
| BR14_TS140 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 020 (program_domain) | Financial Transaction Request | 79 | 0 |
| BR14_TS141 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip | unconfirmed | yes | single-leg | 3, 5 | 05, 95 | 020 (program_domain) | EMV Financial Transaction Request | 183 | 0 |
| BR14_TS142 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip | unconfirmed | yes | single-leg | 3, 5 | 07, 86 | 020 (program_domain) | EMV Financial Transaction Request | 156 | 0 |
| BR14_TS143 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Magnetic Stripe | valid |  | single-leg | 3, 5 | 02, 90 | 020 (program_domain) | Financial Transaction Request | 92 | 0 |
| BR14_TS144 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Magnetic Stripe | valid |  | single-leg | 3, 5 | 91 | 020 (program_domain) | Financial Transaction Request | 86 | 0 |
| BR14_TS145 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Manual / Keyed | valid |  | single-leg | 3, 5 | 01 | 020 (program_domain) | Financial Transaction Request | 89 | 0 |
| BR14_TS146 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Chip Fallback | valid |  | single-leg | 3, 5 | 79, 80 | 020 (program_domain) | Financial Transaction Request | 102 | 0 |
| BR14_TS147 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 020 (program_domain) | Financial Transaction Request | 86 | 0 |
| BR14_TS148 | BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – EMV Contact Chip | unconfirmed | yes | single-leg | 7 | 05, 95 | 020 (program_domain) | EMV Financial Transaction Request | 174 | 0 |
| BR14_TS149 | BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – EMV Contactless Chip | unconfirmed | yes | single-leg | 7 | 07, 86 | 020 (program_domain) | EMV Financial Transaction Request | 148 | 0 |
| BR14_TS150 | BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Magnetic Stripe | spec_implied |  | single-leg | 7 | 02, 90 | 020 (program_domain) | Financial Transaction Request | 83 | 0 |
| BR14_TS151 | BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Contactless Magnetic Stripe | valid |  | single-leg | 7 | 91 | 020 (program_domain) | Financial Transaction Request | 77 | 0 |
| BR14_TS152 | BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Manual / Keyed | valid |  | single-leg | 7 | 01 | 020 (program_domain) | Financial Transaction Request | 79 | 0 |
| BR14_TS153 | BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Chip Fallback | valid |  | single-leg | 7 | 79, 80 | 020 (program_domain) | Financial Transaction Request | 93 | 0 |
| BR14_TS154 | BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 020 (program_domain) | Financial Transaction Request | 77 | 0 |
| BR14_TS155 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 05, 95 | 020 (program_domain) | EMV Financial Transaction Request | 177 | 0 |
| BR14_TS156 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 07, 86 | 020 (program_domain) | EMV Financial Transaction Request | 148 | 0 |
| BR14_TS157 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe | valid |  | single-leg +pre-auth | 0, 4 | 02, 90 | 020 (program_domain) | Financial Transaction Request | 85 | 0 |
| BR14_TS158 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe | valid |  | single-leg +pre-auth | 0, 4 | 91 | 020 (program_domain) | Financial Transaction Request | 79 | 0 |
| BR14_TS159 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 020 (program_domain) | Financial Transaction Request | 79 | 0 |
| BR14_TS160 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip | unconfirmed | yes | single-leg | 3, 5 | 05, 95 | 020 (program_domain) | EMV Financial Transaction Request | 183 | 0 |
| BR14_TS161 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip | unconfirmed | yes | single-leg | 3, 5 | 07, 86 | 020 (program_domain) | EMV Financial Transaction Request | 156 | 0 |
| BR14_TS162 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Magnetic Stripe | valid |  | single-leg | 3, 5 | 02, 90 | 020 (program_domain) | Financial Transaction Request | 92 | 0 |
| BR14_TS163 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Magnetic Stripe | valid |  | single-leg | 3, 5 | 91 | 020 (program_domain) | Financial Transaction Request | 86 | 0 |
| BR14_TS164 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 020 (program_domain) | Financial Transaction Request | 86 | 0 |
| BR14_TS165 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 05, 95 | 020 (program_domain) | EMV Financial Transaction Request | 177 | 0 |
| BR14_TS166 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 07, 86 | 020 (program_domain) | EMV Financial Transaction Request | 148 | 0 |
| BR14_TS167 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe | valid |  | single-leg +pre-auth | 0, 4 | 02, 90 | 020 (program_domain) | Financial Transaction Request | 85 | 0 |
| BR14_TS168 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe | valid |  | single-leg +pre-auth | 0, 4 | 91 | 020 (program_domain) | Financial Transaction Request | 79 | 0 |
| BR14_TS169 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 020 (program_domain) | Financial Transaction Request | 79 | 0 |
| BR14_TS170 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 05, 95 | 020 (program_domain) | EMV Financial Transaction Request | 177 | 0 |
| BR14_TS171 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 07, 86 | 020 (program_domain) | EMV Financial Transaction Request | 148 | 0 |
| BR14_TS172 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe | valid |  | single-leg +pre-auth | 0, 4 | 02, 90 | 020 (program_domain) | Financial Transaction Request | 85 | 0 |
| BR14_TS173 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe | valid |  | single-leg +pre-auth | 0, 4 | 91 | 020 (program_domain) | Financial Transaction Request | 79 | 0 |
| BR14_TS174 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Manual / Keyed | valid |  | single-leg +pre-auth | 0, 4 | 01 | 020 (program_domain) | Financial Transaction Request | 81 | 0 |
| BR14_TS175 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Chip Fallback | valid |  | single-leg +pre-auth | 0, 4 | 79, 80 | 020 (program_domain) | Financial Transaction Request | 95 | 0 |
| BR14_TS176 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 020 (program_domain) | Financial Transaction Request | 79 | 0 |
| BR14_TS177 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip | unconfirmed | yes | single-leg | 3, 5 | 05, 95 | 020 (program_domain) | EMV Financial Transaction Request | 183 | 0 |
| BR14_TS178 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip | unconfirmed | yes | single-leg | 3, 5 | 07, 86 | 020 (program_domain) | EMV Financial Transaction Request | 156 | 0 |
| BR14_TS179 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Magnetic Stripe | valid |  | single-leg | 3, 5 | 02, 90 | 020 (program_domain) | Financial Transaction Request | 92 | 0 |
| BR14_TS180 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Magnetic Stripe | valid |  | single-leg | 3, 5 | 91 | 020 (program_domain) | Financial Transaction Request | 86 | 0 |
| BR14_TS181 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Manual / Keyed | valid |  | single-leg | 3, 5 | 01 | 020 (program_domain) | Financial Transaction Request | 89 | 0 |
| BR14_TS182 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Chip Fallback | valid |  | single-leg | 3, 5 | 79, 80 | 020 (program_domain) | Financial Transaction Request | 102 | 0 |
| BR14_TS183 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 020 (program_domain) | Financial Transaction Request | 86 | 0 |
| BR14_TS184 | BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – EMV Contact Chip | unconfirmed | yes | single-leg | 7 | 05, 95 | 020 (program_domain) | EMV Financial Transaction Request | 174 | 0 |
| BR14_TS185 | BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – EMV Contactless Chip | unconfirmed | yes | single-leg | 7 | 07, 86 | 020 (program_domain) | EMV Financial Transaction Request | 148 | 0 |
| BR14_TS186 | BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Magnetic Stripe | spec_implied |  | single-leg | 7 | 02, 90 | 020 (program_domain) | Financial Transaction Request | 83 | 0 |
| BR14_TS187 | BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Contactless Magnetic Stripe | valid |  | single-leg | 7 | 91 | 020 (program_domain) | Financial Transaction Request | 77 | 0 |
| BR14_TS188 | BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Manual / Keyed | valid |  | single-leg | 7 | 01 | 020 (program_domain) | Financial Transaction Request | 79 | 0 |
| BR14_TS189 | BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Chip Fallback | valid |  | single-leg | 7 | 79, 80 | 020 (program_domain) | Financial Transaction Request | 93 | 0 |
| BR14_TS190 | BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 020 (program_domain) | Financial Transaction Request | 77 | 0 |
| BR14_TS191 | BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – EMV Contact Chip | unconfirmed | yes | single-leg | E | 05, 95 | 020 (program_domain) | EMV Financial Transaction Request | 170 | 0 |
| BR14_TS192 | BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – EMV Contactless Chip | unconfirmed | yes | single-leg | E | 07, 86 | 020 (program_domain) | EMV Financial Transaction Request | 144 | 0 |
| BR14_TS193 | BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Magnetic Stripe | spec_implied |  | single-leg | E | 02, 90 | 020 (program_domain) | Financial Transaction Request | 81 | 0 |
| BR14_TS194 | BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Contactless Magnetic Stripe | valid |  | single-leg | E | 91 | 020 (program_domain) | Financial Transaction Request | 75 | 0 |
| BR14_TS195 | BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Manual / Keyed | valid |  | single-leg | E | 01 | 020 (program_domain) | Financial Transaction Request | 77 | 0 |
| BR14_TS196 | BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Chip Fallback | valid |  | single-leg | E | 79, 80 | 020 (program_domain) | Financial Transaction Request | 91 | 0 |
| BR14_TS197 | BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | E | 82 | 020 (program_domain) | Financial Transaction Request | 75 | 0 |
| BR14_TS198 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 05, 95 | 020 (program_domain) | EMV Financial Transaction Request | 177 | 0 |
| BR14_TS199 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 07, 86 | 020 (program_domain) | EMV Financial Transaction Request | 148 | 0 |
| BR14_TS200 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe | valid |  | single-leg +pre-auth | 0, 4 | 02, 90 | 020 (program_domain) | Financial Transaction Request | 85 | 0 |
| BR14_TS201 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe | valid |  | single-leg +pre-auth | 0, 4 | 91 | 020 (program_domain) | Financial Transaction Request | 79 | 0 |
| BR14_TS202 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Manual / Keyed | valid |  | single-leg +pre-auth | 0, 4 | 01 | 020 (program_domain) | Financial Transaction Request | 81 | 0 |
| BR14_TS203 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Chip Fallback | valid |  | single-leg +pre-auth | 0, 4 | 79, 80 | 020 (program_domain) | Financial Transaction Request | 95 | 0 |
| BR14_TS204 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 020 (program_domain) | Financial Transaction Request | 79 | 0 |
| BR14_TS205 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip | unconfirmed | yes | single-leg | 3, 5 | 05, 95 | 020 (program_domain) | EMV Financial Transaction Request | 183 | 0 |
| BR14_TS206 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip | unconfirmed | yes | single-leg | 3, 5 | 07, 86 | 020 (program_domain) | EMV Financial Transaction Request | 156 | 0 |
| BR14_TS207 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Magnetic Stripe | valid |  | single-leg | 3, 5 | 02, 90 | 020 (program_domain) | Financial Transaction Request | 92 | 0 |
| BR14_TS208 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Magnetic Stripe | valid |  | single-leg | 3, 5 | 91 | 020 (program_domain) | Financial Transaction Request | 86 | 0 |
| BR14_TS209 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Manual / Keyed | valid |  | single-leg | 3, 5 | 01 | 020 (program_domain) | Financial Transaction Request | 89 | 0 |
| BR14_TS210 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Chip Fallback | valid |  | single-leg | 3, 5 | 79, 80 | 020 (program_domain) | Financial Transaction Request | 102 | 0 |
| BR14_TS211 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 020 (program_domain) | Financial Transaction Request | 86 | 0 |
| BR14_TS212 | BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – EMV Contact Chip | unconfirmed | yes | single-leg | 7 | 05, 95 | 020 (program_domain) | EMV Financial Transaction Request | 174 | 0 |
| BR14_TS213 | BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – EMV Contactless Chip | unconfirmed | yes | single-leg | 7 | 07, 86 | 020 (program_domain) | EMV Financial Transaction Request | 148 | 0 |
| BR14_TS214 | BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Magnetic Stripe | spec_implied |  | single-leg | 7 | 02, 90 | 020 (program_domain) | Financial Transaction Request | 83 | 0 |
| BR14_TS215 | BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Contactless Magnetic Stripe | valid |  | single-leg | 7 | 91 | 020 (program_domain) | Financial Transaction Request | 77 | 0 |
| BR14_TS216 | BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Manual / Keyed | valid |  | single-leg | 7 | 01 | 020 (program_domain) | Financial Transaction Request | 79 | 0 |
| BR14_TS217 | BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Chip Fallback | valid |  | single-leg | 7 | 79, 80 | 020 (program_domain) | Financial Transaction Request | 93 | 0 |
| BR14_TS218 | BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 020 (program_domain) | Financial Transaction Request | 77 | 0 |
| BR14_TS219 | BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – EMV Contact Chip | unconfirmed | yes | single-leg | E | 05, 95 | 020 (program_domain) | EMV Financial Transaction Request | 170 | 0 |
| BR14_TS220 | BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – EMV Contactless Chip | unconfirmed | yes | single-leg | E | 07, 86 | 020 (program_domain) | EMV Financial Transaction Request | 144 | 0 |
| BR14_TS221 | BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Magnetic Stripe | spec_implied |  | single-leg | E | 02, 90 | 020 (program_domain) | Financial Transaction Request | 81 | 0 |
| BR14_TS222 | BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Contactless Magnetic Stripe | valid |  | single-leg | E | 91 | 020 (program_domain) | Financial Transaction Request | 75 | 0 |
| BR14_TS223 | BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Manual / Keyed | valid |  | single-leg | E | 01 | 020 (program_domain) | Financial Transaction Request | 77 | 0 |
| BR14_TS224 | BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Chip Fallback | valid |  | single-leg | E | 79, 80 | 020 (program_domain) | Financial Transaction Request | 91 | 0 |
| BR14_TS225 | BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | E | 82 | 020 (program_domain) | Financial Transaction Request | 75 | 0 |

### Multi-leg flows (follow-on scenarios and pre-authorized variants)

Each leg sends its own category's Transaction Type code for the merchant's terminal (attended POS / customer-activated). Flows the spec does not back are listed separately as BLOCKED.

**BR14_TS1 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip** (unconfirmed)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 05/95, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 05/95, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS2 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip** (unconfirmed)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 07/86, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 07/86, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS3 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe** (valid)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS4 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe** (valid)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS5 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Manual / Keyed** (valid)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS6 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Chip Fallback** (valid)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 79/80, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 79/80, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS7 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS31 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip** (unconfirmed)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 05/95, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 05/95, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS32 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip** (unconfirmed)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 07/86, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 07/86, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS33 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe** (valid)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS34 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe** (valid)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS35 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS41 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip** (unconfirmed)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 05/95, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 05/95, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS42 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip** (unconfirmed)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 07/86, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 07/86, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS43 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe** (valid)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS44 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe** (valid)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS45 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Manual / Keyed** (valid)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS46 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Chip Fallback** (valid)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 79/80, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 79/80, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS47 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS55 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip** (unconfirmed)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 05/95, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 05/95, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS56 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip** (unconfirmed)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 07/86, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 07/86, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS57 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe** (valid)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS58 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe** (valid)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS59 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS65 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip** (unconfirmed)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 05/95, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 05/95, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS66 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip** (unconfirmed)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 07/86, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 07/86, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS67 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe** (valid)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS68 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe** (valid)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS69 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Manual / Keyed** (valid)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS70 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Chip Fallback** (valid)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 79/80, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 79/80, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS71 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS86 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip** (unconfirmed)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 05/95, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 05/95, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS87 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip** (unconfirmed)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 07/86, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 07/86, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS88 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe** (valid)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS89 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe** (valid)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS90 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS96 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip** (unconfirmed)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 05/95, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 05/95, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS97 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip** (unconfirmed)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 07/86, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 07/86, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS98 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe** (valid)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS99 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe** (valid)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS100 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Manual / Keyed** (valid)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS101 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Chip Fallback** (valid)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 79/80, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 79/80, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS102 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS124 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip** (unconfirmed)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 05/95, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 05/95, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS125 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip** (unconfirmed)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 07/86, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 07/86, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS126 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe** (valid)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS127 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe** (valid)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS128 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS134 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip** (unconfirmed)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 05/95, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 05/95, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS135 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip** (unconfirmed)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 07/86, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 07/86, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS136 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe** (valid)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS137 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe** (valid)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS138 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Manual / Keyed** (valid)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS139 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Chip Fallback** (valid)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 79/80, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 79/80, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS140 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS155 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip** (unconfirmed)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 05/95, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 05/95, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS156 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip** (unconfirmed)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 07/86, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 07/86, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS157 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe** (valid)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS158 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe** (valid)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS159 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS165 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip** (unconfirmed)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 05/95, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 05/95, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS166 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip** (unconfirmed)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 07/86, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 07/86, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS167 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe** (valid)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS168 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe** (valid)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS169 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS170 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip** (unconfirmed)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 05/95, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 05/95, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS171 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip** (unconfirmed)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 07/86, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 07/86, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS172 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe** (valid)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS173 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe** (valid)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS174 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Manual / Keyed** (valid)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS175 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Chip Fallback** (valid)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 79/80, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 79/80, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS176 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS198 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip** (unconfirmed)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 05/95, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 05/95, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS199 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip** (unconfirmed)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 07/86, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 07/86, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS200 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Magnetic Stripe** (valid)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS201 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Magnetic Stripe** (valid)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS202 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Manual / Keyed** (valid)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS203 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Chip Fallback** (valid)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 79/80, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 79/80, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR14_TS204 BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

### Follow-on combinations (flow legs, not scenarios)

Reversal, time-out reversal, cancellation, void of a return and mail/phone reversal are steps of the original transaction's flow test cases (follow_on_leg_combinations.csv).

| Leg | Combination | Status | Usable flows | Blocked |
|---|---|---|---|---|
| BR14_LEG1 | Void of a Merchandise Return – EMV Contact Chip | unconfirmed | 1 | 0 |
| BR14_LEG2 | Void of a Merchandise Return – EMV Contactless Chip | unconfirmed | 1 | 0 |
| BR14_LEG3 | Void of a Merchandise Return – Magnetic Stripe | spec_implied | 1 | 0 |
| BR14_LEG4 | Void of a Merchandise Return – Contactless Magnetic Stripe | unconfirmed | 1 | 0 |
| BR14_LEG5 | Void of a Merchandise Return – Manual / Keyed | unconfirmed | 1 | 0 |
| BR14_LEG6 | Void of a Merchandise Return – Chip Fallback | unconfirmed | 1 | 0 |
| BR14_LEG7 | Void of a Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | 1 | 0 |
| BR14_LEG8 | Purchase Reversal – EMV Contact Chip | unconfirmed | 1 | 0 |
| BR14_LEG9 | Purchase Reversal – EMV Contactless Chip | unconfirmed | 1 | 0 |
| BR14_LEG10 | Purchase Reversal – Magnetic Stripe | valid | 1 | 0 |
| BR14_LEG11 | Purchase Reversal – Contactless Magnetic Stripe | unconfirmed | 1 | 0 |
| BR14_LEG12 | Purchase Reversal – Manual / Keyed | unconfirmed | 1 | 0 |
| BR14_LEG13 | Purchase Reversal – Chip Fallback | unconfirmed | 1 | 0 |
| BR14_LEG14 | Purchase Reversal – Contactless Mobile Commerce Device | unconfirmed | 1 | 0 |
| BR14_LEG15 | Mail/Phone Reversal – Manual / Keyed | unconfirmed | 1 | 0 |
| BR14_LEG16 | Time-out Reversal – EMV Contact Chip | unconfirmed | 1 | 0 |
| BR14_LEG17 | Time-out Reversal – EMV Contactless Chip | unconfirmed | 1 | 0 |
| BR14_LEG18 | Time-out Reversal – Magnetic Stripe | valid | 1 | 0 |
| BR14_LEG19 | Time-out Reversal – Contactless Magnetic Stripe | unconfirmed | 1 | 0 |
| BR14_LEG20 | Time-out Reversal – Manual / Keyed | unconfirmed | 2 | 0 |
| BR14_LEG21 | Time-out Reversal – Chip Fallback | unconfirmed | 1 | 0 |
| BR14_LEG22 | Time-out Reversal – Contactless Mobile Commerce Device | unconfirmed | 1 | 0 |
| BR14_LEG23 | Cancellation – EMV Contact Chip | unconfirmed | 1 | 0 |
| BR14_LEG24 | Cancellation – EMV Contactless Chip | unconfirmed | 1 | 0 |
| BR14_LEG25 | Cancellation – Magnetic Stripe | valid | 1 | 0 |
| BR14_LEG26 | Cancellation – Contactless Magnetic Stripe | unconfirmed | 1 | 0 |
| BR14_LEG27 | Cancellation – Manual / Keyed | unconfirmed | 2 | 0 |
| BR14_LEG28 | Cancellation – Chip Fallback | unconfirmed | 1 | 0 |
| BR14_LEG29 | Cancellation – Contactless Mobile Commerce Device | unconfirmed | 1 | 0 |

### Scenarios requiring SME confirmation

The spec neither states nor rules out these pairs; the scenario is kept and flagged.

| ID | Scenario | Open pair(s) |
|---|---|---|
| BR14_TS1 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip | program-entry_mode, network-entry_mode |
| BR14_TS2 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip | program-entry_mode, network-entry_mode |
| BR14_TS7 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR14_TS9 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip | program-entry_mode, network-entry_mode |
| BR14_TS10 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip | program-entry_mode, network-entry_mode |
| BR14_TS15 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR14_TS17 | BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – EMV Contact Chip | program-entry_mode, network-entry_mode |
| BR14_TS18 | BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – EMV Contactless Chip | program-entry_mode, network-entry_mode |
| BR14_TS23 | BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR14_TS24 | BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – EMV Contact Chip | program-entry_mode, network-entry_mode |
| BR14_TS25 | BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – EMV Contactless Chip | program-entry_mode, network-entry_mode |
| BR14_TS30 | BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR14_TS31 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip | program-entry_mode, network-entry_mode |
| BR14_TS32 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip | program-entry_mode, network-entry_mode |
| BR14_TS35 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR14_TS36 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip | program-entry_mode, network-entry_mode |
| BR14_TS37 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip | program-entry_mode, network-entry_mode |
| BR14_TS40 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR14_TS41 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip | program-entry_mode, network-entry_mode |
| BR14_TS42 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip | program-entry_mode, network-entry_mode |
| BR14_TS47 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR14_TS48 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip | program-entry_mode, network-entry_mode |
| BR14_TS49 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip | program-entry_mode, network-entry_mode |
| BR14_TS54 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR14_TS55 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip | program-entry_mode, network-entry_mode |
| BR14_TS56 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip | program-entry_mode, network-entry_mode |
| BR14_TS59 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR14_TS60 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip | program-entry_mode, network-entry_mode |
| BR14_TS61 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip | program-entry_mode, network-entry_mode |
| BR14_TS64 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR14_TS65 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip | program-entry_mode, network-entry_mode |
| BR14_TS66 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip | program-entry_mode, network-entry_mode |
| BR14_TS71 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR14_TS72 | BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – EMV Contact Chip | program-entry_mode, network-entry_mode |
| BR14_TS73 | BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – EMV Contactless Chip | program-entry_mode, network-entry_mode |
| BR14_TS78 | BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR14_TS79 | BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – EMV Contact Chip | program-entry_mode, network-entry_mode |
| BR14_TS80 | BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – EMV Contactless Chip | program-entry_mode, network-entry_mode |
| BR14_TS85 | BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR14_TS86 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip | program-entry_mode, network-entry_mode |
| BR14_TS87 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip | program-entry_mode, network-entry_mode |
| BR14_TS90 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR14_TS91 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip | program-entry_mode, network-entry_mode |
| BR14_TS92 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip | program-entry_mode, network-entry_mode |
| BR14_TS95 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR14_TS96 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip | program-entry_mode, network-entry_mode |
| BR14_TS97 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip | program-entry_mode, network-entry_mode |
| BR14_TS102 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR14_TS103 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip | program-entry_mode, network-entry_mode |
| BR14_TS104 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip | program-entry_mode, network-entry_mode |
| BR14_TS109 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR14_TS110 | BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – EMV Contact Chip | program-entry_mode, network-entry_mode |
| BR14_TS111 | BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – EMV Contactless Chip | program-entry_mode, network-entry_mode |
| BR14_TS116 | BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR14_TS117 | BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – EMV Contact Chip | program-entry_mode, network-entry_mode |
| BR14_TS118 | BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – EMV Contactless Chip | program-entry_mode, network-entry_mode |
| BR14_TS123 | BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR14_TS124 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip | program-entry_mode, network-entry_mode |
| BR14_TS125 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip | program-entry_mode, network-entry_mode |
| BR14_TS128 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR14_TS129 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip | program-entry_mode, network-entry_mode |
| BR14_TS130 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip | program-entry_mode, network-entry_mode |
| BR14_TS133 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR14_TS134 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip | program-entry_mode, network-entry_mode |
| BR14_TS135 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip | program-entry_mode, network-entry_mode |
| BR14_TS140 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR14_TS141 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip | program-entry_mode, network-entry_mode |
| BR14_TS142 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip | program-entry_mode, network-entry_mode |
| BR14_TS147 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR14_TS148 | BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – EMV Contact Chip | program-entry_mode, network-entry_mode |
| BR14_TS149 | BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – EMV Contactless Chip | program-entry_mode, network-entry_mode |
| BR14_TS154 | BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR14_TS155 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip | program-entry_mode, network-entry_mode |
| BR14_TS156 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip | program-entry_mode, network-entry_mode |
| BR14_TS159 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR14_TS160 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip | program-entry_mode, network-entry_mode |
| BR14_TS161 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip | program-entry_mode, network-entry_mode |
| BR14_TS164 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR14_TS165 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip | program-entry_mode, network-entry_mode |
| BR14_TS166 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip | program-entry_mode, network-entry_mode |
| BR14_TS169 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR14_TS170 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip | program-entry_mode, network-entry_mode |
| BR14_TS171 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip | program-entry_mode, network-entry_mode |
| BR14_TS176 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR14_TS177 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip | program-entry_mode, network-entry_mode |
| BR14_TS178 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip | program-entry_mode, network-entry_mode |
| BR14_TS183 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR14_TS184 | BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – EMV Contact Chip | program-entry_mode, network-entry_mode |
| BR14_TS185 | BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – EMV Contactless Chip | program-entry_mode, network-entry_mode |
| BR14_TS190 | BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR14_TS191 | BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – EMV Contact Chip | program-entry_mode, network-entry_mode |
| BR14_TS192 | BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – EMV Contactless Chip | program-entry_mode, network-entry_mode |
| BR14_TS197 | BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR14_TS198 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contact Chip | program-entry_mode, network-entry_mode |
| BR14_TS199 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – EMV Contactless Chip | program-entry_mode, network-entry_mode |
| BR14_TS204 | BUYPASS ATL105 Moneris (Canada) Credit Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR14_TS205 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contact Chip | program-entry_mode, network-entry_mode |
| BR14_TS206 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – EMV Contactless Chip | program-entry_mode, network-entry_mode |
| BR14_TS211 | BUYPASS ATL105 Moneris (Canada) Credit Authorization Only – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR14_TS212 | BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – EMV Contact Chip | program-entry_mode, network-entry_mode |
| BR14_TS213 | BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – EMV Contactless Chip | program-entry_mode, network-entry_mode |
| BR14_TS218 | BUYPASS ATL105 Moneris (Canada) Credit Merchandise Return – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR14_TS219 | BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – EMV Contact Chip | program-entry_mode, network-entry_mode |
| BR14_TS220 | BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – EMV Contactless Chip | program-entry_mode, network-entry_mode |
| BR14_TS225 | BUYPASS ATL105 Moneris (Canada) Credit Balance Inquiry – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |

### Excluded combinations (not scenarios)

| Combination | Blocking pair | Evidence |
|---|---|---|
| ATL105 Moneris (Canada) Credit Credential on File Purchase/Capture | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 Moneris (Canada) Credit EMV Contact Chip Mail/Phone Purchase | Mail/Phone Purchase x EMV Contact Chip | p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Moneris (Canada) Credit EMV Contactless Chip Mail/Phone Purchase | Mail/Phone Purchase x EMV Contactless Chip | p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Moneris (Canada) Credit Magnetic Stripe Mail/Phone Purchase | Mail/Phone Purchase x Magnetic Stripe | p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Moneris (Canada) Credit Contactless Magnetic Stripe Mail/Phone Purchase | Mail/Phone Purchase x Contactless Magnetic Stripe | p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Moneris (Canada) Credit Chip Fallback Mail/Phone Purchase | Mail/Phone Purchase x Chip Fallback | p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Moneris (Canada) Credit Credential on File Mail/Phone Purchase | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 Moneris (Canada) Credit Contactless Mobile Commerce Device Mail/Phone Purchase | Mail/Phone Purchase x Contactless Mobile Commerce Device | p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Moneris (Canada) Credit Credential on File Authorization Only | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 Moneris (Canada) Credit EMV Contact Chip Mail/Phone Authorization Only | Mail/Phone Authorization Only x EMV Contact Chip | p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Moneris (Canada) Credit EMV Contactless Chip Mail/Phone Authorization Only | Mail/Phone Authorization Only x EMV Contactless Chip | p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Moneris (Canada) Credit Magnetic Stripe Mail/Phone Authorization Only | Mail/Phone Authorization Only x Magnetic Stripe | p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Moneris (Canada) Credit Contactless Magnetic Stripe Mail/Phone Authorization Only | Mail/Phone Authorization Only x Contactless Magnetic Stripe | p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Moneris (Canada) Credit Chip Fallback Mail/Phone Authorization Only | Mail/Phone Authorization Only x Chip Fallback | p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Moneris (Canada) Credit Credential on File Mail/Phone Authorization Only | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 Moneris (Canada) Credit Contactless Mobile Commerce Device Mail/Phone Authorization Only | Mail/Phone Authorization Only x Contactless Mobile Commerce Device | p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Moneris (Canada) Credit Credential on File Merchandise Return | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 Moneris (Canada) Credit Credential on File Void of a Merchandise Return | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 Moneris (Canada) Credit Credential on File Purchase Reversal | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 Moneris (Canada) Credit EMV Contact Chip Mail/Phone Reversal | Mail/Phone Reversal x EMV Contact Chip | p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Moneris (Canada) Credit EMV Contactless Chip Mail/Phone Reversal | Mail/Phone Reversal x EMV Contactless Chip | p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Moneris (Canada) Credit Magnetic Stripe Mail/Phone Reversal | Mail/Phone Reversal x Magnetic Stripe | p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Moneris (Canada) Credit Contactless Magnetic Stripe Mail/Phone Reversal | Mail/Phone Reversal x Contactless Magnetic Stripe | p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Moneris (Canada) Credit Chip Fallback Mail/Phone Reversal | Mail/Phone Reversal x Chip Fallback | p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Moneris (Canada) Credit Credential on File Mail/Phone Reversal | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 Moneris (Canada) Credit Contactless Mobile Commerce Device Mail/Phone Reversal | Mail/Phone Reversal x Contactless Mobile Commerce Device | p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Moneris (Canada) Credit Credential on File Time-out Reversal | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 Moneris (Canada) Credit Credential on File Cancellation | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 Moneris (Canada) Credit Credential on File Balance Inquiry | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 Moneris (Canada) Credit EMV Contact Chip Account Verification | Credit x Account Verification; Account Verification x EMV Contact Chip | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Moneris (Canada) Credit EMV Contactless Chip Account Verification | Credit x Account Verification; Account Verification x EMV Contactless Chip | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Moneris (Canada) Credit Magnetic Stripe Account Verification | Credit x Account Verification | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:" |
| ATL105 Moneris (Canada) Credit Contactless Magnetic Stripe Account Verification | Credit x Account Verification | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:" |
| ATL105 Moneris (Canada) Credit Manual / Keyed Account Verification | Credit x Account Verification | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:" |
| ATL105 Moneris (Canada) Credit Chip Fallback Account Verification | Credit x Account Verification | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:" |
| ATL105 Moneris (Canada) Credit Credential on File Account Verification | Credit x Account Verification | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:" |
| ATL105 Moneris (Canada) Credit Contactless Mobile Commerce Device Account Verification | Credit x Account Verification | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:" |
| ATL105 Moneris (Canada) Credit EMV Contact Chip Token Registration | Credit x Token Registration; Token Registration x EMV Contact Chip | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Moneris (Canada) Credit EMV Contactless Chip Token Registration | Credit x Token Registration; Token Registration x EMV Contactless Chip | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Moneris (Canada) Credit Magnetic Stripe Token Registration | Credit x Token Registration | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:" |
| ATL105 Moneris (Canada) Credit Contactless Magnetic Stripe Token Registration | Credit x Token Registration | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:" |
| ATL105 Moneris (Canada) Credit Manual / Keyed Token Registration | Credit x Token Registration | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:" |
| ATL105 Moneris (Canada) Credit Chip Fallback Token Registration | Credit x Token Registration | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:" |
| ATL105 Moneris (Canada) Credit Credential on File Token Registration | Credit x Token Registration | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:" |
| ATL105 Moneris (Canada) Credit Contactless Mobile Commerce Device Token Registration | Credit x Token Registration | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:" |
| ATL105 Moneris (Canada) Credit EMV Contact Chip Activate | Credit x Activate; Activate x EMV Contact Chip | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Moneris (Canada) Credit EMV Contactless Chip Activate | Credit x Activate; Activate x EMV Contactless Chip | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Moneris (Canada) Credit Magnetic Stripe Activate | Credit x Activate | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:" |
| ATL105 Moneris (Canada) Credit Contactless Magnetic Stripe Activate | Credit x Activate | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:" |
| ATL105 Moneris (Canada) Credit Manual / Keyed Activate | Credit x Activate | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:" |
| ATL105 Moneris (Canada) Credit Chip Fallback Activate | Credit x Activate | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:" |
| ATL105 Moneris (Canada) Credit Credential on File Activate | Credit x Activate | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:" |
| ATL105 Moneris (Canada) Credit Contactless Mobile Commerce Device Activate | Credit x Activate | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:" |
| ATL105 Moneris (Canada) Credit EMV Contact Chip Deactivate | Credit x Deactivate; Deactivate x EMV Contact Chip | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Moneris (Canada) Credit EMV Contactless Chip Deactivate | Credit x Deactivate; Deactivate x EMV Contactless Chip | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Moneris (Canada) Credit Magnetic Stripe Deactivate | Credit x Deactivate | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:" |
| ATL105 Moneris (Canada) Credit Contactless Magnetic Stripe Deactivate | Credit x Deactivate | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:" |
| ATL105 Moneris (Canada) Credit Manual / Keyed Deactivate | Credit x Deactivate | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:" |
| ATL105 Moneris (Canada) Credit Chip Fallback Deactivate | Credit x Deactivate | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:" |
| ATL105 Moneris (Canada) Credit Credential on File Deactivate | Credit x Deactivate | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:" |
| ATL105 Moneris (Canada) Credit Contactless Mobile Commerce Device Deactivate | Credit x Deactivate | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:" |
| ATL105 Moneris (Canada) Credit EMV Contact Chip Balance Merge | Credit x Balance Merge; Balance Merge x EMV Contact Chip | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Moneris (Canada) Credit EMV Contactless Chip Balance Merge | Credit x Balance Merge; Balance Merge x EMV Contactless Chip | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Moneris (Canada) Credit Magnetic Stripe Balance Merge | Credit x Balance Merge | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:" |
| ATL105 Moneris (Canada) Credit Contactless Magnetic Stripe Balance Merge | Credit x Balance Merge | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:" |
| ATL105 Moneris (Canada) Credit Manual / Keyed Balance Merge | Credit x Balance Merge | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:" |
| ATL105 Moneris (Canada) Credit Chip Fallback Balance Merge | Credit x Balance Merge | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:" |
| ATL105 Moneris (Canada) Credit Credential on File Balance Merge | Credit x Balance Merge | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:" |
| ATL105 Moneris (Canada) Credit Contactless Mobile Commerce Device Balance Merge | Credit x Balance Merge | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:" |
| ATL105 Moneris (Canada) Credit EMV Contact Chip Replace Card | Credit x Replace Card; Replace Card x EMV Contact Chip | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Moneris (Canada) Credit EMV Contactless Chip Replace Card | Credit x Replace Card; Replace Card x EMV Contactless Chip | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Moneris (Canada) Credit Magnetic Stripe Replace Card | Credit x Replace Card | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:" |
| ATL105 Moneris (Canada) Credit Contactless Magnetic Stripe Replace Card | Credit x Replace Card | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:" |
| ATL105 Moneris (Canada) Credit Manual / Keyed Replace Card | Credit x Replace Card | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:" |
| ATL105 Moneris (Canada) Credit Chip Fallback Replace Card | Credit x Replace Card | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:" |
| ATL105 Moneris (Canada) Credit Credential on File Replace Card | Credit x Replace Card | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:" |
| ATL105 Moneris (Canada) Credit Contactless Mobile Commerce Device Replace Card | Credit x Replace Card | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:" |
| ATL105 Moneris (Canada) Credit EMV Contact Chip Recharge Card | Credit x Recharge Card; Recharge Card x EMV Contact Chip | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Moneris (Canada) Credit EMV Contactless Chip Recharge Card | Credit x Recharge Card; Recharge Card x EMV Contactless Chip | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Moneris (Canada) Credit Magnetic Stripe Recharge Card | Credit x Recharge Card | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:" |
| ATL105 Moneris (Canada) Credit Contactless Magnetic Stripe Recharge Card | Credit x Recharge Card | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:" |
| ATL105 Moneris (Canada) Credit Manual / Keyed Recharge Card | Credit x Recharge Card | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:" |
| ATL105 Moneris (Canada) Credit Chip Fallback Recharge Card | Credit x Recharge Card | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:" |
| ATL105 Moneris (Canada) Credit Credential on File Recharge Card | Credit x Recharge Card | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:" |
| ATL105 Moneris (Canada) Credit Contactless Mobile Commerce Device Recharge Card | Credit x Recharge Card | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:" |
| ATL105 Moneris (Canada) Credit EMV Contact Chip RBC Loyalty Lookup | Credit x RBC Loyalty Lookup; RBC Loyalty Lookup x EMV Contact Chip | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Moneris (Canada) Credit EMV Contactless Chip RBC Loyalty Lookup | Credit x RBC Loyalty Lookup; RBC Loyalty Lookup x EMV Contactless Chip | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Moneris (Canada) Credit Magnetic Stripe RBC Loyalty Lookup | Credit x RBC Loyalty Lookup | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:" |
| ATL105 Moneris (Canada) Credit Contactless Magnetic Stripe RBC Loyalty Lookup | Credit x RBC Loyalty Lookup | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:" |
| ATL105 Moneris (Canada) Credit Manual / Keyed RBC Loyalty Lookup | Credit x RBC Loyalty Lookup | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:" |
| ATL105 Moneris (Canada) Credit Chip Fallback RBC Loyalty Lookup | Credit x RBC Loyalty Lookup | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:" |
| ATL105 Moneris (Canada) Credit Credential on File RBC Loyalty Lookup | Credit x RBC Loyalty Lookup | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:" |
| ATL105 Moneris (Canada) Credit Contactless Mobile Commerce Device RBC Loyalty Lookup | Credit x RBC Loyalty Lookup | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:" |
| ATL105 Moneris (Canada) Credit EMV Contact Chip Loyalty Advice Function | Credit x Loyalty Advice Function; Loyalty Advice Function x EMV Contact Chip | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Moneris (Canada) Credit EMV Contactless Chip Loyalty Advice Function | Credit x Loyalty Advice Function; Loyalty Advice Function x EMV Contactless Chip | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Moneris (Canada) Credit Magnetic Stripe Loyalty Advice Function | Credit x Loyalty Advice Function | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:" |
| ATL105 Moneris (Canada) Credit Contactless Magnetic Stripe Loyalty Advice Function | Credit x Loyalty Advice Function | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:" |
| ATL105 Moneris (Canada) Credit Manual / Keyed Loyalty Advice Function | Credit x Loyalty Advice Function | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:" |
| ATL105 Moneris (Canada) Credit Chip Fallback Loyalty Advice Function | Credit x Loyalty Advice Function | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:" |
| ATL105 Moneris (Canada) Credit Credential on File Loyalty Advice Function | Credit x Loyalty Advice Function | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:" |
| ATL105 Moneris (Canada) Credit Contactless Mobile Commerce Device Loyalty Advice Function | Credit x Loyalty Advice Function | p.83 "Not in the list: The following point-of-sale transactions are supported for credit card processing:" |

### Spec citations behind these scenarios

-  p.511 (Appendix C): "11 Moneris (Canada) Credit"
- SRC-ATL105-PDF-001 p.81 (anchored:A-SALE-PREAUTH-TRACK): "If a Pre-Auth transaction is approved offline, the full track data must be sent. Also if a Sale transaction is approved offline, the full track data must be sent"
- SRC-ATL105-PDF-001 p.81 (anchored:A-CREDIT-MANUAL): "Manual entry is allowed on a credit card transaction"
- SRC-ATL105-PDF-001 p.81 (anchored:A-CREDIT-TRACK): "The default track that is sent to the host should be Track 2 if the device supports Track 2"
- SRC-ATL105-PDF-001 p.83 (10.1.2 Supported Transaction Types): "The following point-of-sale transactions are supported for credit card processing: ... Authorization Only"
- SRC-ATL105-PDF-001 p.83 (10.1.2 Supported Transaction Types): "The following point-of-sale transactions are supported for credit card processing: ... Balance Inquiry"
- SRC-ATL105-PDF-001 p.83 (10.1.2 Supported Transaction Types): "The following point-of-sale transactions are supported for credit card processing: ... Mail/Phone Authorization Only"
- SRC-ATL105-PDF-001 p.83 (10.1.2 Supported Transaction Types): "The following point-of-sale transactions are supported for credit card processing: ... Mail/Phone Purchase"
- SRC-ATL105-PDF-001 p.83 (10.1.2 Supported Transaction Types): "The following point-of-sale transactions are supported for credit card processing: ... Merchandise Return"
- SRC-ATL105-PDF-001 p.83 (10.1.2 Supported Transaction Types): "The following point-of-sale transactions are supported for credit card processing: ... Purchase/Capture"
- SRC-ATL105-PDF-001 p.86 (scoped:SR-CREDIT-CONTACTLESS-MAGSTRIPE): "When applied to credit card processing"
- SRC-ATL105-PDF-001 p.86 (anchored:A-CREDIT-RFID): "capture and transmit full, unaltered Track 2 data from a card without requiring the card to have contact with the point-of-sale device"
- SRC-ATL105-PDF-001 p.86 (scoped:SR-CREDIT-MOTO-MANUAL): "non-face-to-face environment, such as mail order, phone order"
- SRC-ATL105-PDF-001 p.161 (10.14.2.4 Supported Transaction Types): "The following point-of-sale transactions are supported for EMV card processing: ... Authorization Only"
- SRC-ATL105-PDF-001 p.161 (10.14.2.4 Supported Transaction Types): "The following point-of-sale transactions are supported for EMV card processing: ... Balance Inquiry"
- SRC-ATL105-PDF-001 p.161 (10.14.2.4 Supported Transaction Types): "The following point-of-sale transactions are supported for EMV card processing: ... Merchandise Return"
- SRC-ATL105-PDF-001 p.161 (10.14.2.4 Supported Transaction Types): "The following point-of-sale transactions are supported for EMV card processing: ... Purchase"
- SRC-ATL105-PDF-001 p.162 (anchored:A-CREDIT-FALLBACK): "If a chip card is presented at a chip capable terminal and a chip transaction cannot be performed, then the merchant may process the chip card as a magnetic stripe read"
- SRC-ATL105-PDF-001 p.162 (scoped:SR-CREDIT-EMV-FALLBACK): "the merchant may process the chip card as a magnetic stripe read (swipe)"

