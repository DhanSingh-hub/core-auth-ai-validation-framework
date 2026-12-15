# Business Requirements - regen-star-signature-debit-signature-debit

Selection: **platform=BUYPASS, spec=ATL105, network=STAR_SIGNATURE_DEBIT, program=SIGNATURE_DEBIT**. A Business Requirement (BR) is one Platform x Spec x Network x Card Program inside the selection; every spec-evaluated original transaction category x entry mode under it is a Scenario. Follow-on categories are flow legs.

- Dimension mapping status: **candidate** (not SME-approved; built with --allow-unapproved)
- Mapping built from the current knowledge base: **True**
- Validation: **passed**
- Built: 2026-12-11T16:11:01.162978+00:00

| BR | Name | Spec | Scenarios | valid | valid (conditional) | requires SME | multi-leg | with gaps | excluded | supporting rules |
|---|---|---|---|---|---|---|---|---|---|---|
| BR1 | BUYPASS ATL105 STAR Signature Debit Signature Debit | ATL105 2026-5 | 14 | 0 | 0 | 14 | 0 | 14 | 133 | 167 |

## BR1. BUYPASS ATL105 STAR Signature Debit Signature Debit

`BR-11A9A258` - status **built**

Programs: Signature Debit 14. Transaction categories: 2. Entry modes: 7. Scenarios with a pre-authorized variant: 7.

### Scenarios

| ID | Scenario | Status | SME | Kind | Txn type | Entry mode | Card type | Message | Rules | Gaps |
|---|---|---|---|---|---|---|---|---|---|---|
| BR1_TS1 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 05, 95 |  (awaiting_sme) | EMV Financial Transaction Request | 134 | 1 |
| BR1_TS2 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 07, 86 |  (awaiting_sme) | EMV Financial Transaction Request | 108 | 1 |
| BR1_TS3 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 |  (awaiting_sme) | Financial Transaction Request | 34 | 1 |
| BR1_TS4 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 |  (awaiting_sme) | Financial Transaction Request | 30 | 1 |
| BR1_TS5 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 |  (awaiting_sme) | Financial Transaction Request | 31 | 1 |
| BR1_TS6 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 79, 80 |  (awaiting_sme) | Financial Transaction Request | 46 | 1 |
| BR1_TS7 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 |  (awaiting_sme) | Financial Transaction Request | 30 | 1 |
| BR1_TS8 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contact Chip | unconfirmed | yes | single-leg | 3, 5 | 05, 95 |  (awaiting_sme) | EMV Financial Transaction Request | 137 | 1 |
| BR1_TS9 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contactless Chip | unconfirmed | yes | single-leg | 3, 5 | 07, 86 |  (awaiting_sme) | EMV Financial Transaction Request | 113 | 1 |
| BR1_TS10 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 |  (awaiting_sme) | Financial Transaction Request | 38 | 1 |
| BR1_TS11 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 |  (awaiting_sme) | Financial Transaction Request | 34 | 1 |
| BR1_TS12 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 |  (awaiting_sme) | Financial Transaction Request | 36 | 1 |
| BR1_TS13 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Chip Fallback | unconfirmed | yes | single-leg | 3, 5 | 79, 80 |  (awaiting_sme) | Financial Transaction Request | 50 | 1 |
| BR1_TS14 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 |  (awaiting_sme) | Financial Transaction Request | 34 | 1 |
| BR1_TS15 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 05, 95 |  (awaiting_sme) | EMV Financial Transaction Request | 134 | 1 |
| BR1_TS16 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 07, 86 |  (awaiting_sme) | EMV Financial Transaction Request | 108 | 1 |
| BR1_TS17 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 |  (awaiting_sme) | Financial Transaction Request | 34 | 1 |
| BR1_TS18 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 |  (awaiting_sme) | Financial Transaction Request | 30 | 1 |
| BR1_TS19 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 |  (awaiting_sme) | Financial Transaction Request | 31 | 1 |
| BR1_TS20 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 79, 80 |  (awaiting_sme) | Financial Transaction Request | 46 | 1 |
| BR1_TS21 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 |  (awaiting_sme) | Financial Transaction Request | 30 | 1 |
| BR1_TS22 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contact Chip | unconfirmed | yes | single-leg | 3, 5 | 05, 95 |  (awaiting_sme) | EMV Financial Transaction Request | 137 | 1 |
| BR1_TS23 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contactless Chip | unconfirmed | yes | single-leg | 3, 5 | 07, 86 |  (awaiting_sme) | EMV Financial Transaction Request | 113 | 1 |
| BR1_TS24 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 |  (awaiting_sme) | Financial Transaction Request | 38 | 1 |
| BR1_TS25 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 |  (awaiting_sme) | Financial Transaction Request | 34 | 1 |
| BR1_TS26 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 |  (awaiting_sme) | Financial Transaction Request | 36 | 1 |
| BR1_TS27 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Chip Fallback | unconfirmed | yes | single-leg | 3, 5 | 79, 80 |  (awaiting_sme) | Financial Transaction Request | 50 | 1 |
| BR1_TS28 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 |  (awaiting_sme) | Financial Transaction Request | 34 | 1 |
| BR1_TS29 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 05, 95 |  (awaiting_sme) | EMV Financial Transaction Request | 134 | 1 |
| BR1_TS30 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 07, 86 |  (awaiting_sme) | EMV Financial Transaction Request | 108 | 1 |
| BR1_TS31 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 |  (awaiting_sme) | Financial Transaction Request | 34 | 1 |
| BR1_TS32 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 |  (awaiting_sme) | Financial Transaction Request | 30 | 1 |
| BR1_TS33 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 |  (awaiting_sme) | Financial Transaction Request | 31 | 1 |
| BR1_TS34 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 79, 80 |  (awaiting_sme) | Financial Transaction Request | 46 | 1 |
| BR1_TS35 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 |  (awaiting_sme) | Financial Transaction Request | 30 | 1 |
| BR1_TS36 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 05, 95 |  (awaiting_sme) | EMV Financial Transaction Request | 134 | 1 |
| BR1_TS37 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 07, 86 |  (awaiting_sme) | EMV Financial Transaction Request | 108 | 1 |
| BR1_TS38 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 |  (awaiting_sme) | Financial Transaction Request | 34 | 1 |
| BR1_TS39 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 |  (awaiting_sme) | Financial Transaction Request | 30 | 1 |
| BR1_TS40 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 |  (awaiting_sme) | Financial Transaction Request | 31 | 1 |
| BR1_TS41 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 79, 80 |  (awaiting_sme) | Financial Transaction Request | 46 | 1 |
| BR1_TS42 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 |  (awaiting_sme) | Financial Transaction Request | 30 | 1 |
| BR1_TS43 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contact Chip | unconfirmed | yes | single-leg | 3, 5 | 05, 95 |  (awaiting_sme) | EMV Financial Transaction Request | 137 | 1 |
| BR1_TS44 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contactless Chip | unconfirmed | yes | single-leg | 3, 5 | 07, 86 |  (awaiting_sme) | EMV Financial Transaction Request | 113 | 1 |
| BR1_TS45 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 |  (awaiting_sme) | Financial Transaction Request | 38 | 1 |
| BR1_TS46 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 |  (awaiting_sme) | Financial Transaction Request | 34 | 1 |
| BR1_TS47 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 |  (awaiting_sme) | Financial Transaction Request | 36 | 1 |
| BR1_TS48 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Chip Fallback | unconfirmed | yes | single-leg | 3, 5 | 79, 80 |  (awaiting_sme) | Financial Transaction Request | 50 | 1 |
| BR1_TS49 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 |  (awaiting_sme) | Financial Transaction Request | 34 | 1 |
| BR1_TS50 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 05, 95 |  (awaiting_sme) | EMV Financial Transaction Request | 134 | 1 |
| BR1_TS51 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 07, 86 |  (awaiting_sme) | EMV Financial Transaction Request | 108 | 1 |
| BR1_TS52 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 |  (awaiting_sme) | Financial Transaction Request | 34 | 1 |
| BR1_TS53 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 |  (awaiting_sme) | Financial Transaction Request | 30 | 1 |
| BR1_TS54 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 |  (awaiting_sme) | Financial Transaction Request | 31 | 1 |
| BR1_TS55 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 79, 80 |  (awaiting_sme) | Financial Transaction Request | 46 | 1 |
| BR1_TS56 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 |  (awaiting_sme) | Financial Transaction Request | 30 | 1 |
| BR1_TS57 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contact Chip | unconfirmed | yes | single-leg | 3, 5 | 05, 95 |  (awaiting_sme) | EMV Financial Transaction Request | 137 | 1 |
| BR1_TS58 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contactless Chip | unconfirmed | yes | single-leg | 3, 5 | 07, 86 |  (awaiting_sme) | EMV Financial Transaction Request | 113 | 1 |
| BR1_TS59 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 |  (awaiting_sme) | Financial Transaction Request | 38 | 1 |
| BR1_TS60 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 |  (awaiting_sme) | Financial Transaction Request | 34 | 1 |
| BR1_TS61 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 |  (awaiting_sme) | Financial Transaction Request | 36 | 1 |
| BR1_TS62 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Chip Fallback | unconfirmed | yes | single-leg | 3, 5 | 79, 80 |  (awaiting_sme) | Financial Transaction Request | 50 | 1 |
| BR1_TS63 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 |  (awaiting_sme) | Financial Transaction Request | 34 | 1 |
| BR1_TS64 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 05, 95 |  (awaiting_sme) | EMV Financial Transaction Request | 134 | 1 |
| BR1_TS65 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 07, 86 |  (awaiting_sme) | EMV Financial Transaction Request | 108 | 1 |
| BR1_TS66 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 |  (awaiting_sme) | Financial Transaction Request | 34 | 1 |
| BR1_TS67 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 |  (awaiting_sme) | Financial Transaction Request | 30 | 1 |
| BR1_TS68 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 |  (awaiting_sme) | Financial Transaction Request | 31 | 1 |
| BR1_TS69 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 79, 80 |  (awaiting_sme) | Financial Transaction Request | 46 | 1 |
| BR1_TS70 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 |  (awaiting_sme) | Financial Transaction Request | 30 | 1 |
| BR1_TS71 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contact Chip | unconfirmed | yes | single-leg | 3, 5 | 05, 95 |  (awaiting_sme) | EMV Financial Transaction Request | 137 | 1 |
| BR1_TS72 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contactless Chip | unconfirmed | yes | single-leg | 3, 5 | 07, 86 |  (awaiting_sme) | EMV Financial Transaction Request | 113 | 1 |
| BR1_TS73 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 |  (awaiting_sme) | Financial Transaction Request | 38 | 1 |
| BR1_TS74 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 |  (awaiting_sme) | Financial Transaction Request | 34 | 1 |
| BR1_TS75 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 |  (awaiting_sme) | Financial Transaction Request | 36 | 1 |
| BR1_TS76 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Chip Fallback | unconfirmed | yes | single-leg | 3, 5 | 79, 80 |  (awaiting_sme) | Financial Transaction Request | 50 | 1 |
| BR1_TS77 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 |  (awaiting_sme) | Financial Transaction Request | 34 | 1 |
| BR1_TS78 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 05, 95 |  (awaiting_sme) | EMV Financial Transaction Request | 134 | 1 |
| BR1_TS79 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 07, 86 |  (awaiting_sme) | EMV Financial Transaction Request | 108 | 1 |
| BR1_TS80 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 |  (awaiting_sme) | Financial Transaction Request | 34 | 1 |
| BR1_TS81 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 |  (awaiting_sme) | Financial Transaction Request | 30 | 1 |
| BR1_TS82 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 |  (awaiting_sme) | Financial Transaction Request | 31 | 1 |
| BR1_TS83 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 79, 80 |  (awaiting_sme) | Financial Transaction Request | 46 | 1 |
| BR1_TS84 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 |  (awaiting_sme) | Financial Transaction Request | 30 | 1 |
| BR1_TS85 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contact Chip | unconfirmed | yes | single-leg | 3, 5 | 05, 95 |  (awaiting_sme) | EMV Financial Transaction Request | 137 | 1 |
| BR1_TS86 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contactless Chip | unconfirmed | yes | single-leg | 3, 5 | 07, 86 |  (awaiting_sme) | EMV Financial Transaction Request | 113 | 1 |
| BR1_TS87 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 |  (awaiting_sme) | Financial Transaction Request | 38 | 1 |
| BR1_TS88 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 |  (awaiting_sme) | Financial Transaction Request | 34 | 1 |
| BR1_TS89 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 |  (awaiting_sme) | Financial Transaction Request | 36 | 1 |
| BR1_TS90 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Chip Fallback | unconfirmed | yes | single-leg | 3, 5 | 79, 80 |  (awaiting_sme) | Financial Transaction Request | 50 | 1 |
| BR1_TS91 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 |  (awaiting_sme) | Financial Transaction Request | 34 | 1 |
| BR1_TS92 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 05, 95 |  (awaiting_sme) | EMV Financial Transaction Request | 134 | 1 |
| BR1_TS93 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 07, 86 |  (awaiting_sme) | EMV Financial Transaction Request | 108 | 1 |
| BR1_TS94 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 02, 90 |  (awaiting_sme) | Financial Transaction Request | 34 | 1 |
| BR1_TS95 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 91 |  (awaiting_sme) | Financial Transaction Request | 30 | 1 |
| BR1_TS96 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 01 |  (awaiting_sme) | Financial Transaction Request | 31 | 1 |
| BR1_TS97 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 79, 80 |  (awaiting_sme) | Financial Transaction Request | 46 | 1 |
| BR1_TS98 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg +pre-auth | 0, 4 | 82 |  (awaiting_sme) | Financial Transaction Request | 30 | 1 |
| BR1_TS99 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contact Chip | unconfirmed | yes | single-leg | 3, 5 | 05, 95 |  (awaiting_sme) | EMV Financial Transaction Request | 137 | 1 |
| BR1_TS100 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contactless Chip | unconfirmed | yes | single-leg | 3, 5 | 07, 86 |  (awaiting_sme) | EMV Financial Transaction Request | 113 | 1 |
| BR1_TS101 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 02, 90 |  (awaiting_sme) | Financial Transaction Request | 38 | 1 |
| BR1_TS102 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 3, 5 | 91 |  (awaiting_sme) | Financial Transaction Request | 34 | 1 |
| BR1_TS103 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Manual / Keyed | unconfirmed | yes | single-leg | 3, 5 | 01 |  (awaiting_sme) | Financial Transaction Request | 36 | 1 |
| BR1_TS104 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Chip Fallback | unconfirmed | yes | single-leg | 3, 5 | 79, 80 |  (awaiting_sme) | Financial Transaction Request | 50 | 1 |
| BR1_TS105 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 3, 5 | 82 |  (awaiting_sme) | Financial Transaction Request | 34 | 1 |

### Multi-leg flows (follow-on scenarios and pre-authorized variants)

Each leg sends its own category's Transaction Type code for the merchant's terminal (attended POS / customer-activated). Flows the spec does not back are listed separately as BLOCKED.

**BR1_TS1 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip** (unconfirmed)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 05/95, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 05/95, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR1_TS2 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip** (unconfirmed)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 07/86, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 07/86, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR1_TS3 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR1_TS4 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR1_TS5 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR1_TS6 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 79/80, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 79/80, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR1_TS7 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR1_TS15 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip** (unconfirmed)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 05/95, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 05/95, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR1_TS16 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip** (unconfirmed)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 07/86, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 07/86, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR1_TS17 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR1_TS18 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR1_TS19 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR1_TS20 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 79/80, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 79/80, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR1_TS21 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR1_TS29 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip** (unconfirmed)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 05/95, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 05/95, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR1_TS30 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip** (unconfirmed)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 07/86, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 07/86, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR1_TS31 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR1_TS32 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR1_TS33 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR1_TS34 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 79/80, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 79/80, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR1_TS35 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR1_TS36 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip** (unconfirmed)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 05/95, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 05/95, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR1_TS37 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip** (unconfirmed)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 07/86, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 07/86, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR1_TS38 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR1_TS39 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR1_TS40 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR1_TS41 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 79/80, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 79/80, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR1_TS42 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR1_TS50 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip** (unconfirmed)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 05/95, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 05/95, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR1_TS51 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip** (unconfirmed)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 07/86, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 07/86, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR1_TS52 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR1_TS53 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR1_TS54 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR1_TS55 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 79/80, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 79/80, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR1_TS56 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR1_TS64 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip** (unconfirmed)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 05/95, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 05/95, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR1_TS65 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip** (unconfirmed)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 07/86, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 07/86, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR1_TS66 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR1_TS67 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR1_TS68 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR1_TS69 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 79/80, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 79/80, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR1_TS70 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR1_TS78 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip** (unconfirmed)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 05/95, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 05/95, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR1_TS79 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip** (unconfirmed)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 07/86, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 07/86, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR1_TS80 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR1_TS81 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR1_TS82 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR1_TS83 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 79/80, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 79/80, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR1_TS84 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR1_TS92 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip** (unconfirmed)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 05/95, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 05/95, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR1_TS93 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip** (unconfirmed)

- *preauthorized* - flow `FLOW-EMV-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 07/86, message EMV Financial Transaction Request, segment(s) 130
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 07/86, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR1_TS94 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 02/90, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 02, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR1_TS95 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 91, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 91, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR1_TS96 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 01, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 01, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR1_TS97 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 79/80, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 79/80, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

**BR1_TS98 BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device** (unconfirmed)

- *preauthorized* - flow `FLOW-AUTH-COMPLETION` - variant status unconfirmed
  - Leg 1 original: Authorization Only (Transaction Type 3/5), entry mode 82, message Financial Transaction Request
  - Leg 2 completion: Purchase/Capture (Transaction Type 0/4), entry mode 82, message Financial Transaction Request; carries Sequence Number (BR-402-1); carries Approval Number (BR-368-6, p.368); carries Terminal Identifier (BR-40-2, p.40)

### Follow-on combinations (flow legs, not scenarios)

Reversal, time-out reversal, cancellation, void of a return and mail/phone reversal are steps of the original transaction's flow test cases (follow_on_leg_combinations.csv).

| Leg | Combination | Status | Usable flows | Blocked |
|---|---|---|---|---|
| BR1_LEG1 | Purchase Reversal – EMV Contact Chip | unconfirmed | 1 | 0 |
| BR1_LEG2 | Purchase Reversal – EMV Contactless Chip | unconfirmed | 1 | 0 |
| BR1_LEG3 | Purchase Reversal – Magnetic Stripe | unconfirmed | 1 | 0 |
| BR1_LEG4 | Purchase Reversal – Contactless Magnetic Stripe | unconfirmed | 1 | 0 |
| BR1_LEG5 | Purchase Reversal – Manual / Keyed | unconfirmed | 1 | 0 |
| BR1_LEG6 | Purchase Reversal – Chip Fallback | unconfirmed | 1 | 0 |
| BR1_LEG7 | Purchase Reversal – Contactless Mobile Commerce Device | unconfirmed | 1 | 0 |
| BR1_LEG8 | Time-out Reversal – EMV Contact Chip | unconfirmed | 1 | 0 |
| BR1_LEG9 | Time-out Reversal – EMV Contactless Chip | unconfirmed | 1 | 0 |
| BR1_LEG10 | Time-out Reversal – Magnetic Stripe | unconfirmed | 1 | 0 |
| BR1_LEG11 | Time-out Reversal – Contactless Magnetic Stripe | unconfirmed | 1 | 0 |
| BR1_LEG12 | Time-out Reversal – Manual / Keyed | unconfirmed | 1 | 0 |
| BR1_LEG13 | Time-out Reversal – Chip Fallback | unconfirmed | 1 | 0 |
| BR1_LEG14 | Time-out Reversal – Contactless Mobile Commerce Device | unconfirmed | 1 | 0 |
| BR1_LEG15 | Cancellation – EMV Contact Chip | unconfirmed | 1 | 0 |
| BR1_LEG16 | Cancellation – EMV Contactless Chip | unconfirmed | 1 | 0 |
| BR1_LEG17 | Cancellation – Magnetic Stripe | unconfirmed | 1 | 0 |
| BR1_LEG18 | Cancellation – Contactless Magnetic Stripe | unconfirmed | 1 | 0 |
| BR1_LEG19 | Cancellation – Manual / Keyed | unconfirmed | 1 | 0 |
| BR1_LEG20 | Cancellation – Chip Fallback | unconfirmed | 1 | 0 |
| BR1_LEG21 | Cancellation – Contactless Mobile Commerce Device | unconfirmed | 1 | 0 |

### Scenarios requiring SME confirmation

The spec neither states nor rules out these pairs; the scenario is kept and flagged.

| ID | Scenario | Open pair(s) |
|---|---|---|
| BR1_TS1 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip | program-entry_mode, network-entry_mode |
| BR1_TS2 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip | program-entry_mode, network-entry_mode |
| BR1_TS3 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR1_TS4 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR1_TS5 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR1_TS6 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR1_TS7 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR1_TS8 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contact Chip | program-entry_mode, network-entry_mode |
| BR1_TS9 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contactless Chip | program-entry_mode, network-entry_mode |
| BR1_TS10 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR1_TS11 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR1_TS12 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR1_TS13 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Chip Fallback | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR1_TS14 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR1_TS15 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip | program-entry_mode, network-entry_mode |
| BR1_TS16 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip | program-entry_mode, network-entry_mode |
| BR1_TS17 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR1_TS18 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR1_TS19 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR1_TS20 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR1_TS21 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR1_TS22 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contact Chip | program-entry_mode, network-entry_mode |
| BR1_TS23 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contactless Chip | program-entry_mode, network-entry_mode |
| BR1_TS24 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR1_TS25 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR1_TS26 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR1_TS27 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Chip Fallback | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR1_TS28 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR1_TS29 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip | program-entry_mode, network-entry_mode |
| BR1_TS30 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip | program-entry_mode, network-entry_mode |
| BR1_TS31 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR1_TS32 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR1_TS33 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR1_TS34 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR1_TS35 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR1_TS36 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip | program-entry_mode, network-entry_mode |
| BR1_TS37 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip | program-entry_mode, network-entry_mode |
| BR1_TS38 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR1_TS39 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR1_TS40 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR1_TS41 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR1_TS42 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR1_TS43 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contact Chip | program-entry_mode, network-entry_mode |
| BR1_TS44 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contactless Chip | program-entry_mode, network-entry_mode |
| BR1_TS45 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR1_TS46 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR1_TS47 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR1_TS48 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Chip Fallback | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR1_TS49 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR1_TS50 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip | program-entry_mode, network-entry_mode |
| BR1_TS51 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip | program-entry_mode, network-entry_mode |
| BR1_TS52 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR1_TS53 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR1_TS54 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR1_TS55 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR1_TS56 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR1_TS57 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contact Chip | program-entry_mode, network-entry_mode |
| BR1_TS58 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contactless Chip | program-entry_mode, network-entry_mode |
| BR1_TS59 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR1_TS60 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR1_TS61 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR1_TS62 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Chip Fallback | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR1_TS63 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR1_TS64 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip | program-entry_mode, network-entry_mode |
| BR1_TS65 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip | program-entry_mode, network-entry_mode |
| BR1_TS66 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR1_TS67 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR1_TS68 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR1_TS69 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR1_TS70 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR1_TS71 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contact Chip | program-entry_mode, network-entry_mode |
| BR1_TS72 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contactless Chip | program-entry_mode, network-entry_mode |
| BR1_TS73 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR1_TS74 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR1_TS75 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR1_TS76 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Chip Fallback | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR1_TS77 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR1_TS78 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip | program-entry_mode, network-entry_mode |
| BR1_TS79 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip | program-entry_mode, network-entry_mode |
| BR1_TS80 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR1_TS81 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR1_TS82 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR1_TS83 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR1_TS84 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR1_TS85 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contact Chip | program-entry_mode, network-entry_mode |
| BR1_TS86 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contactless Chip | program-entry_mode, network-entry_mode |
| BR1_TS87 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR1_TS88 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR1_TS89 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR1_TS90 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Chip Fallback | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR1_TS91 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR1_TS92 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contact Chip | program-entry_mode, network-entry_mode |
| BR1_TS93 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – EMV Contactless Chip | program-entry_mode, network-entry_mode |
| BR1_TS94 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR1_TS95 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR1_TS96 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR1_TS97 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Chip Fallback | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR1_TS98 | BUYPASS ATL105 STAR Signature Debit Signature Debit Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR1_TS99 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contact Chip | program-entry_mode, network-entry_mode |
| BR1_TS100 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – EMV Contactless Chip | program-entry_mode, network-entry_mode |
| BR1_TS101 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR1_TS102 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR1_TS103 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR1_TS104 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Chip Fallback | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR1_TS105 | BUYPASS ATL105 STAR Signature Debit Signature Debit Authorization Only – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |

### Excluded combinations (not scenarios)

| Combination | Blocking pair | Evidence |
|---|---|---|
| ATL105 STAR Signature Debit Signature Debit Credential on File Purchase/Capture | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 STAR Signature Debit Signature Debit EMV Contact Chip Mail/Phone Purchase | Signature Debit x Mail/Phone Purchase; Mail/Phone Purchase x EMV Contact Chip | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 STAR Signature Debit Signature Debit EMV Contactless Chip Mail/Phone Purchase | Signature Debit x Mail/Phone Purchase; Mail/Phone Purchase x EMV Contactless Chip | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 STAR Signature Debit Signature Debit Magnetic Stripe Mail/Phone Purchase | Signature Debit x Mail/Phone Purchase; Mail/Phone Purchase x Magnetic Stripe | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 STAR Signature Debit Signature Debit Contactless Magnetic Stripe Mail/Phone Purchase | Signature Debit x Mail/Phone Purchase; Mail/Phone Purchase x Contactless Magnetic Stripe | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 STAR Signature Debit Signature Debit Manual / Keyed Mail/Phone Purchase | Signature Debit x Mail/Phone Purchase | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Chip Fallback Mail/Phone Purchase | Signature Debit x Mail/Phone Purchase; Mail/Phone Purchase x Chip Fallback | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 STAR Signature Debit Signature Debit Credential on File Mail/Phone Purchase | Signature Debit x Mail/Phone Purchase | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Contactless Mobile Commerce Device Mail/Phone Purchase | Signature Debit x Mail/Phone Purchase; Mail/Phone Purchase x Contactless Mobile Commerce Device | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 STAR Signature Debit Signature Debit Credential on File Authorization Only | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 STAR Signature Debit Signature Debit EMV Contact Chip Mail/Phone Authorization Only | Signature Debit x Mail/Phone Authorization Only; Mail/Phone Authorization Only x EMV Contact Chip | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 STAR Signature Debit Signature Debit EMV Contactless Chip Mail/Phone Authorization Only | Signature Debit x Mail/Phone Authorization Only; Mail/Phone Authorization Only x EMV Contactless Chip | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 STAR Signature Debit Signature Debit Magnetic Stripe Mail/Phone Authorization Only | Signature Debit x Mail/Phone Authorization Only; Mail/Phone Authorization Only x Magnetic Stripe | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 STAR Signature Debit Signature Debit Contactless Magnetic Stripe Mail/Phone Authorization Only | Signature Debit x Mail/Phone Authorization Only; Mail/Phone Authorization Only x Contactless Magnetic Stripe | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 STAR Signature Debit Signature Debit Manual / Keyed Mail/Phone Authorization Only | Signature Debit x Mail/Phone Authorization Only | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Chip Fallback Mail/Phone Authorization Only | Signature Debit x Mail/Phone Authorization Only; Mail/Phone Authorization Only x Chip Fallback | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 STAR Signature Debit Signature Debit Credential on File Mail/Phone Authorization Only | Signature Debit x Mail/Phone Authorization Only | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Contactless Mobile Commerce Device Mail/Phone Authorization Only | Signature Debit x Mail/Phone Authorization Only; Mail/Phone Authorization Only x Contactless Mobile Commerce Device | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 STAR Signature Debit Signature Debit EMV Contact Chip Merchandise Return | Signature Debit x Merchandise Return | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit EMV Contactless Chip Merchandise Return | Signature Debit x Merchandise Return | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Magnetic Stripe Merchandise Return | Signature Debit x Merchandise Return | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Contactless Magnetic Stripe Merchandise Return | Signature Debit x Merchandise Return | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Manual / Keyed Merchandise Return | Signature Debit x Merchandise Return | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Chip Fallback Merchandise Return | Signature Debit x Merchandise Return | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Credential on File Merchandise Return | Signature Debit x Merchandise Return | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Contactless Mobile Commerce Device Merchandise Return | Signature Debit x Merchandise Return | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit EMV Contact Chip Void of a Merchandise Return | Signature Debit x Void of a Merchandise Return | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit EMV Contactless Chip Void of a Merchandise Return | Signature Debit x Void of a Merchandise Return | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Magnetic Stripe Void of a Merchandise Return | Signature Debit x Void of a Merchandise Return | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Contactless Magnetic Stripe Void of a Merchandise Return | Signature Debit x Void of a Merchandise Return | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Manual / Keyed Void of a Merchandise Return | Signature Debit x Void of a Merchandise Return | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Chip Fallback Void of a Merchandise Return | Signature Debit x Void of a Merchandise Return | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Credential on File Void of a Merchandise Return | Signature Debit x Void of a Merchandise Return | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Contactless Mobile Commerce Device Void of a Merchandise Return | Signature Debit x Void of a Merchandise Return | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Credential on File Purchase Reversal | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 STAR Signature Debit Signature Debit EMV Contact Chip Mail/Phone Reversal | Signature Debit x Mail/Phone Reversal; Mail/Phone Reversal x EMV Contact Chip | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 STAR Signature Debit Signature Debit EMV Contactless Chip Mail/Phone Reversal | Signature Debit x Mail/Phone Reversal; Mail/Phone Reversal x EMV Contactless Chip | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 STAR Signature Debit Signature Debit Magnetic Stripe Mail/Phone Reversal | Signature Debit x Mail/Phone Reversal; Mail/Phone Reversal x Magnetic Stripe | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 STAR Signature Debit Signature Debit Contactless Magnetic Stripe Mail/Phone Reversal | Signature Debit x Mail/Phone Reversal; Mail/Phone Reversal x Contactless Magnetic Stripe | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 STAR Signature Debit Signature Debit Manual / Keyed Mail/Phone Reversal | Signature Debit x Mail/Phone Reversal | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Chip Fallback Mail/Phone Reversal | Signature Debit x Mail/Phone Reversal; Mail/Phone Reversal x Chip Fallback | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 STAR Signature Debit Signature Debit Credential on File Mail/Phone Reversal | Signature Debit x Mail/Phone Reversal | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Contactless Mobile Commerce Device Mail/Phone Reversal | Signature Debit x Mail/Phone Reversal; Mail/Phone Reversal x Contactless Mobile Commerce Device | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 STAR Signature Debit Signature Debit Credential on File Time-out Reversal | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 STAR Signature Debit Signature Debit Credential on File Cancellation | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 STAR Signature Debit Signature Debit EMV Contact Chip Balance Inquiry | Signature Debit x Balance Inquiry | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit EMV Contactless Chip Balance Inquiry | Signature Debit x Balance Inquiry | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Magnetic Stripe Balance Inquiry | Signature Debit x Balance Inquiry | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Contactless Magnetic Stripe Balance Inquiry | Signature Debit x Balance Inquiry | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Manual / Keyed Balance Inquiry | Signature Debit x Balance Inquiry | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Chip Fallback Balance Inquiry | Signature Debit x Balance Inquiry | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Credential on File Balance Inquiry | Signature Debit x Balance Inquiry | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Contactless Mobile Commerce Device Balance Inquiry | Signature Debit x Balance Inquiry | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit EMV Contact Chip Account Verification | Signature Debit x Account Verification; Account Verification x EMV Contact Chip | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 STAR Signature Debit Signature Debit EMV Contactless Chip Account Verification | Signature Debit x Account Verification; Account Verification x EMV Contactless Chip | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 STAR Signature Debit Signature Debit Magnetic Stripe Account Verification | Signature Debit x Account Verification | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Contactless Magnetic Stripe Account Verification | Signature Debit x Account Verification | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Manual / Keyed Account Verification | Signature Debit x Account Verification | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Chip Fallback Account Verification | Signature Debit x Account Verification | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Credential on File Account Verification | Signature Debit x Account Verification | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Contactless Mobile Commerce Device Account Verification | Signature Debit x Account Verification | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit EMV Contact Chip Token Registration | Signature Debit x Token Registration; Token Registration x EMV Contact Chip | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 STAR Signature Debit Signature Debit EMV Contactless Chip Token Registration | Signature Debit x Token Registration; Token Registration x EMV Contactless Chip | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 STAR Signature Debit Signature Debit Magnetic Stripe Token Registration | Signature Debit x Token Registration | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Contactless Magnetic Stripe Token Registration | Signature Debit x Token Registration | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Manual / Keyed Token Registration | Signature Debit x Token Registration | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Chip Fallback Token Registration | Signature Debit x Token Registration | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Credential on File Token Registration | Signature Debit x Token Registration | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Contactless Mobile Commerce Device Token Registration | Signature Debit x Token Registration | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit EMV Contact Chip Activate | Signature Debit x Activate; Activate x EMV Contact Chip | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 STAR Signature Debit Signature Debit EMV Contactless Chip Activate | Signature Debit x Activate; Activate x EMV Contactless Chip | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 STAR Signature Debit Signature Debit Magnetic Stripe Activate | Signature Debit x Activate | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Contactless Magnetic Stripe Activate | Signature Debit x Activate | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Manual / Keyed Activate | Signature Debit x Activate | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Chip Fallback Activate | Signature Debit x Activate | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Credential on File Activate | Signature Debit x Activate | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Contactless Mobile Commerce Device Activate | Signature Debit x Activate | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit EMV Contact Chip Deactivate | Signature Debit x Deactivate; Deactivate x EMV Contact Chip | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 STAR Signature Debit Signature Debit EMV Contactless Chip Deactivate | Signature Debit x Deactivate; Deactivate x EMV Contactless Chip | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 STAR Signature Debit Signature Debit Magnetic Stripe Deactivate | Signature Debit x Deactivate | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Contactless Magnetic Stripe Deactivate | Signature Debit x Deactivate | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Manual / Keyed Deactivate | Signature Debit x Deactivate | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Chip Fallback Deactivate | Signature Debit x Deactivate | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Credential on File Deactivate | Signature Debit x Deactivate | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Contactless Mobile Commerce Device Deactivate | Signature Debit x Deactivate | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit EMV Contact Chip Balance Merge | Signature Debit x Balance Merge; Balance Merge x EMV Contact Chip | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 STAR Signature Debit Signature Debit EMV Contactless Chip Balance Merge | Signature Debit x Balance Merge; Balance Merge x EMV Contactless Chip | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 STAR Signature Debit Signature Debit Magnetic Stripe Balance Merge | Signature Debit x Balance Merge | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Contactless Magnetic Stripe Balance Merge | Signature Debit x Balance Merge | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Manual / Keyed Balance Merge | Signature Debit x Balance Merge | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Chip Fallback Balance Merge | Signature Debit x Balance Merge | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Credential on File Balance Merge | Signature Debit x Balance Merge | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Contactless Mobile Commerce Device Balance Merge | Signature Debit x Balance Merge | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit EMV Contact Chip Replace Card | Signature Debit x Replace Card; Replace Card x EMV Contact Chip | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 STAR Signature Debit Signature Debit EMV Contactless Chip Replace Card | Signature Debit x Replace Card; Replace Card x EMV Contactless Chip | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 STAR Signature Debit Signature Debit Magnetic Stripe Replace Card | Signature Debit x Replace Card | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Contactless Magnetic Stripe Replace Card | Signature Debit x Replace Card | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Manual / Keyed Replace Card | Signature Debit x Replace Card | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Chip Fallback Replace Card | Signature Debit x Replace Card | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Credential on File Replace Card | Signature Debit x Replace Card | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Contactless Mobile Commerce Device Replace Card | Signature Debit x Replace Card | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit EMV Contact Chip Recharge Card | Signature Debit x Recharge Card; Recharge Card x EMV Contact Chip | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 STAR Signature Debit Signature Debit EMV Contactless Chip Recharge Card | Signature Debit x Recharge Card; Recharge Card x EMV Contactless Chip | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 STAR Signature Debit Signature Debit Magnetic Stripe Recharge Card | Signature Debit x Recharge Card | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Contactless Magnetic Stripe Recharge Card | Signature Debit x Recharge Card | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Manual / Keyed Recharge Card | Signature Debit x Recharge Card | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Chip Fallback Recharge Card | Signature Debit x Recharge Card | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Credential on File Recharge Card | Signature Debit x Recharge Card | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Contactless Mobile Commerce Device Recharge Card | Signature Debit x Recharge Card | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit EMV Contact Chip RBC Loyalty Lookup | Signature Debit x RBC Loyalty Lookup; RBC Loyalty Lookup x EMV Contact Chip | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 STAR Signature Debit Signature Debit EMV Contactless Chip RBC Loyalty Lookup | Signature Debit x RBC Loyalty Lookup; RBC Loyalty Lookup x EMV Contactless Chip | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 STAR Signature Debit Signature Debit Magnetic Stripe RBC Loyalty Lookup | Signature Debit x RBC Loyalty Lookup | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Contactless Magnetic Stripe RBC Loyalty Lookup | Signature Debit x RBC Loyalty Lookup | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Manual / Keyed RBC Loyalty Lookup | Signature Debit x RBC Loyalty Lookup | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Chip Fallback RBC Loyalty Lookup | Signature Debit x RBC Loyalty Lookup | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Credential on File RBC Loyalty Lookup | Signature Debit x RBC Loyalty Lookup | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Contactless Mobile Commerce Device RBC Loyalty Lookup | Signature Debit x RBC Loyalty Lookup | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit EMV Contact Chip Loyalty Advice Function | Signature Debit x Loyalty Advice Function; Loyalty Advice Function x EMV Contact Chip | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 STAR Signature Debit Signature Debit EMV Contactless Chip Loyalty Advice Function | Signature Debit x Loyalty Advice Function; Loyalty Advice Function x EMV Contactless Chip | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 STAR Signature Debit Signature Debit Magnetic Stripe Loyalty Advice Function | Signature Debit x Loyalty Advice Function | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Contactless Magnetic Stripe Loyalty Advice Function | Signature Debit x Loyalty Advice Function | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Manual / Keyed Loyalty Advice Function | Signature Debit x Loyalty Advice Function | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Chip Fallback Loyalty Advice Function | Signature Debit x Loyalty Advice Function | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Credential on File Loyalty Advice Function | Signature Debit x Loyalty Advice Function | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Contactless Mobile Commerce Device Loyalty Advice Function | Signature Debit x Loyalty Advice Function | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit EMV Contact Chip Electronic Voucher | Signature Debit x Electronic Voucher; Electronic Voucher x EMV Contact Chip | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 STAR Signature Debit Signature Debit EMV Contactless Chip Electronic Voucher | Signature Debit x Electronic Voucher; Electronic Voucher x EMV Contactless Chip | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 STAR Signature Debit Signature Debit Magnetic Stripe Electronic Voucher | Signature Debit x Electronic Voucher | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Contactless Magnetic Stripe Electronic Voucher | Signature Debit x Electronic Voucher | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Manual / Keyed Electronic Voucher | Signature Debit x Electronic Voucher | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Chip Fallback Electronic Voucher | Signature Debit x Electronic Voucher | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Credential on File Electronic Voucher | Signature Debit x Electronic Voucher | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |
| ATL105 STAR Signature Debit Signature Debit Contactless Mobile Commerce Device Electronic Voucher | Signature Debit x Electronic Voucher | p.108 "Not in the list: The following point-of-sale transactions are supported for Signature Debit card processing:" |

### Spec citations behind these scenarios

-  p.513 (Appendix C): "84 STAR Single Message Signature Debit"
- SRC-ATL105-PDF-001 p.81 (anchored:A-SALE-PREAUTH-TRACK): "If a Pre-Auth transaction is approved offline, the full track data must be sent. Also if a Sale transaction is approved offline, the full track data must be sent"
- SRC-ATL105-PDF-001 p.108 (10.4.2 Supported Transaction Types): "The following point-of-sale transactions are supported for Signature Debit card processing: ... Authorization Only"
- SRC-ATL105-PDF-001 p.108 (10.4.2 Supported Transaction Types): "The following point-of-sale transactions are supported for Signature Debit card processing: ... Purchase/Capture"
- SRC-ATL105-PDF-001 p.161 (10.14.2.4 Supported Transaction Types): "The following point-of-sale transactions are supported for EMV card processing: ... Authorization Only"
- SRC-ATL105-PDF-001 p.161 (10.14.2.4 Supported Transaction Types): "The following point-of-sale transactions are supported for EMV card processing: ... Purchase"

