# Business Requirements - full-atl105

Selection: **platform=BUYPASS, spec=ATL105**. A Business Requirement (BR) is one Platform x Spec x Network x Card Program inside the selection; every spec-evaluated original transaction category x entry mode under it is a Scenario. Follow-on categories are flow legs.

- Dimension mapping status: **candidate** (not SME-approved; built with --allow-unapproved)
- Mapping built from the current knowledge base: **True**
- Validation: **passed**
- Built: 2026-12-10T14:59:48.431651+00:00

| BR | Name | Spec | Scenarios | valid | valid (conditional) | requires SME | multi-leg | with gaps | excluded | supporting rules |
|---|---|---|---|---|---|---|---|---|---|---|
| BR72 | BUYPASS ATL105 Western States EBT Association EBT | ATL105 2026-5 | 12 | 0 | 0 | 12 | 0 | 0 | 136 | 65 |

## BR72. BUYPASS ATL105 Western States EBT Association EBT

`BR-7BC4C94B` - status **built**

Programs: EBT 12. Transaction categories: 3. Entry modes: 4. Scenarios with a pre-authorized variant: 0.

### Scenarios

| ID | Scenario | Status | SME | Kind | Txn type | Entry mode | Card type | Message | Rules | Gaps |
|---|---|---|---|---|---|---|---|---|---|---|
| BR72_TS1 | BUYPASS ATL105 Western States EBT Association EBT Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg | 0, 4 | 02, 90 | 073, 074 (own_code_variants) | Financial Transaction Request | 59 | 0 |
| BR72_TS2 | BUYPASS ATL105 Western States EBT Association EBT Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 0, 4 | 91 | 073, 074 (own_code_variants) | Financial Transaction Request | 55 | 0 |
| BR72_TS3 | BUYPASS ATL105 Western States EBT Association EBT Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg | 0, 4 | 01 | 073, 074 (own_code_variants) | Financial Transaction Request | 56 | 0 |
| BR72_TS4 | BUYPASS ATL105 Western States EBT Association EBT Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 0, 4 | 82 | 073, 074 (own_code_variants) | Financial Transaction Request | 55 | 0 |
| BR72_TS5 | BUYPASS ATL105 Western States EBT Association EBT Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 073, 074 (own_code_variants) | Financial Transaction Request | 58 | 0 |
| BR72_TS6 | BUYPASS ATL105 Western States EBT Association EBT Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 073, 074 (own_code_variants) | Financial Transaction Request | 54 | 0 |
| BR72_TS7 | BUYPASS ATL105 Western States EBT Association EBT Merchandise Return – Manual / Keyed | unconfirmed | yes | single-leg | 7 | 01 | 073, 074 (own_code_variants) | Financial Transaction Request | 55 | 0 |
| BR72_TS8 | BUYPASS ATL105 Western States EBT Association EBT Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 073, 074 (own_code_variants) | Financial Transaction Request | 54 | 0 |
| BR72_TS9 | BUYPASS ATL105 Western States EBT Association EBT Balance Inquiry – Magnetic Stripe | unconfirmed | yes | single-leg | E | 02, 90 | 073, 074 (own_code_variants) | Financial Transaction Request | 56 | 0 |
| BR72_TS10 | BUYPASS ATL105 Western States EBT Association EBT Balance Inquiry – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | E | 91 | 073, 074 (own_code_variants) | Financial Transaction Request | 52 | 0 |
| BR72_TS11 | BUYPASS ATL105 Western States EBT Association EBT Balance Inquiry – Manual / Keyed | unconfirmed | yes | single-leg | E | 01 | 073, 074 (own_code_variants) | Financial Transaction Request | 53 | 0 |
| BR72_TS12 | BUYPASS ATL105 Western States EBT Association EBT Balance Inquiry – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | E | 82 | 073, 074 (own_code_variants) | Financial Transaction Request | 52 | 0 |
| BR72_TS13 | BUYPASS ATL105 Western States EBT Association EBT Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg | 0, 4 | 02, 90 | 073, 074 (own_code_variants) | Financial Transaction Request | 59 | 0 |
| BR72_TS14 | BUYPASS ATL105 Western States EBT Association EBT Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 0, 4 | 91 | 073, 074 (own_code_variants) | Financial Transaction Request | 55 | 0 |
| BR72_TS15 | BUYPASS ATL105 Western States EBT Association EBT Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg | 0, 4 | 01 | 073, 074 (own_code_variants) | Financial Transaction Request | 56 | 0 |
| BR72_TS16 | BUYPASS ATL105 Western States EBT Association EBT Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 0, 4 | 82 | 073, 074 (own_code_variants) | Financial Transaction Request | 55 | 0 |
| BR72_TS17 | BUYPASS ATL105 Western States EBT Association EBT Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg | 0, 4 | 02, 90 | 073, 074 (own_code_variants) | Financial Transaction Request | 59 | 0 |
| BR72_TS18 | BUYPASS ATL105 Western States EBT Association EBT Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 0, 4 | 91 | 073, 074 (own_code_variants) | Financial Transaction Request | 55 | 0 |
| BR72_TS19 | BUYPASS ATL105 Western States EBT Association EBT Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg | 0, 4 | 01 | 073, 074 (own_code_variants) | Financial Transaction Request | 56 | 0 |
| BR72_TS20 | BUYPASS ATL105 Western States EBT Association EBT Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 0, 4 | 82 | 073, 074 (own_code_variants) | Financial Transaction Request | 55 | 0 |
| BR72_TS21 | BUYPASS ATL105 Western States EBT Association EBT Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 073, 074 (own_code_variants) | Financial Transaction Request | 58 | 0 |
| BR72_TS22 | BUYPASS ATL105 Western States EBT Association EBT Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 073, 074 (own_code_variants) | Financial Transaction Request | 54 | 0 |
| BR72_TS23 | BUYPASS ATL105 Western States EBT Association EBT Merchandise Return – Manual / Keyed | unconfirmed | yes | single-leg | 7 | 01 | 073, 074 (own_code_variants) | Financial Transaction Request | 55 | 0 |
| BR72_TS24 | BUYPASS ATL105 Western States EBT Association EBT Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 073, 074 (own_code_variants) | Financial Transaction Request | 54 | 0 |
| BR72_TS25 | BUYPASS ATL105 Western States EBT Association EBT Balance Inquiry – Magnetic Stripe | unconfirmed | yes | single-leg | E | 02, 90 | 073, 074 (own_code_variants) | Financial Transaction Request | 56 | 0 |
| BR72_TS26 | BUYPASS ATL105 Western States EBT Association EBT Balance Inquiry – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | E | 91 | 073, 074 (own_code_variants) | Financial Transaction Request | 52 | 0 |
| BR72_TS27 | BUYPASS ATL105 Western States EBT Association EBT Balance Inquiry – Manual / Keyed | unconfirmed | yes | single-leg | E | 01 | 073, 074 (own_code_variants) | Financial Transaction Request | 53 | 0 |
| BR72_TS28 | BUYPASS ATL105 Western States EBT Association EBT Balance Inquiry – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | E | 82 | 073, 074 (own_code_variants) | Financial Transaction Request | 52 | 0 |
| BR72_TS29 | BUYPASS ATL105 Western States EBT Association EBT Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg | 0, 4 | 02, 90 | 073, 074 (own_code_variants) | Financial Transaction Request | 59 | 0 |
| BR72_TS30 | BUYPASS ATL105 Western States EBT Association EBT Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 0, 4 | 91 | 073, 074 (own_code_variants) | Financial Transaction Request | 55 | 0 |
| BR72_TS31 | BUYPASS ATL105 Western States EBT Association EBT Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg | 0, 4 | 01 | 073, 074 (own_code_variants) | Financial Transaction Request | 56 | 0 |
| BR72_TS32 | BUYPASS ATL105 Western States EBT Association EBT Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 0, 4 | 82 | 073, 074 (own_code_variants) | Financial Transaction Request | 55 | 0 |
| BR72_TS33 | BUYPASS ATL105 Western States EBT Association EBT Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 073, 074 (own_code_variants) | Financial Transaction Request | 58 | 0 |
| BR72_TS34 | BUYPASS ATL105 Western States EBT Association EBT Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 073, 074 (own_code_variants) | Financial Transaction Request | 54 | 0 |
| BR72_TS35 | BUYPASS ATL105 Western States EBT Association EBT Merchandise Return – Manual / Keyed | unconfirmed | yes | single-leg | 7 | 01 | 073, 074 (own_code_variants) | Financial Transaction Request | 55 | 0 |
| BR72_TS36 | BUYPASS ATL105 Western States EBT Association EBT Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 073, 074 (own_code_variants) | Financial Transaction Request | 54 | 0 |
| BR72_TS37 | BUYPASS ATL105 Western States EBT Association EBT Balance Inquiry – Magnetic Stripe | unconfirmed | yes | single-leg | E | 02, 90 | 073, 074 (own_code_variants) | Financial Transaction Request | 56 | 0 |
| BR72_TS38 | BUYPASS ATL105 Western States EBT Association EBT Balance Inquiry – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | E | 91 | 073, 074 (own_code_variants) | Financial Transaction Request | 52 | 0 |
| BR72_TS39 | BUYPASS ATL105 Western States EBT Association EBT Balance Inquiry – Manual / Keyed | unconfirmed | yes | single-leg | E | 01 | 073, 074 (own_code_variants) | Financial Transaction Request | 53 | 0 |
| BR72_TS40 | BUYPASS ATL105 Western States EBT Association EBT Balance Inquiry – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | E | 82 | 073, 074 (own_code_variants) | Financial Transaction Request | 52 | 0 |
| BR72_TS41 | BUYPASS ATL105 Western States EBT Association EBT Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg | 0, 4 | 02, 90 | 073, 074 (own_code_variants) | Financial Transaction Request | 59 | 0 |
| BR72_TS42 | BUYPASS ATL105 Western States EBT Association EBT Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 0, 4 | 91 | 073, 074 (own_code_variants) | Financial Transaction Request | 55 | 0 |
| BR72_TS43 | BUYPASS ATL105 Western States EBT Association EBT Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg | 0, 4 | 01 | 073, 074 (own_code_variants) | Financial Transaction Request | 56 | 0 |
| BR72_TS44 | BUYPASS ATL105 Western States EBT Association EBT Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 0, 4 | 82 | 073, 074 (own_code_variants) | Financial Transaction Request | 55 | 0 |
| BR72_TS45 | BUYPASS ATL105 Western States EBT Association EBT Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 073, 074 (own_code_variants) | Financial Transaction Request | 58 | 0 |
| BR72_TS46 | BUYPASS ATL105 Western States EBT Association EBT Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 073, 074 (own_code_variants) | Financial Transaction Request | 54 | 0 |
| BR72_TS47 | BUYPASS ATL105 Western States EBT Association EBT Merchandise Return – Manual / Keyed | unconfirmed | yes | single-leg | 7 | 01 | 073, 074 (own_code_variants) | Financial Transaction Request | 55 | 0 |
| BR72_TS48 | BUYPASS ATL105 Western States EBT Association EBT Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 073, 074 (own_code_variants) | Financial Transaction Request | 54 | 0 |
| BR72_TS49 | BUYPASS ATL105 Western States EBT Association EBT Balance Inquiry – Magnetic Stripe | unconfirmed | yes | single-leg | E | 02, 90 | 073, 074 (own_code_variants) | Financial Transaction Request | 56 | 0 |
| BR72_TS50 | BUYPASS ATL105 Western States EBT Association EBT Balance Inquiry – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | E | 91 | 073, 074 (own_code_variants) | Financial Transaction Request | 52 | 0 |
| BR72_TS51 | BUYPASS ATL105 Western States EBT Association EBT Balance Inquiry – Manual / Keyed | unconfirmed | yes | single-leg | E | 01 | 073, 074 (own_code_variants) | Financial Transaction Request | 53 | 0 |
| BR72_TS52 | BUYPASS ATL105 Western States EBT Association EBT Balance Inquiry – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | E | 82 | 073, 074 (own_code_variants) | Financial Transaction Request | 52 | 0 |
| BR72_TS53 | BUYPASS ATL105 Western States EBT Association EBT Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg | 0, 4 | 02, 90 | 073, 074 (own_code_variants) | Financial Transaction Request | 59 | 0 |
| BR72_TS54 | BUYPASS ATL105 Western States EBT Association EBT Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 0, 4 | 91 | 073, 074 (own_code_variants) | Financial Transaction Request | 55 | 0 |
| BR72_TS55 | BUYPASS ATL105 Western States EBT Association EBT Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg | 0, 4 | 01 | 073, 074 (own_code_variants) | Financial Transaction Request | 56 | 0 |
| BR72_TS56 | BUYPASS ATL105 Western States EBT Association EBT Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 0, 4 | 82 | 073, 074 (own_code_variants) | Financial Transaction Request | 55 | 0 |
| BR72_TS57 | BUYPASS ATL105 Western States EBT Association EBT Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 073, 074 (own_code_variants) | Financial Transaction Request | 58 | 0 |
| BR72_TS58 | BUYPASS ATL105 Western States EBT Association EBT Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 073, 074 (own_code_variants) | Financial Transaction Request | 54 | 0 |
| BR72_TS59 | BUYPASS ATL105 Western States EBT Association EBT Merchandise Return – Manual / Keyed | unconfirmed | yes | single-leg | 7 | 01 | 073, 074 (own_code_variants) | Financial Transaction Request | 55 | 0 |
| BR72_TS60 | BUYPASS ATL105 Western States EBT Association EBT Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 073, 074 (own_code_variants) | Financial Transaction Request | 54 | 0 |
| BR72_TS61 | BUYPASS ATL105 Western States EBT Association EBT Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg | 0, 4 | 02, 90 | 073, 074 (own_code_variants) | Financial Transaction Request | 59 | 0 |
| BR72_TS62 | BUYPASS ATL105 Western States EBT Association EBT Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 0, 4 | 91 | 073, 074 (own_code_variants) | Financial Transaction Request | 55 | 0 |
| BR72_TS63 | BUYPASS ATL105 Western States EBT Association EBT Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg | 0, 4 | 01 | 073, 074 (own_code_variants) | Financial Transaction Request | 56 | 0 |
| BR72_TS64 | BUYPASS ATL105 Western States EBT Association EBT Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 0, 4 | 82 | 073, 074 (own_code_variants) | Financial Transaction Request | 55 | 0 |
| BR72_TS65 | BUYPASS ATL105 Western States EBT Association EBT Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 073, 074 (own_code_variants) | Financial Transaction Request | 58 | 0 |
| BR72_TS66 | BUYPASS ATL105 Western States EBT Association EBT Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 073, 074 (own_code_variants) | Financial Transaction Request | 54 | 0 |
| BR72_TS67 | BUYPASS ATL105 Western States EBT Association EBT Merchandise Return – Manual / Keyed | unconfirmed | yes | single-leg | 7 | 01 | 073, 074 (own_code_variants) | Financial Transaction Request | 55 | 0 |
| BR72_TS68 | BUYPASS ATL105 Western States EBT Association EBT Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 073, 074 (own_code_variants) | Financial Transaction Request | 54 | 0 |
| BR72_TS69 | BUYPASS ATL105 Western States EBT Association EBT Balance Inquiry – Magnetic Stripe | unconfirmed | yes | single-leg | E | 02, 90 | 073, 074 (own_code_variants) | Financial Transaction Request | 56 | 0 |
| BR72_TS70 | BUYPASS ATL105 Western States EBT Association EBT Balance Inquiry – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | E | 91 | 073, 074 (own_code_variants) | Financial Transaction Request | 52 | 0 |
| BR72_TS71 | BUYPASS ATL105 Western States EBT Association EBT Balance Inquiry – Manual / Keyed | unconfirmed | yes | single-leg | E | 01 | 073, 074 (own_code_variants) | Financial Transaction Request | 53 | 0 |
| BR72_TS72 | BUYPASS ATL105 Western States EBT Association EBT Balance Inquiry – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | E | 82 | 073, 074 (own_code_variants) | Financial Transaction Request | 52 | 0 |
| BR72_TS73 | BUYPASS ATL105 Western States EBT Association EBT Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg | 0, 4 | 02, 90 | 073, 074 (own_code_variants) | Financial Transaction Request | 59 | 0 |
| BR72_TS74 | BUYPASS ATL105 Western States EBT Association EBT Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 0, 4 | 91 | 073, 074 (own_code_variants) | Financial Transaction Request | 55 | 0 |
| BR72_TS75 | BUYPASS ATL105 Western States EBT Association EBT Purchase/Capture – Manual / Keyed | unconfirmed | yes | single-leg | 0, 4 | 01 | 073, 074 (own_code_variants) | Financial Transaction Request | 56 | 0 |
| BR72_TS76 | BUYPASS ATL105 Western States EBT Association EBT Purchase/Capture – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 0, 4 | 82 | 073, 074 (own_code_variants) | Financial Transaction Request | 55 | 0 |
| BR72_TS77 | BUYPASS ATL105 Western States EBT Association EBT Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 | 073, 074 (own_code_variants) | Financial Transaction Request | 58 | 0 |
| BR72_TS78 | BUYPASS ATL105 Western States EBT Association EBT Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 | 073, 074 (own_code_variants) | Financial Transaction Request | 54 | 0 |
| BR72_TS79 | BUYPASS ATL105 Western States EBT Association EBT Merchandise Return – Manual / Keyed | unconfirmed | yes | single-leg | 7 | 01 | 073, 074 (own_code_variants) | Financial Transaction Request | 55 | 0 |
| BR72_TS80 | BUYPASS ATL105 Western States EBT Association EBT Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | 7 | 82 | 073, 074 (own_code_variants) | Financial Transaction Request | 54 | 0 |
| BR72_TS81 | BUYPASS ATL105 Western States EBT Association EBT Balance Inquiry – Magnetic Stripe | unconfirmed | yes | single-leg | E | 02, 90 | 073, 074 (own_code_variants) | Financial Transaction Request | 56 | 0 |
| BR72_TS82 | BUYPASS ATL105 Western States EBT Association EBT Balance Inquiry – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | E | 91 | 073, 074 (own_code_variants) | Financial Transaction Request | 52 | 0 |
| BR72_TS83 | BUYPASS ATL105 Western States EBT Association EBT Balance Inquiry – Manual / Keyed | unconfirmed | yes | single-leg | E | 01 | 073, 074 (own_code_variants) | Financial Transaction Request | 53 | 0 |
| BR72_TS84 | BUYPASS ATL105 Western States EBT Association EBT Balance Inquiry – Contactless Mobile Commerce Device | unconfirmed | yes | single-leg | E | 82 | 073, 074 (own_code_variants) | Financial Transaction Request | 52 | 0 |

### Follow-on combinations (flow legs, not scenarios)

Reversal, time-out reversal, cancellation, void of a return and mail/phone reversal are steps of the original transaction's flow test cases (follow_on_leg_combinations.csv).

| Leg | Combination | Status | Usable flows | Blocked |
|---|---|---|---|---|
| BR72_LEG1 | Void of a Merchandise Return – Magnetic Stripe | unconfirmed | 1 | 0 |
| BR72_LEG2 | Void of a Merchandise Return – Contactless Magnetic Stripe | unconfirmed | 1 | 0 |
| BR72_LEG3 | Void of a Merchandise Return – Manual / Keyed | unconfirmed | 1 | 0 |
| BR72_LEG4 | Void of a Merchandise Return – Contactless Mobile Commerce Device | unconfirmed | 1 | 0 |
| BR72_LEG5 | Purchase Reversal – Magnetic Stripe | unconfirmed | 1 | 0 |
| BR72_LEG6 | Purchase Reversal – Contactless Magnetic Stripe | unconfirmed | 1 | 0 |
| BR72_LEG7 | Purchase Reversal – Manual / Keyed | unconfirmed | 1 | 0 |
| BR72_LEG8 | Purchase Reversal – Contactless Mobile Commerce Device | unconfirmed | 1 | 0 |
| BR72_LEG9 | Time-out Reversal – Magnetic Stripe | unconfirmed | 1 | 0 |
| BR72_LEG10 | Time-out Reversal – Contactless Magnetic Stripe | unconfirmed | 1 | 0 |
| BR72_LEG11 | Time-out Reversal – Manual / Keyed | unconfirmed | 1 | 0 |
| BR72_LEG12 | Time-out Reversal – Contactless Mobile Commerce Device | unconfirmed | 1 | 0 |

### Scenarios requiring SME confirmation

The spec neither states nor rules out these pairs; the scenario is kept and flagged.

| ID | Scenario | Open pair(s) |
|---|---|---|
| BR72_TS1 | BUYPASS ATL105 Western States EBT Association EBT Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR72_TS2 | BUYPASS ATL105 Western States EBT Association EBT Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS3 | BUYPASS ATL105 Western States EBT Association EBT Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS4 | BUYPASS ATL105 Western States EBT Association EBT Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS5 | BUYPASS ATL105 Western States EBT Association EBT Merchandise Return – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS6 | BUYPASS ATL105 Western States EBT Association EBT Merchandise Return – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS7 | BUYPASS ATL105 Western States EBT Association EBT Merchandise Return – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS8 | BUYPASS ATL105 Western States EBT Association EBT Merchandise Return – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS9 | BUYPASS ATL105 Western States EBT Association EBT Balance Inquiry – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS10 | BUYPASS ATL105 Western States EBT Association EBT Balance Inquiry – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS11 | BUYPASS ATL105 Western States EBT Association EBT Balance Inquiry – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS12 | BUYPASS ATL105 Western States EBT Association EBT Balance Inquiry – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS13 | BUYPASS ATL105 Western States EBT Association EBT Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR72_TS14 | BUYPASS ATL105 Western States EBT Association EBT Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS15 | BUYPASS ATL105 Western States EBT Association EBT Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS16 | BUYPASS ATL105 Western States EBT Association EBT Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS17 | BUYPASS ATL105 Western States EBT Association EBT Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR72_TS18 | BUYPASS ATL105 Western States EBT Association EBT Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS19 | BUYPASS ATL105 Western States EBT Association EBT Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS20 | BUYPASS ATL105 Western States EBT Association EBT Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS21 | BUYPASS ATL105 Western States EBT Association EBT Merchandise Return – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS22 | BUYPASS ATL105 Western States EBT Association EBT Merchandise Return – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS23 | BUYPASS ATL105 Western States EBT Association EBT Merchandise Return – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS24 | BUYPASS ATL105 Western States EBT Association EBT Merchandise Return – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS25 | BUYPASS ATL105 Western States EBT Association EBT Balance Inquiry – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS26 | BUYPASS ATL105 Western States EBT Association EBT Balance Inquiry – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS27 | BUYPASS ATL105 Western States EBT Association EBT Balance Inquiry – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS28 | BUYPASS ATL105 Western States EBT Association EBT Balance Inquiry – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS29 | BUYPASS ATL105 Western States EBT Association EBT Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR72_TS30 | BUYPASS ATL105 Western States EBT Association EBT Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS31 | BUYPASS ATL105 Western States EBT Association EBT Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS32 | BUYPASS ATL105 Western States EBT Association EBT Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS33 | BUYPASS ATL105 Western States EBT Association EBT Merchandise Return – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS34 | BUYPASS ATL105 Western States EBT Association EBT Merchandise Return – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS35 | BUYPASS ATL105 Western States EBT Association EBT Merchandise Return – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS36 | BUYPASS ATL105 Western States EBT Association EBT Merchandise Return – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS37 | BUYPASS ATL105 Western States EBT Association EBT Balance Inquiry – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS38 | BUYPASS ATL105 Western States EBT Association EBT Balance Inquiry – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS39 | BUYPASS ATL105 Western States EBT Association EBT Balance Inquiry – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS40 | BUYPASS ATL105 Western States EBT Association EBT Balance Inquiry – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS41 | BUYPASS ATL105 Western States EBT Association EBT Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR72_TS42 | BUYPASS ATL105 Western States EBT Association EBT Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS43 | BUYPASS ATL105 Western States EBT Association EBT Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS44 | BUYPASS ATL105 Western States EBT Association EBT Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS45 | BUYPASS ATL105 Western States EBT Association EBT Merchandise Return – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS46 | BUYPASS ATL105 Western States EBT Association EBT Merchandise Return – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS47 | BUYPASS ATL105 Western States EBT Association EBT Merchandise Return – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS48 | BUYPASS ATL105 Western States EBT Association EBT Merchandise Return – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS49 | BUYPASS ATL105 Western States EBT Association EBT Balance Inquiry – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS50 | BUYPASS ATL105 Western States EBT Association EBT Balance Inquiry – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS51 | BUYPASS ATL105 Western States EBT Association EBT Balance Inquiry – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS52 | BUYPASS ATL105 Western States EBT Association EBT Balance Inquiry – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS53 | BUYPASS ATL105 Western States EBT Association EBT Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR72_TS54 | BUYPASS ATL105 Western States EBT Association EBT Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS55 | BUYPASS ATL105 Western States EBT Association EBT Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS56 | BUYPASS ATL105 Western States EBT Association EBT Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS57 | BUYPASS ATL105 Western States EBT Association EBT Merchandise Return – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS58 | BUYPASS ATL105 Western States EBT Association EBT Merchandise Return – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS59 | BUYPASS ATL105 Western States EBT Association EBT Merchandise Return – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS60 | BUYPASS ATL105 Western States EBT Association EBT Merchandise Return – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS61 | BUYPASS ATL105 Western States EBT Association EBT Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR72_TS62 | BUYPASS ATL105 Western States EBT Association EBT Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS63 | BUYPASS ATL105 Western States EBT Association EBT Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS64 | BUYPASS ATL105 Western States EBT Association EBT Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS65 | BUYPASS ATL105 Western States EBT Association EBT Merchandise Return – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS66 | BUYPASS ATL105 Western States EBT Association EBT Merchandise Return – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS67 | BUYPASS ATL105 Western States EBT Association EBT Merchandise Return – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS68 | BUYPASS ATL105 Western States EBT Association EBT Merchandise Return – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS69 | BUYPASS ATL105 Western States EBT Association EBT Balance Inquiry – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS70 | BUYPASS ATL105 Western States EBT Association EBT Balance Inquiry – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS71 | BUYPASS ATL105 Western States EBT Association EBT Balance Inquiry – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS72 | BUYPASS ATL105 Western States EBT Association EBT Balance Inquiry – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS73 | BUYPASS ATL105 Western States EBT Association EBT Purchase/Capture – Magnetic Stripe | program-entry_mode, network-entry_mode |
| BR72_TS74 | BUYPASS ATL105 Western States EBT Association EBT Purchase/Capture – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS75 | BUYPASS ATL105 Western States EBT Association EBT Purchase/Capture – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS76 | BUYPASS ATL105 Western States EBT Association EBT Purchase/Capture – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS77 | BUYPASS ATL105 Western States EBT Association EBT Merchandise Return – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS78 | BUYPASS ATL105 Western States EBT Association EBT Merchandise Return – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS79 | BUYPASS ATL105 Western States EBT Association EBT Merchandise Return – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS80 | BUYPASS ATL105 Western States EBT Association EBT Merchandise Return – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS81 | BUYPASS ATL105 Western States EBT Association EBT Balance Inquiry – Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS82 | BUYPASS ATL105 Western States EBT Association EBT Balance Inquiry – Contactless Magnetic Stripe | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS83 | BUYPASS ATL105 Western States EBT Association EBT Balance Inquiry – Manual / Keyed | program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR72_TS84 | BUYPASS ATL105 Western States EBT Association EBT Balance Inquiry – Contactless Mobile Commerce Device | program-entry_mode, network-entry_mode, txn_category-entry_mode |

### Excluded combinations (not scenarios)

| Combination | Blocking pair | Evidence |
|---|---|---|
| ATL105 Western States EBT Association EBT EMV Contact Chip Purchase/Capture | entry_mode EMV_CONTACT (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 Western States EBT Association EBT EMV Contactless Chip Purchase/Capture | entry_mode EMV_CONTACTLESS (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 Western States EBT Association EBT Chip Fallback Purchase/Capture | entry_mode EMV_FALLBACK (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 Western States EBT Association EBT Credential on File Purchase/Capture | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 Western States EBT Association EBT EMV Contact Chip Mail/Phone Purchase | EBT x Mail/Phone Purchase; Mail/Phone Purchase x EMV Contact Chip | p.114 "Not in the list: The following transaction types are supported for EBT processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Western States EBT Association EBT EMV Contactless Chip Mail/Phone Purchase | EBT x Mail/Phone Purchase; Mail/Phone Purchase x EMV Contactless Chip | p.114 "Not in the list: The following transaction types are supported for EBT processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Western States EBT Association EBT Magnetic Stripe Mail/Phone Purchase | EBT x Mail/Phone Purchase; Mail/Phone Purchase x Magnetic Stripe | p.114 "Not in the list: The following transaction types are supported for EBT processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Western States EBT Association EBT Contactless Magnetic Stripe Mail/Phone Purchase | EBT x Mail/Phone Purchase; Mail/Phone Purchase x Contactless Magnetic Stripe | p.114 "Not in the list: The following transaction types are supported for EBT processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Western States EBT Association EBT Manual / Keyed Mail/Phone Purchase | EBT x Mail/Phone Purchase | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT Chip Fallback Mail/Phone Purchase | EBT x Mail/Phone Purchase; Mail/Phone Purchase x Chip Fallback | p.114 "Not in the list: The following transaction types are supported for EBT processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Western States EBT Association EBT Credential on File Mail/Phone Purchase | EBT x Mail/Phone Purchase | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT Contactless Mobile Commerce Device Mail/Phone Purchase | EBT x Mail/Phone Purchase; Mail/Phone Purchase x Contactless Mobile Commerce Device | p.114 "Not in the list: The following transaction types are supported for EBT processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Western States EBT Association EBT EMV Contact Chip Authorization Only | EBT x Authorization Only | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT EMV Contactless Chip Authorization Only | EBT x Authorization Only | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT Magnetic Stripe Authorization Only | EBT x Authorization Only | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT Contactless Magnetic Stripe Authorization Only | EBT x Authorization Only | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT Manual / Keyed Authorization Only | EBT x Authorization Only | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT Chip Fallback Authorization Only | EBT x Authorization Only | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT Credential on File Authorization Only | EBT x Authorization Only | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT Contactless Mobile Commerce Device Authorization Only | EBT x Authorization Only | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT EMV Contact Chip Mail/Phone Authorization Only | EBT x Mail/Phone Authorization Only; Mail/Phone Authorization Only x EMV Contact Chip | p.114 "Not in the list: The following transaction types are supported for EBT processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Western States EBT Association EBT EMV Contactless Chip Mail/Phone Authorization Only | EBT x Mail/Phone Authorization Only; Mail/Phone Authorization Only x EMV Contactless Chip | p.114 "Not in the list: The following transaction types are supported for EBT processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Western States EBT Association EBT Magnetic Stripe Mail/Phone Authorization Only | EBT x Mail/Phone Authorization Only; Mail/Phone Authorization Only x Magnetic Stripe | p.114 "Not in the list: The following transaction types are supported for EBT processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Western States EBT Association EBT Contactless Magnetic Stripe Mail/Phone Authorization Only | EBT x Mail/Phone Authorization Only; Mail/Phone Authorization Only x Contactless Magnetic Stripe | p.114 "Not in the list: The following transaction types are supported for EBT processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Western States EBT Association EBT Manual / Keyed Mail/Phone Authorization Only | EBT x Mail/Phone Authorization Only | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT Chip Fallback Mail/Phone Authorization Only | EBT x Mail/Phone Authorization Only; Mail/Phone Authorization Only x Chip Fallback | p.114 "Not in the list: The following transaction types are supported for EBT processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Western States EBT Association EBT Credential on File Mail/Phone Authorization Only | EBT x Mail/Phone Authorization Only | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT Contactless Mobile Commerce Device Mail/Phone Authorization Only | EBT x Mail/Phone Authorization Only; Mail/Phone Authorization Only x Contactless Mobile Commerce Device | p.114 "Not in the list: The following transaction types are supported for EBT processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Western States EBT Association EBT EMV Contact Chip Merchandise Return | entry_mode EMV_CONTACT (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 Western States EBT Association EBT EMV Contactless Chip Merchandise Return | entry_mode EMV_CONTACTLESS (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 Western States EBT Association EBT Chip Fallback Merchandise Return | entry_mode EMV_FALLBACK (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 Western States EBT Association EBT Credential on File Merchandise Return | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 Western States EBT Association EBT EMV Contact Chip Void of a Merchandise Return | entry_mode EMV_CONTACT (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 Western States EBT Association EBT EMV Contactless Chip Void of a Merchandise Return | entry_mode EMV_CONTACTLESS (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 Western States EBT Association EBT Chip Fallback Void of a Merchandise Return | entry_mode EMV_FALLBACK (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 Western States EBT Association EBT Credential on File Void of a Merchandise Return | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 Western States EBT Association EBT EMV Contact Chip Purchase Reversal | entry_mode EMV_CONTACT (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 Western States EBT Association EBT EMV Contactless Chip Purchase Reversal | entry_mode EMV_CONTACTLESS (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 Western States EBT Association EBT Chip Fallback Purchase Reversal | entry_mode EMV_FALLBACK (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 Western States EBT Association EBT Credential on File Purchase Reversal | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 Western States EBT Association EBT EMV Contact Chip Mail/Phone Reversal | EBT x Mail/Phone Reversal; Mail/Phone Reversal x EMV Contact Chip | p.114 "Not in the list: The following transaction types are supported for EBT processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Western States EBT Association EBT EMV Contactless Chip Mail/Phone Reversal | EBT x Mail/Phone Reversal; Mail/Phone Reversal x EMV Contactless Chip | p.114 "Not in the list: The following transaction types are supported for EBT processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Western States EBT Association EBT Magnetic Stripe Mail/Phone Reversal | EBT x Mail/Phone Reversal; Mail/Phone Reversal x Magnetic Stripe | p.114 "Not in the list: The following transaction types are supported for EBT processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Western States EBT Association EBT Contactless Magnetic Stripe Mail/Phone Reversal | EBT x Mail/Phone Reversal; Mail/Phone Reversal x Contactless Magnetic Stripe | p.114 "Not in the list: The following transaction types are supported for EBT processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Western States EBT Association EBT Manual / Keyed Mail/Phone Reversal | EBT x Mail/Phone Reversal | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT Chip Fallback Mail/Phone Reversal | EBT x Mail/Phone Reversal; Mail/Phone Reversal x Chip Fallback | p.114 "Not in the list: The following transaction types are supported for EBT processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Western States EBT Association EBT Credential on File Mail/Phone Reversal | EBT x Mail/Phone Reversal | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT Contactless Mobile Commerce Device Mail/Phone Reversal | EBT x Mail/Phone Reversal; Mail/Phone Reversal x Contactless Mobile Commerce Device | p.114 "Not in the list: The following transaction types are supported for EBT processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Western States EBT Association EBT EMV Contact Chip Time-out Reversal | entry_mode EMV_CONTACT (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 Western States EBT Association EBT EMV Contactless Chip Time-out Reversal | entry_mode EMV_CONTACTLESS (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 Western States EBT Association EBT Chip Fallback Time-out Reversal | entry_mode EMV_FALLBACK (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 Western States EBT Association EBT Credential on File Time-out Reversal | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 Western States EBT Association EBT EMV Contact Chip Cancellation | EBT x Cancellation | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT EMV Contactless Chip Cancellation | EBT x Cancellation | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT Magnetic Stripe Cancellation | EBT x Cancellation | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT Contactless Magnetic Stripe Cancellation | EBT x Cancellation | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT Manual / Keyed Cancellation | EBT x Cancellation | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT Chip Fallback Cancellation | EBT x Cancellation | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT Credential on File Cancellation | EBT x Cancellation | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT Contactless Mobile Commerce Device Cancellation | EBT x Cancellation | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT EMV Contact Chip Balance Inquiry | entry_mode EMV_CONTACT (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 Western States EBT Association EBT EMV Contactless Chip Balance Inquiry | entry_mode EMV_CONTACTLESS (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 Western States EBT Association EBT Chip Fallback Balance Inquiry | entry_mode EMV_FALLBACK (CL-EMV-SUPPORTED-CARDS) | p.160 "10.14.2.3 Supported Cards The following credit cards are supported for EMV processing:" |
| ATL105 Western States EBT Association EBT Credential on File Balance Inquiry | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions" |
| ATL105 Western States EBT Association EBT EMV Contact Chip Account Verification | EBT x Account Verification; Account Verification x EMV Contact Chip | p.114 "Not in the list: The following transaction types are supported for EBT processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Western States EBT Association EBT EMV Contactless Chip Account Verification | EBT x Account Verification; Account Verification x EMV Contactless Chip | p.114 "Not in the list: The following transaction types are supported for EBT processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Western States EBT Association EBT Magnetic Stripe Account Verification | EBT x Account Verification | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT Contactless Magnetic Stripe Account Verification | EBT x Account Verification | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT Manual / Keyed Account Verification | EBT x Account Verification | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT Chip Fallback Account Verification | EBT x Account Verification | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT Credential on File Account Verification | EBT x Account Verification | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT Contactless Mobile Commerce Device Account Verification | EBT x Account Verification | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT EMV Contact Chip Token Registration | EBT x Token Registration; Token Registration x EMV Contact Chip | p.114 "Not in the list: The following transaction types are supported for EBT processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Western States EBT Association EBT EMV Contactless Chip Token Registration | EBT x Token Registration; Token Registration x EMV Contactless Chip | p.114 "Not in the list: The following transaction types are supported for EBT processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Western States EBT Association EBT Magnetic Stripe Token Registration | EBT x Token Registration | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT Contactless Magnetic Stripe Token Registration | EBT x Token Registration | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT Manual / Keyed Token Registration | EBT x Token Registration | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT Chip Fallback Token Registration | EBT x Token Registration | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT Credential on File Token Registration | EBT x Token Registration | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT Contactless Mobile Commerce Device Token Registration | EBT x Token Registration | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT EMV Contact Chip Activate | EBT x Activate; Activate x EMV Contact Chip | p.114 "Not in the list: The following transaction types are supported for EBT processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Western States EBT Association EBT EMV Contactless Chip Activate | EBT x Activate; Activate x EMV Contactless Chip | p.114 "Not in the list: The following transaction types are supported for EBT processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Western States EBT Association EBT Magnetic Stripe Activate | EBT x Activate | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT Contactless Magnetic Stripe Activate | EBT x Activate | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT Manual / Keyed Activate | EBT x Activate | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT Chip Fallback Activate | EBT x Activate | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT Credential on File Activate | EBT x Activate | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT Contactless Mobile Commerce Device Activate | EBT x Activate | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT EMV Contact Chip Deactivate | EBT x Deactivate; Deactivate x EMV Contact Chip | p.114 "Not in the list: The following transaction types are supported for EBT processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Western States EBT Association EBT EMV Contactless Chip Deactivate | EBT x Deactivate; Deactivate x EMV Contactless Chip | p.114 "Not in the list: The following transaction types are supported for EBT processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Western States EBT Association EBT Magnetic Stripe Deactivate | EBT x Deactivate | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT Contactless Magnetic Stripe Deactivate | EBT x Deactivate | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT Manual / Keyed Deactivate | EBT x Deactivate | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT Chip Fallback Deactivate | EBT x Deactivate | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT Credential on File Deactivate | EBT x Deactivate | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT Contactless Mobile Commerce Device Deactivate | EBT x Deactivate | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT EMV Contact Chip Balance Merge | EBT x Balance Merge; Balance Merge x EMV Contact Chip | p.114 "Not in the list: The following transaction types are supported for EBT processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Western States EBT Association EBT EMV Contactless Chip Balance Merge | EBT x Balance Merge; Balance Merge x EMV Contactless Chip | p.114 "Not in the list: The following transaction types are supported for EBT processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Western States EBT Association EBT Magnetic Stripe Balance Merge | EBT x Balance Merge | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT Contactless Magnetic Stripe Balance Merge | EBT x Balance Merge | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT Manual / Keyed Balance Merge | EBT x Balance Merge | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT Chip Fallback Balance Merge | EBT x Balance Merge | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT Credential on File Balance Merge | EBT x Balance Merge | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT Contactless Mobile Commerce Device Balance Merge | EBT x Balance Merge | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT EMV Contact Chip Replace Card | EBT x Replace Card; Replace Card x EMV Contact Chip | p.114 "Not in the list: The following transaction types are supported for EBT processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Western States EBT Association EBT EMV Contactless Chip Replace Card | EBT x Replace Card; Replace Card x EMV Contactless Chip | p.114 "Not in the list: The following transaction types are supported for EBT processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Western States EBT Association EBT Magnetic Stripe Replace Card | EBT x Replace Card | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT Contactless Magnetic Stripe Replace Card | EBT x Replace Card | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT Manual / Keyed Replace Card | EBT x Replace Card | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT Chip Fallback Replace Card | EBT x Replace Card | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT Credential on File Replace Card | EBT x Replace Card | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT Contactless Mobile Commerce Device Replace Card | EBT x Replace Card | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT EMV Contact Chip Recharge Card | EBT x Recharge Card; Recharge Card x EMV Contact Chip | p.114 "Not in the list: The following transaction types are supported for EBT processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Western States EBT Association EBT EMV Contactless Chip Recharge Card | EBT x Recharge Card; Recharge Card x EMV Contactless Chip | p.114 "Not in the list: The following transaction types are supported for EBT processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Western States EBT Association EBT Magnetic Stripe Recharge Card | EBT x Recharge Card | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT Contactless Magnetic Stripe Recharge Card | EBT x Recharge Card | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT Manual / Keyed Recharge Card | EBT x Recharge Card | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT Chip Fallback Recharge Card | EBT x Recharge Card | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT Credential on File Recharge Card | EBT x Recharge Card | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT Contactless Mobile Commerce Device Recharge Card | EBT x Recharge Card | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT EMV Contact Chip RBC Loyalty Lookup | EBT x RBC Loyalty Lookup; RBC Loyalty Lookup x EMV Contact Chip | p.114 "Not in the list: The following transaction types are supported for EBT processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Western States EBT Association EBT EMV Contactless Chip RBC Loyalty Lookup | EBT x RBC Loyalty Lookup; RBC Loyalty Lookup x EMV Contactless Chip | p.114 "Not in the list: The following transaction types are supported for EBT processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Western States EBT Association EBT Magnetic Stripe RBC Loyalty Lookup | EBT x RBC Loyalty Lookup | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT Contactless Magnetic Stripe RBC Loyalty Lookup | EBT x RBC Loyalty Lookup | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT Manual / Keyed RBC Loyalty Lookup | EBT x RBC Loyalty Lookup | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT Chip Fallback RBC Loyalty Lookup | EBT x RBC Loyalty Lookup | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT Credential on File RBC Loyalty Lookup | EBT x RBC Loyalty Lookup | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT Contactless Mobile Commerce Device RBC Loyalty Lookup | EBT x RBC Loyalty Lookup | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT EMV Contact Chip Loyalty Advice Function | EBT x Loyalty Advice Function; Loyalty Advice Function x EMV Contact Chip | p.114 "Not in the list: The following transaction types are supported for EBT processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Western States EBT Association EBT EMV Contactless Chip Loyalty Advice Function | EBT x Loyalty Advice Function; Loyalty Advice Function x EMV Contactless Chip | p.114 "Not in the list: The following transaction types are supported for EBT processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Western States EBT Association EBT Magnetic Stripe Loyalty Advice Function | EBT x Loyalty Advice Function | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT Contactless Magnetic Stripe Loyalty Advice Function | EBT x Loyalty Advice Function | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT Manual / Keyed Loyalty Advice Function | EBT x Loyalty Advice Function | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT Chip Fallback Loyalty Advice Function | EBT x Loyalty Advice Function | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT Credential on File Loyalty Advice Function | EBT x Loyalty Advice Function | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |
| ATL105 Western States EBT Association EBT Contactless Mobile Commerce Device Loyalty Advice Function | EBT x Loyalty Advice Function | p.114 "Not in the list: The following transaction types are supported for EBT processing:" |

### Spec citations behind these scenarios

-  p.512 (Appendix C): "65 Western States EBT Association EBT"
- SRC-ATL105-PDF-001 p.81 (anchored:A-SALE-PREAUTH-TRACK): "If a Pre-Auth transaction is approved offline, the full track data must be sent. Also if a Sale transaction is approved offline, the full track data must be sent"
- SRC-ATL105-PDF-001 p.114 (10.5.3 Supported Transaction Types): "The following transaction types are supported for EBT processing: ... Food Stamp Balance Inquiry"
- SRC-ATL105-PDF-001 p.114 (10.5.3 Supported Transaction Types): "The following transaction types are supported for EBT processing: ... Food Stamp Purchase"
- SRC-ATL105-PDF-001 p.114 (10.5.3 Supported Transaction Types): "The following transaction types are supported for EBT processing: ... Food Stamp Return"

