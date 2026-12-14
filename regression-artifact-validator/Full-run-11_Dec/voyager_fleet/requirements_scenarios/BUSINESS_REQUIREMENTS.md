# Business Requirements - full-atl105

Selection: **platform=BUYPASS, spec=ATL105**. A Business Requirement (BR) is one Platform x Spec x Network x Card Program inside the selection; every spec-evaluated original transaction category x entry mode under it is a Scenario. Follow-on categories are flow legs.

- Dimension mapping status: **candidate** (not SME-approved; built with --allow-unapproved)
- Mapping built from the current knowledge base: **True**
- Validation: **passed**
- Built: 2026-12-10T15:36:52.470275+00:00

| BR | Name | Spec | Scenarios | valid | valid (conditional) | requires SME | multi-leg | with gaps | excluded | supporting rules |
|---|---|---|---|---|---|---|---|---|---|---|
| BR94 | BUYPASS ATL105 Voyager Fleet | ATL105 2026-5 | 21 | 6 | 0 | 15 | 0 | 0 | 125 | 249 |

## BR94. BUYPASS ATL105 Voyager Fleet

`BR-7AD07D29` - status **built**

Programs: Fleet 21. Transaction categories: 3. Entry modes: 7. Scenarios with a pre-authorized variant: 7.

### Scenarios

| ID | Scenario | Status | SME | Kind | Txn type | Entry mode | Card type | Message | Rules | Gaps |
|---|---|---|---|---|---|---|---|---|---|---|
| BR94_TS1 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contact Chip | valid |  | single-leg +pre-auth | 0, 4 | 05, 95 | 060 (network_specific) | EMV Financial Transaction Request | 205 | 0 |
| BR94_TS2 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contactless Chip | valid |  | single-leg +pre-auth | 0, 4 | 07, 86 | 060 (network_specific) | EMV Financial Transaction Request | 156 | 0 |
| BR94_TS3 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 060 (network_specific) | Financial Transaction Request | 97 | 0 |
| BR94_TS4 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 060 (network_specific) | Financial Transaction Request | 88 | 0 |
| BR94_TS5 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 060 (network_specific) | Financial Transaction Request | 90 | 0 |
| BR94_TS6 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Chip Fallback | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 79, 80 | 060 (network_specific) | Financial Transaction Request | 104 | 0 |
| BR94_TS7 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 060 (network_specific) | Financial Transaction Request | 88 | 0 |
| BR94_TS8 | BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contact Chip | valid |  | single-leg | 3, 5 | 05, 95 | 060 (network_specific) | EMV Financial Transaction Request | 211 | 0 |
| BR94_TS9 | BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contactless Chip | valid |  | single-leg | 3, 5 | 07, 86 | 060 (network_specific) | EMV Financial Transaction Request | 164 | 0 |
| BR94_TS10 | BUYPASS ATL105 Voyager Fleet Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 060 (network_specific) | Financial Transaction Request | 104 | 0 |
| BR94_TS11 | BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 060 (network_specific) | Financial Transaction Request | 95 | 0 |
| BR94_TS12 | BUYPASS ATL105 Voyager Fleet Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 | 060 (network_specific) | Financial Transaction Request | 98 | 0 |
| BR94_TS13 | BUYPASS ATL105 Voyager Fleet Authorization Only – Chip Fallback | unconfirmed | yes | single-leg | 3, 5 | 79, 80 | 060 (network_specific) | Financial Transaction Request | 111 | 0 |
| BR94_TS14 | BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 060 (network_specific) | Financial Transaction Request | 95 | 0 |
| BR94_TS15 | BUYPASS ATL105 Voyager Fleet Merchandise Return – EMV Contact Chip | valid |  | single-leg | 7 | 05, 95 | 060 (network_specific) | EMV Financial Transaction Request | 203 | 0 |
| BR94_TS16 | BUYPASS ATL105 Voyager Fleet Merchandise Return – EMV Contactless Chip | valid |  | single-leg | 7 | 07, 86 | 060 (network_specific) | EMV Financial Transaction Request | 157 | 0 |
| BR94_TS17 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 060 (network_specific) | Financial Transaction Request | 96 | 0 |
| BR94_TS18 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 060 (network_specific) | Financial Transaction Request | 87 | 0 |
| BR94_TS19 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Manual / Keyed | unconfirmed | yes | single-leg | 7 | 01 | 060 (network_specific) | Financial Transaction Request | 89 | 0 |
| BR94_TS20 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Chip Fallback | unconfirmed | yes | single-leg | 7 | 79, 80 | 060 (network_specific) | Financial Transaction Request | 103 | 0 |
| BR94_TS21 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 060 (network_specific) | Financial Transaction Request | 87 | 0 |
| BR94_TS22 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contact Chip | valid |  | single-leg +pre-auth | 0, 4 | 05, 95 | 060 (network_specific) | EMV Financial Transaction Request | 205 | 0 |
| BR94_TS23 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contactless Chip | valid |  | single-leg +pre-auth | 0, 4 | 07, 86 | 060 (network_specific) | EMV Financial Transaction Request | 156 | 0 |
| BR94_TS24 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 060 (network_specific) | Financial Transaction Request | 97 | 0 |
| BR94_TS25 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 060 (network_specific) | Financial Transaction Request | 88 | 0 |
| BR94_TS26 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 060 (network_specific) | Financial Transaction Request | 90 | 0 |
| BR94_TS27 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Chip Fallback | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 79, 80 | 060 (network_specific) | Financial Transaction Request | 104 | 0 |
| BR94_TS28 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 060 (network_specific) | Financial Transaction Request | 88 | 0 |
| BR94_TS29 | BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contact Chip | valid |  | single-leg | 3, 5 | 05, 95 | 060 (network_specific) | EMV Financial Transaction Request | 211 | 0 |
| BR94_TS30 | BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contactless Chip | valid |  | single-leg | 3, 5 | 07, 86 | 060 (network_specific) | EMV Financial Transaction Request | 164 | 0 |
| BR94_TS31 | BUYPASS ATL105 Voyager Fleet Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 060 (network_specific) | Financial Transaction Request | 104 | 0 |
| BR94_TS32 | BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 060 (network_specific) | Financial Transaction Request | 95 | 0 |
| BR94_TS33 | BUYPASS ATL105 Voyager Fleet Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 | 060 (network_specific) | Financial Transaction Request | 98 | 0 |
| BR94_TS34 | BUYPASS ATL105 Voyager Fleet Authorization Only – Chip Fallback | unconfirmed | yes | single-leg | 3, 5 | 79, 80 | 060 (network_specific) | Financial Transaction Request | 111 | 0 |
| BR94_TS35 | BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 060 (network_specific) | Financial Transaction Request | 95 | 0 |
| BR94_TS36 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contact Chip | valid |  | single-leg +pre-auth | 0, 4 | 05, 95 | 060 (network_specific) | EMV Financial Transaction Request | 205 | 0 |
| BR94_TS37 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contactless Chip | valid |  | single-leg +pre-auth | 0, 4 | 07, 86 | 060 (network_specific) | EMV Financial Transaction Request | 156 | 0 |
| BR94_TS38 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 060 (network_specific) | Financial Transaction Request | 97 | 0 |
| BR94_TS39 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 060 (network_specific) | Financial Transaction Request | 88 | 0 |
| BR94_TS40 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 060 (network_specific) | Financial Transaction Request | 90 | 0 |
| BR94_TS41 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Chip Fallback | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 79, 80 | 060 (network_specific) | Financial Transaction Request | 104 | 0 |
| BR94_TS42 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 060 (network_specific) | Financial Transaction Request | 88 | 0 |
| BR94_TS43 | BUYPASS ATL105 Voyager Fleet Merchandise Return – EMV Contact Chip | valid |  | single-leg | 7 | 05, 95 | 060 (network_specific) | EMV Financial Transaction Request | 203 | 0 |
| BR94_TS44 | BUYPASS ATL105 Voyager Fleet Merchandise Return – EMV Contactless Chip | valid |  | single-leg | 7 | 07, 86 | 060 (network_specific) | EMV Financial Transaction Request | 157 | 0 |
| BR94_TS45 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 060 (network_specific) | Financial Transaction Request | 96 | 0 |
| BR94_TS46 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 060 (network_specific) | Financial Transaction Request | 87 | 0 |
| BR94_TS47 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Manual / Keyed | unconfirmed | yes | single-leg | 7 | 01 | 060 (network_specific) | Financial Transaction Request | 89 | 0 |
| BR94_TS48 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Chip Fallback | unconfirmed | yes | single-leg | 7 | 79, 80 | 060 (network_specific) | Financial Transaction Request | 103 | 0 |
| BR94_TS49 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 060 (network_specific) | Financial Transaction Request | 87 | 0 |
| BR94_TS50 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contact Chip | valid |  | single-leg +pre-auth | 0, 4 | 05, 95 | 060 (network_specific) | EMV Financial Transaction Request | 205 | 0 |
| BR94_TS51 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contactless Chip | valid |  | single-leg +pre-auth | 0, 4 | 07, 86 | 060 (network_specific) | EMV Financial Transaction Request | 156 | 0 |
| BR94_TS52 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 060 (network_specific) | Financial Transaction Request | 97 | 0 |
| BR94_TS53 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 060 (network_specific) | Financial Transaction Request | 88 | 0 |
| BR94_TS54 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 060 (network_specific) | Financial Transaction Request | 90 | 0 |
| BR94_TS55 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Chip Fallback | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 79, 80 | 060 (network_specific) | Financial Transaction Request | 104 | 0 |
| BR94_TS56 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 060 (network_specific) | Financial Transaction Request | 88 | 0 |
| BR94_TS57 | BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contact Chip | valid |  | single-leg | 3, 5 | 05, 95 | 060 (network_specific) | EMV Financial Transaction Request | 211 | 0 |
| BR94_TS58 | BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contactless Chip | valid |  | single-leg | 3, 5 | 07, 86 | 060 (network_specific) | EMV Financial Transaction Request | 164 | 0 |
| BR94_TS59 | BUYPASS ATL105 Voyager Fleet Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 060 (network_specific) | Financial Transaction Request | 104 | 0 |
| BR94_TS60 | BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 060 (network_specific) | Financial Transaction Request | 95 | 0 |
| BR94_TS61 | BUYPASS ATL105 Voyager Fleet Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 | 060 (network_specific) | Financial Transaction Request | 98 | 0 |
| BR94_TS62 | BUYPASS ATL105 Voyager Fleet Authorization Only – Chip Fallback | unconfirmed | yes | single-leg | 3, 5 | 79, 80 | 060 (network_specific) | Financial Transaction Request | 111 | 0 |
| BR94_TS63 | BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 060 (network_specific) | Financial Transaction Request | 95 | 0 |
| BR94_TS64 | BUYPASS ATL105 Voyager Fleet Merchandise Return – EMV Contact Chip | valid |  | single-leg | 7 | 05, 95 | 060 (network_specific) | EMV Financial Transaction Request | 203 | 0 |
| BR94_TS65 | BUYPASS ATL105 Voyager Fleet Merchandise Return – EMV Contactless Chip | valid |  | single-leg | 7 | 07, 86 | 060 (network_specific) | EMV Financial Transaction Request | 157 | 0 |
| BR94_TS66 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 060 (network_specific) | Financial Transaction Request | 96 | 0 |
| BR94_TS67 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 060 (network_specific) | Financial Transaction Request | 87 | 0 |
| BR94_TS68 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Manual / Keyed | unconfirmed | yes | single-leg | 7 | 01 | 060 (network_specific) | Financial Transaction Request | 89 | 0 |
| BR94_TS69 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Chip Fallback | unconfirmed | yes | single-leg | 7 | 79, 80 | 060 (network_specific) | Financial Transaction Request | 103 | 0 |
| BR94_TS70 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 060 (network_specific) | Financial Transaction Request | 87 | 0 |
| BR94_TS71 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contact Chip | valid |  | single-leg +pre-auth | 0, 4 | 05, 95 | 060 (network_specific) | EMV Financial Transaction Request | 205 | 0 |
| BR94_TS72 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contactless Chip | valid |  | single-leg +pre-auth | 0, 4 | 07, 86 | 060 (network_specific) | EMV Financial Transaction Request | 156 | 0 |
| BR94_TS73 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 060 (network_specific) | Financial Transaction Request | 97 | 0 |
| BR94_TS74 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 060 (network_specific) | Financial Transaction Request | 88 | 0 |
| BR94_TS75 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 060 (network_specific) | Financial Transaction Request | 90 | 0 |
| BR94_TS76 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Chip Fallback | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 79, 80 | 060 (network_specific) | Financial Transaction Request | 104 | 0 |
| BR94_TS77 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 060 (network_specific) | Financial Transaction Request | 88 | 0 |
| BR94_TS78 | BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contact Chip | valid |  | single-leg | 3, 5 | 05, 95 | 060 (network_specific) | EMV Financial Transaction Request | 211 | 0 |
| BR94_TS79 | BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contactless Chip | valid |  | single-leg | 3, 5 | 07, 86 | 060 (network_specific) | EMV Financial Transaction Request | 164 | 0 |
| BR94_TS80 | BUYPASS ATL105 Voyager Fleet Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 060 (network_specific) | Financial Transaction Request | 104 | 0 |
| BR94_TS81 | BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 060 (network_specific) | Financial Transaction Request | 95 | 0 |
| BR94_TS82 | BUYPASS ATL105 Voyager Fleet Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 | 060 (network_specific) | Financial Transaction Request | 98 | 0 |
| BR94_TS83 | BUYPASS ATL105 Voyager Fleet Authorization Only – Chip Fallback | unconfirmed | yes | single-leg | 3, 5 | 79, 80 | 060 (network_specific) | Financial Transaction Request | 111 | 0 |
| BR94_TS84 | BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 060 (network_specific) | Financial Transaction Request | 95 | 0 |
| BR94_TS85 | BUYPASS ATL105 Voyager Fleet Merchandise Return – EMV Contact Chip | valid |  | single-leg | 7 | 05, 95 | 060 (network_specific) | EMV Financial Transaction Request | 203 | 0 |
| BR94_TS86 | BUYPASS ATL105 Voyager Fleet Merchandise Return – EMV Contactless Chip | valid |  | single-leg | 7 | 07, 86 | 060 (network_specific) | EMV Financial Transaction Request | 157 | 0 |
| BR94_TS87 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 060 (network_specific) | Financial Transaction Request | 96 | 0 |
| BR94_TS88 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 060 (network_specific) | Financial Transaction Request | 87 | 0 |
| BR94_TS89 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Manual / Keyed | unconfirmed | yes | single-leg | 7 | 01 | 060 (network_specific) | Financial Transaction Request | 89 | 0 |
| BR94_TS90 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Chip Fallback | unconfirmed | yes | single-leg | 7 | 79, 80 | 060 (network_specific) | Financial Transaction Request | 103 | 0 |
| BR94_TS91 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 060 (network_specific) | Financial Transaction Request | 87 | 0 |
| BR94_TS92 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contact Chip | valid |  | single-leg +pre-auth | 0, 4 | 05, 95 | 060 (network_specific) | EMV Financial Transaction Request | 205 | 0 |
| BR94_TS93 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contactless Chip | valid |  | single-leg +pre-auth | 0, 4 | 07, 86 | 060 (network_specific) | EMV Financial Transaction Request | 156 | 0 |
| BR94_TS94 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 060 (network_specific) | Financial Transaction Request | 97 | 0 |
| BR94_TS95 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 060 (network_specific) | Financial Transaction Request | 88 | 0 |
| BR94_TS96 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 060 (network_specific) | Financial Transaction Request | 90 | 0 |
| BR94_TS97 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Chip Fallback | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 79, 80 | 060 (network_specific) | Financial Transaction Request | 104 | 0 |
| BR94_TS98 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 060 (network_specific) | Financial Transaction Request | 88 | 0 |
| BR94_TS99 | BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contact Chip | valid |  | single-leg | 3, 5 | 05, 95 | 060 (network_specific) | EMV Financial Transaction Request | 211 | 0 |
| BR94_TS100 | BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contactless Chip | valid |  | single-leg | 3, 5 | 07, 86 | 060 (network_specific) | EMV Financial Transaction Request | 164 | 0 |
| BR94_TS101 | BUYPASS ATL105 Voyager Fleet Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 060 (network_specific) | Financial Transaction Request | 104 | 0 |
| BR94_TS102 | BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 060 (network_specific) | Financial Transaction Request | 95 | 0 |
| BR94_TS103 | BUYPASS ATL105 Voyager Fleet Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 | 060 (network_specific) | Financial Transaction Request | 98 | 0 |
| BR94_TS104 | BUYPASS ATL105 Voyager Fleet Authorization Only – Chip Fallback | unconfirmed | yes | single-leg | 3, 5 | 79, 80 | 060 (network_specific) | Financial Transaction Request | 111 | 0 |
| BR94_TS105 | BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 060 (network_specific) | Financial Transaction Request | 95 | 0 |
| BR94_TS106 | BUYPASS ATL105 Voyager Fleet Merchandise Return – EMV Contact Chip | valid |  | single-leg | 7 | 05, 95 | 060 (network_specific) | EMV Financial Transaction Request | 203 | 0 |
| BR94_TS107 | BUYPASS ATL105 Voyager Fleet Merchandise Return – EMV Contactless Chip | valid |  | single-leg | 7 | 07, 86 | 060 (network_specific) | EMV Financial Transaction Request | 157 | 0 |
| BR94_TS108 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 060 (network_specific) | Financial Transaction Request | 96 | 0 |
| BR94_TS109 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 060 (network_specific) | Financial Transaction Request | 87 | 0 |
| BR94_TS110 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Manual / Keyed | unconfirmed | yes | single-leg | 7 | 01 | 060 (network_specific) | Financial Transaction Request | 89 | 0 |
| BR94_TS111 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Chip Fallback | unconfirmed | yes | single-leg | 7 | 79, 80 | 060 (network_specific) | Financial Transaction Request | 103 | 0 |
| BR94_TS112 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 060 (network_specific) | Financial Transaction Request | 87 | 0 |
| BR94_TS113 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contact Chip | valid |  | single-leg +pre-auth | 0, 4 | 05, 95 | 060 (network_specific) | EMV Financial Transaction Request | 205 | 0 |
| BR94_TS114 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contactless Chip | valid |  | single-leg +pre-auth | 0, 4 | 07, 86 | 060 (network_specific) | EMV Financial Transaction Request | 156 | 0 |
| BR94_TS115 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 060 (network_specific) | Financial Transaction Request | 97 | 0 |
| BR94_TS116 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 060 (network_specific) | Financial Transaction Request | 88 | 0 |
| BR94_TS117 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 060 (network_specific) | Financial Transaction Request | 90 | 0 |
| BR94_TS118 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Chip Fallback | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 79, 80 | 060 (network_specific) | Financial Transaction Request | 104 | 0 |
| BR94_TS119 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 060 (network_specific) | Financial Transaction Request | 88 | 0 |
| BR94_TS120 | BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contact Chip | valid |  | single-leg | 3, 5 | 05, 95 | 060 (network_specific) | EMV Financial Transaction Request | 211 | 0 |
| BR94_TS121 | BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contactless Chip | valid |  | single-leg | 3, 5 | 07, 86 | 060 (network_specific) | EMV Financial Transaction Request | 164 | 0 |
| BR94_TS122 | BUYPASS ATL105 Voyager Fleet Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 060 (network_specific) | Financial Transaction Request | 104 | 0 |
| BR94_TS123 | BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 060 (network_specific) | Financial Transaction Request | 95 | 0 |
| BR94_TS124 | BUYPASS ATL105 Voyager Fleet Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 | 060 (network_specific) | Financial Transaction Request | 98 | 0 |
| BR94_TS125 | BUYPASS ATL105 Voyager Fleet Authorization Only – Chip Fallback | unconfirmed | yes | single-leg | 3, 5 | 79, 80 | 060 (network_specific) | Financial Transaction Request | 111 | 0 |
| BR94_TS126 | BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 060 (network_specific) | Financial Transaction Request | 95 | 0 |
| BR94_TS127 | BUYPASS ATL105 Voyager Fleet Merchandise Return – EMV Contact Chip | valid |  | single-leg | 7 | 05, 95 | 060 (network_specific) | EMV Financial Transaction Request | 203 | 0 |
| BR94_TS128 | BUYPASS ATL105 Voyager Fleet Merchandise Return – EMV Contactless Chip | valid |  | single-leg | 7 | 07, 86 | 060 (network_specific) | EMV Financial Transaction Request | 157 | 0 |
| BR94_TS129 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 060 (network_specific) | Financial Transaction Request | 96 | 0 |
| BR94_TS130 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 060 (network_specific) | Financial Transaction Request | 87 | 0 |
| BR94_TS131 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Manual / Keyed | unconfirmed | yes | single-leg | 7 | 01 | 060 (network_specific) | Financial Transaction Request | 89 | 0 |
| BR94_TS132 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Chip Fallback | unconfirmed | yes | single-leg | 7 | 79, 80 | 060 (network_specific) | Financial Transaction Request | 103 | 0 |
| BR94_TS133 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 060 (network_specific) | Financial Transaction Request | 87 | 0 |
| BR94_TS134 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contact Chip | valid |  | single-leg +pre-auth | 0, 4 | 05, 95 | 060 (network_specific) | EMV Financial Transaction Request | 205 | 0 |
| BR94_TS135 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contactless Chip | valid |  | single-leg +pre-auth | 0, 4 | 07, 86 | 060 (network_specific) | EMV Financial Transaction Request | 156 | 0 |
| BR94_TS136 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 060 (network_specific) | Financial Transaction Request | 97 | 0 |
| BR94_TS137 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 060 (network_specific) | Financial Transaction Request | 88 | 0 |
| BR94_TS138 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 060 (network_specific) | Financial Transaction Request | 90 | 0 |
| BR94_TS139 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Chip Fallback | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 79, 80 | 060 (network_specific) | Financial Transaction Request | 104 | 0 |
| BR94_TS140 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 060 (network_specific) | Financial Transaction Request | 88 | 0 |
| BR94_TS141 | BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contact Chip | valid |  | single-leg | 3, 5 | 05, 95 | 060 (network_specific) | EMV Financial Transaction Request | 211 | 0 |
| BR94_TS142 | BUYPASS ATL105 Voyager Fleet Authorization Only – EMV Contactless Chip | valid |  | single-leg | 3, 5 | 07, 86 | 060 (network_specific) | EMV Financial Transaction Request | 164 | 0 |
| BR94_TS143 | BUYPASS ATL105 Voyager Fleet Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 060 (network_specific) | Financial Transaction Request | 104 | 0 |
| BR94_TS144 | BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 060 (network_specific) | Financial Transaction Request | 95 | 0 |
| BR94_TS145 | BUYPASS ATL105 Voyager Fleet Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 | 060 (network_specific) | Financial Transaction Request | 98 | 0 |
| BR94_TS146 | BUYPASS ATL105 Voyager Fleet Authorization Only – Chip Fallback | unconfirmed | yes | single-leg | 3, 5 | 79, 80 | 060 (network_specific) | Financial Transaction Request | 111 | 0 |
| BR94_TS147 | BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 060 (network_specific) | Financial Transaction Request | 95 | 0 |
| BR94_TS148 | BUYPASS ATL105 Voyager Fleet Merchandise Return – EMV Contact Chip | valid |  | single-leg | 7 | 05, 95 | 060 (network_specific) | EMV Financial Transaction Request | 203 | 0 |
| BR94_TS149 | BUYPASS ATL105 Voyager Fleet Merchandise Return – EMV Contactless Chip | valid |  | single-leg | 7 | 07, 86 | 060 (network_specific) | EMV Financial Transaction Request | 157 | 0 |
| BR94_TS150 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 060 (network_specific) | Financial Transaction Request | 96 | 0 |
| BR94_TS151 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 060 (network_specific) | Financial Transaction Request | 87 | 0 |
| BR94_TS152 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Manual / Keyed | unconfirmed | yes | single-leg | 7 | 01 | 060 (network_specific) | Financial Transaction Request | 89 | 0 |
| BR94_TS153 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Chip Fallback | unconfirmed | yes | single-leg | 7 | 79, 80 | 060 (network_specific) | Financial Transaction Request | 103 | 0 |
| BR94_TS154 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 060 (network_specific) | Financial Transaction Request | 87 | 0 |

### Multi-leg flows (follow-on scenarios and pre-authorized variants)

Each leg sends its own category's Transaction Type code for the merchant's terminal (attended POS / customer-activated). Flows the spec does not back are listed separately as BLOCKED.

**BR94_TS1 BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contact Chip** (valid)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 05/95, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 05/95, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR94_TS2 BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contactless Chip** (valid)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 07/86, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 07/86, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR94_TS3 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR94_TS4 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR94_TS5 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR94_TS6 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Chip Fallback** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 79/80, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 79/80, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR94_TS7 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR94_TS22 BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contact Chip** (valid)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 05/95, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 05/95, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR94_TS23 BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contactless Chip** (valid)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 07/86, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 07/86, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR94_TS24 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR94_TS25 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR94_TS26 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR94_TS27 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Chip Fallback** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 79/80, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 79/80, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR94_TS28 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR94_TS36 BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contact Chip** (valid)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 05/95, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 05/95, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR94_TS37 BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contactless Chip** (valid)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 07/86, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 07/86, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR94_TS38 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR94_TS39 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR94_TS40 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR94_TS41 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Chip Fallback** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 79/80, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 79/80, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR94_TS42 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR94_TS50 BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contact Chip** (valid)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 05/95, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 05/95, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR94_TS51 BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contactless Chip** (valid)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 07/86, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 07/86, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR94_TS52 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR94_TS53 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR94_TS54 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR94_TS55 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Chip Fallback** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 79/80, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 79/80, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR94_TS56 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR94_TS71 BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contact Chip** (valid)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 05/95, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 05/95, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR94_TS72 BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contactless Chip** (valid)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 07/86, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 07/86, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR94_TS73 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR94_TS74 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR94_TS75 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR94_TS76 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Chip Fallback** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 79/80, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 79/80, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR94_TS77 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR94_TS92 BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contact Chip** (valid)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 05/95, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 05/95, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR94_TS93 BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contactless Chip** (valid)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 07/86, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 07/86, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR94_TS94 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR94_TS95 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR94_TS96 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR94_TS97 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Chip Fallback** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 79/80, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 79/80, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR94_TS98 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR94_TS113 BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contact Chip** (valid)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 05/95, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 05/95, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR94_TS114 BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contactless Chip** (valid)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 07/86, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 07/86, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR94_TS115 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR94_TS116 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR94_TS117 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR94_TS118 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Chip Fallback** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 79/80, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 79/80, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR94_TS119 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR94_TS134 BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contact Chip** (valid)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 05/95, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 05/95, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR94_TS135 BUYPASS ATL105 Voyager Fleet Purchase/Capture – EMV Contactless Chip** (valid)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status valid
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 07/86, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 07/86, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR94_TS136 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR94_TS137 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR94_TS138 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR94_TS139 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Chip Fallback** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 79/80, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 79/80, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR94_TS140 BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

### Follow-on combinations (flow legs, not scenarios)

Reversal, time-out reversal, cancellation, void of a return and mail/phone reversal are steps of the original transaction's flow test cases (follow_on_leg_combinations.csv).

| Leg | Combination | Status | Usable flows | Blocked |
|---|---|---|---|---|
| BR94_LEG1 | Purchase Reversal – EMV Contact Chip | valid | 1 | 0 |
| BR94_LEG2 | Purchase Reversal – EMV Contactless Chip | valid | 1 | 0 |
| BR94_LEG3 | Purchase Reversal – Magnetic Stripe | unconfirmed | 1 | 0 |
| BR94_LEG4 | Purchase Reversal – Contactless Magnetic Stripe | unconfirmed | 1 | 0 |
| BR94_LEG5 | Purchase Reversal – Manual / Keyed | unconfirmed | 1 | 0 |
| BR94_LEG6 | Purchase Reversal – Chip Fallback | unconfirmed | 1 | 0 |
| BR94_LEG7 | Purchase Reversal – Contactless Mobile Commerce Device | unconfirmed | 1 | 0 |
| BR94_LEG8 | Time-out Reversal – EMV Contact Chip | unconfirmed | 1 | 0 |
| BR94_LEG9 | Time-out Reversal – EMV Contactless Chip | unconfirmed | 1 | 0 |
| BR94_LEG10 | Time-out Reversal – Magnetic Stripe | unconfirmed | 1 | 0 |
| BR94_LEG11 | Time-out Reversal – Contactless Magnetic Stripe | unconfirmed | 1 | 0 |
| BR94_LEG12 | Time-out Reversal – Manual / Keyed | unconfirmed | 1 | 0 |
| BR94_LEG13 | Time-out Reversal – Chip Fallback | unconfirmed | 1 | 0 |
| BR94_LEG14 | Time-out Reversal – Contactless Mobile Commerce Device | unconfirmed | 1 | 0 |

### Scenarios requiring SME confirmation

The spec neither states nor rules out these pairs; the scenario is kept and flagged.

| ID | Scenario | Open pair(s) |
|---|---|---|
| BR94_TS3 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR94_TS4 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS5 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS6 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Chip Fallback | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS7 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS10 | BUYPASS ATL105 Voyager Fleet Authorization Only – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR94_TS11 | BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS12 | BUYPASS ATL105 Voyager Fleet Authorization Only – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS13 | BUYPASS ATL105 Voyager Fleet Authorization Only – Chip Fallback | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS14 | BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS17 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS18 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS19 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS20 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Chip Fallback | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS21 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS24 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR94_TS25 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS26 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS27 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Chip Fallback | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS28 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS31 | BUYPASS ATL105 Voyager Fleet Authorization Only – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR94_TS32 | BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS33 | BUYPASS ATL105 Voyager Fleet Authorization Only – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS34 | BUYPASS ATL105 Voyager Fleet Authorization Only – Chip Fallback | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS35 | BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS38 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR94_TS39 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS40 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS41 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Chip Fallback | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS42 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS45 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS46 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS47 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS48 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Chip Fallback | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS49 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS52 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR94_TS53 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS54 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS55 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Chip Fallback | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS56 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS59 | BUYPASS ATL105 Voyager Fleet Authorization Only – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR94_TS60 | BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS61 | BUYPASS ATL105 Voyager Fleet Authorization Only – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS62 | BUYPASS ATL105 Voyager Fleet Authorization Only – Chip Fallback | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS63 | BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS66 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS67 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS68 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS69 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Chip Fallback | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS70 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS73 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR94_TS74 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS75 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS76 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Chip Fallback | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS77 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS80 | BUYPASS ATL105 Voyager Fleet Authorization Only – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR94_TS81 | BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS82 | BUYPASS ATL105 Voyager Fleet Authorization Only – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS83 | BUYPASS ATL105 Voyager Fleet Authorization Only – Chip Fallback | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS84 | BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS87 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS88 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS89 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS90 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Chip Fallback | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS91 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS94 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR94_TS95 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS96 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS97 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Chip Fallback | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS98 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS101 | BUYPASS ATL105 Voyager Fleet Authorization Only – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR94_TS102 | BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS103 | BUYPASS ATL105 Voyager Fleet Authorization Only – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS104 | BUYPASS ATL105 Voyager Fleet Authorization Only – Chip Fallback | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS105 | BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS108 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS109 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS110 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS111 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Chip Fallback | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS112 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS115 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR94_TS116 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS117 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS118 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Chip Fallback | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS119 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS122 | BUYPASS ATL105 Voyager Fleet Authorization Only – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR94_TS123 | BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS124 | BUYPASS ATL105 Voyager Fleet Authorization Only – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS125 | BUYPASS ATL105 Voyager Fleet Authorization Only – Chip Fallback | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS126 | BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS129 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS130 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS131 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS132 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Chip Fallback | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS133 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS136 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR94_TS137 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS138 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS139 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Chip Fallback | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS140 | BUYPASS ATL105 Voyager Fleet Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS143 | BUYPASS ATL105 Voyager Fleet Authorization Only – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR94_TS144 | BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS145 | BUYPASS ATL105 Voyager Fleet Authorization Only – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS146 | BUYPASS ATL105 Voyager Fleet Authorization Only – Chip Fallback | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS147 | BUYPASS ATL105 Voyager Fleet Authorization Only – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS150 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS151 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS152 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS153 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Chip Fallback | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR94_TS154 | BUYPASS ATL105 Voyager Fleet Merchandise Return – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |

### Excluded combinations (not scenarios)

| Combination | Blocking pair | Evidence |
|---|---|---|
| ATL105 Voyager Fleet Credential on File Purchase/Capture | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 Voyager Fleet EMV Contact Chip Mail/Phone Purchase | Voyager (Fleet) x Mail/Phone Purchase; Mail/Phone Purchase x EMV Contact Chip | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Voyager Fleet EMV Contactless Chip Mail/Phone Purchase | Voyager (Fleet) x Mail/Phone Purchase; Mail/Phone Purchase x EMV Contactless Chip | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Voyager Fleet Magnetic Stripe Mail/Phone Purchase | Voyager (Fleet) x Mail/Phone Purchase; Mail/Phone Purchase x Magnetic Stripe | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Voyager Fleet Contactless Magnetic Stripe Mail/Phone Purchase | Voyager (Fleet) x Mail/Phone Purchase; Mail/Phone Purchase x Contactless Magnetic Stripe | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Voyager Fleet Manual / Keyed Mail/Phone Purchase | Voyager (Fleet) x Mail/Phone Purchase | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Chip Fallback Mail/Phone Purchase | Voyager (Fleet) x Mail/Phone Purchase; Mail/Phone Purchase x Chip Fallback | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Voyager Fleet Credential on File Mail/Phone Purchase | Voyager (Fleet) x Mail/Phone Purchase | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Contactless Mobile Commerce Device Mail/Phone Purchase | Voyager (Fleet) x Mail/Phone Purchase; Mail/Phone Purchase x Contactless Mobile Commerce Device | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Voyager Fleet Credential on File Authorization Only | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 Voyager Fleet EMV Contact Chip Mail/Phone Authorization Only | Voyager (Fleet) x Mail/Phone Authorization Only; Mail/Phone Authorization Only x EMV Contact Chip | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Voyager Fleet EMV Contactless Chip Mail/Phone Authorization Only | Voyager (Fleet) x Mail/Phone Authorization Only; Mail/Phone Authorization Only x EMV Contactless Chip | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Voyager Fleet Magnetic Stripe Mail/Phone Authorization Only | Voyager (Fleet) x Mail/Phone Authorization Only; Mail/Phone Authorization Only x Magnetic Stripe | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Voyager Fleet Contactless Magnetic Stripe Mail/Phone Authorization Only | Voyager (Fleet) x Mail/Phone Authorization Only; Mail/Phone Authorization Only x Contactless Magnetic Stripe | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Voyager Fleet Manual / Keyed Mail/Phone Authorization Only | Voyager (Fleet) x Mail/Phone Authorization Only | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Chip Fallback Mail/Phone Authorization Only | Voyager (Fleet) x Mail/Phone Authorization Only; Mail/Phone Authorization Only x Chip Fallback | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Voyager Fleet Credential on File Mail/Phone Authorization Only | Voyager (Fleet) x Mail/Phone Authorization Only | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Contactless Mobile Commerce Device Mail/Phone Authorization Only | Voyager (Fleet) x Mail/Phone Authorization Only; Mail/Phone Authorization Only x Contactless Mobile Commerce Device | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Voyager Fleet Credential on File Merchandise Return | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 Voyager Fleet EMV Contact Chip Void of a Merchandise Return | Voyager (Fleet) x Void of a Merchandise Return | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet EMV Contactless Chip Void of a Merchandise Return | Voyager (Fleet) x Void of a Merchandise Return | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Magnetic Stripe Void of a Merchandise Return | Voyager (Fleet) x Void of a Merchandise Return | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Contactless Magnetic Stripe Void of a Merchandise Return | Voyager (Fleet) x Void of a Merchandise Return | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Manual / Keyed Void of a Merchandise Return | Voyager (Fleet) x Void of a Merchandise Return | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Chip Fallback Void of a Merchandise Return | Voyager (Fleet) x Void of a Merchandise Return | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Credential on File Void of a Merchandise Return | Voyager (Fleet) x Void of a Merchandise Return | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Contactless Mobile Commerce Device Void of a Merchandise Return | Voyager (Fleet) x Void of a Merchandise Return | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Credential on File Purchase Reversal | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 Voyager Fleet EMV Contact Chip Mail/Phone Reversal | Voyager (Fleet) x Mail/Phone Reversal; Mail/Phone Reversal x EMV Contact Chip | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Voyager Fleet EMV Contactless Chip Mail/Phone Reversal | Voyager (Fleet) x Mail/Phone Reversal; Mail/Phone Reversal x EMV Contactless Chip | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Voyager Fleet Magnetic Stripe Mail/Phone Reversal | Voyager (Fleet) x Mail/Phone Reversal; Mail/Phone Reversal x Magnetic Stripe | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Voyager Fleet Contactless Magnetic Stripe Mail/Phone Reversal | Voyager (Fleet) x Mail/Phone Reversal; Mail/Phone Reversal x Contactless Magnetic Stripe | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Voyager Fleet Manual / Keyed Mail/Phone Reversal | Voyager (Fleet) x Mail/Phone Reversal | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Chip Fallback Mail/Phone Reversal | Voyager (Fleet) x Mail/Phone Reversal; Mail/Phone Reversal x Chip Fallback | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Voyager Fleet Credential on File Mail/Phone Reversal | Voyager (Fleet) x Mail/Phone Reversal | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Contactless Mobile Commerce Device Mail/Phone Reversal | Voyager (Fleet) x Mail/Phone Reversal; Mail/Phone Reversal x Contactless Mobile Commerce Device | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Voyager Fleet Credential on File Time-out Reversal | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 Voyager Fleet EMV Contact Chip Cancellation | Voyager (Fleet) x Cancellation | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet EMV Contactless Chip Cancellation | Voyager (Fleet) x Cancellation | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Magnetic Stripe Cancellation | Voyager (Fleet) x Cancellation | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Contactless Magnetic Stripe Cancellation | Voyager (Fleet) x Cancellation | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Manual / Keyed Cancellation | Voyager (Fleet) x Cancellation | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Chip Fallback Cancellation | Voyager (Fleet) x Cancellation | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Credential on File Cancellation | Voyager (Fleet) x Cancellation | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Contactless Mobile Commerce Device Cancellation | Voyager (Fleet) x Cancellation | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet EMV Contact Chip Balance Inquiry | Voyager (Fleet) x Balance Inquiry | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet EMV Contactless Chip Balance Inquiry | Voyager (Fleet) x Balance Inquiry | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Magnetic Stripe Balance Inquiry | Voyager (Fleet) x Balance Inquiry | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Contactless Magnetic Stripe Balance Inquiry | Voyager (Fleet) x Balance Inquiry | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Manual / Keyed Balance Inquiry | Voyager (Fleet) x Balance Inquiry | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Chip Fallback Balance Inquiry | Voyager (Fleet) x Balance Inquiry | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Credential on File Balance Inquiry | Voyager (Fleet) x Balance Inquiry | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Contactless Mobile Commerce Device Balance Inquiry | Voyager (Fleet) x Balance Inquiry | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet EMV Contact Chip Account Verification | Voyager (Fleet) x Account Verification; Account Verification x EMV Contact Chip | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Voyager Fleet EMV Contactless Chip Account Verification | Voyager (Fleet) x Account Verification; Account Verification x EMV Contactless Chip | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Voyager Fleet Magnetic Stripe Account Verification | Voyager (Fleet) x Account Verification | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Contactless Magnetic Stripe Account Verification | Voyager (Fleet) x Account Verification | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Manual / Keyed Account Verification | Voyager (Fleet) x Account Verification | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Chip Fallback Account Verification | Voyager (Fleet) x Account Verification | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Credential on File Account Verification | Voyager (Fleet) x Account Verification | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Contactless Mobile Commerce Device Account Verification | Voyager (Fleet) x Account Verification | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet EMV Contact Chip Token Registration | Voyager (Fleet) x Token Registration; Token Registration x EMV Contact Chip | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Voyager Fleet EMV Contactless Chip Token Registration | Voyager (Fleet) x Token Registration; Token Registration x EMV Contactless Chip | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Voyager Fleet Magnetic Stripe Token Registration | Voyager (Fleet) x Token Registration | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Contactless Magnetic Stripe Token Registration | Voyager (Fleet) x Token Registration | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Manual / Keyed Token Registration | Voyager (Fleet) x Token Registration | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Chip Fallback Token Registration | Voyager (Fleet) x Token Registration | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Credential on File Token Registration | Voyager (Fleet) x Token Registration | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Contactless Mobile Commerce Device Token Registration | Voyager (Fleet) x Token Registration | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet EMV Contact Chip Activate | Voyager (Fleet) x Activate; Activate x EMV Contact Chip | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Voyager Fleet EMV Contactless Chip Activate | Voyager (Fleet) x Activate; Activate x EMV Contactless Chip | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Voyager Fleet Magnetic Stripe Activate | Voyager (Fleet) x Activate | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Contactless Magnetic Stripe Activate | Voyager (Fleet) x Activate | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Manual / Keyed Activate | Voyager (Fleet) x Activate | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Chip Fallback Activate | Voyager (Fleet) x Activate | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Credential on File Activate | Voyager (Fleet) x Activate | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Contactless Mobile Commerce Device Activate | Voyager (Fleet) x Activate | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet EMV Contact Chip Deactivate | Voyager (Fleet) x Deactivate; Deactivate x EMV Contact Chip | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Voyager Fleet EMV Contactless Chip Deactivate | Voyager (Fleet) x Deactivate; Deactivate x EMV Contactless Chip | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Voyager Fleet Magnetic Stripe Deactivate | Voyager (Fleet) x Deactivate | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Contactless Magnetic Stripe Deactivate | Voyager (Fleet) x Deactivate | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Manual / Keyed Deactivate | Voyager (Fleet) x Deactivate | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Chip Fallback Deactivate | Voyager (Fleet) x Deactivate | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Credential on File Deactivate | Voyager (Fleet) x Deactivate | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Contactless Mobile Commerce Device Deactivate | Voyager (Fleet) x Deactivate | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet EMV Contact Chip Balance Merge | Voyager (Fleet) x Balance Merge; Balance Merge x EMV Contact Chip | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Voyager Fleet EMV Contactless Chip Balance Merge | Voyager (Fleet) x Balance Merge; Balance Merge x EMV Contactless Chip | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Voyager Fleet Magnetic Stripe Balance Merge | Voyager (Fleet) x Balance Merge | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Contactless Magnetic Stripe Balance Merge | Voyager (Fleet) x Balance Merge | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Manual / Keyed Balance Merge | Voyager (Fleet) x Balance Merge | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Chip Fallback Balance Merge | Voyager (Fleet) x Balance Merge | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Credential on File Balance Merge | Voyager (Fleet) x Balance Merge | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Contactless Mobile Commerce Device Balance Merge | Voyager (Fleet) x Balance Merge | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet EMV Contact Chip Replace Card | Voyager (Fleet) x Replace Card; Replace Card x EMV Contact Chip | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Voyager Fleet EMV Contactless Chip Replace Card | Voyager (Fleet) x Replace Card; Replace Card x EMV Contactless Chip | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Voyager Fleet Magnetic Stripe Replace Card | Voyager (Fleet) x Replace Card | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Contactless Magnetic Stripe Replace Card | Voyager (Fleet) x Replace Card | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Manual / Keyed Replace Card | Voyager (Fleet) x Replace Card | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Chip Fallback Replace Card | Voyager (Fleet) x Replace Card | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Credential on File Replace Card | Voyager (Fleet) x Replace Card | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Contactless Mobile Commerce Device Replace Card | Voyager (Fleet) x Replace Card | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet EMV Contact Chip Recharge Card | Voyager (Fleet) x Recharge Card; Recharge Card x EMV Contact Chip | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Voyager Fleet EMV Contactless Chip Recharge Card | Voyager (Fleet) x Recharge Card; Recharge Card x EMV Contactless Chip | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Voyager Fleet Magnetic Stripe Recharge Card | Voyager (Fleet) x Recharge Card | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Contactless Magnetic Stripe Recharge Card | Voyager (Fleet) x Recharge Card | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Manual / Keyed Recharge Card | Voyager (Fleet) x Recharge Card | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Chip Fallback Recharge Card | Voyager (Fleet) x Recharge Card | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Credential on File Recharge Card | Voyager (Fleet) x Recharge Card | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Contactless Mobile Commerce Device Recharge Card | Voyager (Fleet) x Recharge Card | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet EMV Contact Chip RBC Loyalty Lookup | Voyager (Fleet) x RBC Loyalty Lookup; RBC Loyalty Lookup x EMV Contact Chip | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Voyager Fleet EMV Contactless Chip RBC Loyalty Lookup | Voyager (Fleet) x RBC Loyalty Lookup; RBC Loyalty Lookup x EMV Contactless Chip | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Voyager Fleet Magnetic Stripe RBC Loyalty Lookup | Voyager (Fleet) x RBC Loyalty Lookup | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Contactless Magnetic Stripe RBC Loyalty Lookup | Voyager (Fleet) x RBC Loyalty Lookup | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Manual / Keyed RBC Loyalty Lookup | Voyager (Fleet) x RBC Loyalty Lookup | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Chip Fallback RBC Loyalty Lookup | Voyager (Fleet) x RBC Loyalty Lookup | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Credential on File RBC Loyalty Lookup | Voyager (Fleet) x RBC Loyalty Lookup | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Contactless Mobile Commerce Device RBC Loyalty Lookup | Voyager (Fleet) x RBC Loyalty Lookup | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet EMV Contact Chip Loyalty Advice Function | Voyager (Fleet) x Loyalty Advice Function; Loyalty Advice Function x EMV Contact Chip | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Voyager Fleet EMV Contactless Chip Loyalty Advice Function | Voyager (Fleet) x Loyalty Advice Function; Loyalty Advice Function x EMV Contactless Chip | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Voyager Fleet Magnetic Stripe Loyalty Advice Function | Voyager (Fleet) x Loyalty Advice Function | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Contactless Magnetic Stripe Loyalty Advice Function | Voyager (Fleet) x Loyalty Advice Function | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Manual / Keyed Loyalty Advice Function | Voyager (Fleet) x Loyalty Advice Function | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Chip Fallback Loyalty Advice Function | Voyager (Fleet) x Loyalty Advice Function | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Credential on File Loyalty Advice Function | Voyager (Fleet) x Loyalty Advice Function | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |
| ATL105 Voyager Fleet Contactless Mobile Commerce Device Loyalty Advice Function | Voyager (Fleet) x Loyalty Advice Function | p.72 "Not in the list: The following transactions are supported for the Voyager fleet card:" |

### Spec citations behind these scenarios

-  p.513 (Appendix C): "94 Voyager Fleet"
- SRC-ATL105-PDF-001 p.81 (anchored:A-SALE-PREAUTH-TRACK): "If a Pre-Auth transaction is approved offline, the full track data must be sent. Also if a Sale transaction is approved offline, the full track data must be sent"
- SRC-ATL105-PDF-001 p.161 (10.14.2.4 Supported Transaction Types): "The following point-of-sale transactions are supported for EMV card processing: ... Authorization Only"
- SRC-ATL105-PDF-001 p.161 (10.14.2.4 Supported Transaction Types): "The following point-of-sale transactions are supported for EMV card processing: ... Merchandise Return"
- SRC-ATL105-PDF-001 p.161 (10.14.2.4 Supported Transaction Types): "The following point-of-sale transactions are supported for EMV card processing: ... Purchase"
- SRC-ATL105-PDF-001 p.161 (10.14.2.3 Supported Cards): "The following proprietary and fleet cards are supported for EMV processing: ... Voyager"
- SRC-BUYPASS-PIPS-PDF-001 p.72 (9.1.1. Supported Transactions): "The following transactions are supported for the Voyager fleet card: ... POS Authorization Only Transaction"
- SRC-BUYPASS-PIPS-PDF-001 p.72 (9.1.1. Supported Transactions): "The following transactions are supported for the Voyager fleet card: ... POS Purchase/Capture Transaction"
- SRC-BUYPASS-PIPS-PDF-001 p.72 (9.1.1. Supported Transactions): "The following transactions are supported for the Voyager fleet card: ... POS Return/Refund Transaction"

