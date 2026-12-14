# Payment completeness

Standard card-authorization risk areas (config/payment_obligations.json) matched to this BR's own KB rules. Nothing is generated from the checklist: a matched rule is tested through the normal techniques; an area with no KB rule is an SME question (domain_gap_candidates.csv).

| Group | Area | Status | Network rules | Tested | Duties met | Shared (DE / OP) rules | Defined in spec |
|---|---|---|---|---|---|---|---|
| Card data | pan_validity | partly | 22 | 0 | 0 / 24 | 75 |  |
| Card data | expiry | partly | 22 | 0 | 0 / 32 | 42 |  |
| Card data | chip_swipe_fallback | partly | 42 | 0 | 0 / 54 | 1 |  |
| Card data | track_data | partly | 15 | 0 | 0 / 16 | 24 |  |
| Card data | commercial_card | partly | 3 | 0 | 0 / 2 | 5 |  |
| EMV / CVM | emv_data | partly | 16 | 0 | 0 / 20 | 18 |  |
| EMV / CVM | cvm | partly | 35 | 0 | 0 / 52 | 13 |  |
| Network rules | transaction_link | partly | 0 | 0 | 0 / 0 | 7 |  |
| Network rules | stored_credential | partly | 15 | 0 | 0 / 24 | 17 |  |
| Network rules | auth_hold | gap | 1 | 0 | 0 / 2 | 0 |  |
| Network rules | incremental | partly | 11 | 0 | 0 / 17 | 1 |  |
| Network rules | three_ds | partly | 5 | 0 | 0 / 6 | 2 |  |
| Network rules | cashback | partly | 2 | 0 | 0 / 2 | 7 |  |
| Network rules | account_verification | defined_no_rule | 0 | 0 | 0 / 0 | 0 | txn_category ACCOUNT_VERIFICATION (p.546) |
| Lifecycle | reversal_void | partly | 33 | 0 | 0 / 40 | 10 |  |
| Lifecycle | duplicate_resubmission | gap | 7 | 0 | 0 / 7 | 0 |  |
| Lifecycle | sequence_uniqueness | partly | 11 | 0 | 0 / 10 | 39 |  |
| Lifecycle | partial_approval | partly | 8 | 0 | 0 / 7 | 7 |  |
| Lifecycle | split_tender | gap | 1 | 0 | 0 / 1 | 0 |  |
| Lifecycle | completion_amount | partly | 7 | 0 | 0 / 10 | 13 |  |
| Ordering | ordering | partly | 9 | 0 | 0 / 10 | 3 |  |
| Time / offline | store_forward | partly | 63 | 0 | 0 / 63 | 4 |  |
| Time / offline | timeout | partly | 7 | 0 | 0 / 9 | 1 |  |
| Time / offline | cut_time | partly | 8 | 0 | 0 / 7 | 4 |  |
| Security | pan_masking | partly | 17 | 0 | 0 / 17 | 3 |  |
| Security | data_retention | partly | 2 | 0 | 0 / 2 | 3 |  |
| Security | key_management | partly | 7 | 0 | 0 / 12 | 21 |  |
| Security | tokenization | partly | 16 | 0 | 0 / 18 | 45 |  |
| Hospitality | tip_gratuity | gap | 1 | 0 | 0 / 1 | 0 |  |
| Hospitality | batch_capture | partly | 2 | 0 | 0 / 2 | 2 |  |
