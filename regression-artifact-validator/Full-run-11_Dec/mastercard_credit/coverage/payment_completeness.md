# Payment completeness

Standard card-authorization risk areas (config/payment_obligations.json) matched to this BR's own KB rules. Nothing is generated from the checklist: a matched rule is tested through the normal techniques; an area with no KB rule is an SME question (domain_gap_candidates.csv).

| Group | Area | Status | Network rules | Tested | Duties met | Shared (DE / OP) rules | Defined in spec |
|---|---|---|---|---|---|---|---|
| Card data | pan_validity | partly | 21 | 0 | 0 / 23 | 75 |  |
| Card data | expiry | partly | 20 | 0 | 0 / 33 | 37 |  |
| Card data | chip_swipe_fallback | partly | 44 | 0 | 0 / 55 | 1 |  |
| Card data | track_data | partly | 19 | 0 | 0 / 16 | 21 |  |
| Card data | commercial_card | partly | 3 | 0 | 0 / 2 | 5 |  |
| EMV / CVM | emv_data | partly | 16 | 0 | 0 / 18 | 17 |  |
| EMV / CVM | cvm | partly | 46 | 0 | 0 / 67 | 13 |  |
| Network rules | transaction_link | partly | 3 | 0 | 0 / 1 | 7 |  |
| Network rules | stored_credential | partly | 18 | 0 | 0 / 40 | 17 |  |
| Network rules | auth_hold | gap | 1 | 0 | 0 / 2 | 0 |  |
| Network rules | incremental | partly | 12 | 0 | 0 / 18 | 1 |  |
| Network rules | three_ds | partly | 10 | 0 | 0 / 12 | 2 |  |
| Network rules | cashback | partly | 3 | 0 | 0 / 4 | 7 |  |
| Network rules | account_verification | defined_no_rule | 0 | 0 | 0 / 0 | 0 | txn_category ACCOUNT_VERIFICATION (p.546) |
| Lifecycle | reversal_void | partly | 53 | 0 | 0 / 66 | 14 |  |
| Lifecycle | duplicate_resubmission | gap | 7 | 0 | 0 / 10 | 0 |  |
| Lifecycle | sequence_uniqueness | partly | 11 | 0 | 0 / 11 | 38 |  |
| Lifecycle | partial_approval | partly | 17 | 0 | 0 / 24 | 11 |  |
| Lifecycle | split_tender | gap | 3 | 0 | 0 / 3 | 0 |  |
| Lifecycle | completion_amount | partly | 16 | 0 | 0 / 22 | 13 |  |
| Ordering | ordering | partly | 9 | 0 | 0 / 10 | 3 |  |
| Time / offline | store_forward | partly | 63 | 0 | 0 / 71 | 4 |  |
| Time / offline | timeout | partly | 8 | 0 | 0 / 11 | 1 |  |
| Time / offline | cut_time | partly | 8 | 0 | 0 / 9 | 4 |  |
| Security | pan_masking | partly | 15 | 0 | 0 / 17 | 2 |  |
| Security | data_retention | partly | 2 | 0 | 0 / 2 | 5 |  |
| Security | key_management | partly | 7 | 0 | 0 / 12 | 21 |  |
| Security | tokenization | partly | 18 | 0 | 0 / 21 | 45 |  |
| Hospitality | tip_gratuity | gap | 1 | 0 | 0 / 1 | 0 |  |
| Hospitality | batch_capture | partly | 3 | 0 | 0 / 4 | 2 |  |
