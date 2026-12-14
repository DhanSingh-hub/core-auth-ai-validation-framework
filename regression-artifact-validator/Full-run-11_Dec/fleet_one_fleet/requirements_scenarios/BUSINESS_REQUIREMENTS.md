# Business Requirements - full-atl105

Selection: **platform=BUYPASS, spec=ATL105**. A Business Requirement (BR) is one Platform x Spec x Network x Card Program inside the selection; every spec-evaluated original transaction category x entry mode under it is a Scenario. Follow-on categories are flow legs.

- Dimension mapping status: **candidate** (not SME-approved; built with --allow-unapproved)
- Mapping built from the current knowledge base: **True**
- Validation: **passed**
- Built: 2026-12-10T15:41:17.414144+00:00

| BR | Name | Spec | Scenarios | valid | valid (conditional) | requires SME | multi-leg | with gaps | excluded | supporting rules |
|---|---|---|---|---|---|---|---|---|---|---|
| BR96 | BUYPASS ATL105 Fleet One Fleet | ATL105 2026-5 | 12 | 0 | 0 | 12 | 0 | 0 | 140 | 113 |

## BR96. BUYPASS ATL105 Fleet One Fleet

`BR-3BF57B3B` - status **built**

Programs: Fleet 12. Transaction categories: 3. Entry modes: 4. Scenarios with a pre-authorized variant: 4.

### Scenarios

| ID | Scenario | Status | SME | Kind | Txn type | Entry mode | Card type | Message | Rules | Gaps |
|---|---|---|---|---|---|---|---|---|---|---|
| BR96_TS1 | BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 071 (network_specific) | Financial Transaction Request | 96 | 0 |
| BR96_TS2 | BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 071 (network_specific) | Financial Transaction Request | 87 | 0 |
| BR96_TS3 | BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 071 (network_specific) | Financial Transaction Request | 90 | 0 |
| BR96_TS4 | BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 071 (network_specific) | Financial Transaction Request | 87 | 0 |
| BR96_TS5 | BUYPASS ATL105 Fleet One Fleet Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 071 (network_specific) | Financial Transaction Request | 102 | 0 |
| BR96_TS6 | BUYPASS ATL105 Fleet One Fleet Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 071 (network_specific) | Financial Transaction Request | 93 | 0 |
| BR96_TS7 | BUYPASS ATL105 Fleet One Fleet Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 | 071 (network_specific) | Financial Transaction Request | 97 | 0 |
| BR96_TS8 | BUYPASS ATL105 Fleet One Fleet Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 071 (network_specific) | Financial Transaction Request | 93 | 0 |
| BR96_TS9 | BUYPASS ATL105 Fleet One Fleet Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 071 (network_specific) | Financial Transaction Request | 95 | 0 |
| BR96_TS10 | BUYPASS ATL105 Fleet One Fleet Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 071 (network_specific) | Financial Transaction Request | 86 | 0 |
| BR96_TS11 | BUYPASS ATL105 Fleet One Fleet Merchandise Return – Manual / Keyed | unconfirmed | yes | single-leg | 7 | 01 | 071 (network_specific) | Financial Transaction Request | 89 | 0 |
| BR96_TS12 | BUYPASS ATL105 Fleet One Fleet Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 071 (network_specific) | Financial Transaction Request | 86 | 0 |
| BR96_TS13 | BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 071 (network_specific) | Financial Transaction Request | 96 | 0 |
| BR96_TS14 | BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 071 (network_specific) | Financial Transaction Request | 87 | 0 |
| BR96_TS15 | BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 071 (network_specific) | Financial Transaction Request | 90 | 0 |
| BR96_TS16 | BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 071 (network_specific) | Financial Transaction Request | 87 | 0 |
| BR96_TS17 | BUYPASS ATL105 Fleet One Fleet Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 071 (network_specific) | Financial Transaction Request | 102 | 0 |
| BR96_TS18 | BUYPASS ATL105 Fleet One Fleet Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 071 (network_specific) | Financial Transaction Request | 93 | 0 |
| BR96_TS19 | BUYPASS ATL105 Fleet One Fleet Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 | 071 (network_specific) | Financial Transaction Request | 97 | 0 |
| BR96_TS20 | BUYPASS ATL105 Fleet One Fleet Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 071 (network_specific) | Financial Transaction Request | 93 | 0 |
| BR96_TS21 | BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 071 (network_specific) | Financial Transaction Request | 96 | 0 |
| BR96_TS22 | BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 071 (network_specific) | Financial Transaction Request | 87 | 0 |
| BR96_TS23 | BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 071 (network_specific) | Financial Transaction Request | 90 | 0 |
| BR96_TS24 | BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 071 (network_specific) | Financial Transaction Request | 87 | 0 |
| BR96_TS25 | BUYPASS ATL105 Fleet One Fleet Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 071 (network_specific) | Financial Transaction Request | 95 | 0 |
| BR96_TS26 | BUYPASS ATL105 Fleet One Fleet Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 071 (network_specific) | Financial Transaction Request | 86 | 0 |
| BR96_TS27 | BUYPASS ATL105 Fleet One Fleet Merchandise Return – Manual / Keyed | unconfirmed | yes | single-leg | 7 | 01 | 071 (network_specific) | Financial Transaction Request | 89 | 0 |
| BR96_TS28 | BUYPASS ATL105 Fleet One Fleet Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 071 (network_specific) | Financial Transaction Request | 86 | 0 |
| BR96_TS29 | BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 071 (network_specific) | Financial Transaction Request | 96 | 0 |
| BR96_TS30 | BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 071 (network_specific) | Financial Transaction Request | 87 | 0 |
| BR96_TS31 | BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 071 (network_specific) | Financial Transaction Request | 90 | 0 |
| BR96_TS32 | BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 071 (network_specific) | Financial Transaction Request | 87 | 0 |
| BR96_TS33 | BUYPASS ATL105 Fleet One Fleet Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 071 (network_specific) | Financial Transaction Request | 102 | 0 |
| BR96_TS34 | BUYPASS ATL105 Fleet One Fleet Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 071 (network_specific) | Financial Transaction Request | 93 | 0 |
| BR96_TS35 | BUYPASS ATL105 Fleet One Fleet Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 | 071 (network_specific) | Financial Transaction Request | 97 | 0 |
| BR96_TS36 | BUYPASS ATL105 Fleet One Fleet Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 071 (network_specific) | Financial Transaction Request | 93 | 0 |
| BR96_TS37 | BUYPASS ATL105 Fleet One Fleet Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 071 (network_specific) | Financial Transaction Request | 95 | 0 |
| BR96_TS38 | BUYPASS ATL105 Fleet One Fleet Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 071 (network_specific) | Financial Transaction Request | 86 | 0 |
| BR96_TS39 | BUYPASS ATL105 Fleet One Fleet Merchandise Return – Manual / Keyed | unconfirmed | yes | single-leg | 7 | 01 | 071 (network_specific) | Financial Transaction Request | 89 | 0 |
| BR96_TS40 | BUYPASS ATL105 Fleet One Fleet Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 071 (network_specific) | Financial Transaction Request | 86 | 0 |
| BR96_TS41 | BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 071 (network_specific) | Financial Transaction Request | 96 | 0 |
| BR96_TS42 | BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 071 (network_specific) | Financial Transaction Request | 87 | 0 |
| BR96_TS43 | BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 071 (network_specific) | Financial Transaction Request | 90 | 0 |
| BR96_TS44 | BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 071 (network_specific) | Financial Transaction Request | 87 | 0 |
| BR96_TS45 | BUYPASS ATL105 Fleet One Fleet Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 071 (network_specific) | Financial Transaction Request | 102 | 0 |
| BR96_TS46 | BUYPASS ATL105 Fleet One Fleet Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 071 (network_specific) | Financial Transaction Request | 93 | 0 |
| BR96_TS47 | BUYPASS ATL105 Fleet One Fleet Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 | 071 (network_specific) | Financial Transaction Request | 97 | 0 |
| BR96_TS48 | BUYPASS ATL105 Fleet One Fleet Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 071 (network_specific) | Financial Transaction Request | 93 | 0 |
| BR96_TS49 | BUYPASS ATL105 Fleet One Fleet Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 071 (network_specific) | Financial Transaction Request | 95 | 0 |
| BR96_TS50 | BUYPASS ATL105 Fleet One Fleet Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 071 (network_specific) | Financial Transaction Request | 86 | 0 |
| BR96_TS51 | BUYPASS ATL105 Fleet One Fleet Merchandise Return – Manual / Keyed | unconfirmed | yes | single-leg | 7 | 01 | 071 (network_specific) | Financial Transaction Request | 89 | 0 |
| BR96_TS52 | BUYPASS ATL105 Fleet One Fleet Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 071 (network_specific) | Financial Transaction Request | 86 | 0 |
| BR96_TS53 | BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 071 (network_specific) | Financial Transaction Request | 96 | 0 |
| BR96_TS54 | BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 071 (network_specific) | Financial Transaction Request | 87 | 0 |
| BR96_TS55 | BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 071 (network_specific) | Financial Transaction Request | 90 | 0 |
| BR96_TS56 | BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 071 (network_specific) | Financial Transaction Request | 87 | 0 |
| BR96_TS57 | BUYPASS ATL105 Fleet One Fleet Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 071 (network_specific) | Financial Transaction Request | 102 | 0 |
| BR96_TS58 | BUYPASS ATL105 Fleet One Fleet Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 071 (network_specific) | Financial Transaction Request | 93 | 0 |
| BR96_TS59 | BUYPASS ATL105 Fleet One Fleet Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 | 071 (network_specific) | Financial Transaction Request | 97 | 0 |
| BR96_TS60 | BUYPASS ATL105 Fleet One Fleet Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 071 (network_specific) | Financial Transaction Request | 93 | 0 |
| BR96_TS61 | BUYPASS ATL105 Fleet One Fleet Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 071 (network_specific) | Financial Transaction Request | 95 | 0 |
| BR96_TS62 | BUYPASS ATL105 Fleet One Fleet Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 071 (network_specific) | Financial Transaction Request | 86 | 0 |
| BR96_TS63 | BUYPASS ATL105 Fleet One Fleet Merchandise Return – Manual / Keyed | unconfirmed | yes | single-leg | 7 | 01 | 071 (network_specific) | Financial Transaction Request | 89 | 0 |
| BR96_TS64 | BUYPASS ATL105 Fleet One Fleet Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 071 (network_specific) | Financial Transaction Request | 86 | 0 |
| BR96_TS65 | BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 071 (network_specific) | Financial Transaction Request | 96 | 0 |
| BR96_TS66 | BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 071 (network_specific) | Financial Transaction Request | 87 | 0 |
| BR96_TS67 | BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 071 (network_specific) | Financial Transaction Request | 90 | 0 |
| BR96_TS68 | BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 071 (network_specific) | Financial Transaction Request | 87 | 0 |
| BR96_TS69 | BUYPASS ATL105 Fleet One Fleet Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 071 (network_specific) | Financial Transaction Request | 102 | 0 |
| BR96_TS70 | BUYPASS ATL105 Fleet One Fleet Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 071 (network_specific) | Financial Transaction Request | 93 | 0 |
| BR96_TS71 | BUYPASS ATL105 Fleet One Fleet Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 | 071 (network_specific) | Financial Transaction Request | 97 | 0 |
| BR96_TS72 | BUYPASS ATL105 Fleet One Fleet Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 071 (network_specific) | Financial Transaction Request | 93 | 0 |
| BR96_TS73 | BUYPASS ATL105 Fleet One Fleet Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 071 (network_specific) | Financial Transaction Request | 95 | 0 |
| BR96_TS74 | BUYPASS ATL105 Fleet One Fleet Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 071 (network_specific) | Financial Transaction Request | 86 | 0 |
| BR96_TS75 | BUYPASS ATL105 Fleet One Fleet Merchandise Return – Manual / Keyed | unconfirmed | yes | single-leg | 7 | 01 | 071 (network_specific) | Financial Transaction Request | 89 | 0 |
| BR96_TS76 | BUYPASS ATL105 Fleet One Fleet Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 071 (network_specific) | Financial Transaction Request | 86 | 0 |
| BR96_TS77 | BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 071 (network_specific) | Financial Transaction Request | 96 | 0 |
| BR96_TS78 | BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 071 (network_specific) | Financial Transaction Request | 87 | 0 |
| BR96_TS79 | BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 071 (network_specific) | Financial Transaction Request | 90 | 0 |
| BR96_TS80 | BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 071 (network_specific) | Financial Transaction Request | 87 | 0 |
| BR96_TS81 | BUYPASS ATL105 Fleet One Fleet Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 071 (network_specific) | Financial Transaction Request | 102 | 0 |
| BR96_TS82 | BUYPASS ATL105 Fleet One Fleet Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 071 (network_specific) | Financial Transaction Request | 93 | 0 |
| BR96_TS83 | BUYPASS ATL105 Fleet One Fleet Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 | 071 (network_specific) | Financial Transaction Request | 97 | 0 |
| BR96_TS84 | BUYPASS ATL105 Fleet One Fleet Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 071 (network_specific) | Financial Transaction Request | 93 | 0 |
| BR96_TS85 | BUYPASS ATL105 Fleet One Fleet Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 071 (network_specific) | Financial Transaction Request | 95 | 0 |
| BR96_TS86 | BUYPASS ATL105 Fleet One Fleet Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 071 (network_specific) | Financial Transaction Request | 86 | 0 |
| BR96_TS87 | BUYPASS ATL105 Fleet One Fleet Merchandise Return – Manual / Keyed | unconfirmed | yes | single-leg | 7 | 01 | 071 (network_specific) | Financial Transaction Request | 89 | 0 |
| BR96_TS88 | BUYPASS ATL105 Fleet One Fleet Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 071 (network_specific) | Financial Transaction Request | 86 | 0 |

### Multi-leg flows (follow-on scenarios and pre-authorized variants)

Each leg sends its own category's Transaction Type code for the merchant's terminal (attended POS / customer-activated). Flows the spec does not back are listed separately as BLOCKED.

**BR96_TS1 BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR96_TS2 BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR96_TS3 BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR96_TS4 BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR96_TS13 BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR96_TS14 BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR96_TS15 BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR96_TS16 BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR96_TS21 BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR96_TS22 BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR96_TS23 BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR96_TS24 BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR96_TS29 BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR96_TS30 BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR96_TS31 BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR96_TS32 BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR96_TS41 BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR96_TS42 BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR96_TS43 BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR96_TS44 BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR96_TS53 BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR96_TS54 BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR96_TS55 BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR96_TS56 BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR96_TS65 BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR96_TS66 BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR96_TS67 BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR96_TS68 BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR96_TS77 BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR96_TS78 BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR96_TS79 BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR96_TS80 BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

### Follow-on combinations (flow legs, not scenarios)

Reversal, time-out reversal, cancellation, void of a return and mail/phone reversal are steps of the original transaction's flow test cases (follow_on_leg_combinations.csv).

| Leg | Combination | Status | Usable flows | Blocked |
|---|---|---|---|---|
| BR96_LEG1 | Purchase Reversal – Magnetic Stripe | unconfirmed | 1 | 0 |
| BR96_LEG2 | Purchase Reversal – Contactless Magnetic Stripe | unconfirmed | 1 | 0 |
| BR96_LEG3 | Purchase Reversal – Manual / Keyed | unconfirmed | 1 | 0 |
| BR96_LEG4 | Purchase Reversal – Contactless Mobile Commerce Device | unconfirmed | 1 | 0 |
| BR96_LEG5 | Time-out Reversal – Magnetic Stripe | unconfirmed | 1 | 0 |
| BR96_LEG6 | Time-out Reversal – Contactless Magnetic Stripe | unconfirmed | 1 | 0 |
| BR96_LEG7 | Time-out Reversal – Manual / Keyed | unconfirmed | 1 | 0 |
| BR96_LEG8 | Time-out Reversal – Contactless Mobile Commerce Device | unconfirmed | 1 | 0 |

### Scenarios requiring SME confirmation

The spec neither states nor rules out these pairs; the scenario is kept and flagged.

| ID | Scenario | Open pair(s) |
|---|---|---|
| BR96_TS1 | BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR96_TS2 | BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR96_TS3 | BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR96_TS4 | BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR96_TS5 | BUYPASS ATL105 Fleet One Fleet Authorization Only – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR96_TS6 | BUYPASS ATL105 Fleet One Fleet Authorization Only – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR96_TS7 | BUYPASS ATL105 Fleet One Fleet Authorization Only – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR96_TS8 | BUYPASS ATL105 Fleet One Fleet Authorization Only – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR96_TS9 | BUYPASS ATL105 Fleet One Fleet Merchandise Return – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR96_TS10 | BUYPASS ATL105 Fleet One Fleet Merchandise Return – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR96_TS11 | BUYPASS ATL105 Fleet One Fleet Merchandise Return – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR96_TS12 | BUYPASS ATL105 Fleet One Fleet Merchandise Return – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR96_TS13 | BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR96_TS14 | BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR96_TS15 | BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR96_TS16 | BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR96_TS17 | BUYPASS ATL105 Fleet One Fleet Authorization Only – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR96_TS18 | BUYPASS ATL105 Fleet One Fleet Authorization Only – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR96_TS19 | BUYPASS ATL105 Fleet One Fleet Authorization Only – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR96_TS20 | BUYPASS ATL105 Fleet One Fleet Authorization Only – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR96_TS21 | BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR96_TS22 | BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR96_TS23 | BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR96_TS24 | BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR96_TS25 | BUYPASS ATL105 Fleet One Fleet Merchandise Return – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR96_TS26 | BUYPASS ATL105 Fleet One Fleet Merchandise Return – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR96_TS27 | BUYPASS ATL105 Fleet One Fleet Merchandise Return – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR96_TS28 | BUYPASS ATL105 Fleet One Fleet Merchandise Return – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR96_TS29 | BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR96_TS30 | BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR96_TS31 | BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR96_TS32 | BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR96_TS33 | BUYPASS ATL105 Fleet One Fleet Authorization Only – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR96_TS34 | BUYPASS ATL105 Fleet One Fleet Authorization Only – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR96_TS35 | BUYPASS ATL105 Fleet One Fleet Authorization Only – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR96_TS36 | BUYPASS ATL105 Fleet One Fleet Authorization Only – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR96_TS37 | BUYPASS ATL105 Fleet One Fleet Merchandise Return – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR96_TS38 | BUYPASS ATL105 Fleet One Fleet Merchandise Return – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR96_TS39 | BUYPASS ATL105 Fleet One Fleet Merchandise Return – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR96_TS40 | BUYPASS ATL105 Fleet One Fleet Merchandise Return – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR96_TS41 | BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR96_TS42 | BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR96_TS43 | BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR96_TS44 | BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR96_TS45 | BUYPASS ATL105 Fleet One Fleet Authorization Only – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR96_TS46 | BUYPASS ATL105 Fleet One Fleet Authorization Only – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR96_TS47 | BUYPASS ATL105 Fleet One Fleet Authorization Only – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR96_TS48 | BUYPASS ATL105 Fleet One Fleet Authorization Only – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR96_TS49 | BUYPASS ATL105 Fleet One Fleet Merchandise Return – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR96_TS50 | BUYPASS ATL105 Fleet One Fleet Merchandise Return – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR96_TS51 | BUYPASS ATL105 Fleet One Fleet Merchandise Return – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR96_TS52 | BUYPASS ATL105 Fleet One Fleet Merchandise Return – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR96_TS53 | BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR96_TS54 | BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR96_TS55 | BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR96_TS56 | BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR96_TS57 | BUYPASS ATL105 Fleet One Fleet Authorization Only – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR96_TS58 | BUYPASS ATL105 Fleet One Fleet Authorization Only – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR96_TS59 | BUYPASS ATL105 Fleet One Fleet Authorization Only – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR96_TS60 | BUYPASS ATL105 Fleet One Fleet Authorization Only – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR96_TS61 | BUYPASS ATL105 Fleet One Fleet Merchandise Return – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR96_TS62 | BUYPASS ATL105 Fleet One Fleet Merchandise Return – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR96_TS63 | BUYPASS ATL105 Fleet One Fleet Merchandise Return – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR96_TS64 | BUYPASS ATL105 Fleet One Fleet Merchandise Return – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR96_TS65 | BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR96_TS66 | BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR96_TS67 | BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR96_TS68 | BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR96_TS69 | BUYPASS ATL105 Fleet One Fleet Authorization Only – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR96_TS70 | BUYPASS ATL105 Fleet One Fleet Authorization Only – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR96_TS71 | BUYPASS ATL105 Fleet One Fleet Authorization Only – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR96_TS72 | BUYPASS ATL105 Fleet One Fleet Authorization Only – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR96_TS73 | BUYPASS ATL105 Fleet One Fleet Merchandise Return – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR96_TS74 | BUYPASS ATL105 Fleet One Fleet Merchandise Return – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR96_TS75 | BUYPASS ATL105 Fleet One Fleet Merchandise Return – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR96_TS76 | BUYPASS ATL105 Fleet One Fleet Merchandise Return – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR96_TS77 | BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR96_TS78 | BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR96_TS79 | BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR96_TS80 | BUYPASS ATL105 Fleet One Fleet Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR96_TS81 | BUYPASS ATL105 Fleet One Fleet Authorization Only – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR96_TS82 | BUYPASS ATL105 Fleet One Fleet Authorization Only – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR96_TS83 | BUYPASS ATL105 Fleet One Fleet Authorization Only – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR96_TS84 | BUYPASS ATL105 Fleet One Fleet Authorization Only – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR96_TS85 | BUYPASS ATL105 Fleet One Fleet Merchandise Return – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR96_TS86 | BUYPASS ATL105 Fleet One Fleet Merchandise Return – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR96_TS87 | BUYPASS ATL105 Fleet One Fleet Merchandise Return – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR96_TS88 | BUYPASS ATL105 Fleet One Fleet Merchandise Return – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |

### Excluded combinations (not scenarios)

| Combination | Blocking pair | Evidence |
|---|---|---|
| ATL105 Fleet One Fleet EMV Contact Chip Purchase/Capture | entry_mode EMV_CONTACT (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 Fleet One Fleet EMV Contactless Chip Purchase/Capture | entry_mode EMV_CONTACTLESS (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 Fleet One Fleet Chip Fallback Purchase/Capture | entry_mode EMV_FALLBACK (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 Fleet One Fleet Credential on File Purchase/Capture | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 Fleet One Fleet EMV Contact Chip Mail/Phone Purchase | Fleet One (Fleet) x Mail/Phone Purchase; Mail/Phone Purchase x EMV Contact Chip | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Fleet One Fleet EMV Contactless Chip Mail/Phone Purchase | Fleet One (Fleet) x Mail/Phone Purchase; Mail/Phone Purchase x EMV Contactless Chip | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Fleet One Fleet Magnetic Stripe Mail/Phone Purchase | Fleet One (Fleet) x Mail/Phone Purchase; Mail/Phone Purchase x Magnetic Stripe | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Fleet One Fleet Contactless Magnetic Stripe Mail/Phone Purchase | Fleet One (Fleet) x Mail/Phone Purchase; Mail/Phone Purchase x Contactless Magnetic Stripe | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Fleet One Fleet Manual / Keyed Mail/Phone Purchase | Fleet One (Fleet) x Mail/Phone Purchase | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Chip Fallback Mail/Phone Purchase | Fleet One (Fleet) x Mail/Phone Purchase; Mail/Phone Purchase x Chip Fallback | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Fleet One Fleet Credential on File Mail/Phone Purchase | Fleet One (Fleet) x Mail/Phone Purchase | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Contactless Mobile Commerce Device Mail/Phone Purchase | Fleet One (Fleet) x Mail/Phone Purchase; Mail/Phone Purchase x Contactless Mobile Commerce Device | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Fleet One Fleet EMV Contact Chip Authorization Only | entry_mode EMV_CONTACT (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 Fleet One Fleet EMV Contactless Chip Authorization Only | entry_mode EMV_CONTACTLESS (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 Fleet One Fleet Chip Fallback Authorization Only | entry_mode EMV_FALLBACK (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 Fleet One Fleet Credential on File Authorization Only | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 Fleet One Fleet EMV Contact Chip Mail/Phone Authorization Only | Fleet One (Fleet) x Mail/Phone Authorization Only; Mail/Phone Authorization Only x EMV Contact Chip | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Fleet One Fleet EMV Contactless Chip Mail/Phone Authorization Only | Fleet One (Fleet) x Mail/Phone Authorization Only; Mail/Phone Authorization Only x EMV Contactless Chip | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Fleet One Fleet Magnetic Stripe Mail/Phone Authorization Only | Fleet One (Fleet) x Mail/Phone Authorization Only; Mail/Phone Authorization Only x Magnetic Stripe | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Fleet One Fleet Contactless Magnetic Stripe Mail/Phone Authorization Only | Fleet One (Fleet) x Mail/Phone Authorization Only; Mail/Phone Authorization Only x Contactless Magnetic Stripe | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Fleet One Fleet Manual / Keyed Mail/Phone Authorization Only | Fleet One (Fleet) x Mail/Phone Authorization Only | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Chip Fallback Mail/Phone Authorization Only | Fleet One (Fleet) x Mail/Phone Authorization Only; Mail/Phone Authorization Only x Chip Fallback | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Fleet One Fleet Credential on File Mail/Phone Authorization Only | Fleet One (Fleet) x Mail/Phone Authorization Only | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Contactless Mobile Commerce Device Mail/Phone Authorization Only | Fleet One (Fleet) x Mail/Phone Authorization Only; Mail/Phone Authorization Only x Contactless Mobile Commerce Device | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Fleet One Fleet EMV Contact Chip Merchandise Return | entry_mode EMV_CONTACT (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 Fleet One Fleet EMV Contactless Chip Merchandise Return | entry_mode EMV_CONTACTLESS (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 Fleet One Fleet Chip Fallback Merchandise Return | entry_mode EMV_FALLBACK (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 Fleet One Fleet Credential on File Merchandise Return | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 Fleet One Fleet EMV Contact Chip Void of a Merchandise Return | Fleet One (Fleet) x Void of a Merchandise Return | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet EMV Contactless Chip Void of a Merchandise Return | Fleet One (Fleet) x Void of a Merchandise Return | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Magnetic Stripe Void of a Merchandise Return | Fleet One (Fleet) x Void of a Merchandise Return | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Contactless Magnetic Stripe Void of a Merchandise Return | Fleet One (Fleet) x Void of a Merchandise Return | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Manual / Keyed Void of a Merchandise Return | Fleet One (Fleet) x Void of a Merchandise Return | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Chip Fallback Void of a Merchandise Return | Fleet One (Fleet) x Void of a Merchandise Return | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Credential on File Void of a Merchandise Return | Fleet One (Fleet) x Void of a Merchandise Return | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Contactless Mobile Commerce Device Void of a Merchandise Return | Fleet One (Fleet) x Void of a Merchandise Return | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet EMV Contact Chip Purchase Reversal | entry_mode EMV_CONTACT (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 Fleet One Fleet EMV Contactless Chip Purchase Reversal | entry_mode EMV_CONTACTLESS (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 Fleet One Fleet Chip Fallback Purchase Reversal | entry_mode EMV_FALLBACK (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 Fleet One Fleet Credential on File Purchase Reversal | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 Fleet One Fleet EMV Contact Chip Mail/Phone Reversal | Fleet One (Fleet) x Mail/Phone Reversal; Mail/Phone Reversal x EMV Contact Chip | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Fleet One Fleet EMV Contactless Chip Mail/Phone Reversal | Fleet One (Fleet) x Mail/Phone Reversal; Mail/Phone Reversal x EMV Contactless Chip | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Fleet One Fleet Magnetic Stripe Mail/Phone Reversal | Fleet One (Fleet) x Mail/Phone Reversal; Mail/Phone Reversal x Magnetic Stripe | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Fleet One Fleet Contactless Magnetic Stripe Mail/Phone Reversal | Fleet One (Fleet) x Mail/Phone Reversal; Mail/Phone Reversal x Contactless Magnetic Stripe | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Fleet One Fleet Manual / Keyed Mail/Phone Reversal | Fleet One (Fleet) x Mail/Phone Reversal | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Chip Fallback Mail/Phone Reversal | Fleet One (Fleet) x Mail/Phone Reversal; Mail/Phone Reversal x Chip Fallback | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Fleet One Fleet Credential on File Mail/Phone Reversal | Fleet One (Fleet) x Mail/Phone Reversal | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Contactless Mobile Commerce Device Mail/Phone Reversal | Fleet One (Fleet) x Mail/Phone Reversal; Mail/Phone Reversal x Contactless Mobile Commerce Device | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Fleet One Fleet EMV Contact Chip Time-out Reversal | entry_mode EMV_CONTACT (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 Fleet One Fleet EMV Contactless Chip Time-out Reversal | entry_mode EMV_CONTACTLESS (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 Fleet One Fleet Chip Fallback Time-out Reversal | entry_mode EMV_FALLBACK (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 Fleet One Fleet Credential on File Time-out Reversal | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 Fleet One Fleet EMV Contact Chip Cancellation | Fleet One (Fleet) x Cancellation | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet EMV Contactless Chip Cancellation | Fleet One (Fleet) x Cancellation | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Magnetic Stripe Cancellation | Fleet One (Fleet) x Cancellation | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Contactless Magnetic Stripe Cancellation | Fleet One (Fleet) x Cancellation | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Manual / Keyed Cancellation | Fleet One (Fleet) x Cancellation | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Chip Fallback Cancellation | Fleet One (Fleet) x Cancellation | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Credential on File Cancellation | Fleet One (Fleet) x Cancellation | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Contactless Mobile Commerce Device Cancellation | Fleet One (Fleet) x Cancellation | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet EMV Contact Chip Balance Inquiry | Fleet One (Fleet) x Balance Inquiry | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet EMV Contactless Chip Balance Inquiry | Fleet One (Fleet) x Balance Inquiry | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Magnetic Stripe Balance Inquiry | Fleet One (Fleet) x Balance Inquiry | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Contactless Magnetic Stripe Balance Inquiry | Fleet One (Fleet) x Balance Inquiry | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Manual / Keyed Balance Inquiry | Fleet One (Fleet) x Balance Inquiry | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Chip Fallback Balance Inquiry | Fleet One (Fleet) x Balance Inquiry | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Credential on File Balance Inquiry | Fleet One (Fleet) x Balance Inquiry | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Contactless Mobile Commerce Device Balance Inquiry | Fleet One (Fleet) x Balance Inquiry | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet EMV Contact Chip Account Verification | Fleet One (Fleet) x Account Verification; Account Verification x EMV Contact Chip | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Fleet One Fleet EMV Contactless Chip Account Verification | Fleet One (Fleet) x Account Verification; Account Verification x EMV Contactless Chip | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Fleet One Fleet Magnetic Stripe Account Verification | Fleet One (Fleet) x Account Verification | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Contactless Magnetic Stripe Account Verification | Fleet One (Fleet) x Account Verification | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Manual / Keyed Account Verification | Fleet One (Fleet) x Account Verification | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Chip Fallback Account Verification | Fleet One (Fleet) x Account Verification | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Credential on File Account Verification | Fleet One (Fleet) x Account Verification | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Contactless Mobile Commerce Device Account Verification | Fleet One (Fleet) x Account Verification | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet EMV Contact Chip Token Registration | Fleet One (Fleet) x Token Registration; Token Registration x EMV Contact Chip | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Fleet One Fleet EMV Contactless Chip Token Registration | Fleet One (Fleet) x Token Registration; Token Registration x EMV Contactless Chip | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Fleet One Fleet Magnetic Stripe Token Registration | Fleet One (Fleet) x Token Registration | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Contactless Magnetic Stripe Token Registration | Fleet One (Fleet) x Token Registration | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Manual / Keyed Token Registration | Fleet One (Fleet) x Token Registration | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Chip Fallback Token Registration | Fleet One (Fleet) x Token Registration | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Credential on File Token Registration | Fleet One (Fleet) x Token Registration | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Contactless Mobile Commerce Device Token Registration | Fleet One (Fleet) x Token Registration | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet EMV Contact Chip Activate | Fleet One (Fleet) x Activate; Activate x EMV Contact Chip | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Fleet One Fleet EMV Contactless Chip Activate | Fleet One (Fleet) x Activate; Activate x EMV Contactless Chip | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Fleet One Fleet Magnetic Stripe Activate | Fleet One (Fleet) x Activate | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Contactless Magnetic Stripe Activate | Fleet One (Fleet) x Activate | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Manual / Keyed Activate | Fleet One (Fleet) x Activate | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Chip Fallback Activate | Fleet One (Fleet) x Activate | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Credential on File Activate | Fleet One (Fleet) x Activate | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Contactless Mobile Commerce Device Activate | Fleet One (Fleet) x Activate | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet EMV Contact Chip Deactivate | Fleet One (Fleet) x Deactivate; Deactivate x EMV Contact Chip | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Fleet One Fleet EMV Contactless Chip Deactivate | Fleet One (Fleet) x Deactivate; Deactivate x EMV Contactless Chip | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Fleet One Fleet Magnetic Stripe Deactivate | Fleet One (Fleet) x Deactivate | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Contactless Magnetic Stripe Deactivate | Fleet One (Fleet) x Deactivate | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Manual / Keyed Deactivate | Fleet One (Fleet) x Deactivate | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Chip Fallback Deactivate | Fleet One (Fleet) x Deactivate | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Credential on File Deactivate | Fleet One (Fleet) x Deactivate | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Contactless Mobile Commerce Device Deactivate | Fleet One (Fleet) x Deactivate | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet EMV Contact Chip Balance Merge | Fleet One (Fleet) x Balance Merge; Balance Merge x EMV Contact Chip | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Fleet One Fleet EMV Contactless Chip Balance Merge | Fleet One (Fleet) x Balance Merge; Balance Merge x EMV Contactless Chip | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Fleet One Fleet Magnetic Stripe Balance Merge | Fleet One (Fleet) x Balance Merge | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Contactless Magnetic Stripe Balance Merge | Fleet One (Fleet) x Balance Merge | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Manual / Keyed Balance Merge | Fleet One (Fleet) x Balance Merge | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Chip Fallback Balance Merge | Fleet One (Fleet) x Balance Merge | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Credential on File Balance Merge | Fleet One (Fleet) x Balance Merge | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Contactless Mobile Commerce Device Balance Merge | Fleet One (Fleet) x Balance Merge | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet EMV Contact Chip Replace Card | Fleet One (Fleet) x Replace Card; Replace Card x EMV Contact Chip | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Fleet One Fleet EMV Contactless Chip Replace Card | Fleet One (Fleet) x Replace Card; Replace Card x EMV Contactless Chip | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Fleet One Fleet Magnetic Stripe Replace Card | Fleet One (Fleet) x Replace Card | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Contactless Magnetic Stripe Replace Card | Fleet One (Fleet) x Replace Card | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Manual / Keyed Replace Card | Fleet One (Fleet) x Replace Card | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Chip Fallback Replace Card | Fleet One (Fleet) x Replace Card | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Credential on File Replace Card | Fleet One (Fleet) x Replace Card | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Contactless Mobile Commerce Device Replace Card | Fleet One (Fleet) x Replace Card | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet EMV Contact Chip Recharge Card | Fleet One (Fleet) x Recharge Card; Recharge Card x EMV Contact Chip | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Fleet One Fleet EMV Contactless Chip Recharge Card | Fleet One (Fleet) x Recharge Card; Recharge Card x EMV Contactless Chip | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Fleet One Fleet Magnetic Stripe Recharge Card | Fleet One (Fleet) x Recharge Card | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Contactless Magnetic Stripe Recharge Card | Fleet One (Fleet) x Recharge Card | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Manual / Keyed Recharge Card | Fleet One (Fleet) x Recharge Card | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Chip Fallback Recharge Card | Fleet One (Fleet) x Recharge Card | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Credential on File Recharge Card | Fleet One (Fleet) x Recharge Card | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Contactless Mobile Commerce Device Recharge Card | Fleet One (Fleet) x Recharge Card | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet EMV Contact Chip RBC Loyalty Lookup | Fleet One (Fleet) x RBC Loyalty Lookup; RBC Loyalty Lookup x EMV Contact Chip | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Fleet One Fleet EMV Contactless Chip RBC Loyalty Lookup | Fleet One (Fleet) x RBC Loyalty Lookup; RBC Loyalty Lookup x EMV Contactless Chip | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Fleet One Fleet Magnetic Stripe RBC Loyalty Lookup | Fleet One (Fleet) x RBC Loyalty Lookup | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Contactless Magnetic Stripe RBC Loyalty Lookup | Fleet One (Fleet) x RBC Loyalty Lookup | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Manual / Keyed RBC Loyalty Lookup | Fleet One (Fleet) x RBC Loyalty Lookup | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Chip Fallback RBC Loyalty Lookup | Fleet One (Fleet) x RBC Loyalty Lookup | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Credential on File RBC Loyalty Lookup | Fleet One (Fleet) x RBC Loyalty Lookup | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Contactless Mobile Commerce Device RBC Loyalty Lookup | Fleet One (Fleet) x RBC Loyalty Lookup | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet EMV Contact Chip Loyalty Advice Function | Fleet One (Fleet) x Loyalty Advice Function; Loyalty Advice Function x EMV Contact Chip | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Fleet One Fleet EMV Contactless Chip Loyalty Advice Function | Fleet One (Fleet) x Loyalty Advice Function; Loyalty Advice Function x EMV Contactless Chip | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Fleet One Fleet Magnetic Stripe Loyalty Advice Function | Fleet One (Fleet) x Loyalty Advice Function | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Contactless Magnetic Stripe Loyalty Advice Function | Fleet One (Fleet) x Loyalty Advice Function | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Manual / Keyed Loyalty Advice Function | Fleet One (Fleet) x Loyalty Advice Function | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Chip Fallback Loyalty Advice Function | Fleet One (Fleet) x Loyalty Advice Function | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Credential on File Loyalty Advice Function | Fleet One (Fleet) x Loyalty Advice Function | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |
| ATL105 Fleet One Fleet Contactless Mobile Commerce Device Loyalty Advice Function | Fleet One (Fleet) x Loyalty Advice Function | p.36 "Not in the list: The following transactions are supported for the Fleet One fleet card:" |

### Spec citations behind these scenarios

-  p.513 (Appendix C): "96 Fleet One Fleet"
- SRC-ATL105-PDF-001 p.81 (anchored:A-SALE-PREAUTH-TRACK): "If a Pre-Auth transaction is approved offline, the full track data must be sent. Also if a Sale transaction is approved offline, the full track data must be sent"
- SRC-BUYPASS-PIPS-PDF-001 p.36 (5.1.1. Supported Transactions): "The following transactions are supported for the Fleet One fleet card: ... POS Authorization Only Transaction"
- SRC-BUYPASS-PIPS-PDF-001 p.36 (5.1.1. Supported Transactions): "The following transactions are supported for the Fleet One fleet card: ... POS Purchase/Capture Transaction"

