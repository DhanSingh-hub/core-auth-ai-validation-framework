# Payment completeness

Standard card-authorization risk areas (config/payment_obligations.json) matched to this BR's own KB rules. Nothing is generated from the checklist: a matched rule is tested through the normal techniques; an area with no KB rule is an SME question (domain_gap_candidates.csv).

| Group | Area | Status | Network rules | Tested | Duties met | Shared (DE / OP) rules | Defined in spec |
|---|---|---|---|---|---|---|---|
| Card data | pan_validity | partly | 18 | 0 | 0 / 21 | 75 |  |
| Card data | expiry | partly | 20 | 0 | 0 / 30 | 41 |  |
| Card data | chip_swipe_fallback | partly | 46 | 0 | 0 / 59 | 1 |  |
| Card data | track_data | partly | 14 | 0 | 0 / 16 | 23 |  |
| Card data | commercial_card | partly | 3 | 0 | 0 / 2 | 5 |  |
| EMV / CVM | emv_data | partly | 16 | 0 | 0 / 20 | 18 |  |
| EMV / CVM | cvm | partly | 36 | 0 | 0 / 54 | 13 |  |
| Network rules | transaction_link | partly | 0 | 0 | 0 / 0 | 7 |  |
| Network rules | stored_credential | partly | 15 | 0 | 0 / 24 | 17 |  |
| Network rules | auth_hold | gap | 1 | 0 | 0 / 2 | 0 |  |
| Network rules | incremental | partly | 12 | 0 | 0 / 18 | 1 |  |
| Network rules | three_ds | partly | 5 | 0 | 0 / 6 | 2 |  |
| Network rules | cashback | partly | 2 | 0 | 0 / 2 | 7 |  |
| Network rules | account_verification | defined_no_rule | 0 | 0 | 0 / 0 | 0 | txn_category ACCOUNT_VERIFICATION (p.546) |
| Lifecycle | reversal_void | partly | 35 | 0 | 0 / 43 | 10 |  |
| Lifecycle | duplicate_resubmission | gap | 7 | 0 | 0 / 7 | 0 |  |
| Lifecycle | sequence_uniqueness | partly | 12 | 0 | 0 / 11 | 39 |  |
| Lifecycle | partial_approval | partly | 8 | 0 | 0 / 7 | 7 |  |
| Lifecycle | split_tender | gap | 1 | 0 | 0 / 1 | 0 |  |
| Lifecycle | completion_amount | partly | 7 | 0 | 0 / 10 | 13 |  |
| Ordering | ordering | partly | 9 | 0 | 0 / 10 | 3 |  |
| Time / offline | store_forward | partly | 67 | 0 | 0 / 67 | 4 |  |
| Time / offline | timeout | partly | 7 | 0 | 0 / 9 | 1 |  |
| Time / offline | cut_time | partly | 8 | 0 | 0 / 7 | 4 |  |
| Security | pan_masking | partly | 16 | 0 | 0 / 16 | 3 |  |
| Security | data_retention | partly | 2 | 0 | 0 / 2 | 3 |  |
| Security | key_management | partly | 7 | 0 | 0 / 12 | 21 |  |
| Security | tokenization | partly | 16 | 0 | 0 / 18 | 45 |  |
| Hospitality | tip_gratuity | gap | 1 | 0 | 0 / 1 | 0 |  |
| Hospitality | batch_capture | partly | 2 | 0 | 0 / 2 | 2 |  |
