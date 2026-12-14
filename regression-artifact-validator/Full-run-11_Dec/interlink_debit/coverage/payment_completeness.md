# Payment completeness

Standard card-authorization risk areas (config/payment_obligations.json) matched to this BR's own KB rules. Nothing is generated from the checklist: a matched rule is tested through the normal techniques; an area with no KB rule is an SME question (domain_gap_candidates.csv).

| Group | Area | Status | Network rules | Tested | Duties met | Shared (DE / OP) rules | Defined in spec |
|---|---|---|---|---|---|---|---|
| Card data | pan_validity | partly | 13 | 0 | 0 / 15 | 73 |  |
| Card data | expiry | partly | 18 | 0 | 0 / 29 | 36 |  |
| Card data | chip_swipe_fallback | partly | 45 | 0 | 0 / 57 | 1 |  |
| Card data | track_data | partly | 7 | 0 | 0 / 7 | 20 |  |
| Card data | commercial_card | partly | 3 | 0 | 0 / 2 | 5 |  |
| EMV / CVM | emv_data | partly | 17 | 0 | 0 / 21 | 17 |  |
| EMV / CVM | cvm | partly | 45 | 0 | 0 / 60 | 13 |  |
| Network rules | transaction_link | partly | 0 | 0 | 0 / 0 | 7 |  |
| Network rules | stored_credential | partly | 16 | 0 | 0 / 25 | 17 |  |
| Network rules | auth_hold | gap | 1 | 0 | 0 / 2 | 0 |  |
| Network rules | incremental | partly | 11 | 0 | 0 / 17 | 1 |  |
| Network rules | three_ds | partly | 6 | 0 | 0 / 6 | 2 |  |
| Network rules | cashback | partly | 7 | 0 | 0 / 8 | 8 |  |
| Network rules | account_verification | defined_no_rule | 0 | 0 | 0 / 0 | 0 | txn_category ACCOUNT_VERIFICATION (p.546) |
| Lifecycle | reversal_void | partly | 52 | 0 | 0 / 64 | 12 |  |
| Lifecycle | duplicate_resubmission | gap | 10 | 0 | 0 / 10 | 0 |  |
| Lifecycle | sequence_uniqueness | partly | 11 | 0 | 0 / 12 | 37 |  |
| Lifecycle | partial_approval | partly | 15 | 0 | 0 / 18 | 13 |  |
| Lifecycle | split_tender | gap | 3 | 0 | 0 / 3 | 0 |  |
| Lifecycle | completion_amount | partly | 14 | 0 | 0 / 19 | 13 |  |
| Ordering | ordering | partly | 8 | 0 | 0 / 9 | 3 |  |
| Time / offline | store_forward | partly | 60 | 0 | 0 / 61 | 4 |  |
| Time / offline | timeout | partly | 11 | 0 | 0 / 13 | 1 |  |
| Time / offline | cut_time | partly | 8 | 0 | 0 / 7 | 4 |  |
| Security | pan_masking | partly | 11 | 0 | 0 / 11 | 2 |  |
| Security | data_retention | partly | 2 | 0 | 0 / 2 | 4 |  |
| Security | key_management | partly | 9 | 0 | 0 / 14 | 21 |  |
| Security | tokenization | partly | 16 | 0 | 0 / 18 | 45 |  |
| Hospitality | tip_gratuity | gap | 3 | 0 | 0 / 5 | 0 |  |
| Hospitality | batch_capture | partly | 3 | 0 | 0 / 2 | 2 |  |
