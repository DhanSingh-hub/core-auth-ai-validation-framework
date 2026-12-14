# Business Requirements - full-atl105

Selection: **platform=BUYPASS, spec=ATL105**. A Business Requirement (BR) is one Platform x Spec x Network x Card Program inside the selection; every spec-evaluated original transaction category x entry mode under it is a Scenario. Follow-on categories are flow legs.

- Dimension mapping status: **candidate** (not SME-approved; built with --allow-unapproved)
- Mapping built from the current knowledge base: **True**
- Validation: **passed**
- Built: 2026-12-10T14:48:49.986819+00:00

| BR | Name | Spec | Scenarios | valid | valid (conditional) | requires SME | multi-leg | with gaps | excluded | supporting rules |
|---|---|---|---|---|---|---|---|---|---|---|
| BR65 | BUYPASS ATL105 Shazam PINless POS Debit | ATL105 2026-5 | 10 | 0 | 0 | 10 | 0 | 10 | 145 | 145 |

## BR65. BUYPASS ATL105 Shazam PINless POS Debit

`BR-DBC7BD07` - status **built**

Programs: PINless POS Debit 10. Transaction categories: 2. Entry modes: 5. Scenarios with a pre-authorized variant: 0.

### Scenarios

| ID | Scenario | Status | SME | Kind | Txn type | Entry mode | Card type | Message | Rules | Gaps |
|---|---|---|---|---|---|---|---|---|---|---|
| BR65_TS1 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip | unconfirmed | yes | single-leg | 0, 4 | 05, 95 |  (awaiting_sme) | EMV Financial Transaction Request | 122 | 1 |
| BR65_TS2 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip | unconfirmed | yes | single-leg | 0, 4 | 07, 86 |  (awaiting_sme) | EMV Financial Transaction Request | 98 | 1 |
| BR65_TS3 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg | 0, 4 | 02, 90 |  (awaiting_sme) | Financial Transaction Request | 35 | 1 |
| BR65_TS4 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 0, 4 | 91 |  (awaiting_sme) | Financial Transaction Request | 31 | 1 |
| BR65_TS5 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback | unconfirmed | yes | single-leg | 0, 4 | 80 |  (awaiting_sme) | Financial Transaction Request | 47 | 1 |
| BR65_TS6 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contact Chip | unconfirmed | yes | single-leg | 7 | 05, 95 |  (awaiting_sme) | EMV Financial Transaction Request | 123 | 1 |
| BR65_TS7 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contactless Chip | unconfirmed | yes | single-leg | 7 | 07, 86 |  (awaiting_sme) | EMV Financial Transaction Request | 99 | 1 |
| BR65_TS8 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 |  (awaiting_sme) | Financial Transaction Request | 34 | 1 |
| BR65_TS9 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 |  (awaiting_sme) | Financial Transaction Request | 30 | 1 |
| BR65_TS10 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Chip Fallback | unconfirmed | yes | single-leg | 7 | 80 |  (awaiting_sme) | Financial Transaction Request | 46 | 1 |
| BR65_TS11 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip | unconfirmed | yes | single-leg | 0, 4 | 05, 95 |  (awaiting_sme) | EMV Financial Transaction Request | 122 | 1 |
| BR65_TS12 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip | unconfirmed | yes | single-leg | 0, 4 | 07, 86 |  (awaiting_sme) | EMV Financial Transaction Request | 98 | 1 |
| BR65_TS13 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg | 0, 4 | 02, 90 |  (awaiting_sme) | Financial Transaction Request | 35 | 1 |
| BR65_TS14 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 0, 4 | 91 |  (awaiting_sme) | Financial Transaction Request | 31 | 1 |
| BR65_TS15 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback | unconfirmed | yes | single-leg | 0, 4 | 80 |  (awaiting_sme) | Financial Transaction Request | 47 | 1 |
| BR65_TS16 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip | unconfirmed | yes | single-leg | 0, 4 | 05, 95 |  (awaiting_sme) | EMV Financial Transaction Request | 122 | 1 |
| BR65_TS17 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip | unconfirmed | yes | single-leg | 0, 4 | 07, 86 |  (awaiting_sme) | EMV Financial Transaction Request | 98 | 1 |
| BR65_TS18 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg | 0, 4 | 02, 90 |  (awaiting_sme) | Financial Transaction Request | 35 | 1 |
| BR65_TS19 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 0, 4 | 91 |  (awaiting_sme) | Financial Transaction Request | 31 | 1 |
| BR65_TS20 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback | unconfirmed | yes | single-leg | 0, 4 | 80 |  (awaiting_sme) | Financial Transaction Request | 47 | 1 |
| BR65_TS21 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contact Chip | unconfirmed | yes | single-leg | 7 | 05, 95 |  (awaiting_sme) | EMV Financial Transaction Request | 123 | 1 |
| BR65_TS22 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contactless Chip | unconfirmed | yes | single-leg | 7 | 07, 86 |  (awaiting_sme) | EMV Financial Transaction Request | 99 | 1 |
| BR65_TS23 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 |  (awaiting_sme) | Financial Transaction Request | 34 | 1 |
| BR65_TS24 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 |  (awaiting_sme) | Financial Transaction Request | 30 | 1 |
| BR65_TS25 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Chip Fallback | unconfirmed | yes | single-leg | 7 | 80 |  (awaiting_sme) | Financial Transaction Request | 46 | 1 |
| BR65_TS26 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip | unconfirmed | yes | single-leg | 0, 4 | 05, 95 |  (awaiting_sme) | EMV Financial Transaction Request | 122 | 1 |
| BR65_TS27 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip | unconfirmed | yes | single-leg | 0, 4 | 07, 86 |  (awaiting_sme) | EMV Financial Transaction Request | 98 | 1 |
| BR65_TS28 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg | 0, 4 | 02, 90 |  (awaiting_sme) | Financial Transaction Request | 35 | 1 |
| BR65_TS29 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 0, 4 | 91 |  (awaiting_sme) | Financial Transaction Request | 31 | 1 |
| BR65_TS30 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback | unconfirmed | yes | single-leg | 0, 4 | 80 |  (awaiting_sme) | Financial Transaction Request | 47 | 1 |
| BR65_TS31 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contact Chip | unconfirmed | yes | single-leg | 7 | 05, 95 |  (awaiting_sme) | EMV Financial Transaction Request | 123 | 1 |
| BR65_TS32 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contactless Chip | unconfirmed | yes | single-leg | 7 | 07, 86 |  (awaiting_sme) | EMV Financial Transaction Request | 99 | 1 |
| BR65_TS33 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 |  (awaiting_sme) | Financial Transaction Request | 34 | 1 |
| BR65_TS34 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 |  (awaiting_sme) | Financial Transaction Request | 30 | 1 |
| BR65_TS35 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Chip Fallback | unconfirmed | yes | single-leg | 7 | 80 |  (awaiting_sme) | Financial Transaction Request | 46 | 1 |
| BR65_TS36 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip | unconfirmed | yes | single-leg | 0, 4 | 05, 95 |  (awaiting_sme) | EMV Financial Transaction Request | 122 | 1 |
| BR65_TS37 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip | unconfirmed | yes | single-leg | 0, 4 | 07, 86 |  (awaiting_sme) | EMV Financial Transaction Request | 98 | 1 |
| BR65_TS38 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg | 0, 4 | 02, 90 |  (awaiting_sme) | Financial Transaction Request | 35 | 1 |
| BR65_TS39 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 0, 4 | 91 |  (awaiting_sme) | Financial Transaction Request | 31 | 1 |
| BR65_TS40 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback | unconfirmed | yes | single-leg | 0, 4 | 80 |  (awaiting_sme) | Financial Transaction Request | 47 | 1 |
| BR65_TS41 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contact Chip | unconfirmed | yes | single-leg | 7 | 05, 95 |  (awaiting_sme) | EMV Financial Transaction Request | 123 | 1 |
| BR65_TS42 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contactless Chip | unconfirmed | yes | single-leg | 7 | 07, 86 |  (awaiting_sme) | EMV Financial Transaction Request | 99 | 1 |
| BR65_TS43 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 |  (awaiting_sme) | Financial Transaction Request | 34 | 1 |
| BR65_TS44 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 |  (awaiting_sme) | Financial Transaction Request | 30 | 1 |
| BR65_TS45 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Chip Fallback | unconfirmed | yes | single-leg | 7 | 80 |  (awaiting_sme) | Financial Transaction Request | 46 | 1 |
| BR65_TS46 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip | unconfirmed | yes | single-leg | 0, 4 | 05, 95 |  (awaiting_sme) | EMV Financial Transaction Request | 122 | 1 |
| BR65_TS47 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip | unconfirmed | yes | single-leg | 0, 4 | 07, 86 |  (awaiting_sme) | EMV Financial Transaction Request | 98 | 1 |
| BR65_TS48 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg | 0, 4 | 02, 90 |  (awaiting_sme) | Financial Transaction Request | 35 | 1 |
| BR65_TS49 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 0, 4 | 91 |  (awaiting_sme) | Financial Transaction Request | 31 | 1 |
| BR65_TS50 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback | unconfirmed | yes | single-leg | 0, 4 | 80 |  (awaiting_sme) | Financial Transaction Request | 47 | 1 |
| BR65_TS51 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contact Chip | unconfirmed | yes | single-leg | 7 | 05, 95 |  (awaiting_sme) | EMV Financial Transaction Request | 123 | 1 |
| BR65_TS52 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contactless Chip | unconfirmed | yes | single-leg | 7 | 07, 86 |  (awaiting_sme) | EMV Financial Transaction Request | 99 | 1 |
| BR65_TS53 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 |  (awaiting_sme) | Financial Transaction Request | 34 | 1 |
| BR65_TS54 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 |  (awaiting_sme) | Financial Transaction Request | 30 | 1 |
| BR65_TS55 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Chip Fallback | unconfirmed | yes | single-leg | 7 | 80 |  (awaiting_sme) | Financial Transaction Request | 46 | 1 |
| BR65_TS56 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip | unconfirmed | yes | single-leg | 0, 4 | 05, 95 |  (awaiting_sme) | EMV Financial Transaction Request | 122 | 1 |
| BR65_TS57 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip | unconfirmed | yes | single-leg | 0, 4 | 07, 86 |  (awaiting_sme) | EMV Financial Transaction Request | 98 | 1 |
| BR65_TS58 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg | 0, 4 | 02, 90 |  (awaiting_sme) | Financial Transaction Request | 35 | 1 |
| BR65_TS59 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 0, 4 | 91 |  (awaiting_sme) | Financial Transaction Request | 31 | 1 |
| BR65_TS60 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback | unconfirmed | yes | single-leg | 0, 4 | 80 |  (awaiting_sme) | Financial Transaction Request | 47 | 1 |
| BR65_TS61 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contact Chip | unconfirmed | yes | single-leg | 7 | 05, 95 |  (awaiting_sme) | EMV Financial Transaction Request | 123 | 1 |
| BR65_TS62 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contactless Chip | unconfirmed | yes | single-leg | 7 | 07, 86 |  (awaiting_sme) | EMV Financial Transaction Request | 99 | 1 |
| BR65_TS63 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 |  (awaiting_sme) | Financial Transaction Request | 34 | 1 |
| BR65_TS64 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 |  (awaiting_sme) | Financial Transaction Request | 30 | 1 |
| BR65_TS65 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Chip Fallback | unconfirmed | yes | single-leg | 7 | 80 |  (awaiting_sme) | Financial Transaction Request | 46 | 1 |
| BR65_TS66 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip | unconfirmed | yes | single-leg | 0, 4 | 05, 95 |  (awaiting_sme) | EMV Financial Transaction Request | 122 | 1 |
| BR65_TS67 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip | unconfirmed | yes | single-leg | 0, 4 | 07, 86 |  (awaiting_sme) | EMV Financial Transaction Request | 98 | 1 |
| BR65_TS68 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe | unconfirmed | yes | single-leg | 0, 4 | 02, 90 |  (awaiting_sme) | Financial Transaction Request | 35 | 1 |
| BR65_TS69 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 0, 4 | 91 |  (awaiting_sme) | Financial Transaction Request | 31 | 1 |
| BR65_TS70 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback | unconfirmed | yes | single-leg | 0, 4 | 80 |  (awaiting_sme) | Financial Transaction Request | 47 | 1 |
| BR65_TS71 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contact Chip | unconfirmed | yes | single-leg | 7 | 05, 95 |  (awaiting_sme) | EMV Financial Transaction Request | 123 | 1 |
| BR65_TS72 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contactless Chip | unconfirmed | yes | single-leg | 7 | 07, 86 |  (awaiting_sme) | EMV Financial Transaction Request | 99 | 1 |
| BR65_TS73 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 02, 90 |  (awaiting_sme) | Financial Transaction Request | 34 | 1 |
| BR65_TS74 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Contactless Magnetic Stripe | unconfirmed | yes | single-leg | 7 | 91 |  (awaiting_sme) | Financial Transaction Request | 30 | 1 |
| BR65_TS75 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Chip Fallback | unconfirmed | yes | single-leg | 7 | 80 |  (awaiting_sme) | Financial Transaction Request | 46 | 1 |

### Follow-on combinations (flow legs, not scenarios)

Reversal, time-out reversal, cancellation, void of a return and mail/phone reversal are steps of the original transaction's flow test cases (follow_on_leg_combinations.csv).

| Leg | Combination | Status | Usable flows | Blocked |
|---|---|---|---|---|
| BR65_LEG1 | Time-out Reversal – EMV Contact Chip | unconfirmed | 1 | 0 |
| BR65_LEG2 | Time-out Reversal – EMV Contactless Chip | unconfirmed | 1 | 0 |
| BR65_LEG3 | Time-out Reversal – Magnetic Stripe | unconfirmed | 1 | 0 |
| BR65_LEG4 | Time-out Reversal – Contactless Magnetic Stripe | unconfirmed | 1 | 0 |
| BR65_LEG5 | Time-out Reversal – Chip Fallback | unconfirmed | 1 | 0 |

### Scenarios requiring SME confirmation

The spec neither states nor rules out these pairs; the scenario is kept and flagged.

| ID | Scenario | Open pair(s) |
|---|---|---|
| BR65_TS1 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip | program-network, program-entry_mode, network-entry_mode |
| BR65_TS2 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip | program-network, program-entry_mode, network-entry_mode |
| BR65_TS3 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe | program-network, program-entry_mode, network-entry_mode |
| BR65_TS4 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe | program-network, program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR65_TS5 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback | program-network, program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR65_TS6 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contact Chip | program-network, program-entry_mode, network-entry_mode |
| BR65_TS7 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contactless Chip | program-network, program-entry_mode, network-entry_mode |
| BR65_TS8 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Magnetic Stripe | program-network, program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR65_TS9 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Contactless Magnetic Stripe | program-network, program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR65_TS10 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Chip Fallback | program-network, program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR65_TS11 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip | program-network, program-entry_mode, network-entry_mode |
| BR65_TS12 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip | program-network, program-entry_mode, network-entry_mode |
| BR65_TS13 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe | program-network, program-entry_mode, network-entry_mode |
| BR65_TS14 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe | program-network, program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR65_TS15 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback | program-network, program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR65_TS16 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip | program-network, program-entry_mode, network-entry_mode |
| BR65_TS17 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip | program-network, program-entry_mode, network-entry_mode |
| BR65_TS18 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe | program-network, program-entry_mode, network-entry_mode |
| BR65_TS19 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe | program-network, program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR65_TS20 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback | program-network, program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR65_TS21 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contact Chip | program-network, program-entry_mode, network-entry_mode |
| BR65_TS22 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contactless Chip | program-network, program-entry_mode, network-entry_mode |
| BR65_TS23 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Magnetic Stripe | program-network, program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR65_TS24 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Contactless Magnetic Stripe | program-network, program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR65_TS25 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Chip Fallback | program-network, program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR65_TS26 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip | program-network, program-entry_mode, network-entry_mode |
| BR65_TS27 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip | program-network, program-entry_mode, network-entry_mode |
| BR65_TS28 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe | program-network, program-entry_mode, network-entry_mode |
| BR65_TS29 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe | program-network, program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR65_TS30 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback | program-network, program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR65_TS31 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contact Chip | program-network, program-entry_mode, network-entry_mode |
| BR65_TS32 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contactless Chip | program-network, program-entry_mode, network-entry_mode |
| BR65_TS33 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Magnetic Stripe | program-network, program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR65_TS34 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Contactless Magnetic Stripe | program-network, program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR65_TS35 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Chip Fallback | program-network, program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR65_TS36 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip | program-network, program-entry_mode, network-entry_mode |
| BR65_TS37 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip | program-network, program-entry_mode, network-entry_mode |
| BR65_TS38 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe | program-network, program-entry_mode, network-entry_mode |
| BR65_TS39 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe | program-network, program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR65_TS40 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback | program-network, program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR65_TS41 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contact Chip | program-network, program-entry_mode, network-entry_mode |
| BR65_TS42 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contactless Chip | program-network, program-entry_mode, network-entry_mode |
| BR65_TS43 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Magnetic Stripe | program-network, program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR65_TS44 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Contactless Magnetic Stripe | program-network, program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR65_TS45 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Chip Fallback | program-network, program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR65_TS46 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip | program-network, program-entry_mode, network-entry_mode |
| BR65_TS47 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip | program-network, program-entry_mode, network-entry_mode |
| BR65_TS48 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe | program-network, program-entry_mode, network-entry_mode |
| BR65_TS49 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe | program-network, program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR65_TS50 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback | program-network, program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR65_TS51 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contact Chip | program-network, program-entry_mode, network-entry_mode |
| BR65_TS52 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contactless Chip | program-network, program-entry_mode, network-entry_mode |
| BR65_TS53 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Magnetic Stripe | program-network, program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR65_TS54 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Contactless Magnetic Stripe | program-network, program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR65_TS55 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Chip Fallback | program-network, program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR65_TS56 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip | program-network, program-entry_mode, network-entry_mode |
| BR65_TS57 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip | program-network, program-entry_mode, network-entry_mode |
| BR65_TS58 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe | program-network, program-entry_mode, network-entry_mode |
| BR65_TS59 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe | program-network, program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR65_TS60 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback | program-network, program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR65_TS61 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contact Chip | program-network, program-entry_mode, network-entry_mode |
| BR65_TS62 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contactless Chip | program-network, program-entry_mode, network-entry_mode |
| BR65_TS63 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Magnetic Stripe | program-network, program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR65_TS64 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Contactless Magnetic Stripe | program-network, program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR65_TS65 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Chip Fallback | program-network, program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR65_TS66 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contact Chip | program-network, program-entry_mode, network-entry_mode |
| BR65_TS67 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – EMV Contactless Chip | program-network, program-entry_mode, network-entry_mode |
| BR65_TS68 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Magnetic Stripe | program-network, program-entry_mode, network-entry_mode |
| BR65_TS69 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Contactless Magnetic Stripe | program-network, program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR65_TS70 | BUYPASS ATL105 Shazam PINless POS Debit Purchase/Capture – Chip Fallback | program-network, program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR65_TS71 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contact Chip | program-network, program-entry_mode, network-entry_mode |
| BR65_TS72 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – EMV Contactless Chip | program-network, program-entry_mode, network-entry_mode |
| BR65_TS73 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Magnetic Stripe | program-network, program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR65_TS74 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Contactless Magnetic Stripe | program-network, program-entry_mode, network-entry_mode, txn_category-entry_mode |
| BR65_TS75 | BUYPASS ATL105 Shazam PINless POS Debit Merchandise Return – Chip Fallback | program-network, program-entry_mode, network-entry_mode, txn_category-entry_mode |

### Excluded combinations (not scenarios)

| Combination | Blocking pair | Evidence |
|---|---|---|
| ATL105 Shazam PINless POS Debit Manual / Keyed Purchase/Capture | entry_mode MANUAL (CL-PINLESS-CARD-REQUIREMENTS) | p.106 "For MSR, Card must be swiped at a POS device" |
| ATL105 Shazam PINless POS Debit Credential on File Purchase/Capture | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10); entry_mode CREDENTIAL_ON_FILE (CL-PINLESS-CARD-REQUIREMENTS) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions"; p.106 "For MSR, Card must be swiped at a POS device" |
| ATL105 Shazam PINless POS Debit Contactless Mobile Commerce Device Purchase/Capture | entry_mode CONTACTLESS_MOBILE (CL-PINLESS-CARD-REQUIREMENTS) | p.106 "For MSR, Card must be swiped at a POS device" |
| ATL105 Shazam PINless POS Debit EMV Contact Chip Mail/Phone Purchase | PINless POS Debit x Mail/Phone Purchase; Mail/Phone Purchase x EMV Contact Chip | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Shazam PINless POS Debit EMV Contactless Chip Mail/Phone Purchase | PINless POS Debit x Mail/Phone Purchase; Mail/Phone Purchase x EMV Contactless Chip | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Shazam PINless POS Debit Magnetic Stripe Mail/Phone Purchase | PINless POS Debit x Mail/Phone Purchase; Mail/Phone Purchase x Magnetic Stripe | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Shazam PINless POS Debit Contactless Magnetic Stripe Mail/Phone Purchase | PINless POS Debit x Mail/Phone Purchase; Mail/Phone Purchase x Contactless Magnetic Stripe | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Shazam PINless POS Debit Manual / Keyed Mail/Phone Purchase | PINless POS Debit x Mail/Phone Purchase | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Chip Fallback Mail/Phone Purchase | PINless POS Debit x Mail/Phone Purchase; Mail/Phone Purchase x Chip Fallback | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Shazam PINless POS Debit Credential on File Mail/Phone Purchase | PINless POS Debit x Mail/Phone Purchase | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Contactless Mobile Commerce Device Mail/Phone Purchase | PINless POS Debit x Mail/Phone Purchase; Mail/Phone Purchase x Contactless Mobile Commerce Device | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Shazam PINless POS Debit EMV Contact Chip Authorization Only | PINless POS Debit x Authorization Only | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit EMV Contactless Chip Authorization Only | PINless POS Debit x Authorization Only | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Magnetic Stripe Authorization Only | PINless POS Debit x Authorization Only | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Contactless Magnetic Stripe Authorization Only | PINless POS Debit x Authorization Only | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Manual / Keyed Authorization Only | PINless POS Debit x Authorization Only | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Chip Fallback Authorization Only | PINless POS Debit x Authorization Only | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Credential on File Authorization Only | PINless POS Debit x Authorization Only | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Contactless Mobile Commerce Device Authorization Only | PINless POS Debit x Authorization Only | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit EMV Contact Chip Mail/Phone Authorization Only | PINless POS Debit x Mail/Phone Authorization Only; Mail/Phone Authorization Only x EMV Contact Chip | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Shazam PINless POS Debit EMV Contactless Chip Mail/Phone Authorization Only | PINless POS Debit x Mail/Phone Authorization Only; Mail/Phone Authorization Only x EMV Contactless Chip | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Shazam PINless POS Debit Magnetic Stripe Mail/Phone Authorization Only | PINless POS Debit x Mail/Phone Authorization Only; Mail/Phone Authorization Only x Magnetic Stripe | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Shazam PINless POS Debit Contactless Magnetic Stripe Mail/Phone Authorization Only | PINless POS Debit x Mail/Phone Authorization Only; Mail/Phone Authorization Only x Contactless Magnetic Stripe | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Shazam PINless POS Debit Manual / Keyed Mail/Phone Authorization Only | PINless POS Debit x Mail/Phone Authorization Only | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Chip Fallback Mail/Phone Authorization Only | PINless POS Debit x Mail/Phone Authorization Only; Mail/Phone Authorization Only x Chip Fallback | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Shazam PINless POS Debit Credential on File Mail/Phone Authorization Only | PINless POS Debit x Mail/Phone Authorization Only | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Contactless Mobile Commerce Device Mail/Phone Authorization Only | PINless POS Debit x Mail/Phone Authorization Only; Mail/Phone Authorization Only x Contactless Mobile Commerce Device | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Shazam PINless POS Debit Manual / Keyed Merchandise Return | entry_mode MANUAL (CL-PINLESS-CARD-REQUIREMENTS) | p.106 "For MSR, Card must be swiped at a POS device" |
| ATL105 Shazam PINless POS Debit Credential on File Merchandise Return | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10); entry_mode CREDENTIAL_ON_FILE (CL-PINLESS-CARD-REQUIREMENTS) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions"; p.106 "For MSR, Card must be swiped at a POS device" |
| ATL105 Shazam PINless POS Debit Contactless Mobile Commerce Device Merchandise Return | entry_mode CONTACTLESS_MOBILE (CL-PINLESS-CARD-REQUIREMENTS) | p.106 "For MSR, Card must be swiped at a POS device" |
| ATL105 Shazam PINless POS Debit EMV Contact Chip Void of a Merchandise Return | PINless POS Debit x Void of a Merchandise Return | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit EMV Contactless Chip Void of a Merchandise Return | PINless POS Debit x Void of a Merchandise Return | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Magnetic Stripe Void of a Merchandise Return | PINless POS Debit x Void of a Merchandise Return | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Contactless Magnetic Stripe Void of a Merchandise Return | PINless POS Debit x Void of a Merchandise Return | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Manual / Keyed Void of a Merchandise Return | PINless POS Debit x Void of a Merchandise Return | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Chip Fallback Void of a Merchandise Return | PINless POS Debit x Void of a Merchandise Return | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Credential on File Void of a Merchandise Return | PINless POS Debit x Void of a Merchandise Return | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Contactless Mobile Commerce Device Void of a Merchandise Return | PINless POS Debit x Void of a Merchandise Return | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit EMV Contact Chip Purchase Reversal | PINless POS Debit x Purchase Reversal | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit EMV Contactless Chip Purchase Reversal | PINless POS Debit x Purchase Reversal | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Magnetic Stripe Purchase Reversal | PINless POS Debit x Purchase Reversal | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Contactless Magnetic Stripe Purchase Reversal | PINless POS Debit x Purchase Reversal | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Manual / Keyed Purchase Reversal | PINless POS Debit x Purchase Reversal | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Chip Fallback Purchase Reversal | PINless POS Debit x Purchase Reversal | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Credential on File Purchase Reversal | PINless POS Debit x Purchase Reversal | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Contactless Mobile Commerce Device Purchase Reversal | PINless POS Debit x Purchase Reversal | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit EMV Contact Chip Mail/Phone Reversal | PINless POS Debit x Mail/Phone Reversal; Mail/Phone Reversal x EMV Contact Chip | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Shazam PINless POS Debit EMV Contactless Chip Mail/Phone Reversal | PINless POS Debit x Mail/Phone Reversal; Mail/Phone Reversal x EMV Contactless Chip | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Shazam PINless POS Debit Magnetic Stripe Mail/Phone Reversal | PINless POS Debit x Mail/Phone Reversal; Mail/Phone Reversal x Magnetic Stripe | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Shazam PINless POS Debit Contactless Magnetic Stripe Mail/Phone Reversal | PINless POS Debit x Mail/Phone Reversal; Mail/Phone Reversal x Contactless Magnetic Stripe | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Shazam PINless POS Debit Manual / Keyed Mail/Phone Reversal | PINless POS Debit x Mail/Phone Reversal | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Chip Fallback Mail/Phone Reversal | PINless POS Debit x Mail/Phone Reversal; Mail/Phone Reversal x Chip Fallback | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Shazam PINless POS Debit Credential on File Mail/Phone Reversal | PINless POS Debit x Mail/Phone Reversal | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Contactless Mobile Commerce Device Mail/Phone Reversal | PINless POS Debit x Mail/Phone Reversal; Mail/Phone Reversal x Contactless Mobile Commerce Device | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:"; p.695 "Mail and/or telephone order (customer not present)" |
| ATL105 Shazam PINless POS Debit Manual / Keyed Time-out Reversal | entry_mode MANUAL (CL-PINLESS-CARD-REQUIREMENTS) | p.106 "For MSR, Card must be swiped at a POS device" |
| ATL105 Shazam PINless POS Debit Credential on File Time-out Reversal | entry_mode CREDENTIAL_ON_FILE (CL-COF-ENTRY-MODE-10); entry_mode CREDENTIAL_ON_FILE (CL-PINLESS-CARD-REQUIREMENTS) | p.638 "Entry Mode 10 is applicable to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions"; p.106 "For MSR, Card must be swiped at a POS device" |
| ATL105 Shazam PINless POS Debit Contactless Mobile Commerce Device Time-out Reversal | entry_mode CONTACTLESS_MOBILE (CL-PINLESS-CARD-REQUIREMENTS) | p.106 "For MSR, Card must be swiped at a POS device" |
| ATL105 Shazam PINless POS Debit EMV Contact Chip Cancellation | PINless POS Debit x Cancellation | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit EMV Contactless Chip Cancellation | PINless POS Debit x Cancellation | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Magnetic Stripe Cancellation | PINless POS Debit x Cancellation | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Contactless Magnetic Stripe Cancellation | PINless POS Debit x Cancellation | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Manual / Keyed Cancellation | PINless POS Debit x Cancellation | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Chip Fallback Cancellation | PINless POS Debit x Cancellation | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Credential on File Cancellation | PINless POS Debit x Cancellation | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Contactless Mobile Commerce Device Cancellation | PINless POS Debit x Cancellation | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit EMV Contact Chip Balance Inquiry | PINless POS Debit x Balance Inquiry | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit EMV Contactless Chip Balance Inquiry | PINless POS Debit x Balance Inquiry | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Magnetic Stripe Balance Inquiry | PINless POS Debit x Balance Inquiry | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Contactless Magnetic Stripe Balance Inquiry | PINless POS Debit x Balance Inquiry | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Manual / Keyed Balance Inquiry | PINless POS Debit x Balance Inquiry | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Chip Fallback Balance Inquiry | PINless POS Debit x Balance Inquiry | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Credential on File Balance Inquiry | PINless POS Debit x Balance Inquiry | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Contactless Mobile Commerce Device Balance Inquiry | PINless POS Debit x Balance Inquiry | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit EMV Contact Chip Account Verification | PINless POS Debit x Account Verification; Account Verification x EMV Contact Chip | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Shazam PINless POS Debit EMV Contactless Chip Account Verification | PINless POS Debit x Account Verification; Account Verification x EMV Contactless Chip | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Shazam PINless POS Debit Magnetic Stripe Account Verification | PINless POS Debit x Account Verification | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Contactless Magnetic Stripe Account Verification | PINless POS Debit x Account Verification | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Manual / Keyed Account Verification | PINless POS Debit x Account Verification | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Chip Fallback Account Verification | PINless POS Debit x Account Verification | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Credential on File Account Verification | PINless POS Debit x Account Verification | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Contactless Mobile Commerce Device Account Verification | PINless POS Debit x Account Verification | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit EMV Contact Chip Token Registration | PINless POS Debit x Token Registration; Token Registration x EMV Contact Chip | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Shazam PINless POS Debit EMV Contactless Chip Token Registration | PINless POS Debit x Token Registration; Token Registration x EMV Contactless Chip | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Shazam PINless POS Debit Magnetic Stripe Token Registration | PINless POS Debit x Token Registration | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Contactless Magnetic Stripe Token Registration | PINless POS Debit x Token Registration | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Manual / Keyed Token Registration | PINless POS Debit x Token Registration | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Chip Fallback Token Registration | PINless POS Debit x Token Registration | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Credential on File Token Registration | PINless POS Debit x Token Registration | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Contactless Mobile Commerce Device Token Registration | PINless POS Debit x Token Registration | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit EMV Contact Chip Activate | PINless POS Debit x Activate; Activate x EMV Contact Chip | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Shazam PINless POS Debit EMV Contactless Chip Activate | PINless POS Debit x Activate; Activate x EMV Contactless Chip | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Shazam PINless POS Debit Magnetic Stripe Activate | PINless POS Debit x Activate | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Contactless Magnetic Stripe Activate | PINless POS Debit x Activate | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Manual / Keyed Activate | PINless POS Debit x Activate | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Chip Fallback Activate | PINless POS Debit x Activate | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Credential on File Activate | PINless POS Debit x Activate | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Contactless Mobile Commerce Device Activate | PINless POS Debit x Activate | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit EMV Contact Chip Deactivate | PINless POS Debit x Deactivate; Deactivate x EMV Contact Chip | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Shazam PINless POS Debit EMV Contactless Chip Deactivate | PINless POS Debit x Deactivate; Deactivate x EMV Contactless Chip | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Shazam PINless POS Debit Magnetic Stripe Deactivate | PINless POS Debit x Deactivate | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Contactless Magnetic Stripe Deactivate | PINless POS Debit x Deactivate | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Manual / Keyed Deactivate | PINless POS Debit x Deactivate | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Chip Fallback Deactivate | PINless POS Debit x Deactivate | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Credential on File Deactivate | PINless POS Debit x Deactivate | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Contactless Mobile Commerce Device Deactivate | PINless POS Debit x Deactivate | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit EMV Contact Chip Balance Merge | PINless POS Debit x Balance Merge; Balance Merge x EMV Contact Chip | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Shazam PINless POS Debit EMV Contactless Chip Balance Merge | PINless POS Debit x Balance Merge; Balance Merge x EMV Contactless Chip | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Shazam PINless POS Debit Magnetic Stripe Balance Merge | PINless POS Debit x Balance Merge | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Contactless Magnetic Stripe Balance Merge | PINless POS Debit x Balance Merge | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Manual / Keyed Balance Merge | PINless POS Debit x Balance Merge | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Chip Fallback Balance Merge | PINless POS Debit x Balance Merge | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Credential on File Balance Merge | PINless POS Debit x Balance Merge | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Contactless Mobile Commerce Device Balance Merge | PINless POS Debit x Balance Merge | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit EMV Contact Chip Replace Card | PINless POS Debit x Replace Card; Replace Card x EMV Contact Chip | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Shazam PINless POS Debit EMV Contactless Chip Replace Card | PINless POS Debit x Replace Card; Replace Card x EMV Contactless Chip | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Shazam PINless POS Debit Magnetic Stripe Replace Card | PINless POS Debit x Replace Card | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Contactless Magnetic Stripe Replace Card | PINless POS Debit x Replace Card | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Manual / Keyed Replace Card | PINless POS Debit x Replace Card | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Chip Fallback Replace Card | PINless POS Debit x Replace Card | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Credential on File Replace Card | PINless POS Debit x Replace Card | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Contactless Mobile Commerce Device Replace Card | PINless POS Debit x Replace Card | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit EMV Contact Chip Recharge Card | PINless POS Debit x Recharge Card; Recharge Card x EMV Contact Chip | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Shazam PINless POS Debit EMV Contactless Chip Recharge Card | PINless POS Debit x Recharge Card; Recharge Card x EMV Contactless Chip | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Shazam PINless POS Debit Magnetic Stripe Recharge Card | PINless POS Debit x Recharge Card | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Contactless Magnetic Stripe Recharge Card | PINless POS Debit x Recharge Card | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Manual / Keyed Recharge Card | PINless POS Debit x Recharge Card | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Chip Fallback Recharge Card | PINless POS Debit x Recharge Card | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Credential on File Recharge Card | PINless POS Debit x Recharge Card | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Contactless Mobile Commerce Device Recharge Card | PINless POS Debit x Recharge Card | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit EMV Contact Chip RBC Loyalty Lookup | PINless POS Debit x RBC Loyalty Lookup; RBC Loyalty Lookup x EMV Contact Chip | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Shazam PINless POS Debit EMV Contactless Chip RBC Loyalty Lookup | PINless POS Debit x RBC Loyalty Lookup; RBC Loyalty Lookup x EMV Contactless Chip | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Shazam PINless POS Debit Magnetic Stripe RBC Loyalty Lookup | PINless POS Debit x RBC Loyalty Lookup | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Contactless Magnetic Stripe RBC Loyalty Lookup | PINless POS Debit x RBC Loyalty Lookup | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Manual / Keyed RBC Loyalty Lookup | PINless POS Debit x RBC Loyalty Lookup | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Chip Fallback RBC Loyalty Lookup | PINless POS Debit x RBC Loyalty Lookup | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Credential on File RBC Loyalty Lookup | PINless POS Debit x RBC Loyalty Lookup | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Contactless Mobile Commerce Device RBC Loyalty Lookup | PINless POS Debit x RBC Loyalty Lookup | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit EMV Contact Chip Loyalty Advice Function | PINless POS Debit x Loyalty Advice Function; Loyalty Advice Function x EMV Contact Chip | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Shazam PINless POS Debit EMV Contactless Chip Loyalty Advice Function | PINless POS Debit x Loyalty Advice Function; Loyalty Advice Function x EMV Contactless Chip | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:"; p.161 "Not in the list: The following point-of-sale transactions are supported for EMV card processing:" |
| ATL105 Shazam PINless POS Debit Magnetic Stripe Loyalty Advice Function | PINless POS Debit x Loyalty Advice Function | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Contactless Magnetic Stripe Loyalty Advice Function | PINless POS Debit x Loyalty Advice Function | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Manual / Keyed Loyalty Advice Function | PINless POS Debit x Loyalty Advice Function | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Chip Fallback Loyalty Advice Function | PINless POS Debit x Loyalty Advice Function | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Credential on File Loyalty Advice Function | PINless POS Debit x Loyalty Advice Function | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |
| ATL105 Shazam PINless POS Debit Contactless Mobile Commerce Device Loyalty Advice Function | PINless POS Debit x Loyalty Advice Function | p.106 "Not in the list: The following point-of-sale transactions are supported for PINless POS Debit card processing:" |

### Spec citations behind these scenarios

-  p.106 (policy): "Candidate: PINless POS Debit has no Authorizer Type of its own; DEBIT networks proposed (SME to confirm)."
- SRC-ATL105-PDF-001 p.81 (anchored:A-SALE-PREAUTH-TRACK): "If a Pre-Auth transaction is approved offline, the full track data must be sent. Also if a Sale transaction is approved offline, the full track data must be sent"
- SRC-ATL105-PDF-001 p.106 (10.3.2 Supported Transaction Types): "The following point-of-sale transactions are supported for PINless POS Debit card processing: ... Merchandise Return\Refund"
- SRC-ATL105-PDF-001 p.106 (10.3.2 Supported Transaction Types): "The following point-of-sale transactions are supported for PINless POS Debit card processing: ... Purchase"
- SRC-ATL105-PDF-001 p.161 (10.14.2.4 Supported Transaction Types): "The following point-of-sale transactions are supported for EMV card processing: ... Merchandise Return"
- SRC-ATL105-PDF-001 p.161 (10.14.2.4 Supported Transaction Types): "The following point-of-sale transactions are supported for EMV card processing: ... Purchase"

