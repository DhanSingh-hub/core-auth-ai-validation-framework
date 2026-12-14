# Payment completeness

Standard card-authorization risk areas (config/payment_obligations.json) matched to this BR's own KB rules. Nothing is generated from the checklist: a matched rule is tested through the normal techniques; an area with no KB rule is an SME question (domain_gap_candidates.csv).

| Group | Area | Status | Network rules | Tested | Duties met | Shared (DE / OP) rules | Defined in spec |
|---|---|---|---|---|---|---|---|
| Card data | pan_validity | partly | 23 | 0 | 0 / 39 | 75 |  |
| Card data | expiry | partly | 23 | 0 | 0 / 40 | 44 |  |
| Card data | chip_swipe_fallback | partly | 46 | 0 | 0 / 56 | 1 |  |
| Card data | track_data | partly | 19 | 0 | 0 / 30 | 24 |  |
| Card data | commercial_card | partly | 3 | 0 | 0 / 2 | 5 |  |
| EMV / CVM | emv_data | partly | 18 | 0 | 0 / 22 | 18 |  |
| EMV / CVM | cvm | partly | 40 | 0 | 0 / 67 | 13 |  |
| Network rules | transaction_link | partly | 3 | 0 | 0 / 1 | 7 |  |
| Network rules | stored_credential | partly | 17 | 0 | 0 / 26 | 17 |  |
| Network rules | auth_hold | gap | 1 | 0 | 0 / 2 | 0 |  |
| Network rules | incremental | partly | 12 | 0 | 0 / 18 | 1 |  |
| Network rules | three_ds | partly | 10 | 0 | 0 / 12 | 2 |  |
| Network rules | cashback | partly | 3 | 0 | 0 / 3 | 7 |  |
| Network rules | account_verification | defined_no_rule | 0 | 0 | 0 / 0 | 0 | txn_category ACCOUNT_VERIFICATION (p.546) |
| Lifecycle | reversal_void | partly | 38 | 0 | 0 / 48 | 10 |  |
| Lifecycle | duplicate_resubmission | gap | 7 | 0 | 0 / 10 | 0 |  |
| Lifecycle | sequence_uniqueness | partly | 11 | 0 | 0 / 12 | 39 |  |
| Lifecycle | partial_approval | partly | 8 | 0 | 0 / 8 | 7 |  |
| Lifecycle | split_tender | gap | 1 | 0 | 0 / 1 | 0 |  |
| Lifecycle | completion_amount | partly | 8 | 0 | 0 / 11 | 13 |  |
| Ordering | ordering | partly | 9 | 0 | 0 / 10 | 3 |  |
| Time / offline | store_forward | partly | 67 | 0 | 0 / 72 | 4 |  |
| Time / offline | timeout | partly | 7 | 0 | 0 / 10 | 1 |  |
| Time / offline | cut_time | partly | 8 | 0 | 0 / 9 | 4 |  |
| Security | pan_masking | partly | 18 | 0 | 0 / 22 | 3 |  |
| Security | data_retention | partly | 2 | 0 | 0 / 2 | 3 |  |
| Security | key_management | partly | 7 | 0 | 0 / 12 | 21 |  |
| Security | tokenization | partly | 18 | 0 | 0 / 21 | 45 |  |
| Hospitality | tip_gratuity | gap | 1 | 0 | 0 / 1 | 0 |  |
| Hospitality | batch_capture | partly | 2 | 0 | 0 / 2 | 2 |  |
