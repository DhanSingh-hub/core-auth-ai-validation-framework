# Business Requirements - full-atl105

Selection: **platform=BUYPASS, spec=ATL105**. A Business Requirement (BR) is one Platform x Spec x Network x Card Program inside the selection; every spec-evaluated original transaction category x entry mode under it is a Scenario. Follow-on categories are flow legs.

- Dimension mapping status: **candidate** (not SME-approved; built with --allow-unapproved)
- Mapping built from the current knowledge base: **True**
- Validation: **passed**
- Built: 2026-12-10T12:23:21.090507+00:00

| BR | Name | Spec | Scenarios | valid | valid (conditional) | requires SME | multi-leg | with gaps | excluded | supporting rules |
|---|---|---|---|---|---|---|---|---|---|---|
| BR13 | BUYPASS ATL105 ECA/ TeleCheck Service Check | ATL105 2026-5 | 8 | 0 | 0 | 8 | 0 | 0 | 152 | 65 |

## BR13. BUYPASS ATL105 ECA/ TeleCheck Service Check

`BR-0CA61F2D` - status **built**

Programs: Check 8. Transaction categories: 2. Entry modes: 4. Scenarios with a pre-authorized variant: 4.

### Scenarios

| ID | Scenario | Status | SME | Kind | Txn type | Entry mode | Card type | Message | Rules | Gaps |
|---|---|---|---|---|---|---|---|---|---|---|
| BR13_TS1 | BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 046 (network_specific) | ECA/TeleCheck Service Transaction Request | 51 | 0 |
| BR13_TS2 | BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 046 (network_specific) | ECA/TeleCheck Service Transaction Request | 47 | 0 |
| BR13_TS3 | BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 046 (network_specific) | ECA/TeleCheck Service Transaction Request | 51 | 0 |
| BR13_TS4 | BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 046 (network_specific) | ECA/TeleCheck Service Transaction Request | 47 | 0 |
| BR13_TS5 | BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 046 (network_specific) | ECA/TeleCheck Service Transaction Request | 53 | 0 |
| BR13_TS6 | BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 046 (network_specific) | ECA/TeleCheck Service Transaction Request | 49 | 0 |
| BR13_TS7 | BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 | 046 (network_specific) | ECA/TeleCheck Service Transaction Request | 54 | 0 |
| BR13_TS8 | BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 046 (network_specific) | ECA/TeleCheck Service Transaction Request | 49 | 0 |
| BR13_TS9 | BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 046 (network_specific) | ECA/TeleCheck Service Transaction Request | 51 | 0 |
| BR13_TS10 | BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 046 (network_specific) | ECA/TeleCheck Service Transaction Request | 47 | 0 |
| BR13_TS11 | BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 046 (network_specific) | ECA/TeleCheck Service Transaction Request | 51 | 0 |
| BR13_TS12 | BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 046 (network_specific) | ECA/TeleCheck Service Transaction Request | 47 | 0 |
| BR13_TS13 | BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 046 (network_specific) | ECA/TeleCheck Service Transaction Request | 53 | 0 |
| BR13_TS14 | BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 046 (network_specific) | ECA/TeleCheck Service Transaction Request | 49 | 0 |
| BR13_TS15 | BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 | 046 (network_specific) | ECA/TeleCheck Service Transaction Request | 54 | 0 |
| BR13_TS16 | BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 046 (network_specific) | ECA/TeleCheck Service Transaction Request | 49 | 0 |
| BR13_TS17 | BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 046 (network_specific) | ECA/TeleCheck Service Transaction Request | 51 | 0 |
| BR13_TS18 | BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 046 (network_specific) | ECA/TeleCheck Service Transaction Request | 47 | 0 |
| BR13_TS19 | BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 046 (network_specific) | ECA/TeleCheck Service Transaction Request | 51 | 0 |
| BR13_TS20 | BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 046 (network_specific) | ECA/TeleCheck Service Transaction Request | 47 | 0 |
| BR13_TS21 | BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 046 (network_specific) | ECA/TeleCheck Service Transaction Request | 51 | 0 |
| BR13_TS22 | BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 046 (network_specific) | ECA/TeleCheck Service Transaction Request | 47 | 0 |
| BR13_TS23 | BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 046 (network_specific) | ECA/TeleCheck Service Transaction Request | 51 | 0 |
| BR13_TS24 | BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 046 (network_specific) | ECA/TeleCheck Service Transaction Request | 47 | 0 |
| BR13_TS25 | BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 046 (network_specific) | ECA/TeleCheck Service Transaction Request | 53 | 0 |
| BR13_TS26 | BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 046 (network_specific) | ECA/TeleCheck Service Transaction Request | 49 | 0 |
| BR13_TS27 | BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 | 046 (network_specific) | ECA/TeleCheck Service Transaction Request | 54 | 0 |
| BR13_TS28 | BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 046 (network_specific) | ECA/TeleCheck Service Transaction Request | 49 | 0 |
| BR13_TS29 | BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 046 (network_specific) | ECA/TeleCheck Service Transaction Request | 51 | 0 |
| BR13_TS30 | BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 046 (network_specific) | ECA/TeleCheck Service Transaction Request | 47 | 0 |
| BR13_TS31 | BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 046 (network_specific) | ECA/TeleCheck Service Transaction Request | 51 | 0 |
| BR13_TS32 | BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 046 (network_specific) | ECA/TeleCheck Service Transaction Request | 47 | 0 |
| BR13_TS33 | BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 046 (network_specific) | ECA/TeleCheck Service Transaction Request | 53 | 0 |
| BR13_TS34 | BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 046 (network_specific) | ECA/TeleCheck Service Transaction Request | 49 | 0 |
| BR13_TS35 | BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 | 046 (network_specific) | ECA/TeleCheck Service Transaction Request | 54 | 0 |
| BR13_TS36 | BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 046 (network_specific) | ECA/TeleCheck Service Transaction Request | 49 | 0 |
| BR13_TS37 | BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 046 (network_specific) | ECA/TeleCheck Service Transaction Request | 51 | 0 |
| BR13_TS38 | BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 046 (network_specific) | ECA/TeleCheck Service Transaction Request | 47 | 0 |
| BR13_TS39 | BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 046 (network_specific) | ECA/TeleCheck Service Transaction Request | 51 | 0 |
| BR13_TS40 | BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 046 (network_specific) | ECA/TeleCheck Service Transaction Request | 47 | 0 |
| BR13_TS41 | BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 046 (network_specific) | ECA/TeleCheck Service Transaction Request | 53 | 0 |
| BR13_TS42 | BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 046 (network_specific) | ECA/TeleCheck Service Transaction Request | 49 | 0 |
| BR13_TS43 | BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 | 046 (network_specific) | ECA/TeleCheck Service Transaction Request | 54 | 0 |
| BR13_TS44 | BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 046 (network_specific) | ECA/TeleCheck Service Transaction Request | 49 | 0 |
| BR13_TS45 | BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 046 (network_specific) | ECA/TeleCheck Service Transaction Request | 51 | 0 |
| BR13_TS46 | BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 046 (network_specific) | ECA/TeleCheck Service Transaction Request | 47 | 0 |
| BR13_TS47 | BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 046 (network_specific) | ECA/TeleCheck Service Transaction Request | 51 | 0 |
| BR13_TS48 | BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 046 (network_specific) | ECA/TeleCheck Service Transaction Request | 47 | 0 |
| BR13_TS49 | BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 046 (network_specific) | ECA/TeleCheck Service Transaction Request | 53 | 0 |
| BR13_TS50 | BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 046 (network_specific) | ECA/TeleCheck Service Transaction Request | 49 | 0 |
| BR13_TS51 | BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 | 046 (network_specific) | ECA/TeleCheck Service Transaction Request | 54 | 0 |
| BR13_TS52 | BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 046 (network_specific) | ECA/TeleCheck Service Transaction Request | 49 | 0 |
| BR13_TS53 | BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 | 046 (network_specific) | ECA/TeleCheck Service Transaction Request | 51 | 0 |
| BR13_TS54 | BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 | 046 (network_specific) | ECA/TeleCheck Service Transaction Request | 47 | 0 |
| BR13_TS55 | BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 | 046 (network_specific) | ECA/TeleCheck Service Transaction Request | 51 | 0 |
| BR13_TS56 | BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 | 046 (network_specific) | ECA/TeleCheck Service Transaction Request | 47 | 0 |
| BR13_TS57 | BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 | 046 (network_specific) | ECA/TeleCheck Service Transaction Request | 53 | 0 |
| BR13_TS58 | BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 | 046 (network_specific) | ECA/TeleCheck Service Transaction Request | 49 | 0 |
| BR13_TS59 | BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 | 046 (network_specific) | ECA/TeleCheck Service Transaction Request | 54 | 0 |
| BR13_TS60 | BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 | 046 (network_specific) | ECA/TeleCheck Service Transaction Request | 49 | 0 |

### Multi-leg flows (follow-on scenarios and pre-authorized variants)

Each leg sends its own category's Transaction Type code for the merchant's terminal (attended POS / customer-activated). Flows the spec does not back are listed separately as BLOCKED.

**BR13_TS1 BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message ECA/TeleCheck Service Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message ECA/TeleCheck Service Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR13_TS2 BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message ECA/TeleCheck Service Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message ECA/TeleCheck Service Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR13_TS3 BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message ECA/TeleCheck Service Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message ECA/TeleCheck Service Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR13_TS4 BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message ECA/TeleCheck Service Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message ECA/TeleCheck Service Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR13_TS9 BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message ECA/TeleCheck Service Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message ECA/TeleCheck Service Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR13_TS10 BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message ECA/TeleCheck Service Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message ECA/TeleCheck Service Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR13_TS11 BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message ECA/TeleCheck Service Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message ECA/TeleCheck Service Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR13_TS12 BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message ECA/TeleCheck Service Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message ECA/TeleCheck Service Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR13_TS17 BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message ECA/TeleCheck Service Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message ECA/TeleCheck Service Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR13_TS18 BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message ECA/TeleCheck Service Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message ECA/TeleCheck Service Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR13_TS19 BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message ECA/TeleCheck Service Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message ECA/TeleCheck Service Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR13_TS20 BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message ECA/TeleCheck Service Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message ECA/TeleCheck Service Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR13_TS21 BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message ECA/TeleCheck Service Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message ECA/TeleCheck Service Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR13_TS22 BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message ECA/TeleCheck Service Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message ECA/TeleCheck Service Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR13_TS23 BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message ECA/TeleCheck Service Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message ECA/TeleCheck Service Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR13_TS24 BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message ECA/TeleCheck Service Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message ECA/TeleCheck Service Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR13_TS29 BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message ECA/TeleCheck Service Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message ECA/TeleCheck Service Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR13_TS30 BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message ECA/TeleCheck Service Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message ECA/TeleCheck Service Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR13_TS31 BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message ECA/TeleCheck Service Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message ECA/TeleCheck Service Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR13_TS32 BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message ECA/TeleCheck Service Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message ECA/TeleCheck Service Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR13_TS37 BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message ECA/TeleCheck Service Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message ECA/TeleCheck Service Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR13_TS38 BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message ECA/TeleCheck Service Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message ECA/TeleCheck Service Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR13_TS39 BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message ECA/TeleCheck Service Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message ECA/TeleCheck Service Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR13_TS40 BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message ECA/TeleCheck Service Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message ECA/TeleCheck Service Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR13_TS45 BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message ECA/TeleCheck Service Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message ECA/TeleCheck Service Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR13_TS46 BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message ECA/TeleCheck Service Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message ECA/TeleCheck Service Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR13_TS47 BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message ECA/TeleCheck Service Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message ECA/TeleCheck Service Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR13_TS48 BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message ECA/TeleCheck Service Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message ECA/TeleCheck Service Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR13_TS53 BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message ECA/TeleCheck Service Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message ECA/TeleCheck Service Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR13_TS54 BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message ECA/TeleCheck Service Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message ECA/TeleCheck Service Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR13_TS55 BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message ECA/TeleCheck Service Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message ECA/TeleCheck Service Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR13_TS56 BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message ECA/TeleCheck Service Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message ECA/TeleCheck Service Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

### Scenarios requiring SME confirmation

The spec neither states nor rules out these pairs; the scenario is kept and flagged.

| ID | Scenario | Open pair(s) |
|---|---|---|
| BR13_TS1 | BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR13_TS2 | BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR13_TS3 | BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR13_TS4 | BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR13_TS5 | BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR13_TS6 | BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR13_TS7 | BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR13_TS8 | BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR13_TS9 | BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR13_TS10 | BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR13_TS11 | BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR13_TS12 | BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR13_TS13 | BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR13_TS14 | BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR13_TS15 | BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR13_TS16 | BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR13_TS17 | BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR13_TS18 | BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR13_TS19 | BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR13_TS20 | BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR13_TS21 | BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR13_TS22 | BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR13_TS23 | BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR13_TS24 | BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR13_TS25 | BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR13_TS26 | BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR13_TS27 | BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR13_TS28 | BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR13_TS29 | BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR13_TS30 | BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR13_TS31 | BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR13_TS32 | BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR13_TS33 | BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR13_TS34 | BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR13_TS35 | BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR13_TS36 | BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR13_TS37 | BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR13_TS38 | BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR13_TS39 | BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR13_TS40 | BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR13_TS41 | BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR13_TS42 | BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR13_TS43 | BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR13_TS44 | BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR13_TS45 | BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR13_TS46 | BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR13_TS47 | BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR13_TS48 | BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR13_TS49 | BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR13_TS50 | BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR13_TS51 | BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR13_TS52 | BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR13_TS53 | BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR13_TS54 | BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR13_TS55 | BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR13_TS56 | BUYPASS ATL105 ECA/ TeleCheck Service Check Purchase/Capture – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR13_TS57 | BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode |
| BR13_TS58 | BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Magnetic Stripe | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR13_TS59 | BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Manual / Keyed | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |
| BR13_TS60 | BUYPASS ATL105 ECA/ TeleCheck Service Check Authorization Only – Contactless Mobile Commerce Device | program-txn_category, program-entry_mode, network-txn_category, network-entry_mode, txn_category-entry_mode |

### Excluded combinations (not scenarios)

| Combination | Blocking pair | Evidence |
|---|---|---|
| ATL105 ECA/ TeleCheck Service Check EMV Contact Chip Purchase/Capture | entry_mode EMV_CONTACT (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 ECA/ TeleCheck Service Check EMV Contactless Chip Purchase/Capture | entry_mode EMV_CONTACTLESS (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 ECA/ TeleCheck Service Check Chip Fallback Purchase/Capture | entry_mode EMV_FALLBACK (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 ECA/ TeleCheck Service Check Credential on File Purchase/Capture | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 ECA/ TeleCheck Service Check EMV Contact Chip Mail/Phone Purchase | Check x Mail/Phone Purchase; Mail/Phone Purchase x EMV Contact Chip | p.132 "Not in the list: The following transaction is supported for check processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 ECA/ TeleCheck Service Check EMV Contactless Chip Mail/Phone Purchase | Check x Mail/Phone Purchase; Mail/Phone Purchase x EMV Contactless Chip | p.132 "Not in the list: The following transaction is supported for check processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 ECA/ TeleCheck Service Check Magnetic Stripe Mail/Phone Purchase | Check x Mail/Phone Purchase; Mail/Phone Purchase x Magnetic Stripe | p.132 "Not in the list: The following transaction is supported for check processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 ECA/ TeleCheck Service Check Contactless Magnetic Stripe Mail/Phone Purchase | Check x Mail/Phone Purchase; Mail/Phone Purchase x Contactless Magnetic Stripe | p.132 "Not in the list: The following transaction is supported for check processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 ECA/ TeleCheck Service Check Manual / Keyed Mail/Phone Purchase | Check x Mail/Phone Purchase | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Chip Fallback Mail/Phone Purchase | Check x Mail/Phone Purchase; Mail/Phone Purchase x Chip Fallback | p.132 "Not in the list: The following transaction is supported for check processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 ECA/ TeleCheck Service Check Credential on File Mail/Phone Purchase | Check x Mail/Phone Purchase | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Contactless Mobile Commerce Device Mail/Phone Purchase | Check x Mail/Phone Purchase; Mail/Phone Purchase x Contactless Mobile Commerce Device | p.132 "Not in the list: The following transaction is supported for check processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 ECA/ TeleCheck Service Check EMV Contact Chip Authorization Only | entry_mode EMV_CONTACT (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 ECA/ TeleCheck Service Check EMV Contactless Chip Authorization Only | entry_mode EMV_CONTACTLESS (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 ECA/ TeleCheck Service Check Chip Fallback Authorization Only | entry_mode EMV_FALLBACK (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 ECA/ TeleCheck Service Check Credential on File Authorization Only | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 ECA/ TeleCheck Service Check EMV Contact Chip Mail/Phone Authorization Only | Check x Mail/Phone Authorization Only; Mail/Phone Authorization Only x EMV Contact Chip | p.132 "Not in the list: The following transaction is supported for check processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 ECA/ TeleCheck Service Check EMV Contactless Chip Mail/Phone Authorization Only | Check x Mail/Phone Authorization Only; Mail/Phone Authorization Only x EMV Contactless Chip | p.132 "Not in the list: The following transaction is supported for check processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 ECA/ TeleCheck Service Check Magnetic Stripe Mail/Phone Authorization Only | Check x Mail/Phone Authorization Only; Mail/Phone Authorization Only x Magnetic Stripe | p.132 "Not in the list: The following transaction is supported for check processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 ECA/ TeleCheck Service Check Contactless Magnetic Stripe Mail/Phone Authorization Only | Check x Mail/Phone Authorization Only; Mail/Phone Authorization Only x Contactless Magnetic Stripe | p.132 "Not in the list: The following transaction is supported for check processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 ECA/ TeleCheck Service Check Manual / Keyed Mail/Phone Authorization Only | Check x Mail/Phone Authorization Only | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Chip Fallback Mail/Phone Authorization Only | Check x Mail/Phone Authorization Only; Mail/Phone Authorization Only x Chip Fallback | p.132 "Not in the list: The following transaction is supported for check processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 ECA/ TeleCheck Service Check Credential on File Mail/Phone Authorization Only | Check x Mail/Phone Authorization Only | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Contactless Mobile Commerce Device Mail/Phone Authorization Only | Check x Mail/Phone Authorization Only; Mail/Phone Authorization Only x Contactless Mobile Commerce Device | p.132 "Not in the list: The following transaction is supported for check processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 ECA/ TeleCheck Service Check EMV Contact Chip Merchandise Return | Check x Merchandise Return | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check EMV Contactless Chip Merchandise Return | Check x Merchandise Return | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Magnetic Stripe Merchandise Return | Check x Merchandise Return | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Contactless Magnetic Stripe Merchandise Return | Check x Merchandise Return | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Manual / Keyed Merchandise Return | Check x Merchandise Return | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Chip Fallback Merchandise Return | Check x Merchandise Return | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Credential on File Merchandise Return | Check x Merchandise Return | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Contactless Mobile Commerce Device Merchandise Return | Check x Merchandise Return | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check EMV Contact Chip Void of a Merchandise Return | Check x Void of a Merchandise Return | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check EMV Contactless Chip Void of a Merchandise Return | Check x Void of a Merchandise Return | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Magnetic Stripe Void of a Merchandise Return | Check x Void of a Merchandise Return | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Contactless Magnetic Stripe Void of a Merchandise Return | Check x Void of a Merchandise Return | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Manual / Keyed Void of a Merchandise Return | Check x Void of a Merchandise Return | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Chip Fallback Void of a Merchandise Return | Check x Void of a Merchandise Return | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Credential on File Void of a Merchandise Return | Check x Void of a Merchandise Return | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Contactless Mobile Commerce Device Void of a Merchandise Return | Check x Void of a Merchandise Return | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check EMV Contact Chip Purchase Reversal | Check x Purchase Reversal | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check EMV Contactless Chip Purchase Reversal | Check x Purchase Reversal | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Magnetic Stripe Purchase Reversal | Check x Purchase Reversal | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Contactless Magnetic Stripe Purchase Reversal | Check x Purchase Reversal | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Manual / Keyed Purchase Reversal | Check x Purchase Reversal | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Chip Fallback Purchase Reversal | Check x Purchase Reversal | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Credential on File Purchase Reversal | Check x Purchase Reversal | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Contactless Mobile Commerce Device Purchase Reversal | Check x Purchase Reversal | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check EMV Contact Chip Mail/Phone Reversal | Check x Mail/Phone Reversal; Mail/Phone Reversal x EMV Contact Chip | p.132 "Not in the list: The following transaction is supported for check processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 ECA/ TeleCheck Service Check EMV Contactless Chip Mail/Phone Reversal | Check x Mail/Phone Reversal; Mail/Phone Reversal x EMV Contactless Chip | p.132 "Not in the list: The following transaction is supported for check processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 ECA/ TeleCheck Service Check Magnetic Stripe Mail/Phone Reversal | Check x Mail/Phone Reversal; Mail/Phone Reversal x Magnetic Stripe | p.132 "Not in the list: The following transaction is supported for check processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 ECA/ TeleCheck Service Check Contactless Magnetic Stripe Mail/Phone Reversal | Check x Mail/Phone Reversal; Mail/Phone Reversal x Contactless Magnetic Stripe | p.132 "Not in the list: The following transaction is supported for check processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 ECA/ TeleCheck Service Check Manual / Keyed Mail/Phone Reversal | Check x Mail/Phone Reversal | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Chip Fallback Mail/Phone Reversal | Check x Mail/Phone Reversal; Mail/Phone Reversal x Chip Fallback | p.132 "Not in the list: The following transaction is supported for check processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 ECA/ TeleCheck Service Check Credential on File Mail/Phone Reversal | Check x Mail/Phone Reversal | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Contactless Mobile Commerce Device Mail/Phone Reversal | Check x Mail/Phone Reversal; Mail/Phone Reversal x Contactless Mobile Commerce Device | p.132 "Not in the list: The following transaction is supported for check processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 ECA/ TeleCheck Service Check EMV Contact Chip Time-out Reversal | Check x Time-out Reversal | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check EMV Contactless Chip Time-out Reversal | Check x Time-out Reversal | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Magnetic Stripe Time-out Reversal | Check x Time-out Reversal | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Contactless Magnetic Stripe Time-out Reversal | Check x Time-out Reversal | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Manual / Keyed Time-out Reversal | Check x Time-out Reversal | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Chip Fallback Time-out Reversal | Check x Time-out Reversal | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Credential on File Time-out Reversal | Check x Time-out Reversal | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Contactless Mobile Commerce Device Time-out Reversal | Check x Time-out Reversal | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check EMV Contact Chip Cancellation | Check x Cancellation | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check EMV Contactless Chip Cancellation | Check x Cancellation | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Magnetic Stripe Cancellation | Check x Cancellation | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Contactless Magnetic Stripe Cancellation | Check x Cancellation | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Manual / Keyed Cancellation | Check x Cancellation | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Chip Fallback Cancellation | Check x Cancellation | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Credential on File Cancellation | Check x Cancellation | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Contactless Mobile Commerce Device Cancellation | Check x Cancellation | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check EMV Contact Chip Balance Inquiry | Check x Balance Inquiry | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check EMV Contactless Chip Balance Inquiry | Check x Balance Inquiry | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Magnetic Stripe Balance Inquiry | Check x Balance Inquiry | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Contactless Magnetic Stripe Balance Inquiry | Check x Balance Inquiry | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Manual / Keyed Balance Inquiry | Check x Balance Inquiry | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Chip Fallback Balance Inquiry | Check x Balance Inquiry | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Credential on File Balance Inquiry | Check x Balance Inquiry | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Contactless Mobile Commerce Device Balance Inquiry | Check x Balance Inquiry | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check EMV Contact Chip Account Verification | Check x Account Verification; Account Verification x EMV Contact Chip | p.132 "Not in the list: The following transaction is supported for check processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 ECA/ TeleCheck Service Check EMV Contactless Chip Account Verification | Check x Account Verification; Account Verification x EMV Contactless Chip | p.132 "Not in the list: The following transaction is supported for check processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 ECA/ TeleCheck Service Check Magnetic Stripe Account Verification | Check x Account Verification | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Contactless Magnetic Stripe Account Verification | Check x Account Verification | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Manual / Keyed Account Verification | Check x Account Verification | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Chip Fallback Account Verification | Check x Account Verification | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Credential on File Account Verification | Check x Account Verification | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Contactless Mobile Commerce Device Account Verification | Check x Account Verification | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check EMV Contact Chip Token Registration | Check x Token Registration; Token Registration x EMV Contact Chip | p.132 "Not in the list: The following transaction is supported for check processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 ECA/ TeleCheck Service Check EMV Contactless Chip Token Registration | Check x Token Registration; Token Registration x EMV Contactless Chip | p.132 "Not in the list: The following transaction is supported for check processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 ECA/ TeleCheck Service Check Magnetic Stripe Token Registration | Check x Token Registration | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Contactless Magnetic Stripe Token Registration | Check x Token Registration | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Manual / Keyed Token Registration | Check x Token Registration | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Chip Fallback Token Registration | Check x Token Registration | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Credential on File Token Registration | Check x Token Registration | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Contactless Mobile Commerce Device Token Registration | Check x Token Registration | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check EMV Contact Chip Activate | Check x Activate; Activate x EMV Contact Chip | p.132 "Not in the list: The following transaction is supported for check processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 ECA/ TeleCheck Service Check EMV Contactless Chip Activate | Check x Activate; Activate x EMV Contactless Chip | p.132 "Not in the list: The following transaction is supported for check processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 ECA/ TeleCheck Service Check Magnetic Stripe Activate | Check x Activate | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Contactless Magnetic Stripe Activate | Check x Activate | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Manual / Keyed Activate | Check x Activate | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Chip Fallback Activate | Check x Activate | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Credential on File Activate | Check x Activate | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Contactless Mobile Commerce Device Activate | Check x Activate | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check EMV Contact Chip Deactivate | Check x Deactivate; Deactivate x EMV Contact Chip | p.132 "Not in the list: The following transaction is supported for check processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 ECA/ TeleCheck Service Check EMV Contactless Chip Deactivate | Check x Deactivate; Deactivate x EMV Contactless Chip | p.132 "Not in the list: The following transaction is supported for check processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 ECA/ TeleCheck Service Check Magnetic Stripe Deactivate | Check x Deactivate | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Contactless Magnetic Stripe Deactivate | Check x Deactivate | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Manual / Keyed Deactivate | Check x Deactivate | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Chip Fallback Deactivate | Check x Deactivate | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Credential on File Deactivate | Check x Deactivate | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Contactless Mobile Commerce Device Deactivate | Check x Deactivate | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check EMV Contact Chip Balance Merge | Check x Balance Merge; Balance Merge x EMV Contact Chip | p.132 "Not in the list: The following transaction is supported for check processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 ECA/ TeleCheck Service Check EMV Contactless Chip Balance Merge | Check x Balance Merge; Balance Merge x EMV Contactless Chip | p.132 "Not in the list: The following transaction is supported for check processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 ECA/ TeleCheck Service Check Magnetic Stripe Balance Merge | Check x Balance Merge | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Contactless Magnetic Stripe Balance Merge | Check x Balance Merge | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Manual / Keyed Balance Merge | Check x Balance Merge | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Chip Fallback Balance Merge | Check x Balance Merge | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Credential on File Balance Merge | Check x Balance Merge | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Contactless Mobile Commerce Device Balance Merge | Check x Balance Merge | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check EMV Contact Chip Replace Card | Check x Replace Card; Replace Card x EMV Contact Chip | p.132 "Not in the list: The following transaction is supported for check processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 ECA/ TeleCheck Service Check EMV Contactless Chip Replace Card | Check x Replace Card; Replace Card x EMV Contactless Chip | p.132 "Not in the list: The following transaction is supported for check processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 ECA/ TeleCheck Service Check Magnetic Stripe Replace Card | Check x Replace Card | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Contactless Magnetic Stripe Replace Card | Check x Replace Card | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Manual / Keyed Replace Card | Check x Replace Card | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Chip Fallback Replace Card | Check x Replace Card | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Credential on File Replace Card | Check x Replace Card | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Contactless Mobile Commerce Device Replace Card | Check x Replace Card | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check EMV Contact Chip Recharge Card | Check x Recharge Card; Recharge Card x EMV Contact Chip | p.132 "Not in the list: The following transaction is supported for check processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 ECA/ TeleCheck Service Check EMV Contactless Chip Recharge Card | Check x Recharge Card; Recharge Card x EMV Contactless Chip | p.132 "Not in the list: The following transaction is supported for check processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 ECA/ TeleCheck Service Check Magnetic Stripe Recharge Card | Check x Recharge Card | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Contactless Magnetic Stripe Recharge Card | Check x Recharge Card | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Manual / Keyed Recharge Card | Check x Recharge Card | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Chip Fallback Recharge Card | Check x Recharge Card | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Credential on File Recharge Card | Check x Recharge Card | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Contactless Mobile Commerce Device Recharge Card | Check x Recharge Card | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check EMV Contact Chip RBC Loyalty Lookup | Check x RBC Loyalty Lookup; RBC Loyalty Lookup x EMV Contact Chip | p.132 "Not in the list: The following transaction is supported for check processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 ECA/ TeleCheck Service Check EMV Contactless Chip RBC Loyalty Lookup | Check x RBC Loyalty Lookup; RBC Loyalty Lookup x EMV Contactless Chip | p.132 "Not in the list: The following transaction is supported for check processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 ECA/ TeleCheck Service Check Magnetic Stripe RBC Loyalty Lookup | Check x RBC Loyalty Lookup | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Contactless Magnetic Stripe RBC Loyalty Lookup | Check x RBC Loyalty Lookup | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Manual / Keyed RBC Loyalty Lookup | Check x RBC Loyalty Lookup | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Chip Fallback RBC Loyalty Lookup | Check x RBC Loyalty Lookup | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Credential on File RBC Loyalty Lookup | Check x RBC Loyalty Lookup | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Contactless Mobile Commerce Device RBC Loyalty Lookup | Check x RBC Loyalty Lookup | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check EMV Contact Chip Loyalty Advice Function | Check x Loyalty Advice Function; Loyalty Advice Function x EMV Contact Chip | p.132 "Not in the list: The following transaction is supported for check processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 ECA/ TeleCheck Service Check EMV Contactless Chip Loyalty Advice Function | Check x Loyalty Advice Function; Loyalty Advice Function x EMV Contactless Chip | p.132 "Not in the list: The following transaction is supported for check processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 ECA/ TeleCheck Service Check Magnetic Stripe Loyalty Advice Function | Check x Loyalty Advice Function | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Contactless Magnetic Stripe Loyalty Advice Function | Check x Loyalty Advice Function | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Manual / Keyed Loyalty Advice Function | Check x Loyalty Advice Function | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Chip Fallback Loyalty Advice Function | Check x Loyalty Advice Function | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Credential on File Loyalty Advice Function | Check x Loyalty Advice Function | p.132 "Not in the list: The following transaction is supported for check processing:" |
| ATL105 ECA/ TeleCheck Service Check Contactless Mobile Commerce Device Loyalty Advice Function | Check x Loyalty Advice Function | p.132 "Not in the list: The following transaction is supported for check processing:" |

### Spec citations behind these scenarios

-  p.511 (Appendix C): "09 ECA/ TeleCheck Service Check"
- SRC-ATL105-PDF-001 p.81 (anchored:A-SALE-PREAUTH-TRACK): "If a Pre-Auth transaction is approved offline, the full track data must be sent. Also if a Sale transaction is approved offline, the full track data must be sent"
- SRC-ATL105-PDF-001 p.132 (10.8.2 Supported Transaction Types): "The following transaction is supported for check processing: ... Purchase"
- SRC-BUYPASS-PIPS-PDF-001 p.133 (13.1.1. Supported Transactions): "The following transaction is supported for Check processing (Card Type 096): ... POS Authorization Only Transaction"

