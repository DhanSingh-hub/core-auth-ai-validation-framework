# Business Requirements - full-atl105

Selection: **platform=BUYPASS, spec=ATL105**. A Business Requirement (BR) is one Platform x Spec x Network x Card Program inside the selection; every spec-evaluated original transaction category x entry mode under it is a Scenario. Follow-on categories are flow legs.

- Dimension mapping status: **candidate** (not SME-approved; built with --allow-unapproved)
- Mapping built from the current knowledge base: **True**
- Validation: **passed**
- Built: 2026-12-10T15:09:47.857765+00:00

| BR | Name | Spec | Scenarios | valid | valid (conditional) | requires SME | multi-leg | with gaps | excluded | supporting rules |
|---|---|---|---|---|---|---|---|---|---|---|
| BR78 | BUYPASS ATL105 Wright Express Fleet | ATL105 2026-5 | 21 | 6 | 0 | 15 | 0 | 0 | 132 | 217 |

## BR78. BUYPASS ATL105 Wright Express Fleet

`BR-511D2384` - status **built**

Programs: Fleet 21. Transaction categories: 3. Entry modes: 7. Scenarios with a pre-authorized variant: 7.

### Scenarios

| ID | Scenario | Status | SME | Kind | Txn type | Entry mode | Card type | Message | Rules | Gaps |
|---|---|---|---|---|---|---|---|---|---|---|
| BR78_TS1 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contact Chip | valid |  | single-leg +pre-auth | 0, 4 | 05, 95 | 059 (network_specific) | EMV Financial Transaction Request | 175 | 0 |
| BR78_TS2 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contactless Chip | valid |  | single-leg +pre-auth | 0, 4 | 07, 86 | 059 (network_specific) | EMV Financial Transaction Request | 142 | 0 |
| BR78_TS3 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 059 (network_specific) | Financial Transaction Request | 84 | 0 |
| BR78_TS4 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 059 (network_specific) | Financial Transaction Request | 75 | 0 |
| BR78_TS5 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 059 (network_specific) | Financial Transaction Request | 77 | 0 |
| BR78_TS6 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Chip Fallback | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 79, 80 | 059 (network_specific) | Financial Transaction Request | 91 | 0 |
| BR78_TS7 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 059 (network_specific) | Financial Transaction Request | 75 | 0 |
| BR78_TS8 | BUYPASS ATL105 Wright Express Fleet Authorization Only – EMV Contact Chip | valid |  | single-leg | 3, 5 | 05, 95 | 059 (network_specific) | EMV Financial Transaction Request | 180 | 0 |
| BR78_TS9 | BUYPASS ATL105 Wright Express Fleet Authorization Only – EMV Contactless Chip | valid |  | single-leg | 3, 5 | 07, 86 | 059 (network_specific) | EMV Financial Transaction Request | 149 | 0 |
| BR78_TS10 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 059 (network_specific) | Financial Transaction Request | 90 | 0 |
| BR78_TS11 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 059 (network_specific) | Financial Transaction Request | 81 | 0 |
| BR78_TS12 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 | 059 (network_specific) | Financial Transaction Request | 84 | 0 |
| BR78_TS13 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Chip Fallback | unconfirmed | yes | single-leg | 3, 5 | 79, 80 | 059 (network_specific) | Financial Transaction Request | 97 | 0 |
| BR78_TS14 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 059 (network_specific) | Financial Transaction Request | 81 | 0 |
| BR78_TS15 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – EMV Contact Chip | valid |  | single-leg | 7 | 05, 95 | 059 (network_specific) | EMV Financial Transaction Request | 173 | 0 |
| BR78_TS16 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – EMV Contactless Chip | valid |  | single-leg | 7 | 07, 86 | 059 (network_specific) | EMV Financial Transaction Request | 143 | 0 |
| BR78_TS17 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 059 (network_specific) | Financial Transaction Request | 83 | 0 |
| BR78_TS18 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 059 (network_specific) | Financial Transaction Request | 74 | 0 |
| BR78_TS19 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Manual / Keyed | unconfirmed | yes | single-leg | 7 | 01 | 059 (network_specific) | Financial Transaction Request | 76 | 0 |
| BR78_TS20 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Chip Fallback | unconfirmed | yes | single-leg | 7 | 79, 80 | 059 (network_specific) | Financial Transaction Request | 90 | 0 |
| BR78_TS21 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 059 (network_specific) | Financial Transaction Request | 74 | 0 |
| BR78_TS22 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contact Chip | valid |  | single-leg +pre-auth | 0, 4 | 05, 95 | 059 (network_specific) | EMV Financial Transaction Request | 175 | 0 |
| BR78_TS23 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contactless Chip | valid |  | single-leg +pre-auth | 0, 4 | 07, 86 | 059 (network_specific) | EMV Financial Transaction Request | 142 | 0 |
| BR78_TS24 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 059 (network_specific) | Financial Transaction Request | 84 | 0 |
| BR78_TS25 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 059 (network_specific) | Financial Transaction Request | 75 | 0 |
| BR78_TS26 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 059 (network_specific) | Financial Transaction Request | 77 | 0 |
| BR78_TS27 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Chip Fallback | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 79, 80 | 059 (network_specific) | Financial Transaction Request | 91 | 0 |
| BR78_TS28 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 059 (network_specific) | Financial Transaction Request | 75 | 0 |
| BR78_TS29 | BUYPASS ATL105 Wright Express Fleet Authorization Only – EMV Contact Chip | valid |  | single-leg | 3, 5 | 05, 95 | 059 (network_specific) | EMV Financial Transaction Request | 180 | 0 |
| BR78_TS30 | BUYPASS ATL105 Wright Express Fleet Authorization Only – EMV Contactless Chip | valid |  | single-leg | 3, 5 | 07, 86 | 059 (network_specific) | EMV Financial Transaction Request | 149 | 0 |
| BR78_TS31 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 059 (network_specific) | Financial Transaction Request | 90 | 0 |
| BR78_TS32 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 059 (network_specific) | Financial Transaction Request | 81 | 0 |
| BR78_TS33 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 | 059 (network_specific) | Financial Transaction Request | 84 | 0 |
| BR78_TS34 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Chip Fallback | unconfirmed | yes | single-leg | 3, 5 | 79, 80 | 059 (network_specific) | Financial Transaction Request | 97 | 0 |
| BR78_TS35 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 059 (network_specific) | Financial Transaction Request | 81 | 0 |
| BR78_TS36 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contact Chip | valid |  | single-leg +pre-auth | 0, 4 | 05, 95 | 059 (network_specific) | EMV Financial Transaction Request | 175 | 0 |
| BR78_TS37 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contactless Chip | valid |  | single-leg +pre-auth | 0, 4 | 07, 86 | 059 (network_specific) | EMV Financial Transaction Request | 142 | 0 |
| BR78_TS38 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 059 (network_specific) | Financial Transaction Request | 84 | 0 |
| BR78_TS39 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 059 (network_specific) | Financial Transaction Request | 75 | 0 |
| BR78_TS40 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 059 (network_specific) | Financial Transaction Request | 77 | 0 |
| BR78_TS41 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Chip Fallback | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 79, 80 | 059 (network_specific) | Financial Transaction Request | 91 | 0 |
| BR78_TS42 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 059 (network_specific) | Financial Transaction Request | 75 | 0 |
| BR78_TS43 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – EMV Contact Chip | valid |  | single-leg | 7 | 05, 95 | 059 (network_specific) | EMV Financial Transaction Request | 173 | 0 |
| BR78_TS44 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – EMV Contactless Chip | valid |  | single-leg | 7 | 07, 86 | 059 (network_specific) | EMV Financial Transaction Request | 143 | 0 |
| BR78_TS45 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 059 (network_specific) | Financial Transaction Request | 83 | 0 |
| BR78_TS46 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 059 (network_specific) | Financial Transaction Request | 74 | 0 |
| BR78_TS47 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Manual / Keyed | unconfirmed | yes | single-leg | 7 | 01 | 059 (network_specific) | Financial Transaction Request | 76 | 0 |
| BR78_TS48 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Chip Fallback | unconfirmed | yes | single-leg | 7 | 79, 80 | 059 (network_specific) | Financial Transaction Request | 90 | 0 |
| BR78_TS49 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 059 (network_specific) | Financial Transaction Request | 74 | 0 |
| BR78_TS50 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contact Chip | valid |  | single-leg +pre-auth | 0, 4 | 05, 95 | 059 (network_specific) | EMV Financial Transaction Request | 175 | 0 |
| BR78_TS51 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contactless Chip | valid |  | single-leg +pre-auth | 0, 4 | 07, 86 | 059 (network_specific) | EMV Financial Transaction Request | 142 | 0 |
| BR78_TS52 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 059 (network_specific) | Financial Transaction Request | 84 | 0 |
| BR78_TS53 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 059 (network_specific) | Financial Transaction Request | 75 | 0 |
| BR78_TS54 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 059 (network_specific) | Financial Transaction Request | 77 | 0 |
| BR78_TS55 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Chip Fallback | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 79, 80 | 059 (network_specific) | Financial Transaction Request | 91 | 0 |
| BR78_TS56 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 059 (network_specific) | Financial Transaction Request | 75 | 0 |
| BR78_TS57 | BUYPASS ATL105 Wright Express Fleet Authorization Only – EMV Contact Chip | valid |  | single-leg | 3, 5 | 05, 95 | 059 (network_specific) | EMV Financial Transaction Request | 180 | 0 |
| BR78_TS58 | BUYPASS ATL105 Wright Express Fleet Authorization Only – EMV Contactless Chip | valid |  | single-leg | 3, 5 | 07, 86 | 059 (network_specific) | EMV Financial Transaction Request | 149 | 0 |
| BR78_TS59 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 059 (network_specific) | Financial Transaction Request | 90 | 0 |
| BR78_TS60 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 059 (network_specific) | Financial Transaction Request | 81 | 0 |
| BR78_TS61 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 | 059 (network_specific) | Financial Transaction Request | 84 | 0 |
| BR78_TS62 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Chip Fallback | unconfirmed | yes | single-leg | 3, 5 | 79, 80 | 059 (network_specific) | Financial Transaction Request | 97 | 0 |
| BR78_TS63 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 059 (network_specific) | Financial Transaction Request | 81 | 0 |
| BR78_TS64 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – EMV Contact Chip | valid |  | single-leg | 7 | 05, 95 | 059 (network_specific) | EMV Financial Transaction Request | 173 | 0 |
| BR78_TS65 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – EMV Contactless Chip | valid |  | single-leg | 7 | 07, 86 | 059 (network_specific) | EMV Financial Transaction Request | 143 | 0 |
| BR78_TS66 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 059 (network_specific) | Financial Transaction Request | 83 | 0 |
| BR78_TS67 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 059 (network_specific) | Financial Transaction Request | 74 | 0 |
| BR78_TS68 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Manual / Keyed | unconfirmed | yes | single-leg | 7 | 01 | 059 (network_specific) | Financial Transaction Request | 76 | 0 |
| BR78_TS69 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Chip Fallback | unconfirmed | yes | single-leg | 7 | 79, 80 | 059 (network_specific) | Financial Transaction Request | 90 | 0 |
| BR78_TS70 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 059 (network_specific) | Financial Transaction Request | 74 | 0 |
| BR78_TS71 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contact Chip | valid |  | single-leg +pre-auth | 0, 4 | 05, 95 | 059 (network_specific) | EMV Financial Transaction Request | 175 | 0 |
| BR78_TS72 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contactless Chip | valid |  | single-leg +pre-auth | 0, 4 | 07, 86 | 059 (network_specific) | EMV Financial Transaction Request | 142 | 0 |
| BR78_TS73 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 059 (network_specific) | Financial Transaction Request | 84 | 0 |
| BR78_TS74 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 059 (network_specific) | Financial Transaction Request | 75 | 0 |
| BR78_TS75 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 059 (network_specific) | Financial Transaction Request | 77 | 0 |
| BR78_TS76 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Chip Fallback | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 79, 80 | 059 (network_specific) | Financial Transaction Request | 91 | 0 |
| BR78_TS77 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 059 (network_specific) | Financial Transaction Request | 75 | 0 |
| BR78_TS78 | BUYPASS ATL105 Wright Express Fleet Authorization Only – EMV Contact Chip | valid |  | single-leg | 3, 5 | 05, 95 | 059 (network_specific) | EMV Financial Transaction Request | 180 | 0 |
| BR78_TS79 | BUYPASS ATL105 Wright Express Fleet Authorization Only – EMV Contactless Chip | valid |  | single-leg | 3, 5 | 07, 86 | 059 (network_specific) | EMV Financial Transaction Request | 149 | 0 |
| BR78_TS80 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 059 (network_specific) | Financial Transaction Request | 90 | 0 |
| BR78_TS81 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 059 (network_specific) | Financial Transaction Request | 81 | 0 |
| BR78_TS82 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 | 059 (network_specific) | Financial Transaction Request | 84 | 0 |
| BR78_TS83 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Chip Fallback | unconfirmed | yes | single-leg | 3, 5 | 79, 80 | 059 (network_specific) | Financial Transaction Request | 97 | 0 |
| BR78_TS84 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 059 (network_specific) | Financial Transaction Request | 81 | 0 |
| BR78_TS85 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – EMV Contact Chip | valid |  | single-leg | 7 | 05, 95 | 059 (network_specific) | EMV Financial Transaction Request | 173 | 0 |
| BR78_TS86 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – EMV Contactless Chip | valid |  | single-leg | 7 | 07, 86 | 059 (network_specific) | EMV Financial Transaction Request | 143 | 0 |
| BR78_TS87 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 059 (network_specific) | Financial Transaction Request | 83 | 0 |
| BR78_TS88 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 059 (network_specific) | Financial Transaction Request | 74 | 0 |
| BR78_TS89 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Manual / Keyed | unconfirmed | yes | single-leg | 7 | 01 | 059 (network_specific) | Financial Transaction Request | 76 | 0 |
| BR78_TS90 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Chip Fallback | unconfirmed | yes | single-leg | 7 | 79, 80 | 059 (network_specific) | Financial Transaction Request | 90 | 0 |
| BR78_TS91 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 059 (network_specific) | Financial Transaction Request | 74 | 0 |
| BR78_TS92 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contact Chip | valid |  | single-leg +pre-auth | 0, 4 | 05, 95 | 059 (network_specific) | EMV Financial Transaction Request | 175 | 0 |
| BR78_TS93 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contactless Chip | valid |  | single-leg +pre-auth | 0, 4 | 07, 86 | 059 (network_specific) | EMV Financial Transaction Request | 142 | 0 |
| BR78_TS94 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 059 (network_specific) | Financial Transaction Request | 84 | 0 |
| BR78_TS95 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 059 (network_specific) | Financial Transaction Request | 75 | 0 |
| BR78_TS96 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 059 (network_specific) | Financial Transaction Request | 77 | 0 |
| BR78_TS97 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Chip Fallback | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 79, 80 | 059 (network_specific) | Financial Transaction Request | 91 | 0 |
| BR78_TS98 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 059 (network_specific) | Financial Transaction Request | 75 | 0 |
| BR78_TS99 | BUYPASS ATL105 Wright Express Fleet Authorization Only – EMV Contact Chip | valid |  | single-leg | 3, 5 | 05, 95 | 059 (network_specific) | EMV Financial Transaction Request | 180 | 0 |
| BR78_TS100 | BUYPASS ATL105 Wright Express Fleet Authorization Only – EMV Contactless Chip | valid |  | single-leg | 3, 5 | 07, 86 | 059 (network_specific) | EMV Financial Transaction Request | 149 | 0 |
| BR78_TS101 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 059 (network_specific) | Financial Transaction Request | 90 | 0 |
| BR78_TS102 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 059 (network_specific) | Financial Transaction Request | 81 | 0 |
| BR78_TS103 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 | 059 (network_specific) | Financial Transaction Request | 84 | 0 |
| BR78_TS104 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Chip Fallback | unconfirmed | yes | single-leg | 3, 5 | 79, 80 | 059 (network_specific) | Financial Transaction Request | 97 | 0 |
| BR78_TS105 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 059 (network_specific) | Financial Transaction Request | 81 | 0 |
| BR78_TS106 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – EMV Contact Chip | valid |  | single-leg | 7 | 05, 95 | 059 (network_specific) | EMV Financial Transaction Request | 173 | 0 |
| BR78_TS107 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – EMV Contactless Chip | valid |  | single-leg | 7 | 07, 86 | 059 (network_specific) | EMV Financial Transaction Request | 143 | 0 |
| BR78_TS108 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 059 (network_specific) | Financial Transaction Request | 83 | 0 |
| BR78_TS109 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 059 (network_specific) | Financial Transaction Request | 74 | 0 |
| BR78_TS110 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Manual / Keyed | unconfirmed | yes | single-leg | 7 | 01 | 059 (network_specific) | Financial Transaction Request | 76 | 0 |
| BR78_TS111 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Chip Fallback | unconfirmed | yes | single-leg | 7 | 79, 80 | 059 (network_specific) | Financial Transaction Request | 90 | 0 |
| BR78_TS112 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 059 (network_specific) | Financial Transaction Request | 74 | 0 |
| BR78_TS113 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contact Chip | valid |  | single-leg +pre-auth | 0, 4 | 05, 95 | 059 (network_specific) | EMV Financial Transaction Request | 175 | 0 |
| BR78_TS114 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contactless Chip | valid |  | single-leg +pre-auth | 0, 4 | 07, 86 | 059 (network_specific) | EMV Financial Transaction Request | 142 | 0 |
| BR78_TS115 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 059 (network_specific) | Financial Transaction Request | 84 | 0 |
| BR78_TS116 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 059 (network_specific) | Financial Transaction Request | 75 | 0 |
| BR78_TS117 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 059 (network_specific) | Financial Transaction Request | 77 | 0 |
| BR78_TS118 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Chip Fallback | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 79, 80 | 059 (network_specific) | Financial Transaction Request | 91 | 0 |
| BR78_TS119 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 059 (network_specific) | Financial Transaction Request | 75 | 0 |
| BR78_TS120 | BUYPASS ATL105 Wright Express Fleet Authorization Only – EMV Contact Chip | valid |  | single-leg | 3, 5 | 05, 95 | 059 (network_specific) | EMV Financial Transaction Request | 180 | 0 |
| BR78_TS121 | BUYPASS ATL105 Wright Express Fleet Authorization Only – EMV Contactless Chip | valid |  | single-leg | 3, 5 | 07, 86 | 059 (network_specific) | EMV Financial Transaction Request | 149 | 0 |
| BR78_TS122 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 059 (network_specific) | Financial Transaction Request | 90 | 0 |
| BR78_TS123 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 059 (network_specific) | Financial Transaction Request | 81 | 0 |
| BR78_TS124 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 | 059 (network_specific) | Financial Transaction Request | 84 | 0 |
| BR78_TS125 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Chip Fallback | unconfirmed | yes | single-leg | 3, 5 | 79, 80 | 059 (network_specific) | Financial Transaction Request | 97 | 0 |
| BR78_TS126 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 059 (network_specific) | Financial Transaction Request | 81 | 0 |
| BR78_TS127 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – EMV Contact Chip | valid |  | single-leg | 7 | 05, 95 | 059 (network_specific) | EMV Financial Transaction Request | 173 | 0 |
| BR78_TS128 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – EMV Contactless Chip | valid |  | single-leg | 7 | 07, 86 | 059 (network_specific) | EMV Financial Transaction Request | 143 | 0 |
| BR78_TS129 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 059 (network_specific) | Financial Transaction Request | 83 | 0 |
| BR78_TS130 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 059 (network_specific) | Financial Transaction Request | 74 | 0 |
| BR78_TS131 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Manual / Keyed | unconfirmed | yes | single-leg | 7 | 01 | 059 (network_specific) | Financial Transaction Request | 76 | 0 |
| BR78_TS132 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Chip Fallback | unconfirmed | yes | single-leg | 7 | 79, 80 | 059 (network_specific) | Financial Transaction Request | 90 | 0 |
| BR78_TS133 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 059 (network_specific) | Financial Transaction Request | 74 | 0 |
| BR78_TS134 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contact Chip | valid |  | single-leg +pre-auth | 0, 4 | 05, 95 | 059 (network_specific) | EMV Financial Transaction Request | 175 | 0 |
| BR78_TS135 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contactless Chip | valid |  | single-leg +pre-auth | 0, 4 | 07, 86 | 059 (network_specific) | EMV Financial Transaction Request | 142 | 0 |
| BR78_TS136 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 059 (network_specific) | Financial Transaction Request | 84 | 0 |
| BR78_TS137 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 059 (network_specific) | Financial Transaction Request | 75 | 0 |
| BR78_TS138 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 059 (network_specific) | Financial Transaction Request | 77 | 0 |
| BR78_TS139 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Chip Fallback | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 79, 80 | 059 (network_specific) | Financial Transaction Request | 91 | 0 |
| BR78_TS140 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 059 (network_specific) | Financial Transaction Request | 75 | 0 |
| BR78_TS141 | BUYPASS ATL105 Wright Express Fleet Authorization Only – EMV Contact Chip | valid |  | single-leg | 3, 5 | 05, 95 | 059 (network_specific) | EMV Financial Transaction Request | 180 | 0 |
| BR78_TS142 | BUYPASS ATL105 Wright Express Fleet Authorization Only – EMV Contactless Chip | valid |  | single-leg | 3, 5 | 07, 86 | 059 (network_specific) | EMV Financial Transaction Request | 149 | 0 |
| BR78_TS143 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 059 (network_specific) | Financial Transaction Request | 90 | 0 |
| BR78_TS144 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 059 (network_specific) | Financial Transaction Request | 81 | 0 |
| BR78_TS145 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 | 059 (network_specific) | Financial Transaction Request | 84 | 0 |
| BR78_TS146 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Chip Fallback | unconfirmed | yes | single-leg | 3, 5 | 79, 80 | 059 (network_specific) | Financial Transaction Request | 97 | 0 |
| BR78_TS147 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 059 (network_specific) | Financial Transaction Request | 81 | 0 |
| BR78_TS148 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – EMV Contact Chip | valid |  | single-leg | 7 | 05, 95 | 059 (network_specific) | EMV Financial Transaction Request | 173 | 0 |
| BR78_TS149 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – EMV Contactless Chip | valid |  | single-leg | 7 | 07, 86 | 059 (network_specific) | EMV Financial Transaction Request | 143 | 0 |
| BR78_TS150 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 059 (network_specific) | Financial Transaction Request | 83 | 0 |
| BR78_TS151 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 059 (network_specific) | Financial Transaction Request | 74 | 0 |
| BR78_TS152 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Manual / Keyed | unconfirmed | yes | single-leg | 7 | 01 | 059 (network_specific) | Financial Transaction Request | 76 | 0 |
| BR78_TS153 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Chip Fallback | unconfirmed | yes | single-leg | 7 | 79, 80 | 059 (network_specific) | Financial Transaction Request | 90 | 0 |
| BR78_TS154 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 059 (network_specific) | Financial Transaction Request | 74 | 0 |

### Multi-leg flows (follow-on scenarios and pre-authorized variants)

Each leg sends its own category's Transaction Type code for the merchant's terminal (attended POS / customer-activated). Flows the spec does not back are listed separately as BLOCKED.

**BR78_TS1 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contact Chip** (valid)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 05/95, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 05/95, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR78_TS2 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contactless Chip** (valid)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 07/86, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 07/86, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR78_TS3 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR78_TS4 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR78_TS5 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR78_TS6 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Chip Fallback** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 79/80, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 79/80, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR78_TS7 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR78_TS22 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contact Chip** (valid)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 05/95, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 05/95, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR78_TS23 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contactless Chip** (valid)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 07/86, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 07/86, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR78_TS24 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR78_TS25 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR78_TS26 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR78_TS27 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Chip Fallback** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 79/80, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 79/80, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR78_TS28 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR78_TS36 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contact Chip** (valid)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 05/95, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 05/95, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR78_TS37 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contactless Chip** (valid)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 07/86, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 07/86, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR78_TS38 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR78_TS39 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR78_TS40 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR78_TS41 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Chip Fallback** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 79/80, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 79/80, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR78_TS42 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR78_TS50 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contact Chip** (valid)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 05/95, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 05/95, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR78_TS51 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contactless Chip** (valid)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 07/86, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 07/86, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR78_TS52 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR78_TS53 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR78_TS54 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR78_TS55 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Chip Fallback** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 79/80, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 79/80, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR78_TS56 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR78_TS71 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contact Chip** (valid)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 05/95, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 05/95, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR78_TS72 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contactless Chip** (valid)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 07/86, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 07/86, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR78_TS73 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR78_TS74 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR78_TS75 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR78_TS76 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Chip Fallback** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 79/80, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 79/80, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR78_TS77 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR78_TS92 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contact Chip** (valid)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 05/95, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 05/95, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR78_TS93 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contactless Chip** (valid)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 07/86, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 07/86, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR78_TS94 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR78_TS95 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR78_TS96 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR78_TS97 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Chip Fallback** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 79/80, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 79/80, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR78_TS98 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR78_TS113 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contact Chip** (valid)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 05/95, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 05/95, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR78_TS114 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contactless Chip** (valid)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 07/86, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 07/86, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR78_TS115 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR78_TS116 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR78_TS117 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR78_TS118 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Chip Fallback** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 79/80, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 79/80, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR78_TS119 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR78_TS134 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contact Chip** (valid)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 05/95, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 05/95, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR78_TS135 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – EMV Contactless Chip** (valid)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 07/86, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 07/86, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR78_TS136 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR78_TS137 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR78_TS138 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR78_TS139 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Chip Fallback** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 79/80, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 79/80, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR78_TS140 BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

### Follow-on combinations (flow legs, not scenarios)

Reversal, time-out reversal, cancellation, void of a return and mail/phone reversal are steps of the original transaction's flow test cases (follow_on_leg_combinations.csv).

| Leg | Combination | Status | Usable flows | Blocked |
|---|---|---|---|---|
| BR78_LEG1 | Purchase Reversal – EMV Contact Chip | valid | 1 | 0 |
| BR78_LEG2 | Purchase Reversal – EMV Contactless Chip | valid | 1 | 0 |
| BR78_LEG3 | Purchase Reversal – Magnetic Stripe | unconfirmed | 1 | 0 |
| BR78_LEG4 | Purchase Reversal – Contactless Magnetic Stripe | unconfirmed | 1 | 0 |
| BR78_LEG5 | Purchase Reversal – Manual / Keyed | unconfirmed | 1 | 0 |
| BR78_LEG6 | Purchase Reversal – Chip Fallback | unconfirmed | 1 | 0 |
| BR78_LEG7 | Purchase Reversal – Contactless Mobile Commerce Device | unconfirmed | 1 | 0 |

### Scenarios requiring SME confirmation

The spec neither states nor rules out these pairs; the scenario is kept and flagged.

| ID | Scenario | Open pair(s) |
|---|---|---|
| BR78_TS3 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR78_TS4 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS5 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS6 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Chip Fallback | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS7 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS10 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR78_TS11 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS12 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS13 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Chip Fallback | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS14 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS17 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS18 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS19 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS20 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Chip Fallback | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS21 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS24 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR78_TS25 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS26 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS27 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Chip Fallback | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS28 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS31 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR78_TS32 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS33 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS34 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Chip Fallback | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS35 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS38 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR78_TS39 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS40 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS41 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Chip Fallback | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS42 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS45 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS46 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS47 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS48 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Chip Fallback | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS49 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS52 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR78_TS53 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS54 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS55 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Chip Fallback | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS56 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS59 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR78_TS60 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS61 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS62 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Chip Fallback | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS63 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS66 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS67 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS68 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS69 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Chip Fallback | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS70 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS73 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR78_TS74 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS75 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS76 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Chip Fallback | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS77 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS80 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR78_TS81 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS82 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS83 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Chip Fallback | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS84 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS87 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS88 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS89 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS90 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Chip Fallback | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS91 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS94 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR78_TS95 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS96 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS97 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Chip Fallback | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS98 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS101 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR78_TS102 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS103 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS104 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Chip Fallback | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS105 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS108 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS109 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS110 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS111 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Chip Fallback | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS112 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS115 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR78_TS116 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS117 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS118 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Chip Fallback | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS119 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS122 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR78_TS123 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS124 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS125 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Chip Fallback | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS126 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS129 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS130 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS131 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS132 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Chip Fallback | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS133 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS136 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR78_TS137 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS138 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS139 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Chip Fallback | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS140 | BUYPASS ATL105 Wright Express Fleet Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS143 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR78_TS144 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS145 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS146 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Chip Fallback | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS147 | BUYPASS ATL105 Wright Express Fleet Authorization Only – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS150 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS151 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS152 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS153 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Chip Fallback | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR78_TS154 | BUYPASS ATL105 Wright Express Fleet Merchandise Return – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |

### Excluded combinations (not scenarios)

| Combination | Blocking pair | Evidence |
|---|---|---|
| ATL105 Wright Express Fleet Credential on File Purchase/Capture | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 Wright Express Fleet EMV Contact Chip Mail/Phone Purchase | Fleet x Mail/Phone Purchase; Mail/Phone Purchase x EMV Contact Chip | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Wright Express Fleet EMV Contactless Chip Mail/Phone Purchase | Fleet x Mail/Phone Purchase; Mail/Phone Purchase x EMV Contactless Chip | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Wright Express Fleet Magnetic Stripe Mail/Phone Purchase | Fleet x Mail/Phone Purchase; Mail/Phone Purchase x Magnetic Stripe | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Wright Express Fleet Contactless Magnetic Stripe Mail/Phone Purchase | Fleet x Mail/Phone Purchase; Mail/Phone Purchase x Contactless Magnetic Stripe | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Wright Express Fleet Manual / Keyed Mail/Phone Purchase | Fleet x Mail/Phone Purchase | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Chip Fallback Mail/Phone Purchase | Fleet x Mail/Phone Purchase; Mail/Phone Purchase x Chip Fallback | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Wright Express Fleet Credential on File Mail/Phone Purchase | Fleet x Mail/Phone Purchase | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Contactless Mobile Commerce Device Mail/Phone Purchase | Fleet x Mail/Phone Purchase; Mail/Phone Purchase x Contactless Mobile Commerce Device | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Wright Express Fleet Credential on File Authorization Only | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 Wright Express Fleet EMV Contact Chip Mail/Phone Authorization Only | Fleet x Mail/Phone Authorization Only; Mail/Phone Authorization Only x EMV Contact Chip | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Wright Express Fleet EMV Contactless Chip Mail/Phone Authorization Only | Fleet x Mail/Phone Authorization Only; Mail/Phone Authorization Only x EMV Contactless Chip | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Wright Express Fleet Magnetic Stripe Mail/Phone Authorization Only | Fleet x Mail/Phone Authorization Only; Mail/Phone Authorization Only x Magnetic Stripe | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Wright Express Fleet Contactless Magnetic Stripe Mail/Phone Authorization Only | Fleet x Mail/Phone Authorization Only; Mail/Phone Authorization Only x Contactless Magnetic Stripe | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Wright Express Fleet Manual / Keyed Mail/Phone Authorization Only | Fleet x Mail/Phone Authorization Only | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Chip Fallback Mail/Phone Authorization Only | Fleet x Mail/Phone Authorization Only; Mail/Phone Authorization Only x Chip Fallback | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Wright Express Fleet Credential on File Mail/Phone Authorization Only | Fleet x Mail/Phone Authorization Only | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Contactless Mobile Commerce Device Mail/Phone Authorization Only | Fleet x Mail/Phone Authorization Only; Mail/Phone Authorization Only x Contactless Mobile Commerce Device | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Wright Express Fleet Credential on File Merchandise Return | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 Wright Express Fleet EMV Contact Chip Void of a Merchandise Return | Fleet x Void of a Merchandise Return | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet EMV Contactless Chip Void of a Merchandise Return | Fleet x Void of a Merchandise Return | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Magnetic Stripe Void of a Merchandise Return | Fleet x Void of a Merchandise Return | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Contactless Magnetic Stripe Void of a Merchandise Return | Fleet x Void of a Merchandise Return | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Manual / Keyed Void of a Merchandise Return | Fleet x Void of a Merchandise Return | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Chip Fallback Void of a Merchandise Return | Fleet x Void of a Merchandise Return | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Credential on File Void of a Merchandise Return | Fleet x Void of a Merchandise Return | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Contactless Mobile Commerce Device Void of a Merchandise Return | Fleet x Void of a Merchandise Return | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Credential on File Purchase Reversal | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 Wright Express Fleet EMV Contact Chip Mail/Phone Reversal | Fleet x Mail/Phone Reversal; Mail/Phone Reversal x EMV Contact Chip | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Wright Express Fleet EMV Contactless Chip Mail/Phone Reversal | Fleet x Mail/Phone Reversal; Mail/Phone Reversal x EMV Contactless Chip | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Wright Express Fleet Magnetic Stripe Mail/Phone Reversal | Fleet x Mail/Phone Reversal; Mail/Phone Reversal x Magnetic Stripe | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Wright Express Fleet Contactless Magnetic Stripe Mail/Phone Reversal | Fleet x Mail/Phone Reversal; Mail/Phone Reversal x Contactless Magnetic Stripe | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Wright Express Fleet Manual / Keyed Mail/Phone Reversal | Fleet x Mail/Phone Reversal | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Chip Fallback Mail/Phone Reversal | Fleet x Mail/Phone Reversal; Mail/Phone Reversal x Chip Fallback | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Wright Express Fleet Credential on File Mail/Phone Reversal | Fleet x Mail/Phone Reversal | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Contactless Mobile Commerce Device Mail/Phone Reversal | Fleet x Mail/Phone Reversal; Mail/Phone Reversal x Contactless Mobile Commerce Device | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Wright Express Fleet EMV Contact Chip Time-out Reversal | Fleet x Time-out Reversal | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet EMV Contactless Chip Time-out Reversal | Fleet x Time-out Reversal | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Magnetic Stripe Time-out Reversal | Fleet x Time-out Reversal | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Contactless Magnetic Stripe Time-out Reversal | Fleet x Time-out Reversal | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Manual / Keyed Time-out Reversal | Fleet x Time-out Reversal | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Chip Fallback Time-out Reversal | Fleet x Time-out Reversal | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Credential on File Time-out Reversal | Fleet x Time-out Reversal | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Contactless Mobile Commerce Device Time-out Reversal | Fleet x Time-out Reversal | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet EMV Contact Chip Cancellation | Fleet x Cancellation | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet EMV Contactless Chip Cancellation | Fleet x Cancellation | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Magnetic Stripe Cancellation | Fleet x Cancellation | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Contactless Magnetic Stripe Cancellation | Fleet x Cancellation | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Manual / Keyed Cancellation | Fleet x Cancellation | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Chip Fallback Cancellation | Fleet x Cancellation | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Credential on File Cancellation | Fleet x Cancellation | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Contactless Mobile Commerce Device Cancellation | Fleet x Cancellation | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet EMV Contact Chip Balance Inquiry | Fleet x Balance Inquiry | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet EMV Contactless Chip Balance Inquiry | Fleet x Balance Inquiry | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Magnetic Stripe Balance Inquiry | Fleet x Balance Inquiry | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Contactless Magnetic Stripe Balance Inquiry | Fleet x Balance Inquiry | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Manual / Keyed Balance Inquiry | Fleet x Balance Inquiry | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Chip Fallback Balance Inquiry | Fleet x Balance Inquiry | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Credential on File Balance Inquiry | Fleet x Balance Inquiry | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Contactless Mobile Commerce Device Balance Inquiry | Fleet x Balance Inquiry | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet EMV Contact Chip Account Verification | Fleet x Account Verification; Account Verification x EMV Contact Chip | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Wright Express Fleet EMV Contactless Chip Account Verification | Fleet x Account Verification; Account Verification x EMV Contactless Chip | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Wright Express Fleet Magnetic Stripe Account Verification | Fleet x Account Verification | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Contactless Magnetic Stripe Account Verification | Fleet x Account Verification | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Manual / Keyed Account Verification | Fleet x Account Verification | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Chip Fallback Account Verification | Fleet x Account Verification | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Credential on File Account Verification | Fleet x Account Verification | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Contactless Mobile Commerce Device Account Verification | Fleet x Account Verification | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet EMV Contact Chip Token Registration | Fleet x Token Registration; Token Registration x EMV Contact Chip | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Wright Express Fleet EMV Contactless Chip Token Registration | Fleet x Token Registration; Token Registration x EMV Contactless Chip | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Wright Express Fleet Magnetic Stripe Token Registration | Fleet x Token Registration | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Contactless Magnetic Stripe Token Registration | Fleet x Token Registration | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Manual / Keyed Token Registration | Fleet x Token Registration | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Chip Fallback Token Registration | Fleet x Token Registration | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Credential on File Token Registration | Fleet x Token Registration | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Contactless Mobile Commerce Device Token Registration | Fleet x Token Registration | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet EMV Contact Chip Activate | Fleet x Activate; Activate x EMV Contact Chip | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Wright Express Fleet EMV Contactless Chip Activate | Fleet x Activate; Activate x EMV Contactless Chip | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Wright Express Fleet Magnetic Stripe Activate | Fleet x Activate | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Contactless Magnetic Stripe Activate | Fleet x Activate | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Manual / Keyed Activate | Fleet x Activate | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Chip Fallback Activate | Fleet x Activate | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Credential on File Activate | Fleet x Activate | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Contactless Mobile Commerce Device Activate | Fleet x Activate | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet EMV Contact Chip Deactivate | Fleet x Deactivate; Deactivate x EMV Contact Chip | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Wright Express Fleet EMV Contactless Chip Deactivate | Fleet x Deactivate; Deactivate x EMV Contactless Chip | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Wright Express Fleet Magnetic Stripe Deactivate | Fleet x Deactivate | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Contactless Magnetic Stripe Deactivate | Fleet x Deactivate | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Manual / Keyed Deactivate | Fleet x Deactivate | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Chip Fallback Deactivate | Fleet x Deactivate | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Credential on File Deactivate | Fleet x Deactivate | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Contactless Mobile Commerce Device Deactivate | Fleet x Deactivate | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet EMV Contact Chip Balance Merge | Fleet x Balance Merge; Balance Merge x EMV Contact Chip | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Wright Express Fleet EMV Contactless Chip Balance Merge | Fleet x Balance Merge; Balance Merge x EMV Contactless Chip | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Wright Express Fleet Magnetic Stripe Balance Merge | Fleet x Balance Merge | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Contactless Magnetic Stripe Balance Merge | Fleet x Balance Merge | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Manual / Keyed Balance Merge | Fleet x Balance Merge | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Chip Fallback Balance Merge | Fleet x Balance Merge | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Credential on File Balance Merge | Fleet x Balance Merge | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Contactless Mobile Commerce Device Balance Merge | Fleet x Balance Merge | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet EMV Contact Chip Replace Card | Fleet x Replace Card; Replace Card x EMV Contact Chip | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Wright Express Fleet EMV Contactless Chip Replace Card | Fleet x Replace Card; Replace Card x EMV Contactless Chip | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Wright Express Fleet Magnetic Stripe Replace Card | Fleet x Replace Card | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Contactless Magnetic Stripe Replace Card | Fleet x Replace Card | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Manual / Keyed Replace Card | Fleet x Replace Card | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Chip Fallback Replace Card | Fleet x Replace Card | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Credential on File Replace Card | Fleet x Replace Card | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Contactless Mobile Commerce Device Replace Card | Fleet x Replace Card | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet EMV Contact Chip Recharge Card | Fleet x Recharge Card; Recharge Card x EMV Contact Chip | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Wright Express Fleet EMV Contactless Chip Recharge Card | Fleet x Recharge Card; Recharge Card x EMV Contactless Chip | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Wright Express Fleet Magnetic Stripe Recharge Card | Fleet x Recharge Card | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Contactless Magnetic Stripe Recharge Card | Fleet x Recharge Card | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Manual / Keyed Recharge Card | Fleet x Recharge Card | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Chip Fallback Recharge Card | Fleet x Recharge Card | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Credential on File Recharge Card | Fleet x Recharge Card | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Contactless Mobile Commerce Device Recharge Card | Fleet x Recharge Card | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet EMV Contact Chip RBC Loyalty Lookup | Fleet x RBC Loyalty Lookup; RBC Loyalty Lookup x EMV Contact Chip | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Wright Express Fleet EMV Contactless Chip RBC Loyalty Lookup | Fleet x RBC Loyalty Lookup; RBC Loyalty Lookup x EMV Contactless Chip | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Wright Express Fleet Magnetic Stripe RBC Loyalty Lookup | Fleet x RBC Loyalty Lookup | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Contactless Magnetic Stripe RBC Loyalty Lookup | Fleet x RBC Loyalty Lookup | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Manual / Keyed RBC Loyalty Lookup | Fleet x RBC Loyalty Lookup | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Chip Fallback RBC Loyalty Lookup | Fleet x RBC Loyalty Lookup | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Credential on File RBC Loyalty Lookup | Fleet x RBC Loyalty Lookup | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Contactless Mobile Commerce Device RBC Loyalty Lookup | Fleet x RBC Loyalty Lookup | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet EMV Contact Chip Loyalty Advice Function | Fleet x Loyalty Advice Function; Loyalty Advice Function x EMV Contact Chip | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Wright Express Fleet EMV Contactless Chip Loyalty Advice Function | Fleet x Loyalty Advice Function; Loyalty Advice Function x EMV Contactless Chip | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Wright Express Fleet Magnetic Stripe Loyalty Advice Function | Fleet x Loyalty Advice Function | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Contactless Magnetic Stripe Loyalty Advice Function | Fleet x Loyalty Advice Function | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Manual / Keyed Loyalty Advice Function | Fleet x Loyalty Advice Function | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Chip Fallback Loyalty Advice Function | Fleet x Loyalty Advice Function | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Credential on File Loyalty Advice Function | Fleet x Loyalty Advice Function | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |
| ATL105 Wright Express Fleet Contactless Mobile Commerce Device Loyalty Advice Function | Fleet x Loyalty Advice Function | p.94 "Not in the list: The following transactions are supported for the WEX fleet card:" |

### Spec citations behind these scenarios

-  p.512 (Appendix C): "72 Wright Express Fleet"
- SRC-ATL105-PDF-001 p.81 (anchored:A-SALE-PREAUTH-TRACK): "If a Pre-Auth transaction is approved offline, the full track data must be sent. Also if a Sale transaction is approved offline, the full track data must be sent"
- SRC-ATL105-PDF-001 p.161 (10.14.2.4 Supported Transaction Types): "The following point-of-sale transactions are supported for EMV card processing: ... Authorization Only"
- SRC-ATL105-PDF-001 p.161 (10.14.2.4 Supported Transaction Types): "The following point-of-sale transactions are supported for EMV card processing: ... Merchandise Return"
- SRC-ATL105-PDF-001 p.161 (10.14.2.4 Supported Transaction Types): "The following point-of-sale transactions are supported for EMV card processing: ... Purchase"
- SRC-ATL105-PDF-001 p.161 (10.14.2.3 Supported Cards): "The following proprietary and fleet cards are supported for EMV processing: ... Wright Express"
- SRC-BUYPASS-PIPS-PDF-001 p.94 (10.1.1. Supported Transactions): "The following transactions are supported for the WEX fleet card: ... POS Authorization Only Transaction"
- SRC-BUYPASS-PIPS-PDF-001 p.94 (10.1.1. Supported Transactions): "The following transactions are supported for the WEX fleet card: ... POS Purchase/Capture Transaction"
- SRC-BUYPASS-PIPS-PDF-001 p.94 (10.1.1. Supported Transactions): "The following transactions are supported for the WEX fleet card: ... POS Return/Refund Transaction"

