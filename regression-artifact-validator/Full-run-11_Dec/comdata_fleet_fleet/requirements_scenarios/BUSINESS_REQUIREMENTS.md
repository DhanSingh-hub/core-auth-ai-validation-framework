# Business Requirements - full-atl105

Selection: **platform=BUYPASS, spec=ATL105**. A Business Requirement (BR) is one Platform x Spec x Network x Card Program inside the selection; every spec-evaluated original transaction category x entry mode under it is a Scenario. Follow-on categories are flow legs.

- Dimension mapping status: **candidate** (not SME-approved; built with --allow-unapproved)
- Mapping built from the current knowledge base: **True**
- Validation: **passed**
- Built: 2026-12-10T12:56:01.814377+00:00

| BR | Name | Spec | Scenarios | valid | valid (conditional) | requires SME | multi-leg | with gaps | excluded | supporting rules |
|---|---|---|---|---|---|---|---|---|---|---|
| BR31 | BUYPASS ATL105 COMDATA Fleet Fleet | ATL105 2026-5 | 16 | 0 | 0 | 16 | 0 | 0 | 132 | 94 |

## BR31. BUYPASS ATL105 COMDATA Fleet Fleet

`BR-232A8274` - status **built**

Programs: Fleet 16. Transaction categories: 4. Entry modes: 4. Scenarios with a pre-authorized variant: 4.

### Scenarios

| ID | Scenario | Status | SME | Kind | Txn type | Entry mode | Card type | Message | Rules | Gaps |
|---|---|---|---|---|---|---|---|---|---|---|
| BR31_TS1 | BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 053, 083 (own_code_variants) | Financial Transaction Request | 77 | 0 |
| BR31_TS2 | BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 053, 083 (own_code_variants) | Financial Transaction Request | 68 | 0 |
| BR31_TS3 | BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 053, 083 (own_code_variants) | Financial Transaction Request | 70 | 0 |
| BR31_TS4 | BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 053, 083 (own_code_variants) | Financial Transaction Request | 68 | 0 |
| BR31_TS5 | BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 053, 083 (own_code_variants) | Financial Transaction Request | 83 | 0 |
| BR31_TS6 | BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 053, 083 (own_code_variants) | Financial Transaction Request | 74 | 0 |
| BR31_TS7 | BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 | 053, 083 (own_code_variants) | Financial Transaction Request | 77 | 0 |
| BR31_TS8 | BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 053, 083 (own_code_variants) | Financial Transaction Request | 74 | 0 |
| BR31_TS9 | BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 053, 083 (own_code_variants) | Financial Transaction Request | 76 | 0 |
| BR31_TS10 | BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 053, 083 (own_code_variants) | Financial Transaction Request | 67 | 0 |
| BR31_TS11 | BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Manual / Keyed | unconfirmed | yes | single-leg | 7 | 01 | 053, 083 (own_code_variants) | Financial Transaction Request | 69 | 0 |
| BR31_TS12 | BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 053, 083 (own_code_variants) | Financial Transaction Request | 67 | 0 |
| BR31_TS13 | BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Magnetic Stripe | unconfirmed | yes | single-leg | A | 02, 90 | 053, 083 (own_code_variants) | Financial Transaction Request | 75 | 0 |
| BR31_TS14 | BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | A | 91 | 053, 083 (own_code_variants) | Financial Transaction Request | 66 | 0 |
| BR31_TS15 | BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Manual / Keyed | unconfirmed | yes | single-leg | A | 01 | 053, 083 (own_code_variants) | Financial Transaction Request | 68 | 0 |
| BR31_TS16 | BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | A | 82 | 053, 083 (own_code_variants) | Financial Transaction Request | 66 | 0 |
| BR31_TS17 | BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 053, 083 (own_code_variants) | Financial Transaction Request | 77 | 0 |
| BR31_TS18 | BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 053, 083 (own_code_variants) | Financial Transaction Request | 68 | 0 |
| BR31_TS19 | BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 053, 083 (own_code_variants) | Financial Transaction Request | 70 | 0 |
| BR31_TS20 | BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 053, 083 (own_code_variants) | Financial Transaction Request | 68 | 0 |
| BR31_TS21 | BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 053, 083 (own_code_variants) | Financial Transaction Request | 83 | 0 |
| BR31_TS22 | BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 053, 083 (own_code_variants) | Financial Transaction Request | 74 | 0 |
| BR31_TS23 | BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 | 053, 083 (own_code_variants) | Financial Transaction Request | 77 | 0 |
| BR31_TS24 | BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 053, 083 (own_code_variants) | Financial Transaction Request | 74 | 0 |
| BR31_TS25 | BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 053, 083 (own_code_variants) | Financial Transaction Request | 77 | 0 |
| BR31_TS26 | BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 053, 083 (own_code_variants) | Financial Transaction Request | 68 | 0 |
| BR31_TS27 | BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 053, 083 (own_code_variants) | Financial Transaction Request | 70 | 0 |
| BR31_TS28 | BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 053, 083 (own_code_variants) | Financial Transaction Request | 68 | 0 |
| BR31_TS29 | BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 053, 083 (own_code_variants) | Financial Transaction Request | 76 | 0 |
| BR31_TS30 | BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 053, 083 (own_code_variants) | Financial Transaction Request | 67 | 0 |
| BR31_TS31 | BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Manual / Keyed | unconfirmed | yes | single-leg | 7 | 01 | 053, 083 (own_code_variants) | Financial Transaction Request | 69 | 0 |
| BR31_TS32 | BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 053, 083 (own_code_variants) | Financial Transaction Request | 67 | 0 |
| BR31_TS33 | BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 053, 083 (own_code_variants) | Financial Transaction Request | 77 | 0 |
| BR31_TS34 | BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 053, 083 (own_code_variants) | Financial Transaction Request | 68 | 0 |
| BR31_TS35 | BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 053, 083 (own_code_variants) | Financial Transaction Request | 70 | 0 |
| BR31_TS36 | BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 053, 083 (own_code_variants) | Financial Transaction Request | 68 | 0 |
| BR31_TS37 | BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 053, 083 (own_code_variants) | Financial Transaction Request | 83 | 0 |
| BR31_TS38 | BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 053, 083 (own_code_variants) | Financial Transaction Request | 74 | 0 |
| BR31_TS39 | BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 | 053, 083 (own_code_variants) | Financial Transaction Request | 77 | 0 |
| BR31_TS40 | BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 053, 083 (own_code_variants) | Financial Transaction Request | 74 | 0 |
| BR31_TS41 | BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 053, 083 (own_code_variants) | Financial Transaction Request | 76 | 0 |
| BR31_TS42 | BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 053, 083 (own_code_variants) | Financial Transaction Request | 67 | 0 |
| BR31_TS43 | BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Manual / Keyed | unconfirmed | yes | single-leg | 7 | 01 | 053, 083 (own_code_variants) | Financial Transaction Request | 69 | 0 |
| BR31_TS44 | BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 053, 083 (own_code_variants) | Financial Transaction Request | 67 | 0 |
| BR31_TS45 | BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Magnetic Stripe | unconfirmed | yes | single-leg | A | 02, 90 | 053, 083 (own_code_variants) | Financial Transaction Request | 75 | 0 |
| BR31_TS46 | BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | A | 91 | 053, 083 (own_code_variants) | Financial Transaction Request | 66 | 0 |
| BR31_TS47 | BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Manual / Keyed | unconfirmed | yes | single-leg | A | 01 | 053, 083 (own_code_variants) | Financial Transaction Request | 68 | 0 |
| BR31_TS48 | BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | A | 82 | 053, 083 (own_code_variants) | Financial Transaction Request | 66 | 0 |
| BR31_TS49 | BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 053, 083 (own_code_variants) | Financial Transaction Request | 77 | 0 |
| BR31_TS50 | BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 053, 083 (own_code_variants) | Financial Transaction Request | 68 | 0 |
| BR31_TS51 | BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 053, 083 (own_code_variants) | Financial Transaction Request | 70 | 0 |
| BR31_TS52 | BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 053, 083 (own_code_variants) | Financial Transaction Request | 68 | 0 |
| BR31_TS53 | BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 053, 083 (own_code_variants) | Financial Transaction Request | 83 | 0 |
| BR31_TS54 | BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 053, 083 (own_code_variants) | Financial Transaction Request | 74 | 0 |
| BR31_TS55 | BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 | 053, 083 (own_code_variants) | Financial Transaction Request | 77 | 0 |
| BR31_TS56 | BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 053, 083 (own_code_variants) | Financial Transaction Request | 74 | 0 |
| BR31_TS57 | BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 053, 083 (own_code_variants) | Financial Transaction Request | 76 | 0 |
| BR31_TS58 | BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 053, 083 (own_code_variants) | Financial Transaction Request | 67 | 0 |
| BR31_TS59 | BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Manual / Keyed | unconfirmed | yes | single-leg | 7 | 01 | 053, 083 (own_code_variants) | Financial Transaction Request | 69 | 0 |
| BR31_TS60 | BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 053, 083 (own_code_variants) | Financial Transaction Request | 67 | 0 |
| BR31_TS61 | BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Magnetic Stripe | unconfirmed | yes | single-leg | A | 02, 90 | 053, 083 (own_code_variants) | Financial Transaction Request | 75 | 0 |
| BR31_TS62 | BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | A | 91 | 053, 083 (own_code_variants) | Financial Transaction Request | 66 | 0 |
| BR31_TS63 | BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Manual / Keyed | unconfirmed | yes | single-leg | A | 01 | 053, 083 (own_code_variants) | Financial Transaction Request | 68 | 0 |
| BR31_TS64 | BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | A | 82 | 053, 083 (own_code_variants) | Financial Transaction Request | 66 | 0 |
| BR31_TS65 | BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 053, 083 (own_code_variants) | Financial Transaction Request | 77 | 0 |
| BR31_TS66 | BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 053, 083 (own_code_variants) | Financial Transaction Request | 68 | 0 |
| BR31_TS67 | BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 053, 083 (own_code_variants) | Financial Transaction Request | 70 | 0 |
| BR31_TS68 | BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 053, 083 (own_code_variants) | Financial Transaction Request | 68 | 0 |
| BR31_TS69 | BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 053, 083 (own_code_variants) | Financial Transaction Request | 83 | 0 |
| BR31_TS70 | BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 053, 083 (own_code_variants) | Financial Transaction Request | 74 | 0 |
| BR31_TS71 | BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 | 053, 083 (own_code_variants) | Financial Transaction Request | 77 | 0 |
| BR31_TS72 | BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 053, 083 (own_code_variants) | Financial Transaction Request | 74 | 0 |
| BR31_TS73 | BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 053, 083 (own_code_variants) | Financial Transaction Request | 76 | 0 |
| BR31_TS74 | BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 053, 083 (own_code_variants) | Financial Transaction Request | 67 | 0 |
| BR31_TS75 | BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Manual / Keyed | unconfirmed | yes | single-leg | 7 | 01 | 053, 083 (own_code_variants) | Financial Transaction Request | 69 | 0 |
| BR31_TS76 | BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 053, 083 (own_code_variants) | Financial Transaction Request | 67 | 0 |
| BR31_TS77 | BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 053, 083 (own_code_variants) | Financial Transaction Request | 77 | 0 |
| BR31_TS78 | BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 053, 083 (own_code_variants) | Financial Transaction Request | 68 | 0 |
| BR31_TS79 | BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 053, 083 (own_code_variants) | Financial Transaction Request | 70 | 0 |
| BR31_TS80 | BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 053, 083 (own_code_variants) | Financial Transaction Request | 68 | 0 |
| BR31_TS81 | BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 053, 083 (own_code_variants) | Financial Transaction Request | 83 | 0 |
| BR31_TS82 | BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 053, 083 (own_code_variants) | Financial Transaction Request | 74 | 0 |
| BR31_TS83 | BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 | 053, 083 (own_code_variants) | Financial Transaction Request | 77 | 0 |
| BR31_TS84 | BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 053, 083 (own_code_variants) | Financial Transaction Request | 74 | 0 |
| BR31_TS85 | BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 053, 083 (own_code_variants) | Financial Transaction Request | 76 | 0 |
| BR31_TS86 | BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 053, 083 (own_code_variants) | Financial Transaction Request | 67 | 0 |
| BR31_TS87 | BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Manual / Keyed | unconfirmed | yes | single-leg | 7 | 01 | 053, 083 (own_code_variants) | Financial Transaction Request | 69 | 0 |
| BR31_TS88 | BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 053, 083 (own_code_variants) | Financial Transaction Request | 67 | 0 |
| BR31_TS89 | BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Magnetic Stripe | unconfirmed | yes | single-leg | A | 02, 90 | 053, 083 (own_code_variants) | Financial Transaction Request | 75 | 0 |
| BR31_TS90 | BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | A | 91 | 053, 083 (own_code_variants) | Financial Transaction Request | 66 | 0 |
| BR31_TS91 | BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Manual / Keyed | unconfirmed | yes | single-leg | A | 01 | 053, 083 (own_code_variants) | Financial Transaction Request | 68 | 0 |
| BR31_TS92 | BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | A | 82 | 053, 083 (own_code_variants) | Financial Transaction Request | 66 | 0 |
| BR31_TS93 | BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 053, 083 (own_code_variants) | Financial Transaction Request | 77 | 0 |
| BR31_TS94 | BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 053, 083 (own_code_variants) | Financial Transaction Request | 68 | 0 |
| BR31_TS95 | BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 053, 083 (own_code_variants) | Financial Transaction Request | 70 | 0 |
| BR31_TS96 | BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 053, 083 (own_code_variants) | Financial Transaction Request | 68 | 0 |
| BR31_TS97 | BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 053, 083 (own_code_variants) | Financial Transaction Request | 83 | 0 |
| BR31_TS98 | BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 053, 083 (own_code_variants) | Financial Transaction Request | 74 | 0 |
| BR31_TS99 | BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 | 053, 083 (own_code_variants) | Financial Transaction Request | 77 | 0 |
| BR31_TS100 | BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 053, 083 (own_code_variants) | Financial Transaction Request | 74 | 0 |
| BR31_TS101 | BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 053, 083 (own_code_variants) | Financial Transaction Request | 76 | 0 |
| BR31_TS102 | BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 053, 083 (own_code_variants) | Financial Transaction Request | 67 | 0 |
| BR31_TS103 | BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Manual / Keyed | unconfirmed | yes | single-leg | 7 | 01 | 053, 083 (own_code_variants) | Financial Transaction Request | 69 | 0 |
| BR31_TS104 | BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 053, 083 (own_code_variants) | Financial Transaction Request | 67 | 0 |
| BR31_TS105 | BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Magnetic Stripe | unconfirmed | yes | single-leg | A | 02, 90 | 053, 083 (own_code_variants) | Financial Transaction Request | 75 | 0 |
| BR31_TS106 | BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | A | 91 | 053, 083 (own_code_variants) | Financial Transaction Request | 66 | 0 |
| BR31_TS107 | BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Manual / Keyed | unconfirmed | yes | single-leg | A | 01 | 053, 083 (own_code_variants) | Financial Transaction Request | 68 | 0 |
| BR31_TS108 | BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | A | 82 | 053, 083 (own_code_variants) | Financial Transaction Request | 66 | 0 |

### Multi-leg flows (follow-on scenarios and pre-authorized variants)

Each leg sends its own category's Transaction Type code for the merchant's terminal (attended POS / customer-activated). Flows the spec does not back are listed separately as BLOCKED.

**BR31_TS1 BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR31_TS2 BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR31_TS3 BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR31_TS4 BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR31_TS17 BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR31_TS18 BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR31_TS19 BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR31_TS20 BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR31_TS25 BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR31_TS26 BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR31_TS27 BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR31_TS28 BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR31_TS33 BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR31_TS34 BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR31_TS35 BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR31_TS36 BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR31_TS49 BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR31_TS50 BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR31_TS51 BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR31_TS52 BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR31_TS65 BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR31_TS66 BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR31_TS67 BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR31_TS68 BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR31_TS77 BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR31_TS78 BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR31_TS79 BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR31_TS80 BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR31_TS93 BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR31_TS94 BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR31_TS95 BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR31_TS96 BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

### Follow-on combinations (flow legs, not scenarios)

Reversal, time-out reversal, cancellation, void of a return and mail/phone reversal are steps of the original transaction's flow test cases (follow_on_leg_combinations.csv).

| Leg | Combination | Status | Usable flows | Blocked |
|---|---|---|---|---|
| BR31_LEG1 | Purchase Reversal – Magnetic Stripe | unconfirmed | 1 | 0 |
| BR31_LEG2 | Purchase Reversal – Contactless Magnetic Stripe | unconfirmed | 1 | 0 |
| BR31_LEG3 | Purchase Reversal – Manual / Keyed | unconfirmed | 1 | 0 |
| BR31_LEG4 | Purchase Reversal – Contactless Mobile Commerce Device | unconfirmed | 1 | 0 |
| BR31_LEG5 | Time-out Reversal – Magnetic Stripe | unconfirmed | 1 | 0 |
| BR31_LEG6 | Time-out Reversal – Contactless Magnetic Stripe | unconfirmed | 1 | 0 |
| BR31_LEG7 | Time-out Reversal – Manual / Keyed | unconfirmed | 1 | 0 |
| BR31_LEG8 | Time-out Reversal – Contactless Mobile Commerce Device | unconfirmed | 1 | 0 |
| BR31_LEG9 | Cancellation – Magnetic Stripe | unconfirmed | 1 | 0 |
| BR31_LEG10 | Cancellation – Contactless Magnetic Stripe | unconfirmed | 1 | 0 |
| BR31_LEG11 | Cancellation – Manual / Keyed | unconfirmed | 1 | 0 |
| BR31_LEG12 | Cancellation – Contactless Mobile Commerce Device | unconfirmed | 1 | 0 |

### Scenarios requiring SME confirmation

The spec neither states nor rules out these pairs; the scenario is kept and flagged.

| ID | Scenario | Open pair(s) |
|---|---|---|
| BR31_TS1 | BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR31_TS2 | BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR31_TS3 | BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR31_TS4 | BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR31_TS5 | BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR31_TS6 | BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR31_TS7 | BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR31_TS8 | BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR31_TS9 | BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR31_TS10 | BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR31_TS11 | BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR31_TS12 | BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR31_TS13 | BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR31_TS14 | BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR31_TS15 | BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR31_TS16 | BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR31_TS17 | BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR31_TS18 | BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR31_TS19 | BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR31_TS20 | BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR31_TS21 | BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR31_TS22 | BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR31_TS23 | BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR31_TS24 | BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR31_TS25 | BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR31_TS26 | BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR31_TS27 | BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR31_TS28 | BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR31_TS29 | BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR31_TS30 | BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR31_TS31 | BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR31_TS32 | BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR31_TS33 | BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR31_TS34 | BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR31_TS35 | BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR31_TS36 | BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR31_TS37 | BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR31_TS38 | BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR31_TS39 | BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR31_TS40 | BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR31_TS41 | BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR31_TS42 | BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR31_TS43 | BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR31_TS44 | BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR31_TS45 | BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR31_TS46 | BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR31_TS47 | BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR31_TS48 | BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR31_TS49 | BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR31_TS50 | BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR31_TS51 | BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR31_TS52 | BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR31_TS53 | BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR31_TS54 | BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR31_TS55 | BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR31_TS56 | BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR31_TS57 | BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR31_TS58 | BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR31_TS59 | BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR31_TS60 | BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR31_TS61 | BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR31_TS62 | BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR31_TS63 | BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR31_TS64 | BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR31_TS65 | BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR31_TS66 | BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR31_TS67 | BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR31_TS68 | BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR31_TS69 | BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR31_TS70 | BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR31_TS71 | BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR31_TS72 | BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR31_TS73 | BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR31_TS74 | BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR31_TS75 | BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR31_TS76 | BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR31_TS77 | BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR31_TS78 | BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR31_TS79 | BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR31_TS80 | BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR31_TS81 | BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR31_TS82 | BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR31_TS83 | BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR31_TS84 | BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR31_TS85 | BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR31_TS86 | BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR31_TS87 | BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR31_TS88 | BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR31_TS89 | BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR31_TS90 | BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR31_TS91 | BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR31_TS92 | BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR31_TS93 | BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR31_TS94 | BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR31_TS95 | BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR31_TS96 | BUYPASS ATL105 COMDATA Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR31_TS97 | BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR31_TS98 | BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR31_TS99 | BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR31_TS100 | BUYPASS ATL105 COMDATA Fleet Fleet Authorization Only – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR31_TS101 | BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR31_TS102 | BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR31_TS103 | BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR31_TS104 | BUYPASS ATL105 COMDATA Fleet Fleet Merchandise Return – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR31_TS105 | BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR31_TS106 | BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR31_TS107 | BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR31_TS108 | BUYPASS ATL105 COMDATA Fleet Fleet Account Verification – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |

### Excluded combinations (not scenarios)

| Combination | Blocking pair | Evidence |
|---|---|---|
| ATL105 COMDATA Fleet Fleet EMV Contact Chip Purchase/Capture | entry_mode EMV_CONTACT (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 COMDATA Fleet Fleet EMV Contactless Chip Purchase/Capture | entry_mode EMV_CONTACTLESS (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 COMDATA Fleet Fleet Chip Fallback Purchase/Capture | entry_mode EMV_FALLBACK (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 COMDATA Fleet Fleet Credential on File Purchase/Capture | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 COMDATA Fleet Fleet EMV Contact Chip Mail/Phone Purchase | COMDATA Fleet (Fleet) x Mail/Phone Purchase; Mail/Phone Purchase x EMV Contact Chip | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 COMDATA Fleet Fleet EMV Contactless Chip Mail/Phone Purchase | COMDATA Fleet (Fleet) x Mail/Phone Purchase; Mail/Phone Purchase x EMV Contactless Chip | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 COMDATA Fleet Fleet Magnetic Stripe Mail/Phone Purchase | COMDATA Fleet (Fleet) x Mail/Phone Purchase; Mail/Phone Purchase x Magnetic Stripe | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 COMDATA Fleet Fleet Contactless Magnetic Stripe Mail/Phone Purchase | COMDATA Fleet (Fleet) x Mail/Phone Purchase; Mail/Phone Purchase x Contactless Magnetic Stripe | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 COMDATA Fleet Fleet Manual / Keyed Mail/Phone Purchase | COMDATA Fleet (Fleet) x Mail/Phone Purchase | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet Chip Fallback Mail/Phone Purchase | COMDATA Fleet (Fleet) x Mail/Phone Purchase; Mail/Phone Purchase x Chip Fallback | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 COMDATA Fleet Fleet Credential on File Mail/Phone Purchase | COMDATA Fleet (Fleet) x Mail/Phone Purchase | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet Contactless Mobile Commerce Device Mail/Phone Purchase | COMDATA Fleet (Fleet) x Mail/Phone Purchase; Mail/Phone Purchase x Contactless Mobile Commerce Device | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 COMDATA Fleet Fleet EMV Contact Chip Authorization Only | entry_mode EMV_CONTACT (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 COMDATA Fleet Fleet EMV Contactless Chip Authorization Only | entry_mode EMV_CONTACTLESS (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 COMDATA Fleet Fleet Chip Fallback Authorization Only | entry_mode EMV_FALLBACK (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 COMDATA Fleet Fleet Credential on File Authorization Only | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 COMDATA Fleet Fleet EMV Contact Chip Mail/Phone Authorization Only | COMDATA Fleet (Fleet) x Mail/Phone Authorization Only; Mail/Phone Authorization Only x EMV Contact Chip | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 COMDATA Fleet Fleet EMV Contactless Chip Mail/Phone Authorization Only | COMDATA Fleet (Fleet) x Mail/Phone Authorization Only; Mail/Phone Authorization Only x EMV Contactless Chip | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 COMDATA Fleet Fleet Magnetic Stripe Mail/Phone Authorization Only | COMDATA Fleet (Fleet) x Mail/Phone Authorization Only; Mail/Phone Authorization Only x Magnetic Stripe | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 COMDATA Fleet Fleet Contactless Magnetic Stripe Mail/Phone Authorization Only | COMDATA Fleet (Fleet) x Mail/Phone Authorization Only; Mail/Phone Authorization Only x Contactless Magnetic Stripe | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 COMDATA Fleet Fleet Manual / Keyed Mail/Phone Authorization Only | COMDATA Fleet (Fleet) x Mail/Phone Authorization Only | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet Chip Fallback Mail/Phone Authorization Only | COMDATA Fleet (Fleet) x Mail/Phone Authorization Only; Mail/Phone Authorization Only x Chip Fallback | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 COMDATA Fleet Fleet Credential on File Mail/Phone Authorization Only | COMDATA Fleet (Fleet) x Mail/Phone Authorization Only | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet Contactless Mobile Commerce Device Mail/Phone Authorization Only | COMDATA Fleet (Fleet) x Mail/Phone Authorization Only; Mail/Phone Authorization Only x Contactless Mobile Commerce Device | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 COMDATA Fleet Fleet EMV Contact Chip Merchandise Return | entry_mode EMV_CONTACT (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 COMDATA Fleet Fleet EMV Contactless Chip Merchandise Return | entry_mode EMV_CONTACTLESS (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 COMDATA Fleet Fleet Chip Fallback Merchandise Return | entry_mode EMV_FALLBACK (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 COMDATA Fleet Fleet Credential on File Merchandise Return | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 COMDATA Fleet Fleet EMV Contact Chip Void of a Merchandise Return | COMDATA Fleet (Fleet) x Void of a Merchandise Return | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet EMV Contactless Chip Void of a Merchandise Return | COMDATA Fleet (Fleet) x Void of a Merchandise Return | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet Magnetic Stripe Void of a Merchandise Return | COMDATA Fleet (Fleet) x Void of a Merchandise Return | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet Contactless Magnetic Stripe Void of a Merchandise Return | COMDATA Fleet (Fleet) x Void of a Merchandise Return | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet Manual / Keyed Void of a Merchandise Return | COMDATA Fleet (Fleet) x Void of a Merchandise Return | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet Chip Fallback Void of a Merchandise Return | COMDATA Fleet (Fleet) x Void of a Merchandise Return | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet Credential on File Void of a Merchandise Return | COMDATA Fleet (Fleet) x Void of a Merchandise Return | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet Contactless Mobile Commerce Device Void of a Merchandise Return | COMDATA Fleet (Fleet) x Void of a Merchandise Return | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet EMV Contact Chip Purchase Reversal | entry_mode EMV_CONTACT (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 COMDATA Fleet Fleet EMV Contactless Chip Purchase Reversal | entry_mode EMV_CONTACTLESS (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 COMDATA Fleet Fleet Chip Fallback Purchase Reversal | entry_mode EMV_FALLBACK (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 COMDATA Fleet Fleet Credential on File Purchase Reversal | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 COMDATA Fleet Fleet EMV Contact Chip Mail/Phone Reversal | COMDATA Fleet (Fleet) x Mail/Phone Reversal; Mail/Phone Reversal x EMV Contact Chip | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 COMDATA Fleet Fleet EMV Contactless Chip Mail/Phone Reversal | COMDATA Fleet (Fleet) x Mail/Phone Reversal; Mail/Phone Reversal x EMV Contactless Chip | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 COMDATA Fleet Fleet Magnetic Stripe Mail/Phone Reversal | COMDATA Fleet (Fleet) x Mail/Phone Reversal; Mail/Phone Reversal x Magnetic Stripe | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 COMDATA Fleet Fleet Contactless Magnetic Stripe Mail/Phone Reversal | COMDATA Fleet (Fleet) x Mail/Phone Reversal; Mail/Phone Reversal x Contactless Magnetic Stripe | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 COMDATA Fleet Fleet Manual / Keyed Mail/Phone Reversal | COMDATA Fleet (Fleet) x Mail/Phone Reversal | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet Chip Fallback Mail/Phone Reversal | COMDATA Fleet (Fleet) x Mail/Phone Reversal; Mail/Phone Reversal x Chip Fallback | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 COMDATA Fleet Fleet Credential on File Mail/Phone Reversal | COMDATA Fleet (Fleet) x Mail/Phone Reversal | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet Contactless Mobile Commerce Device Mail/Phone Reversal | COMDATA Fleet (Fleet) x Mail/Phone Reversal; Mail/Phone Reversal x Contactless Mobile Commerce Device | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 COMDATA Fleet Fleet EMV Contact Chip Time-out Reversal | entry_mode EMV_CONTACT (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 COMDATA Fleet Fleet EMV Contactless Chip Time-out Reversal | entry_mode EMV_CONTACTLESS (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 COMDATA Fleet Fleet Chip Fallback Time-out Reversal | entry_mode EMV_FALLBACK (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 COMDATA Fleet Fleet Credential on File Time-out Reversal | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 COMDATA Fleet Fleet EMV Contact Chip Cancellation | entry_mode EMV_CONTACT (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 COMDATA Fleet Fleet EMV Contactless Chip Cancellation | entry_mode EMV_CONTACTLESS (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 COMDATA Fleet Fleet Chip Fallback Cancellation | entry_mode EMV_FALLBACK (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 COMDATA Fleet Fleet Credential on File Cancellation | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 COMDATA Fleet Fleet EMV Contact Chip Balance Inquiry | COMDATA Fleet (Fleet) x Balance Inquiry | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet EMV Contactless Chip Balance Inquiry | COMDATA Fleet (Fleet) x Balance Inquiry | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet Magnetic Stripe Balance Inquiry | COMDATA Fleet (Fleet) x Balance Inquiry | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet Contactless Magnetic Stripe Balance Inquiry | COMDATA Fleet (Fleet) x Balance Inquiry | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet Manual / Keyed Balance Inquiry | COMDATA Fleet (Fleet) x Balance Inquiry | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet Chip Fallback Balance Inquiry | COMDATA Fleet (Fleet) x Balance Inquiry | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet Credential on File Balance Inquiry | COMDATA Fleet (Fleet) x Balance Inquiry | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet Contactless Mobile Commerce Device Balance Inquiry | COMDATA Fleet (Fleet) x Balance Inquiry | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet EMV Contact Chip Account Verification | Account Verification x EMV Contact Chip | p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 COMDATA Fleet Fleet EMV Contactless Chip Account Verification | Account Verification x EMV Contactless Chip | p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 COMDATA Fleet Fleet Chip Fallback Account Verification | entry_mode EMV_FALLBACK (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 COMDATA Fleet Fleet Credential on File Account Verification | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 COMDATA Fleet Fleet EMV Contact Chip Token Registration | COMDATA Fleet (Fleet) x Token Registration; Token Registration x EMV Contact Chip | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 COMDATA Fleet Fleet EMV Contactless Chip Token Registration | COMDATA Fleet (Fleet) x Token Registration; Token Registration x EMV Contactless Chip | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 COMDATA Fleet Fleet Magnetic Stripe Token Registration | COMDATA Fleet (Fleet) x Token Registration | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet Contactless Magnetic Stripe Token Registration | COMDATA Fleet (Fleet) x Token Registration | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet Manual / Keyed Token Registration | COMDATA Fleet (Fleet) x Token Registration | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet Chip Fallback Token Registration | COMDATA Fleet (Fleet) x Token Registration | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet Credential on File Token Registration | COMDATA Fleet (Fleet) x Token Registration | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet Contactless Mobile Commerce Device Token Registration | COMDATA Fleet (Fleet) x Token Registration | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet EMV Contact Chip Activate | COMDATA Fleet (Fleet) x Activate; Activate x EMV Contact Chip | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 COMDATA Fleet Fleet EMV Contactless Chip Activate | COMDATA Fleet (Fleet) x Activate; Activate x EMV Contactless Chip | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 COMDATA Fleet Fleet Magnetic Stripe Activate | COMDATA Fleet (Fleet) x Activate | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet Contactless Magnetic Stripe Activate | COMDATA Fleet (Fleet) x Activate | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet Manual / Keyed Activate | COMDATA Fleet (Fleet) x Activate | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet Chip Fallback Activate | COMDATA Fleet (Fleet) x Activate | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet Credential on File Activate | COMDATA Fleet (Fleet) x Activate | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet Contactless Mobile Commerce Device Activate | COMDATA Fleet (Fleet) x Activate | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet EMV Contact Chip Deactivate | COMDATA Fleet (Fleet) x Deactivate; Deactivate x EMV Contact Chip | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 COMDATA Fleet Fleet EMV Contactless Chip Deactivate | COMDATA Fleet (Fleet) x Deactivate; Deactivate x EMV Contactless Chip | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 COMDATA Fleet Fleet Magnetic Stripe Deactivate | COMDATA Fleet (Fleet) x Deactivate | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet Contactless Magnetic Stripe Deactivate | COMDATA Fleet (Fleet) x Deactivate | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet Manual / Keyed Deactivate | COMDATA Fleet (Fleet) x Deactivate | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet Chip Fallback Deactivate | COMDATA Fleet (Fleet) x Deactivate | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet Credential on File Deactivate | COMDATA Fleet (Fleet) x Deactivate | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet Contactless Mobile Commerce Device Deactivate | COMDATA Fleet (Fleet) x Deactivate | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet EMV Contact Chip Balance Merge | COMDATA Fleet (Fleet) x Balance Merge; Balance Merge x EMV Contact Chip | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 COMDATA Fleet Fleet EMV Contactless Chip Balance Merge | COMDATA Fleet (Fleet) x Balance Merge; Balance Merge x EMV Contactless Chip | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 COMDATA Fleet Fleet Magnetic Stripe Balance Merge | COMDATA Fleet (Fleet) x Balance Merge | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet Contactless Magnetic Stripe Balance Merge | COMDATA Fleet (Fleet) x Balance Merge | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet Manual / Keyed Balance Merge | COMDATA Fleet (Fleet) x Balance Merge | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet Chip Fallback Balance Merge | COMDATA Fleet (Fleet) x Balance Merge | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet Credential on File Balance Merge | COMDATA Fleet (Fleet) x Balance Merge | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet Contactless Mobile Commerce Device Balance Merge | COMDATA Fleet (Fleet) x Balance Merge | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet EMV Contact Chip Replace Card | COMDATA Fleet (Fleet) x Replace Card; Replace Card x EMV Contact Chip | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 COMDATA Fleet Fleet EMV Contactless Chip Replace Card | COMDATA Fleet (Fleet) x Replace Card; Replace Card x EMV Contactless Chip | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 COMDATA Fleet Fleet Magnetic Stripe Replace Card | COMDATA Fleet (Fleet) x Replace Card | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet Contactless Magnetic Stripe Replace Card | COMDATA Fleet (Fleet) x Replace Card | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet Manual / Keyed Replace Card | COMDATA Fleet (Fleet) x Replace Card | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet Chip Fallback Replace Card | COMDATA Fleet (Fleet) x Replace Card | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet Credential on File Replace Card | COMDATA Fleet (Fleet) x Replace Card | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet Contactless Mobile Commerce Device Replace Card | COMDATA Fleet (Fleet) x Replace Card | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet EMV Contact Chip Recharge Card | COMDATA Fleet (Fleet) x Recharge Card; Recharge Card x EMV Contact Chip | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 COMDATA Fleet Fleet EMV Contactless Chip Recharge Card | COMDATA Fleet (Fleet) x Recharge Card; Recharge Card x EMV Contactless Chip | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 COMDATA Fleet Fleet Magnetic Stripe Recharge Card | COMDATA Fleet (Fleet) x Recharge Card | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet Contactless Magnetic Stripe Recharge Card | COMDATA Fleet (Fleet) x Recharge Card | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet Manual / Keyed Recharge Card | COMDATA Fleet (Fleet) x Recharge Card | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet Chip Fallback Recharge Card | COMDATA Fleet (Fleet) x Recharge Card | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet Credential on File Recharge Card | COMDATA Fleet (Fleet) x Recharge Card | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet Contactless Mobile Commerce Device Recharge Card | COMDATA Fleet (Fleet) x Recharge Card | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet EMV Contact Chip RBC Loyalty Lookup | COMDATA Fleet (Fleet) x RBC Loyalty Lookup; RBC Loyalty Lookup x EMV Contact Chip | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 COMDATA Fleet Fleet EMV Contactless Chip RBC Loyalty Lookup | COMDATA Fleet (Fleet) x RBC Loyalty Lookup; RBC Loyalty Lookup x EMV Contactless Chip | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 COMDATA Fleet Fleet Magnetic Stripe RBC Loyalty Lookup | COMDATA Fleet (Fleet) x RBC Loyalty Lookup | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet Contactless Magnetic Stripe RBC Loyalty Lookup | COMDATA Fleet (Fleet) x RBC Loyalty Lookup | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet Manual / Keyed RBC Loyalty Lookup | COMDATA Fleet (Fleet) x RBC Loyalty Lookup | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet Chip Fallback RBC Loyalty Lookup | COMDATA Fleet (Fleet) x RBC Loyalty Lookup | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet Credential on File RBC Loyalty Lookup | COMDATA Fleet (Fleet) x RBC Loyalty Lookup | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet Contactless Mobile Commerce Device RBC Loyalty Lookup | COMDATA Fleet (Fleet) x RBC Loyalty Lookup | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet EMV Contact Chip Loyalty Advice Function | COMDATA Fleet (Fleet) x Loyalty Advice Function; Loyalty Advice Function x EMV Contact Chip | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 COMDATA Fleet Fleet EMV Contactless Chip Loyalty Advice Function | COMDATA Fleet (Fleet) x Loyalty Advice Function; Loyalty Advice Function x EMV Contactless Chip | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 COMDATA Fleet Fleet Magnetic Stripe Loyalty Advice Function | COMDATA Fleet (Fleet) x Loyalty Advice Function | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet Contactless Magnetic Stripe Loyalty Advice Function | COMDATA Fleet (Fleet) x Loyalty Advice Function | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet Manual / Keyed Loyalty Advice Function | COMDATA Fleet (Fleet) x Loyalty Advice Function | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet Chip Fallback Loyalty Advice Function | COMDATA Fleet (Fleet) x Loyalty Advice Function | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet Credential on File Loyalty Advice Function | COMDATA Fleet (Fleet) x Loyalty Advice Function | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |
| ATL105 COMDATA Fleet Fleet Contactless Mobile Commerce Device Loyalty Advice Function | COMDATA Fleet (Fleet) x Loyalty Advice Function | p.125 "Not in the list: The following transactions are supported for the COMDATA fleet cards:" |

### Spec citations behind these scenarios

-  p.511 (Appendix C): "33 COMDATA Fleet Fleet"
- SRC-ATL105-PDF-001 p.81 (anchored:A-SALE-PREAUTH-TRACK): "If a Pre-Auth transaction is approved offline, the full track data must be sent. Also if a Sale transaction is approved offline, the full track data must be sent"
- SRC-BUYPASS-PIPS-PDF-001 p.125 (11.1.1. Supported Transactions): "The following transactions are supported for the COMDATA fleet cards: ... POS Authorization Only Transaction"
- SRC-BUYPASS-PIPS-PDF-001 p.125 (11.1.1. Supported Transactions): "The following transactions are supported for the COMDATA fleet cards: ... POS Capture Transaction"

