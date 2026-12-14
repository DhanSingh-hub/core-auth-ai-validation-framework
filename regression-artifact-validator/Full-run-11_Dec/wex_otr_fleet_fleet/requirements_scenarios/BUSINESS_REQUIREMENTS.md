# Business Requirements - full-atl105

Selection: **platform=BUYPASS, spec=ATL105**. A Business Requirement (BR) is one Platform x Spec x Network x Card Program inside the selection; every spec-evaluated original transaction category x entry mode under it is a Scenario. Follow-on categories are flow legs.

- Dimension mapping status: **candidate** (not SME-approved; built with --allow-unapproved)
- Mapping built from the current knowledge base: **True**
- Validation: **passed**
- Built: 2026-12-10T15:21:56.477408+00:00

| BR | Name | Spec | Scenarios | valid | valid (conditional) | requires SME | multi-leg | with gaps | excluded | supporting rules |
|---|---|---|---|---|---|---|---|---|---|---|
| BR85 | BUYPASS ATL105 WEX OTR Fleet Fleet | ATL105 2026-5 | 12 | 0 | 0 | 12 | 0 | 0 | 140 | 105 |

## BR85. BUYPASS ATL105 WEX OTR Fleet Fleet

`BR-796590A0` - status **built**

Programs: Fleet 12. Transaction categories: 3. Entry modes: 4. Scenarios with a pre-authorized variant: 4.

### Scenarios

| ID | Scenario | Status | SME | Kind | Txn type | Entry mode | Card type | Message | Rules | Gaps |
|---|---|---|---|---|---|---|---|---|---|---|
| BR85_TS1 | BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 053, 083 (own_code_variants) | Financial Transaction Request | 89 | 0 |
| BR85_TS2 | BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 053, 083 (own_code_variants) | Financial Transaction Request | 80 | 0 |
| BR85_TS3 | BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 053, 083 (own_code_variants) | Financial Transaction Request | 82 | 0 |
| BR85_TS4 | BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 053, 083 (own_code_variants) | Financial Transaction Request | 80 | 0 |
| BR85_TS5 | BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 053, 083 (own_code_variants) | Financial Transaction Request | 95 | 0 |
| BR85_TS6 | BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 053, 083 (own_code_variants) | Financial Transaction Request | 86 | 0 |
| BR85_TS7 | BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 | 053, 083 (own_code_variants) | Financial Transaction Request | 89 | 0 |
| BR85_TS8 | BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 053, 083 (own_code_variants) | Financial Transaction Request | 86 | 0 |
| BR85_TS9 | BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 053, 083 (own_code_variants) | Financial Transaction Request | 88 | 0 |
| BR85_TS10 | BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 053, 083 (own_code_variants) | Financial Transaction Request | 79 | 0 |
| BR85_TS11 | BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Manual / Keyed | unconfirmed | yes | single-leg | 7 | 01 | 053, 083 (own_code_variants) | Financial Transaction Request | 81 | 0 |
| BR85_TS12 | BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 053, 083 (own_code_variants) | Financial Transaction Request | 79 | 0 |
| BR85_TS13 | BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 053, 083 (own_code_variants) | Financial Transaction Request | 89 | 0 |
| BR85_TS14 | BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 053, 083 (own_code_variants) | Financial Transaction Request | 80 | 0 |
| BR85_TS15 | BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 053, 083 (own_code_variants) | Financial Transaction Request | 82 | 0 |
| BR85_TS16 | BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 053, 083 (own_code_variants) | Financial Transaction Request | 80 | 0 |
| BR85_TS17 | BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 053, 083 (own_code_variants) | Financial Transaction Request | 95 | 0 |
| BR85_TS18 | BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 053, 083 (own_code_variants) | Financial Transaction Request | 86 | 0 |
| BR85_TS19 | BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 | 053, 083 (own_code_variants) | Financial Transaction Request | 89 | 0 |
| BR85_TS20 | BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 053, 083 (own_code_variants) | Financial Transaction Request | 86 | 0 |
| BR85_TS21 | BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 053, 083 (own_code_variants) | Financial Transaction Request | 89 | 0 |
| BR85_TS22 | BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 053, 083 (own_code_variants) | Financial Transaction Request | 80 | 0 |
| BR85_TS23 | BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 053, 083 (own_code_variants) | Financial Transaction Request | 82 | 0 |
| BR85_TS24 | BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 053, 083 (own_code_variants) | Financial Transaction Request | 80 | 0 |
| BR85_TS25 | BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 053, 083 (own_code_variants) | Financial Transaction Request | 88 | 0 |
| BR85_TS26 | BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 053, 083 (own_code_variants) | Financial Transaction Request | 79 | 0 |
| BR85_TS27 | BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Manual / Keyed | unconfirmed | yes | single-leg | 7 | 01 | 053, 083 (own_code_variants) | Financial Transaction Request | 81 | 0 |
| BR85_TS28 | BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 053, 083 (own_code_variants) | Financial Transaction Request | 79 | 0 |
| BR85_TS29 | BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 053, 083 (own_code_variants) | Financial Transaction Request | 89 | 0 |
| BR85_TS30 | BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 053, 083 (own_code_variants) | Financial Transaction Request | 80 | 0 |
| BR85_TS31 | BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 053, 083 (own_code_variants) | Financial Transaction Request | 82 | 0 |
| BR85_TS32 | BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 053, 083 (own_code_variants) | Financial Transaction Request | 80 | 0 |
| BR85_TS33 | BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 053, 083 (own_code_variants) | Financial Transaction Request | 95 | 0 |
| BR85_TS34 | BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 053, 083 (own_code_variants) | Financial Transaction Request | 86 | 0 |
| BR85_TS35 | BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 | 053, 083 (own_code_variants) | Financial Transaction Request | 89 | 0 |
| BR85_TS36 | BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 053, 083 (own_code_variants) | Financial Transaction Request | 86 | 0 |
| BR85_TS37 | BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 053, 083 (own_code_variants) | Financial Transaction Request | 88 | 0 |
| BR85_TS38 | BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 053, 083 (own_code_variants) | Financial Transaction Request | 79 | 0 |
| BR85_TS39 | BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Manual / Keyed | unconfirmed | yes | single-leg | 7 | 01 | 053, 083 (own_code_variants) | Financial Transaction Request | 81 | 0 |
| BR85_TS40 | BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 053, 083 (own_code_variants) | Financial Transaction Request | 79 | 0 |
| BR85_TS41 | BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 053, 083 (own_code_variants) | Financial Transaction Request | 89 | 0 |
| BR85_TS42 | BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 053, 083 (own_code_variants) | Financial Transaction Request | 80 | 0 |
| BR85_TS43 | BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 053, 083 (own_code_variants) | Financial Transaction Request | 82 | 0 |
| BR85_TS44 | BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 053, 083 (own_code_variants) | Financial Transaction Request | 80 | 0 |
| BR85_TS45 | BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 053, 083 (own_code_variants) | Financial Transaction Request | 95 | 0 |
| BR85_TS46 | BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 053, 083 (own_code_variants) | Financial Transaction Request | 86 | 0 |
| BR85_TS47 | BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 | 053, 083 (own_code_variants) | Financial Transaction Request | 89 | 0 |
| BR85_TS48 | BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 053, 083 (own_code_variants) | Financial Transaction Request | 86 | 0 |
| BR85_TS49 | BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 053, 083 (own_code_variants) | Financial Transaction Request | 88 | 0 |
| BR85_TS50 | BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 053, 083 (own_code_variants) | Financial Transaction Request | 79 | 0 |
| BR85_TS51 | BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Manual / Keyed | unconfirmed | yes | single-leg | 7 | 01 | 053, 083 (own_code_variants) | Financial Transaction Request | 81 | 0 |
| BR85_TS52 | BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 053, 083 (own_code_variants) | Financial Transaction Request | 79 | 0 |
| BR85_TS53 | BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 053, 083 (own_code_variants) | Financial Transaction Request | 89 | 0 |
| BR85_TS54 | BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 053, 083 (own_code_variants) | Financial Transaction Request | 80 | 0 |
| BR85_TS55 | BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 053, 083 (own_code_variants) | Financial Transaction Request | 82 | 0 |
| BR85_TS56 | BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 053, 083 (own_code_variants) | Financial Transaction Request | 80 | 0 |
| BR85_TS57 | BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 053, 083 (own_code_variants) | Financial Transaction Request | 95 | 0 |
| BR85_TS58 | BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 053, 083 (own_code_variants) | Financial Transaction Request | 86 | 0 |
| BR85_TS59 | BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 | 053, 083 (own_code_variants) | Financial Transaction Request | 89 | 0 |
| BR85_TS60 | BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 053, 083 (own_code_variants) | Financial Transaction Request | 86 | 0 |
| BR85_TS61 | BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 053, 083 (own_code_variants) | Financial Transaction Request | 88 | 0 |
| BR85_TS62 | BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 053, 083 (own_code_variants) | Financial Transaction Request | 79 | 0 |
| BR85_TS63 | BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Manual / Keyed | unconfirmed | yes | single-leg | 7 | 01 | 053, 083 (own_code_variants) | Financial Transaction Request | 81 | 0 |
| BR85_TS64 | BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 053, 083 (own_code_variants) | Financial Transaction Request | 79 | 0 |
| BR85_TS65 | BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 053, 083 (own_code_variants) | Financial Transaction Request | 89 | 0 |
| BR85_TS66 | BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 053, 083 (own_code_variants) | Financial Transaction Request | 80 | 0 |
| BR85_TS67 | BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 053, 083 (own_code_variants) | Financial Transaction Request | 82 | 0 |
| BR85_TS68 | BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 053, 083 (own_code_variants) | Financial Transaction Request | 80 | 0 |
| BR85_TS69 | BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 053, 083 (own_code_variants) | Financial Transaction Request | 95 | 0 |
| BR85_TS70 | BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 053, 083 (own_code_variants) | Financial Transaction Request | 86 | 0 |
| BR85_TS71 | BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 | 053, 083 (own_code_variants) | Financial Transaction Request | 89 | 0 |
| BR85_TS72 | BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 053, 083 (own_code_variants) | Financial Transaction Request | 86 | 0 |
| BR85_TS73 | BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 053, 083 (own_code_variants) | Financial Transaction Request | 88 | 0 |
| BR85_TS74 | BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 053, 083 (own_code_variants) | Financial Transaction Request | 79 | 0 |
| BR85_TS75 | BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Manual / Keyed | unconfirmed | yes | single-leg | 7 | 01 | 053, 083 (own_code_variants) | Financial Transaction Request | 81 | 0 |
| BR85_TS76 | BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 053, 083 (own_code_variants) | Financial Transaction Request | 79 | 0 |
| BR85_TS77 | BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 053, 083 (own_code_variants) | Financial Transaction Request | 89 | 0 |
| BR85_TS78 | BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 053, 083 (own_code_variants) | Financial Transaction Request | 80 | 0 |
| BR85_TS79 | BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 053, 083 (own_code_variants) | Financial Transaction Request | 82 | 0 |
| BR85_TS80 | BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 053, 083 (own_code_variants) | Financial Transaction Request | 80 | 0 |
| BR85_TS81 | BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 053, 083 (own_code_variants) | Financial Transaction Request | 95 | 0 |
| BR85_TS82 | BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 053, 083 (own_code_variants) | Financial Transaction Request | 86 | 0 |
| BR85_TS83 | BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 | 053, 083 (own_code_variants) | Financial Transaction Request | 89 | 0 |
| BR85_TS84 | BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 053, 083 (own_code_variants) | Financial Transaction Request | 86 | 0 |
| BR85_TS85 | BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 053, 083 (own_code_variants) | Financial Transaction Request | 88 | 0 |
| BR85_TS86 | BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 053, 083 (own_code_variants) | Financial Transaction Request | 79 | 0 |
| BR85_TS87 | BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Manual / Keyed | unconfirmed | yes | single-leg | 7 | 01 | 053, 083 (own_code_variants) | Financial Transaction Request | 81 | 0 |
| BR85_TS88 | BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 053, 083 (own_code_variants) | Financial Transaction Request | 79 | 0 |

### Multi-leg flows (follow-on scenarios and pre-authorized variants)

Each leg sends its own category's Transaction Type code for the merchant's terminal (attended POS / customer-activated). Flows the spec does not back are listed separately as BLOCKED.

**BR85_TS1 BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR85_TS2 BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR85_TS3 BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR85_TS4 BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR85_TS13 BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR85_TS14 BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR85_TS15 BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR85_TS16 BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR85_TS21 BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR85_TS22 BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR85_TS23 BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR85_TS24 BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR85_TS29 BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR85_TS30 BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR85_TS31 BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR85_TS32 BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR85_TS41 BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR85_TS42 BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR85_TS43 BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR85_TS44 BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR85_TS53 BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR85_TS54 BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR85_TS55 BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR85_TS56 BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR85_TS65 BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR85_TS66 BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR85_TS67 BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR85_TS68 BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR85_TS77 BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR85_TS78 BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR85_TS79 BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR85_TS80 BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

### Follow-on combinations (flow legs, not scenarios)

Reversal, time-out reversal, cancellation, void of a return and mail/phone reversal are steps of the original transaction's flow test cases (follow_on_leg_combinations.csv).

| Leg | Combination | Status | Usable flows | Blocked |
|---|---|---|---|---|
| BR85_LEG1 | Purchase Reversal – Magnetic Stripe | unconfirmed | 1 | 0 |
| BR85_LEG2 | Purchase Reversal – Contactless Magnetic Stripe | unconfirmed | 1 | 0 |
| BR85_LEG3 | Purchase Reversal – Manual / Keyed | unconfirmed | 1 | 0 |
| BR85_LEG4 | Purchase Reversal – Contactless Mobile Commerce Device | unconfirmed | 1 | 0 |
| BR85_LEG5 | Time-out Reversal – Magnetic Stripe | unconfirmed | 1 | 0 |
| BR85_LEG6 | Time-out Reversal – Contactless Magnetic Stripe | unconfirmed | 1 | 0 |
| BR85_LEG7 | Time-out Reversal – Manual / Keyed | unconfirmed | 1 | 0 |
| BR85_LEG8 | Time-out Reversal – Contactless Mobile Commerce Device | unconfirmed | 1 | 0 |

### Scenarios requiring SME confirmation

The spec neither states nor rules out these pairs; the scenario is kept and flagged.

| ID | Scenario | Open pair(s) |
|---|---|---|
| BR85_TS1 | BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR85_TS2 | BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS3 | BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS4 | BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS5 | BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR85_TS6 | BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS7 | BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS8 | BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS9 | BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS10 | BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS11 | BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS12 | BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS13 | BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR85_TS14 | BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS15 | BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS16 | BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS17 | BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR85_TS18 | BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS19 | BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS20 | BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS21 | BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR85_TS22 | BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS23 | BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS24 | BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS25 | BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS26 | BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS27 | BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS28 | BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS29 | BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR85_TS30 | BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS31 | BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS32 | BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS33 | BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR85_TS34 | BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS35 | BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS36 | BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS37 | BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS38 | BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS39 | BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS40 | BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS41 | BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR85_TS42 | BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS43 | BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS44 | BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS45 | BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR85_TS46 | BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS47 | BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS48 | BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS49 | BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS50 | BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS51 | BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS52 | BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS53 | BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR85_TS54 | BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS55 | BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS56 | BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS57 | BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR85_TS58 | BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS59 | BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS60 | BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS61 | BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS62 | BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS63 | BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS64 | BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS65 | BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR85_TS66 | BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS67 | BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS68 | BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS69 | BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR85_TS70 | BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS71 | BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS72 | BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS73 | BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS74 | BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS75 | BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS76 | BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS77 | BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR85_TS78 | BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS79 | BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS80 | BUYPASS ATL105 WEX OTR Fleet Fleet Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS81 | BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR85_TS82 | BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS83 | BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS84 | BUYPASS ATL105 WEX OTR Fleet Fleet Authorization Only – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS85 | BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS86 | BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS87 | BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR85_TS88 | BUYPASS ATL105 WEX OTR Fleet Fleet Merchandise Return – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |

### Excluded combinations (not scenarios)

| Combination | Blocking pair | Evidence |
|---|---|---|
| ATL105 WEX OTR Fleet Fleet EMV Contact Chip Purchase/Capture | entry_mode EMV_CONTACT (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 WEX OTR Fleet Fleet EMV Contactless Chip Purchase/Capture | entry_mode EMV_CONTACTLESS (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 WEX OTR Fleet Fleet Chip Fallback Purchase/Capture | entry_mode EMV_FALLBACK (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 WEX OTR Fleet Fleet Credential on File Purchase/Capture | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 WEX OTR Fleet Fleet EMV Contact Chip Mail/Phone Purchase | WEX OTR Fleet (Fleet) x Mail/Phone Purchase; Mail/Phone Purchase x EMV Contact Chip | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 WEX OTR Fleet Fleet EMV Contactless Chip Mail/Phone Purchase | WEX OTR Fleet (Fleet) x Mail/Phone Purchase; Mail/Phone Purchase x EMV Contactless Chip | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 WEX OTR Fleet Fleet Magnetic Stripe Mail/Phone Purchase | WEX OTR Fleet (Fleet) x Mail/Phone Purchase; Mail/Phone Purchase x Magnetic Stripe | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 WEX OTR Fleet Fleet Contactless Magnetic Stripe Mail/Phone Purchase | WEX OTR Fleet (Fleet) x Mail/Phone Purchase; Mail/Phone Purchase x Contactless Magnetic Stripe | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 WEX OTR Fleet Fleet Manual / Keyed Mail/Phone Purchase | WEX OTR Fleet (Fleet) x Mail/Phone Purchase | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Chip Fallback Mail/Phone Purchase | WEX OTR Fleet (Fleet) x Mail/Phone Purchase; Mail/Phone Purchase x Chip Fallback | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 WEX OTR Fleet Fleet Credential on File Mail/Phone Purchase | WEX OTR Fleet (Fleet) x Mail/Phone Purchase | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Contactless Mobile Commerce Device Mail/Phone Purchase | WEX OTR Fleet (Fleet) x Mail/Phone Purchase; Mail/Phone Purchase x Contactless Mobile Commerce Device | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 WEX OTR Fleet Fleet EMV Contact Chip Authorization Only | entry_mode EMV_CONTACT (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 WEX OTR Fleet Fleet EMV Contactless Chip Authorization Only | entry_mode EMV_CONTACTLESS (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 WEX OTR Fleet Fleet Chip Fallback Authorization Only | entry_mode EMV_FALLBACK (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 WEX OTR Fleet Fleet Credential on File Authorization Only | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 WEX OTR Fleet Fleet EMV Contact Chip Mail/Phone Authorization Only | WEX OTR Fleet (Fleet) x Mail/Phone Authorization Only; Mail/Phone Authorization Only x EMV Contact Chip | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 WEX OTR Fleet Fleet EMV Contactless Chip Mail/Phone Authorization Only | WEX OTR Fleet (Fleet) x Mail/Phone Authorization Only; Mail/Phone Authorization Only x EMV Contactless Chip | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 WEX OTR Fleet Fleet Magnetic Stripe Mail/Phone Authorization Only | WEX OTR Fleet (Fleet) x Mail/Phone Authorization Only; Mail/Phone Authorization Only x Magnetic Stripe | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 WEX OTR Fleet Fleet Contactless Magnetic Stripe Mail/Phone Authorization Only | WEX OTR Fleet (Fleet) x Mail/Phone Authorization Only; Mail/Phone Authorization Only x Contactless Magnetic Stripe | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 WEX OTR Fleet Fleet Manual / Keyed Mail/Phone Authorization Only | WEX OTR Fleet (Fleet) x Mail/Phone Authorization Only | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Chip Fallback Mail/Phone Authorization Only | WEX OTR Fleet (Fleet) x Mail/Phone Authorization Only; Mail/Phone Authorization Only x Chip Fallback | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 WEX OTR Fleet Fleet Credential on File Mail/Phone Authorization Only | WEX OTR Fleet (Fleet) x Mail/Phone Authorization Only | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Contactless Mobile Commerce Device Mail/Phone Authorization Only | WEX OTR Fleet (Fleet) x Mail/Phone Authorization Only; Mail/Phone Authorization Only x Contactless Mobile Commerce Device | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 WEX OTR Fleet Fleet EMV Contact Chip Merchandise Return | entry_mode EMV_CONTACT (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 WEX OTR Fleet Fleet EMV Contactless Chip Merchandise Return | entry_mode EMV_CONTACTLESS (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 WEX OTR Fleet Fleet Chip Fallback Merchandise Return | entry_mode EMV_FALLBACK (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 WEX OTR Fleet Fleet Credential on File Merchandise Return | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 WEX OTR Fleet Fleet EMV Contact Chip Void of a Merchandise Return | WEX OTR Fleet (Fleet) x Void of a Merchandise Return | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet EMV Contactless Chip Void of a Merchandise Return | WEX OTR Fleet (Fleet) x Void of a Merchandise Return | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Magnetic Stripe Void of a Merchandise Return | WEX OTR Fleet (Fleet) x Void of a Merchandise Return | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Contactless Magnetic Stripe Void of a Merchandise Return | WEX OTR Fleet (Fleet) x Void of a Merchandise Return | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Manual / Keyed Void of a Merchandise Return | WEX OTR Fleet (Fleet) x Void of a Merchandise Return | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Chip Fallback Void of a Merchandise Return | WEX OTR Fleet (Fleet) x Void of a Merchandise Return | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Credential on File Void of a Merchandise Return | WEX OTR Fleet (Fleet) x Void of a Merchandise Return | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Contactless Mobile Commerce Device Void of a Merchandise Return | WEX OTR Fleet (Fleet) x Void of a Merchandise Return | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet EMV Contact Chip Purchase Reversal | entry_mode EMV_CONTACT (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 WEX OTR Fleet Fleet EMV Contactless Chip Purchase Reversal | entry_mode EMV_CONTACTLESS (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 WEX OTR Fleet Fleet Chip Fallback Purchase Reversal | entry_mode EMV_FALLBACK (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 WEX OTR Fleet Fleet Credential on File Purchase Reversal | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 WEX OTR Fleet Fleet EMV Contact Chip Mail/Phone Reversal | WEX OTR Fleet (Fleet) x Mail/Phone Reversal; Mail/Phone Reversal x EMV Contact Chip | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 WEX OTR Fleet Fleet EMV Contactless Chip Mail/Phone Reversal | WEX OTR Fleet (Fleet) x Mail/Phone Reversal; Mail/Phone Reversal x EMV Contactless Chip | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 WEX OTR Fleet Fleet Magnetic Stripe Mail/Phone Reversal | WEX OTR Fleet (Fleet) x Mail/Phone Reversal; Mail/Phone Reversal x Magnetic Stripe | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 WEX OTR Fleet Fleet Contactless Magnetic Stripe Mail/Phone Reversal | WEX OTR Fleet (Fleet) x Mail/Phone Reversal; Mail/Phone Reversal x Contactless Magnetic Stripe | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 WEX OTR Fleet Fleet Manual / Keyed Mail/Phone Reversal | WEX OTR Fleet (Fleet) x Mail/Phone Reversal | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Chip Fallback Mail/Phone Reversal | WEX OTR Fleet (Fleet) x Mail/Phone Reversal; Mail/Phone Reversal x Chip Fallback | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 WEX OTR Fleet Fleet Credential on File Mail/Phone Reversal | WEX OTR Fleet (Fleet) x Mail/Phone Reversal | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Contactless Mobile Commerce Device Mail/Phone Reversal | WEX OTR Fleet (Fleet) x Mail/Phone Reversal; Mail/Phone Reversal x Contactless Mobile Commerce Device | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 WEX OTR Fleet Fleet EMV Contact Chip Time-out Reversal | entry_mode EMV_CONTACT (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 WEX OTR Fleet Fleet EMV Contactless Chip Time-out Reversal | entry_mode EMV_CONTACTLESS (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 WEX OTR Fleet Fleet Chip Fallback Time-out Reversal | entry_mode EMV_FALLBACK (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 WEX OTR Fleet Fleet Credential on File Time-out Reversal | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 WEX OTR Fleet Fleet EMV Contact Chip Cancellation | WEX OTR Fleet (Fleet) x Cancellation | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet EMV Contactless Chip Cancellation | WEX OTR Fleet (Fleet) x Cancellation | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Magnetic Stripe Cancellation | WEX OTR Fleet (Fleet) x Cancellation | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Contactless Magnetic Stripe Cancellation | WEX OTR Fleet (Fleet) x Cancellation | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Manual / Keyed Cancellation | WEX OTR Fleet (Fleet) x Cancellation | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Chip Fallback Cancellation | WEX OTR Fleet (Fleet) x Cancellation | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Credential on File Cancellation | WEX OTR Fleet (Fleet) x Cancellation | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Contactless Mobile Commerce Device Cancellation | WEX OTR Fleet (Fleet) x Cancellation | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet EMV Contact Chip Balance Inquiry | WEX OTR Fleet (Fleet) x Balance Inquiry | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet EMV Contactless Chip Balance Inquiry | WEX OTR Fleet (Fleet) x Balance Inquiry | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Magnetic Stripe Balance Inquiry | WEX OTR Fleet (Fleet) x Balance Inquiry | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Contactless Magnetic Stripe Balance Inquiry | WEX OTR Fleet (Fleet) x Balance Inquiry | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Manual / Keyed Balance Inquiry | WEX OTR Fleet (Fleet) x Balance Inquiry | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Chip Fallback Balance Inquiry | WEX OTR Fleet (Fleet) x Balance Inquiry | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Credential on File Balance Inquiry | WEX OTR Fleet (Fleet) x Balance Inquiry | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Contactless Mobile Commerce Device Balance Inquiry | WEX OTR Fleet (Fleet) x Balance Inquiry | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet EMV Contact Chip Account Verification | WEX OTR Fleet (Fleet) x Account Verification; Account Verification x EMV Contact Chip | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 WEX OTR Fleet Fleet EMV Contactless Chip Account Verification | WEX OTR Fleet (Fleet) x Account Verification; Account Verification x EMV Contactless Chip | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 WEX OTR Fleet Fleet Magnetic Stripe Account Verification | WEX OTR Fleet (Fleet) x Account Verification | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Contactless Magnetic Stripe Account Verification | WEX OTR Fleet (Fleet) x Account Verification | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Manual / Keyed Account Verification | WEX OTR Fleet (Fleet) x Account Verification | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Chip Fallback Account Verification | WEX OTR Fleet (Fleet) x Account Verification | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Credential on File Account Verification | WEX OTR Fleet (Fleet) x Account Verification | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Contactless Mobile Commerce Device Account Verification | WEX OTR Fleet (Fleet) x Account Verification | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet EMV Contact Chip Token Registration | WEX OTR Fleet (Fleet) x Token Registration; Token Registration x EMV Contact Chip | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 WEX OTR Fleet Fleet EMV Contactless Chip Token Registration | WEX OTR Fleet (Fleet) x Token Registration; Token Registration x EMV Contactless Chip | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 WEX OTR Fleet Fleet Magnetic Stripe Token Registration | WEX OTR Fleet (Fleet) x Token Registration | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Contactless Magnetic Stripe Token Registration | WEX OTR Fleet (Fleet) x Token Registration | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Manual / Keyed Token Registration | WEX OTR Fleet (Fleet) x Token Registration | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Chip Fallback Token Registration | WEX OTR Fleet (Fleet) x Token Registration | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Credential on File Token Registration | WEX OTR Fleet (Fleet) x Token Registration | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Contactless Mobile Commerce Device Token Registration | WEX OTR Fleet (Fleet) x Token Registration | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet EMV Contact Chip Activate | WEX OTR Fleet (Fleet) x Activate; Activate x EMV Contact Chip | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 WEX OTR Fleet Fleet EMV Contactless Chip Activate | WEX OTR Fleet (Fleet) x Activate; Activate x EMV Contactless Chip | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 WEX OTR Fleet Fleet Magnetic Stripe Activate | WEX OTR Fleet (Fleet) x Activate | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Contactless Magnetic Stripe Activate | WEX OTR Fleet (Fleet) x Activate | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Manual / Keyed Activate | WEX OTR Fleet (Fleet) x Activate | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Chip Fallback Activate | WEX OTR Fleet (Fleet) x Activate | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Credential on File Activate | WEX OTR Fleet (Fleet) x Activate | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Contactless Mobile Commerce Device Activate | WEX OTR Fleet (Fleet) x Activate | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet EMV Contact Chip Deactivate | WEX OTR Fleet (Fleet) x Deactivate; Deactivate x EMV Contact Chip | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 WEX OTR Fleet Fleet EMV Contactless Chip Deactivate | WEX OTR Fleet (Fleet) x Deactivate; Deactivate x EMV Contactless Chip | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 WEX OTR Fleet Fleet Magnetic Stripe Deactivate | WEX OTR Fleet (Fleet) x Deactivate | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Contactless Magnetic Stripe Deactivate | WEX OTR Fleet (Fleet) x Deactivate | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Manual / Keyed Deactivate | WEX OTR Fleet (Fleet) x Deactivate | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Chip Fallback Deactivate | WEX OTR Fleet (Fleet) x Deactivate | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Credential on File Deactivate | WEX OTR Fleet (Fleet) x Deactivate | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Contactless Mobile Commerce Device Deactivate | WEX OTR Fleet (Fleet) x Deactivate | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet EMV Contact Chip Balance Merge | WEX OTR Fleet (Fleet) x Balance Merge; Balance Merge x EMV Contact Chip | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 WEX OTR Fleet Fleet EMV Contactless Chip Balance Merge | WEX OTR Fleet (Fleet) x Balance Merge; Balance Merge x EMV Contactless Chip | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 WEX OTR Fleet Fleet Magnetic Stripe Balance Merge | WEX OTR Fleet (Fleet) x Balance Merge | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Contactless Magnetic Stripe Balance Merge | WEX OTR Fleet (Fleet) x Balance Merge | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Manual / Keyed Balance Merge | WEX OTR Fleet (Fleet) x Balance Merge | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Chip Fallback Balance Merge | WEX OTR Fleet (Fleet) x Balance Merge | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Credential on File Balance Merge | WEX OTR Fleet (Fleet) x Balance Merge | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Contactless Mobile Commerce Device Balance Merge | WEX OTR Fleet (Fleet) x Balance Merge | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet EMV Contact Chip Replace Card | WEX OTR Fleet (Fleet) x Replace Card; Replace Card x EMV Contact Chip | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 WEX OTR Fleet Fleet EMV Contactless Chip Replace Card | WEX OTR Fleet (Fleet) x Replace Card; Replace Card x EMV Contactless Chip | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 WEX OTR Fleet Fleet Magnetic Stripe Replace Card | WEX OTR Fleet (Fleet) x Replace Card | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Contactless Magnetic Stripe Replace Card | WEX OTR Fleet (Fleet) x Replace Card | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Manual / Keyed Replace Card | WEX OTR Fleet (Fleet) x Replace Card | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Chip Fallback Replace Card | WEX OTR Fleet (Fleet) x Replace Card | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Credential on File Replace Card | WEX OTR Fleet (Fleet) x Replace Card | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Contactless Mobile Commerce Device Replace Card | WEX OTR Fleet (Fleet) x Replace Card | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet EMV Contact Chip Recharge Card | WEX OTR Fleet (Fleet) x Recharge Card; Recharge Card x EMV Contact Chip | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 WEX OTR Fleet Fleet EMV Contactless Chip Recharge Card | WEX OTR Fleet (Fleet) x Recharge Card; Recharge Card x EMV Contactless Chip | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 WEX OTR Fleet Fleet Magnetic Stripe Recharge Card | WEX OTR Fleet (Fleet) x Recharge Card | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Contactless Magnetic Stripe Recharge Card | WEX OTR Fleet (Fleet) x Recharge Card | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Manual / Keyed Recharge Card | WEX OTR Fleet (Fleet) x Recharge Card | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Chip Fallback Recharge Card | WEX OTR Fleet (Fleet) x Recharge Card | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Credential on File Recharge Card | WEX OTR Fleet (Fleet) x Recharge Card | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Contactless Mobile Commerce Device Recharge Card | WEX OTR Fleet (Fleet) x Recharge Card | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet EMV Contact Chip RBC Loyalty Lookup | WEX OTR Fleet (Fleet) x RBC Loyalty Lookup; RBC Loyalty Lookup x EMV Contact Chip | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 WEX OTR Fleet Fleet EMV Contactless Chip RBC Loyalty Lookup | WEX OTR Fleet (Fleet) x RBC Loyalty Lookup; RBC Loyalty Lookup x EMV Contactless Chip | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 WEX OTR Fleet Fleet Magnetic Stripe RBC Loyalty Lookup | WEX OTR Fleet (Fleet) x RBC Loyalty Lookup | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Contactless Magnetic Stripe RBC Loyalty Lookup | WEX OTR Fleet (Fleet) x RBC Loyalty Lookup | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Manual / Keyed RBC Loyalty Lookup | WEX OTR Fleet (Fleet) x RBC Loyalty Lookup | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Chip Fallback RBC Loyalty Lookup | WEX OTR Fleet (Fleet) x RBC Loyalty Lookup | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Credential on File RBC Loyalty Lookup | WEX OTR Fleet (Fleet) x RBC Loyalty Lookup | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Contactless Mobile Commerce Device RBC Loyalty Lookup | WEX OTR Fleet (Fleet) x RBC Loyalty Lookup | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet EMV Contact Chip Loyalty Advice Function | WEX OTR Fleet (Fleet) x Loyalty Advice Function; Loyalty Advice Function x EMV Contact Chip | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 WEX OTR Fleet Fleet EMV Contactless Chip Loyalty Advice Function | WEX OTR Fleet (Fleet) x Loyalty Advice Function; Loyalty Advice Function x EMV Contactless Chip | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 WEX OTR Fleet Fleet Magnetic Stripe Loyalty Advice Function | WEX OTR Fleet (Fleet) x Loyalty Advice Function | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Contactless Magnetic Stripe Loyalty Advice Function | WEX OTR Fleet (Fleet) x Loyalty Advice Function | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Manual / Keyed Loyalty Advice Function | WEX OTR Fleet (Fleet) x Loyalty Advice Function | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Chip Fallback Loyalty Advice Function | WEX OTR Fleet (Fleet) x Loyalty Advice Function | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Credential on File Loyalty Advice Function | WEX OTR Fleet (Fleet) x Loyalty Advice Function | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |
| ATL105 WEX OTR Fleet Fleet Contactless Mobile Commerce Device Loyalty Advice Function | WEX OTR Fleet (Fleet) x Loyalty Advice Function | p.137 "Not in the list: The following transactions are supported for the WEX OTR fleet cards:" |

### Spec citations behind these scenarios

-  p.513 (Appendix C): "81 WEX OTR Fleet Fleet"
- SRC-ATL105-PDF-001 p.81 (anchored:A-SALE-PREAUTH-TRACK): "If a Pre-Auth transaction is approved offline, the full track data must be sent. Also if a Sale transaction is approved offline, the full track data must be sent"
- SRC-BUYPASS-PIPS-PDF-001 p.137 (15.2.1. Supported Transactions): "The following transactions are supported for the WEX OTR fleet cards: ... POS Authorization Only Transaction"
- SRC-BUYPASS-PIPS-PDF-001 p.137 (15.2.1. Supported Transactions): "The following transactions are supported for the WEX OTR fleet cards: ... POS Capture Transaction"
- SRC-BUYPASS-PIPS-PDF-001 p.137 (15.2.1. Supported Transactions): "The following transactions are supported for the WEX OTR fleet cards: ... POS Return/Refund Transaction"

