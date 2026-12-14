# Full-run-11_Dec: total_Consildated_BR_Defect - 56 unique defects (Spec BUYPASS_Platform_ATL105_Message 2026-5)

<table>
<thead>
<tr>
<th align="left" valign="top">Item</th>
<th align="left" valign="top">Value</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

Run

</td>
<td align="left" valign="top">

Full-run-11_Dec - 99 BRs, each validated separately from only this run's own files

</td>
</tr>
<tr>
<td align="left" valign="top">

Test cases / test data

</td>
<td align="left" valign="top">

22,352 TCs across the 99 BRs; 32,387 test data files

</td>
</tr>
<tr>
<td align="left" valign="top">

DEV status of the test cases

</td>
<td align="left" valign="top">

Every test case was validated, whatever its DEV status. **status:** `pending_sme` 21,454 · `blocked_verification` 619 · `blocked_no_test_data` 279; **status_reasons:** `pending_sme` 22,352 · `needs_client_input` 17,093 · `requires_review` 21,932 · `blocked_verification` 859 · `blocked_no_test_data` 279 (of 22,352 test cases). A DEV status is not itself reported as a defect; the defects in this sheet are in 21,757 of these test cases (status_reasons: `pending_sme` 21,757 · `needs_client_input` 16,548 · `requires_review` 21,475 · `blocked_verification` 619).

</td>
</tr>
<tr>
<td align="left" valign="top">

Specification

</td>
<td align="left" valign="top">

**Spec BUYPASS_Platform_ATL105_Message** - BUYPASS Platform ATL105 Message Format Specifications **2026-5**; every quoted sentence below was found word for word on the cited PDF page

</td>
</tr>
<tr>
<td align="left" valign="top">

Not used

</td>
<td align="left" valign="top">

ATL105 Reference Compendium; other ATL105 versions (2026-3, 2026-4) and addenda (incl. TransArmor); network, EMV and other product guides (incl. IIN, Petroleum, Conexxus, InComm); earlier defect reports and earlier runs; MANIFEST.json, build_manifest.json, run_set.json, DELIVERY_CONTRACT.md, coverage\, reports\, test_data_meta\ and the generator's own validation/coverage/readiness files

</td>
</tr>
<tr>
<td align="left" valign="top">

Scope

</td>
<td align="left" valign="top">

Request level only: BR, scenarios, test cases and test data JSON. Not in scope: response codes and expected responses, wire conversion by the Provo converter, coverage gaps, the generator's open questions (open items, fact tickets) and a readiness status as a defect in itself (pending/blocked status, awaiting inputs, test cases without test data). Test cases and values that carry a DEV readiness status (pending_sme, needs_client_input, requires_review, blocked_verification) are validated like all others and their defects are reported.

</td>
</tr>
<tr>
<td align="left" valign="top">

How the defects were found

</td>
<td align="left" valign="top">

Deterministic rules on 100% of every BR's test data files and test cases; every failure pattern AI-reviewed against the cited page; rejected patterns are listed per BR under "Not defects" and not counted

</td>
</tr>
<tr>
<td align="left" valign="top">

Result

</td>
<td align="left" valign="top">

**56 unique defects** (40 test data · 16 test design · 0 BR / scenario); High 32 · Medium 22 · Low 2. A defect that repeats in several BRs is listed once here (Scope "Common - k of 99 BRs"); the per-BR sheets hold **1,288 BR-level defect entries** (99 BRs with defects, 0 without); 21,757 test cases affected. See "Defects per BR" below

</td>
</tr>
<tr>
<td align="left" valign="top">

Per-BR defect sheets (all defects)

</td>
<td align="left" valign="top">

[a_toda_hora_banco_popular_debit](<../Full-run-11_Dec_2026-12-13_ext/a_toda_hora_banco_popular_debit/Defect_Report.md>) • [a_toda_hora_banco_popular_ebt](<../Full-run-11_Dec_2026-12-13_ext/a_toda_hora_banco_popular_ebt/Defect_Report.md>) • [a_toda_hora_banco_popular_pinless_debit](<../Full-run-11_Dec_2026-12-13_ext/a_toda_hora_banco_popular_pinless_debit/Defect_Report.md>) • [a_toda_hora_global_debit](<../Full-run-11_Dec_2026-12-13_ext/a_toda_hora_global_debit/Defect_Report.md>) • [a_toda_hora_global_ebt](<../Full-run-11_Dec_2026-12-13_ext/a_toda_hora_global_ebt/Defect_Report.md>) • [a_toda_hora_global_pinless_debit](<../Full-run-11_Dec_2026-12-13_ext/a_toda_hora_global_pinless_debit/Defect_Report.md>) • [accel_debit](<../Full-run-11_Dec_2026-12-13_ext/accel_debit/Defect_Report.md>) • [accel_pinless_debit](<../Full-run-11_Dec_2026-12-13_ext/accel_pinless_debit/Defect_Report.md>) • [acormida_bp_paypoint_fleet](<../Full-run-11_Dec_2026-12-13_ext/acormida_bp_paypoint_fleet/Defect_Report.md>) • [acs_direct_ebt](<../Full-run-11_Dec_2026-12-13_ext/acs_direct_ebt/Defect_Report.md>) • [acs_wic_ebt](<../Full-run-11_Dec_2026-12-13_ext/acs_wic_ebt/Defect_Report.md>) • [alliance_data_systems_proprietary](<../Full-run-11_Dec_2026-12-13_ext/alliance_data_systems_proprietary/Defect_Report.md>) • [american_express_credit](<../Full-run-11_Dec_2026-12-13_ext/american_express_credit/Defect_Report.md>) • [bank_of_america_deluxe_ebt](<../Full-run-11_Dec_2026-12-13_ext/bank_of_america_deluxe_ebt/Defect_Report.md>) • [bank_of_america_direct_debit](<../Full-run-11_Dec_2026-12-13_ext/bank_of_america_direct_debit/Defect_Report.md>) • [bank_of_america_direct_pinless_debit](<../Full-run-11_Dec_2026-12-13_ext/bank_of_america_direct_pinless_debit/Defect_Report.md>) • [bank_of_america_paypoint_debit](<../Full-run-11_Dec_2026-12-13_ext/bank_of_america_paypoint_debit/Defect_Report.md>) • [bank_of_america_paypoint_pinless_debit](<../Full-run-11_Dec_2026-12-13_ext/bank_of_america_paypoint_pinless_debit/Defect_Report.md>) • [buycheck_check](<../Full-run-11_Dec_2026-12-13_ext/buycheck_check/Defect_Report.md>) • [buypass_fleet](<../Full-run-11_Dec_2026-12-13_ext/buypass_fleet/Defect_Report.md>) • [car_care_proprietary](<../Full-run-11_Dec_2026-12-13_ext/car_care_proprietary/Defect_Report.md>) • [cardlock_bp_paypoint_fleet](<../Full-run-11_Dec_2026-12-13_ext/cardlock_bp_paypoint_fleet/Defect_Report.md>) • [certegy_check](<../Full-run-11_Dec_2026-12-13_ext/certegy_check/Defect_Report.md>) • [citi_proprietary](<../Full-run-11_Dec_2026-12-13_ext/citi_proprietary/Defect_Report.md>) • [comdata_corporation_proprietary](<../Full-run-11_Dec_2026-12-13_ext/comdata_corporation_proprietary/Defect_Report.md>) • [comdata_fleet_fleet](<../Full-run-11_Dec_2026-12-13_ext/comdata_fleet_fleet/Defect_Report.md>) • [connectpay_debit](<../Full-run-11_Dec_2026-12-13_ext/connectpay_debit/Defect_Report.md>) • [connectpay_pinless_debit](<../Full-run-11_Dec_2026-12-13_ext/connectpay_pinless_debit/Defect_Report.md>) • [credit_union_24_fid_debit](<../Full-run-11_Dec_2026-12-13_ext/credit_union_24_fid_debit/Defect_Report.md>) • [credit_union_24_fid_pinless_debit](<../Full-run-11_Dec_2026-12-13_ext/credit_union_24_fid_pinless_debit/Defect_Report.md>) • [deluxe_ebt](<../Full-run-11_Dec_2026-12-13_ext/deluxe_ebt/Defect_Report.md>) • [discover_network_credit](<../Full-run-11_Dec_2026-12-13_ext/discover_network_credit/Defect_Report.md>) • [eca_telecheck_debit_proprietary](<../Full-run-11_Dec_2026-12-13_ext/eca_telecheck_debit_proprietary/Defect_Report.md>) • [eca_telecheck_service_check](<../Full-run-11_Dec_2026-12-13_ext/eca_telecheck_service_check/Defect_Report.md>) • [eds_ebt](<../Full-run-11_Dec_2026-12-13_ext/eds_ebt/Defect_Report.md>) • [esi_loyalty_canada_stored_value](<../Full-run-11_Dec_2026-12-13_ext/esi_loyalty_canada_stored_value/Defect_Report.md>) • [everywhere_gift_card_stored_value](<../Full-run-11_Dec_2026-12-13_ext/everywhere_gift_card_stored_value/Defect_Report.md>) • [first_data_loyalty_solutions_loyalty](<../Full-run-11_Dec_2026-12-13_ext/first_data_loyalty_solutions_loyalty/Defect_Report.md>) • [first_data_standard_gift_card_stored_value](<../Full-run-11_Dec_2026-12-13_ext/first_data_standard_gift_card_stored_value/Defect_Report.md>) • [fleet_one_fleet](<../Full-run-11_Dec_2026-12-13_ext/fleet_one_fleet/Defect_Report.md>) • [fleetcor2_fleet](<../Full-run-11_Dec_2026-12-13_ext/fleetcor2_fleet/Defect_Report.md>) • [fleetcor_fleet](<../Full-run-11_Dec_2026-12-13_ext/fleetcor_fleet/Defect_Report.md>) • [gascard_fleet](<../Full-run-11_Dec_2026-12-13_ext/gascard_fleet/Defect_Report.md>) • [hrs_stored_value](<../Full-run-11_Dec_2026-12-13_ext/hrs_stored_value/Defect_Report.md>) • [hsbc_direct_proprietary](<../Full-run-11_Dec_2026-12-13_ext/hsbc_direct_proprietary/Defect_Report.md>) • [hsbc_paypoint_proprietary](<../Full-run-11_Dec_2026-12-13_ext/hsbc_paypoint_proprietary/Defect_Report.md>) • [incomm_stored_value](<../Full-run-11_Dec_2026-12-13_ext/incomm_stored_value/Defect_Report.md>) • [interlink_debit](<../Full-run-11_Dec_2026-12-13_ext/interlink_debit/Defect_Report.md>) • [interlink_pinless_debit](<../Full-run-11_Dec_2026-12-13_ext/interlink_pinless_debit/Defect_Report.md>) • [jeanie_direct_debit](<../Full-run-11_Dec_2026-12-13_ext/jeanie_direct_debit/Defect_Report.md>) • [jeanie_direct_pinless_debit](<../Full-run-11_Dec_2026-12-13_ext/jeanie_direct_pinless_debit/Defect_Report.md>) • [kentucky_ebt](<../Full-run-11_Dec_2026-12-13_ext/kentucky_ebt/Defect_Report.md>) • [lml_check_service_check](<../Full-run-11_Dec_2026-12-13_ext/lml_check_service_check/Defect_Report.md>) • [lockheed_martin_ins_ebt](<../Full-run-11_Dec_2026-12-13_ext/lockheed_martin_ins_ebt/Defect_Report.md>) • [maestro_direct_debit](<../Full-run-11_Dec_2026-12-13_ext/maestro_direct_debit/Defect_Report.md>) • [maestro_direct_pinless_debit](<../Full-run-11_Dec_2026-12-13_ext/maestro_direct_pinless_debit/Defect_Report.md>) • [mastercard_credit](<../Full-run-11_Dec_2026-12-13_ext/mastercard_credit/Defect_Report.md>) • [mastercard_fleet](<../Full-run-11_Dec_2026-12-13_ext/mastercard_fleet/Defect_Report.md>) • [moneris_canada_credit](<../Full-run-11_Dec_2026-12-13_ext/moneris_canada_credit/Defect_Report.md>) • [netspend_stored_value](<../Full-run-11_Dec_2026-12-13_ext/netspend_stored_value/Defect_Report.md>) • [nevada_ebt](<../Full-run-11_Dec_2026-12-13_ext/nevada_ebt/Defect_Report.md>) • [northeast_coalition_of_states_ebt](<../Full-run-11_Dec_2026-12-13_ext/northeast_coalition_of_states_ebt/Defect_Report.md>) • [nyce_debit](<../Full-run-11_Dec_2026-12-13_ext/nyce_debit/Defect_Report.md>) • [nyce_pinless_debit](<../Full-run-11_Dec_2026-12-13_ext/nyce_pinless_debit/Defect_Report.md>) • [optis_omaha_cycle_debit](<../Full-run-11_Dec_2026-12-13_ext/optis_omaha_cycle_debit/Defect_Report.md>) • [optis_omaha_cycle_pinless_debit](<../Full-run-11_Dec_2026-12-13_ext/optis_omaha_cycle_pinless_debit/Defect_Report.md>) • [optum_proprietary](<../Full-run-11_Dec_2026-12-13_ext/optum_proprietary/Defect_Report.md>) • [paypoint_check](<../Full-run-11_Dec_2026-12-13_ext/paypoint_check/Defect_Report.md>) • [paypoint_stored_value](<../Full-run-11_Dec_2026-12-13_ext/paypoint_stored_value/Defect_Report.md>) • [pulse_debit](<../Full-run-11_Dec_2026-12-13_ext/pulse_debit/Defect_Report.md>) • [pulse_pinless_debit](<../Full-run-11_Dec_2026-12-13_ext/pulse_pinless_debit/Defect_Report.md>) • [safeway_stored_value](<../Full-run-11_Dec_2026-12-13_ext/safeway_stored_value/Defect_Report.md>) • [shazam_debit](<../Full-run-11_Dec_2026-12-13_ext/shazam_debit/Defect_Report.md>) • [shazam_pinless_debit](<../Full-run-11_Dec_2026-12-13_ext/shazam_pinless_debit/Defect_Report.md>) • [sinclair_proprietary](<../Full-run-11_Dec_2026-12-13_ext/sinclair_proprietary/Defect_Report.md>) • [southern_alliance_of_states_ebt](<../Full-run-11_Dec_2026-12-13_ext/southern_alliance_of_states_ebt/Defect_Report.md>) • [star_debit](<../Full-run-11_Dec_2026-12-13_ext/star_debit/Defect_Report.md>) • [star_pinless_debit](<../Full-run-11_Dec_2026-12-13_ext/star_pinless_debit/Defect_Report.md>) • [star_signature_debit_signature_debit](<../Full-run-11_Dec_2026-12-13_ext/star_signature_debit_signature_debit/Defect_Report.md>) • [stored_value_systems_stored_value](<../Full-run-11_Dec_2026-12-13_ext/stored_value_systems_stored_value/Defect_Report.md>) • [sun_oil_proprietary](<../Full-run-11_Dec_2026-12-13_ext/sun_oil_proprietary/Defect_Report.md>) • [texaco_proprietary](<../Full-run-11_Dec_2026-12-13_ext/texaco_proprietary/Defect_Report.md>) • [the_home_depot_gift_card_stored_value](<../Full-run-11_Dec_2026-12-13_ext/the_home_depot_gift_card_stored_value/Defect_Report.md>) • [transactive_ebt_illinois_ebt](<../Full-run-11_Dec_2026-12-13_ext/transactive_ebt_illinois_ebt/Defect_Report.md>) • [transactive_ebt_texas_ebt](<../Full-run-11_Dec_2026-12-13_ext/transactive_ebt_texas_ebt/Defect_Report.md>) • [unocal_corporation_proprietary](<../Full-run-11_Dec_2026-12-13_ext/unocal_corporation_proprietary/Defect_Report.md>) • [valero_fleet](<../Full-run-11_Dec_2026-12-13_ext/valero_fleet/Defect_Report.md>) • [valero_proprietary](<../Full-run-11_Dec_2026-12-13_ext/valero_proprietary/Defect_Report.md>) • [visa_credit](<../Full-run-11_Dec_2026-12-13_ext/visa_credit/Defect_Report.md>) • [voyager_fleet](<../Full-run-11_Dec_2026-12-13_ext/voyager_fleet/Defect_Report.md>) • [walmart_mdex_ebt](<../Full-run-11_Dec_2026-12-13_ext/walmart_mdex_ebt/Defect_Report.md>) • [wells_fargo_direct_debit](<../Full-run-11_Dec_2026-12-13_ext/wells_fargo_direct_debit/Defect_Report.md>) • [wells_fargo_direct_pinless_debit](<../Full-run-11_Dec_2026-12-13_ext/wells_fargo_direct_pinless_debit/Defect_Report.md>) • [wells_fargo_paypoint_debit](<../Full-run-11_Dec_2026-12-13_ext/wells_fargo_paypoint_debit/Defect_Report.md>) • [wells_fargo_paypoint_pinless_debit](<../Full-run-11_Dec_2026-12-13_ext/wells_fargo_paypoint_pinless_debit/Defect_Report.md>) • [western_states_ebt_association_ebt](<../Full-run-11_Dec_2026-12-13_ext/western_states_ebt_association_ebt/Defect_Report.md>) • [wex_iso_fleet](<../Full-run-11_Dec_2026-12-13_ext/wex_iso_fleet/Defect_Report.md>) • [wex_otr_fleet_fleet](<../Full-run-11_Dec_2026-12-13_ext/wex_otr_fleet_fleet/Defect_Report.md>) • [wright_express_fleet](<../Full-run-11_Dec_2026-12-13_ext/wright_express_fleet/Defect_Report.md>)

</td>
</tr>
<tr>
<td align="left" valign="top">

Signs used in the examples

</td>
<td align="left" valign="top">

❌ = actual value that breaks the rule · ✅ = the value ATL105 2026-5 requires (comment on the same line) · bold TC = the worked example

</td>
</tr>
</tbody>
</table>

**How to read the example test data:** a test-data file is the request message sent to BUYPASS. It is built from **segments** (Segment 100 Standard Message, Segment 102 Product Code, Segment 105 Totals, Segment 111 Variable Information, Segment 130 EMV, ...). Segment 111 holds small **tables** (Table ID, Length, Data). The **Prompt Code** in Segment 100 is the **Transaction Type** (Appendix G) plus the 3-digit **Card Type** (Appendix E). Every worked example below shows the **complete test data** of the example test case exactly as delivered; the line with the defect carries a comment: ❌ the actual value → ✅ the value ATL105 2026-5 requires.

**Confirmation gates (a candidate is reported only if it passes all of them):**

1. **Spec only** - the rule is a sentence or table row of the ATL105 2026-5 PDF, quoted word for word and machine-verified on the cited page.
2. **Program-aware** - the rule applies only to the card programs, message types, transaction types and step roles it names.
3. **Not an intended violation** - a negative test's own target is never reported.
4. **DEV status does not exempt** - test cases with the DEV status pending_sme, needs_client_input, requires_review or blocked_verification are validated like every other test case. Stand-in values (card number, track, PIN block, EMV data, terminal ID) are judged on format; where ATL105 lists the allowed codes (for example EMVYES / EMVNOT, Card Label) the list is the format. Runtime-linked values (filled from a response at execution) are judged on format and linkage; a relation between amounts is still reported when they provably cancel out (same declared response value on both sides). A placeholder is reported when ATL105 and the message itself determine the value (for example a length); only a placeholder whose value can come from the client alone is listed under "Not defects".
5. **Deterministic and complete** - the same exact condition was evaluated by code on every test case and every test data file.
6. **AI review** - every failure pattern was opened and checked against the cited page; patterns judged false were removed and are listed under "Not defects".

## Defect numbers in this sheet

<table>
<thead>
<tr>
<th align="left" valign="top">#</th>
<th align="left" valign="top">Defect</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Severity</th>
<th align="left" valign="top">Scope</th>
<th align="left" valign="top">Test cases</th>
</tr>
</thead>
<tbody>
<tr><td>1</td><td><code>D-TOT-010</code> Totals Request is sent without the merchant password</td><td>Test data defect</td><td>High</td><td>Common - 80 of 99 BRs</td><td>3,177</td></tr>
<tr><td>2</td><td><code>D-VI-002</code> Variable Information Length is not the 3-digit length of its Variable Information</td><td>Test data defect</td><td>High</td><td>Common - 79 of 99 BRs</td><td>459</td></tr>
<tr><td>3</td><td><code>D-MSG-007</code> Standard Message Data Segment length does not match its fields and separators</td><td>Test data defect</td><td>High</td><td>Common - 78 of 99 BRs</td><td>19,302</td></tr>
<tr><td>4</td><td><code>D-PRS-002</code> Approval Number sent on an original purchase request</td><td>Test data defect</td><td>High</td><td>Common - 78 of 99 BRs</td><td>9,692</td></tr>
<tr><td>5</td><td><code>D-EMV-003</code> EMV Chip Data Length must equal the byte length of EMV Chip Data</td><td>Test data defect</td><td>High</td><td>Common - 28 of 99 BRs</td><td>3,300</td></tr>
<tr><td>6</td><td><code>D-PRD-008</code> Product amounts do not add up to the Standard Message amounts</td><td>Test data defect</td><td>High</td><td>Common - 21 of 99 BRs</td><td>220</td></tr>
<tr><td>7</td><td><code>D-LIF-013</code> Follow-up references an original transaction of the wrong type</td><td>Test design defect</td><td>High</td><td>Common - 13 of 99 BRs</td><td>122</td></tr>
<tr><td>8</td><td><code>D-TOT-008</code> Card Label is not a listed code of four characters</td><td>Test data defect</td><td>High</td><td>Common - 13 of 99 BRs</td><td>228</td></tr>
<tr><td>9</td><td><code>D-PRG-004</code> EMV request sent for a transaction type not supported for EMV</td><td>Test design defect</td><td>High</td><td>Common - 9 of 99 BRs</td><td>27</td></tr>
<tr><td>10</td><td><code>D-PRG-002</code> Transaction type not supported for credit card processing</td><td>Test design defect</td><td>High</td><td>Common - 5 of 99 BRs</td><td>5</td></tr>
<tr><td>11</td><td><code>D-DSN-005</code> Negative test does not actually break the constraint it targets</td><td>Test design defect</td><td>High</td><td>Common - 4 of 99 BRs</td><td>4</td></tr>
<tr><td>12</td><td><code>D-VI-001</code> Segment 111 Segment Length does not match the segment's actual content</td><td>Test data defect</td><td>High</td><td>Common - 4 of 99 BRs</td><td>70</td></tr>
<tr><td>13</td><td><code>D-PRS-004</code> Cash back amount sent on a Visa or MasterCard credit transaction</td><td>Test data defect</td><td>High</td><td>Common - 2 of 99 BRs</td><td>1,241</td></tr>
<tr><td>14</td><td><code>D-VI-034</code> Fraud Enhanced Data (Table 039) is not a valid DDMMCCYY date</td><td>Test data defect</td><td>Medium</td><td>Common - 79 of 99 BRs</td><td>371</td></tr>
<tr><td>15</td><td><code>D-LIF-015</code> Local Date and Local Time sent on a transaction that does not carry it</td><td>Test data defect</td><td>Medium</td><td>Common - 78 of 99 BRs</td><td>10,858</td></tr>
<tr><td>16</td><td><code>D-EMV-011</code> EMV Additional Information must use indicator 001 with EMVYES or EMVNOT</td><td>Test data defect</td><td>Medium</td><td>Common - 25 of 99 BRs</td><td>2,434</td></tr>
<tr><td>17</td><td><code>D-EMV-010</code> EMV Card Sequence Number must match tag 5F34, or be three spaces</td><td>Test data defect</td><td>Medium</td><td>Common - 23 of 99 BRs</td><td>2,399</td></tr>
<tr><td>18</td><td><code>D-LIF-008</code> Follow-up POS entry mode does not persist from the original transaction</td><td>Test data defect</td><td>Medium</td><td>Common - 22 of 99 BRs</td><td>242</td></tr>
<tr><td>19</td><td><code>D-PRD-009</code> Fuel product amounts do not add up to the Fuel Purchase Amount</td><td>Test data defect</td><td>Medium</td><td>Common - 21 of 99 BRs</td><td>3,426</td></tr>
<tr><td>20</td><td><code>D-FLD-008</code> Full card discretionary data sent on a credit follow-up transaction</td><td>Test data defect</td><td>Medium</td><td>Common - 5 of 99 BRs</td><td>725</td></tr>
<tr><td>21</td><td><code>D-LIF-007</code> Follow-up expiration date is not in YYMM storage format</td><td>Test data defect</td><td>Medium</td><td>Common - 5 of 99 BRs</td><td>360</td></tr>
<tr><td>22</td><td><code>D-VI-012</code> Recurring or installment credential-on-file request has indicators that contradict its initiator</td><td>Test data defect</td><td>Medium</td><td>Common - 4 of 99 BRs</td><td>8</td></tr>
<tr><td>23</td><td><code>D-VI-009</code> Subsequent credential-on-file request lacks the Transaction Initiation Indicator (Table 049 sub-table 02)</td><td>Test data defect</td><td>Medium</td><td>Common - 2 of 99 BRs</td><td>3</td></tr>
<tr><td>24</td><td><code>D-VI-011</code> MasterCard credential-on-file request lacks or mis-sets the MIT/CIT category (Table 056 sub-table 09)</td><td>Test data defect</td><td>Medium</td><td>Unique - mastercard_credit</td><td>1</td></tr>
<tr><td>25</td><td><code>D-DSN-002</code> Step message label does not match the transaction actually sent</td><td>Test design defect</td><td>Low</td><td>Common - 74 of 99 BRs</td><td>621</td></tr>
<tr><td>26</td><td><code>D-CIT-001</code> ATL105 quote not found on the cited 2026-5 page</td><td>Test design defect</td><td>Low</td><td>Unique - voyager_fleet</td><td>278</td></tr>
<tr><td>27</td><td><code>D-FLD-013</code> Track 2 data is longer than 37 characters</td><td>Test data defect</td><td>High</td><td>Common - 76 of 99 BRs</td><td>7,361</td></tr>
<tr><td>28</td><td><code>D-MSG-008</code> NFC Payment Tokenization Data Segment is sent without its Segment Type 123</td><td>Test data defect</td><td>High</td><td>Common - 71 of 99 BRs</td><td>71</td></tr>
<tr><td>29</td><td><code>D-PRG-007</code> Transaction type not supported for debit card processing</td><td>Test design defect</td><td>High</td><td>Common - 17 of 99 BRs</td><td>51</td></tr>
<tr><td>30</td><td><code>D-PRG-008</code> Time-out reversal of a debit completion</td><td>Test design defect</td><td>High</td><td>Common - 17 of 99 BRs</td><td>72</td></tr>
<tr><td>31</td><td><code>D-PRG-010</code> Transaction type not supported for PINless POS Debit card processing</td><td>Test design defect</td><td>High</td><td>Common - 17 of 99 BRs</td><td>102</td></tr>
<tr><td>32</td><td><code>D-PRG-011</code> PINless POS Debit test case requests cash back</td><td>Test design defect</td><td>High</td><td>Common - 17 of 99 BRs</td><td>1,824</td></tr>
<tr><td>33</td><td><code>D-MSG-009</code> Loyalty Card Data Segment is sent without its Segment Type 108</td><td>Test data defect</td><td>High</td><td>Common - 16 of 99 BRs</td><td>16</td></tr>
<tr><td>34</td><td><code>D-PRG-009</code> Transaction type not supported for EBT processing</td><td>Test design defect</td><td>High</td><td>Common - 16 of 99 BRs</td><td>206</td></tr>
<tr><td>35</td><td><code>D-PRS-007</code> Loyalty Program ID missing from the Loyalty Card Data Segment</td><td>Test data defect</td><td>High</td><td>Common - 16 of 99 BRs</td><td>16</td></tr>
<tr><td>36</td><td><code>D-FLD-011</code> WIC Discount Amount does not follow Account Type 97 / Amount Type 52 / currency / amount</td><td>Test data defect</td><td>High</td><td>Common - 13 of 99 BRs</td><td>52</td></tr>
<tr><td>37</td><td><code>D-FLD-012</code> WIC Product Data is not a Total Length followed by WIC subelements</td><td>Test data defect</td><td>High</td><td>Common - 13 of 99 BRs</td><td>52</td></tr>
<tr><td>38</td><td><code>D-PRG-014</code> Transaction type not supported for stored value card processing</td><td>Test design defect</td><td>High</td><td>Common - 10 of 99 BRs</td><td>29</td></tr>
<tr><td>39</td><td><code>D-PRG-015</code> Transaction type not supported for check processing (Purchase only)</td><td>Test design defect</td><td>High</td><td>Common - 5 of 99 BRs</td><td>159</td></tr>
<tr><td>40</td><td><code>D-PRS-009</code> Check Account Number does not carry the check's MICR data</td><td>Test data defect</td><td>High</td><td>Common - 5 of 99 BRs</td><td>527</td></tr>
<tr><td>41</td><td><code>D-FLD-010</code> Moneris Data holds only a table ID instead of &lt;tag&gt;&lt;len&gt;&lt;data&gt;</td><td>Test data defect</td><td>High</td><td>Unique - moneris_canada_credit</td><td>427</td></tr>
<tr><td>42</td><td><code>D-PRG-012</code> Transaction type not supported for Signature Debit card processing</td><td>Test design defect</td><td>High</td><td>Unique - star_signature_debit_signature_debit</td><td>5</td></tr>
<tr><td>43</td><td><code>D-PRG-013</code> Signature Debit test case requests cash back</td><td>Test design defect</td><td>High</td><td>Unique - star_signature_debit_signature_debit</td><td>304</td></tr>
<tr><td>44</td><td><code>D-PRS-012</code> ECA/TeleCheck void request is sent without the original Trace ID</td><td>Test data defect</td><td>High</td><td>Unique - eca_telecheck_service_check</td><td>1</td></tr>
<tr><td>45</td><td><code>D-VI-056</code> Visa Trusted Agent Program data (Table 010) is not the fixed 30 characters</td><td>Test data defect</td><td>High</td><td>Unique - visa_credit</td><td>8</td></tr>
<tr><td>46</td><td><code>D-VI-054</code> Universal Unique Identifier (Table 029) sent on a transaction that never received one</td><td>Test data defect</td><td>Medium</td><td>Common - 79 of 99 BRs</td><td>389</td></tr>
<tr><td>47</td><td><code>D-PRS-006</code> Token PAN Suffix is sent in the request although the authorizer returns it</td><td>Test data defect</td><td>Medium</td><td>Common - 71 of 99 BRs</td><td>71</td></tr>
<tr><td>48</td><td><code>D-VI-057</code> Partial Approval Indicator in Table 009 contradicts Element 121</td><td>Test data defect</td><td>Medium</td><td>Common - 35 of 99 BRs</td><td>174</td></tr>
<tr><td>49</td><td><code>D-LIF-019</code> Debit void or completion sends full card discretionary (track) data</td><td>Test data defect</td><td>Medium</td><td>Common - 17 of 99 BRs</td><td>748</td></tr>
<tr><td>50</td><td><code>D-FLD-009</code> Alternate MICR Indicator says RAW TOAD format but the MICR data is in TAC format</td><td>Test data defect</td><td>Medium</td><td>Common - 5 of 99 BRs</td><td>513</td></tr>
<tr><td>51</td><td><code>D-PRS-010</code> Manually keyed check is sent without its Check Number</td><td>Test data defect</td><td>Medium</td><td>Common - 5 of 99 BRs</td><td>125</td></tr>
<tr><td>52</td><td><code>D-PRG-016</code> Loyalty card information sent on a transaction type that cannot carry it</td><td>Test design defect</td><td>Medium</td><td>Common - 2 of 99 BRs</td><td>8</td></tr>
<tr><td>53</td><td><code>D-PRS-011</code> Manually entered check lacks the driver's license data its check processor requires</td><td>Test data defect</td><td>Medium</td><td>Common - 2 of 99 BRs</td><td>50</td></tr>
<tr><td>54</td><td><code>D-VI-055</code> POS Entry Mode 10 (credential on file) sent on a debit transaction</td><td>Test data defect</td><td>Medium</td><td>Common - 2 of 99 BRs</td><td>63</td></tr>
<tr><td>55</td><td><code>D-PRS-008</code> Loyalty Expiration Date is populated although it is reserved for future use</td><td>Test data defect</td><td>Medium</td><td>Unique - first_data_loyalty_solutions_loyalty</td><td>4</td></tr>
<tr><td>56</td><td><code>D-PRS-013</code> Fleet card request is sent without the Fleet Data Segment</td><td>Test data defect</td><td>Medium</td><td>Unique - mastercard_fleet</td><td>1</td></tr>
</tbody>
</table>

## Defects per BR (how the unique defects add up to the per-BR sheets)

Each row is one BR: its number of defects and, in this sheet's numbering, every defect number; the BR link opens its per-BR sheet with all of them.

<table>
<thead>
<tr>
<th align="left" valign="top">#</th>
<th align="left" valign="top">BR</th>
<th align="left" valign="top">Program</th>
<th align="left" valign="top">Total defects</th>
<th align="left" valign="top">Defect numbers in this sheet</th>
<th align="left" valign="top">Test cases with defects</th>
</tr>
</thead>
<tbody>
<tr><td>1</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/a_toda_hora_banco_popular_debit/Defect_Report.md">a_toda_hora_banco_popular_debit</a></td><td>DEBIT</td><td>16</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 18 <code>D-LIF-008</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 29 <code>D-PRG-007</code> · 30 <code>D-PRG-008</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code> · 48 <code>D-VI-057</code> · 49 <code>D-LIF-019</code></td><td>183</td></tr>
<tr><td>2</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/a_toda_hora_banco_popular_ebt/Defect_Report.md">a_toda_hora_banco_popular_ebt</a></td><td>EBT</td><td>14</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 34 <code>D-PRG-009</code> · 36 <code>D-FLD-011</code> · 37 <code>D-FLD-012</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code></td><td>147</td></tr>
<tr><td>3</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/a_toda_hora_banco_popular_pinless_debit/Defect_Report.md">a_toda_hora_banco_popular_pinless_debit</a></td><td>PINLESS_DEBIT</td><td>2</td><td>31 <code>D-PRG-010</code> · 32 <code>D-PRG-011</code></td><td>67</td></tr>
<tr><td>4</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/a_toda_hora_global_debit/Defect_Report.md">a_toda_hora_global_debit</a></td><td>DEBIT</td><td>16</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 18 <code>D-LIF-008</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 29 <code>D-PRG-007</code> · 30 <code>D-PRG-008</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code> · 48 <code>D-VI-057</code> · 49 <code>D-LIF-019</code></td><td>183</td></tr>
<tr><td>5</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/a_toda_hora_global_ebt/Defect_Report.md">a_toda_hora_global_ebt</a></td><td>EBT</td><td>14</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 34 <code>D-PRG-009</code> · 36 <code>D-FLD-011</code> · 37 <code>D-FLD-012</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code></td><td>147</td></tr>
<tr><td>6</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/a_toda_hora_global_pinless_debit/Defect_Report.md">a_toda_hora_global_pinless_debit</a></td><td>PINLESS_DEBIT</td><td>2</td><td>31 <code>D-PRG-010</code> · 32 <code>D-PRG-011</code></td><td>67</td></tr>
<tr><td>7</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/accel_debit/Defect_Report.md">accel_debit</a></td><td>DEBIT</td><td>21</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 5 <code>D-EMV-003</code> · 9 <code>D-PRG-004</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 16 <code>D-EMV-011</code> · 17 <code>D-EMV-010</code> · 18 <code>D-LIF-008</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 29 <code>D-PRG-007</code> · 30 <code>D-PRG-008</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code> · 48 <code>D-VI-057</code> · 49 <code>D-LIF-019</code> · 54 <code>D-VI-055</code></td><td>401</td></tr>
<tr><td>8</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/accel_pinless_debit/Defect_Report.md">accel_pinless_debit</a></td><td>PINLESS_DEBIT</td><td>2</td><td>31 <code>D-PRG-010</code> · 32 <code>D-PRG-011</code></td><td>165</td></tr>
<tr><td>9</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/acormida_bp_paypoint_fleet/Defect_Report.md">acormida_bp_paypoint_fleet</a></td><td>FLEET</td><td>15</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 6 <code>D-PRD-008</code> · 7 <code>D-LIF-013</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 19 <code>D-PRD-009</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code> · 48 <code>D-VI-057</code></td><td>161</td></tr>
<tr><td>10</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/acs_direct_ebt/Defect_Report.md">acs_direct_ebt</a></td><td>EBT</td><td>14</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 34 <code>D-PRG-009</code> · 36 <code>D-FLD-011</code> · 37 <code>D-FLD-012</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code></td><td>147</td></tr>
<tr><td>11</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/acs_wic_ebt/Defect_Report.md">acs_wic_ebt</a></td><td>EBT</td><td>12</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 6 <code>D-PRD-008</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 19 <code>D-PRD-009</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 34 <code>D-PRG-009</code> · 46 <code>D-VI-054</code></td><td>183</td></tr>
<tr><td>12</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/alliance_data_systems_proprietary/Defect_Report.md">alliance_data_systems_proprietary</a></td><td>PROPRIETARY</td><td>16</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 5 <code>D-EMV-003</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 16 <code>D-EMV-011</code> · 17 <code>D-EMV-010</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 33 <code>D-MSG-009</code> · 35 <code>D-PRS-007</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code></td><td>340</td></tr>
<tr><td>13</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/american_express_credit/Defect_Report.md">american_express_credit</a></td><td>CREDIT</td><td>18</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 5 <code>D-EMV-003</code> · 6 <code>D-PRD-008</code> · 8 <code>D-TOT-008</code> · 10 <code>D-PRG-002</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 18 <code>D-LIF-008</code> · 19 <code>D-PRD-009</code> · 20 <code>D-FLD-008</code> · 21 <code>D-LIF-007</code> · 22 <code>D-VI-012</code> · 25 <code>D-DSN-002</code> · 46 <code>D-VI-054</code> · 48 <code>D-VI-057</code></td><td>580</td></tr>
<tr><td>14</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/bank_of_america_deluxe_ebt/Defect_Report.md">bank_of_america_deluxe_ebt</a></td><td>EBT</td><td>14</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 34 <code>D-PRG-009</code> · 36 <code>D-FLD-011</code> · 37 <code>D-FLD-012</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code></td><td>147</td></tr>
<tr><td>15</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/bank_of_america_direct_debit/Defect_Report.md">bank_of_america_direct_debit</a></td><td>DEBIT</td><td>16</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 18 <code>D-LIF-008</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 29 <code>D-PRG-007</code> · 30 <code>D-PRG-008</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code> · 48 <code>D-VI-057</code> · 49 <code>D-LIF-019</code></td><td>183</td></tr>
<tr><td>16</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/bank_of_america_direct_pinless_debit/Defect_Report.md">bank_of_america_direct_pinless_debit</a></td><td>PINLESS_DEBIT</td><td>2</td><td>31 <code>D-PRG-010</code> · 32 <code>D-PRG-011</code></td><td>67</td></tr>
<tr><td>17</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/bank_of_america_paypoint_debit/Defect_Report.md">bank_of_america_paypoint_debit</a></td><td>DEBIT</td><td>16</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 18 <code>D-LIF-008</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 29 <code>D-PRG-007</code> · 30 <code>D-PRG-008</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code> · 48 <code>D-VI-057</code> · 49 <code>D-LIF-019</code></td><td>183</td></tr>
<tr><td>18</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/bank_of_america_paypoint_pinless_debit/Defect_Report.md">bank_of_america_paypoint_pinless_debit</a></td><td>PINLESS_DEBIT</td><td>2</td><td>31 <code>D-PRG-010</code> · 32 <code>D-PRG-011</code></td><td>67</td></tr>
<tr><td>19</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/buycheck_check/Defect_Report.md">buycheck_check</a></td><td>CHECK</td><td>14</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 39 <code>D-PRG-015</code> · 40 <code>D-PRS-009</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code> · 50 <code>D-FLD-009</code> · 51 <code>D-PRS-010</code></td><td>105</td></tr>
<tr><td>20</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/buypass_fleet/Defect_Report.md">buypass_fleet</a></td><td>FLEET</td><td>15</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 6 <code>D-PRD-008</code> · 7 <code>D-LIF-013</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 19 <code>D-PRD-009</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code> · 48 <code>D-VI-057</code></td><td>149</td></tr>
<tr><td>21</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/car_care_proprietary/Defect_Report.md">car_care_proprietary</a></td><td>PROPRIETARY</td><td>16</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 5 <code>D-EMV-003</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 16 <code>D-EMV-011</code> · 17 <code>D-EMV-010</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 33 <code>D-MSG-009</code> · 35 <code>D-PRS-007</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code></td><td>312</td></tr>
<tr><td>22</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/cardlock_bp_paypoint_fleet/Defect_Report.md">cardlock_bp_paypoint_fleet</a></td><td>FLEET</td><td>15</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 6 <code>D-PRD-008</code> · 7 <code>D-LIF-013</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 19 <code>D-PRD-009</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code> · 48 <code>D-VI-057</code></td><td>161</td></tr>
<tr><td>23</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/certegy_check/Defect_Report.md">certegy_check</a></td><td>CHECK</td><td>15</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 39 <code>D-PRG-015</code> · 40 <code>D-PRS-009</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code> · 50 <code>D-FLD-009</code> · 51 <code>D-PRS-010</code> · 53 <code>D-PRS-011</code></td><td>107</td></tr>
<tr><td>24</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/citi_proprietary/Defect_Report.md">citi_proprietary</a></td><td>PROPRIETARY</td><td>16</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 5 <code>D-EMV-003</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 16 <code>D-EMV-011</code> · 17 <code>D-EMV-010</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 33 <code>D-MSG-009</code> · 35 <code>D-PRS-007</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code></td><td>340</td></tr>
<tr><td>25</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/comdata_corporation_proprietary/Defect_Report.md">comdata_corporation_proprietary</a></td><td>PROPRIETARY</td><td>16</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 5 <code>D-EMV-003</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 16 <code>D-EMV-011</code> · 17 <code>D-EMV-010</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 33 <code>D-MSG-009</code> · 35 <code>D-PRS-007</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code></td><td>340</td></tr>
<tr><td>26</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/comdata_fleet_fleet/Defect_Report.md">comdata_fleet_fleet</a></td><td>FLEET</td><td>2</td><td>11 <code>D-DSN-005</code> · 27 <code>D-FLD-013</code></td><td>1</td></tr>
<tr><td>27</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/connectpay_debit/Defect_Report.md">connectpay_debit</a></td><td>DEBIT</td><td>16</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 18 <code>D-LIF-008</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 29 <code>D-PRG-007</code> · 30 <code>D-PRG-008</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code> · 48 <code>D-VI-057</code> · 49 <code>D-LIF-019</code></td><td>183</td></tr>
<tr><td>28</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/connectpay_pinless_debit/Defect_Report.md">connectpay_pinless_debit</a></td><td>PINLESS_DEBIT</td><td>2</td><td>31 <code>D-PRG-010</code> · 32 <code>D-PRG-011</code></td><td>67</td></tr>
<tr><td>29</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/credit_union_24_fid_debit/Defect_Report.md">credit_union_24_fid_debit</a></td><td>DEBIT</td><td>16</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 18 <code>D-LIF-008</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 29 <code>D-PRG-007</code> · 30 <code>D-PRG-008</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code> · 48 <code>D-VI-057</code> · 49 <code>D-LIF-019</code></td><td>183</td></tr>
<tr><td>30</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/credit_union_24_fid_pinless_debit/Defect_Report.md">credit_union_24_fid_pinless_debit</a></td><td>PINLESS_DEBIT</td><td>2</td><td>31 <code>D-PRG-010</code> · 32 <code>D-PRG-011</code></td><td>67</td></tr>
<tr><td>31</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/deluxe_ebt/Defect_Report.md">deluxe_ebt</a></td><td>EBT</td><td>14</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 34 <code>D-PRG-009</code> · 36 <code>D-FLD-011</code> · 37 <code>D-FLD-012</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code></td><td>147</td></tr>
<tr><td>32</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/discover_network_credit/Defect_Report.md">discover_network_credit</a></td><td>CREDIT</td><td>21</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 5 <code>D-EMV-003</code> · 6 <code>D-PRD-008</code> · 8 <code>D-TOT-008</code> · 10 <code>D-PRG-002</code> · 12 <code>D-VI-001</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 16 <code>D-EMV-011</code> · 17 <code>D-EMV-010</code> · 18 <code>D-LIF-008</code> · 19 <code>D-PRD-009</code> · 20 <code>D-FLD-008</code> · 21 <code>D-LIF-007</code> · 22 <code>D-VI-012</code> · 25 <code>D-DSN-002</code> · 46 <code>D-VI-054</code> · 48 <code>D-VI-057</code></td><td>561</td></tr>
<tr><td>33</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/eca_telecheck_debit_proprietary/Defect_Report.md">eca_telecheck_debit_proprietary</a></td><td>PROPRIETARY</td><td>16</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 5 <code>D-EMV-003</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 16 <code>D-EMV-011</code> · 17 <code>D-EMV-010</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 33 <code>D-MSG-009</code> · 35 <code>D-PRS-007</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code></td><td>340</td></tr>
<tr><td>34</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/eca_telecheck_service_check/Defect_Report.md">eca_telecheck_service_check</a></td><td>CHECK</td><td>11</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 14 <code>D-VI-034</code> · 27 <code>D-FLD-013</code> · 39 <code>D-PRG-015</code> · 40 <code>D-PRS-009</code> · 44 <code>D-PRS-012</code> · 46 <code>D-VI-054</code> · 50 <code>D-FLD-009</code> · 51 <code>D-PRS-010</code> · 53 <code>D-PRS-011</code></td><td>106</td></tr>
<tr><td>35</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/eds_ebt/Defect_Report.md">eds_ebt</a></td><td>EBT</td><td>14</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 34 <code>D-PRG-009</code> · 36 <code>D-FLD-011</code> · 37 <code>D-FLD-012</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code></td><td>147</td></tr>
<tr><td>36</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/esi_loyalty_canada_stored_value/Defect_Report.md">esi_loyalty_canada_stored_value</a></td><td>STORED_VALUE</td><td>13</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 8 <code>D-TOT-008</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 38 <code>D-PRG-014</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code></td><td>226</td></tr>
<tr><td>37</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/everywhere_gift_card_stored_value/Defect_Report.md">everywhere_gift_card_stored_value</a></td><td>STORED_VALUE</td><td>13</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 8 <code>D-TOT-008</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 38 <code>D-PRG-014</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code></td><td>226</td></tr>
<tr><td>38</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/first_data_loyalty_solutions_loyalty/Defect_Report.md">first_data_loyalty_solutions_loyalty</a></td><td>LOYALTY</td><td>4</td><td>1 <code>D-TOT-010</code> · 8 <code>D-TOT-008</code> · 52 <code>D-PRG-016</code> · 55 <code>D-PRS-008</code></td><td>27</td></tr>
<tr><td>39</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/first_data_standard_gift_card_stored_value/Defect_Report.md">first_data_standard_gift_card_stored_value</a></td><td>STORED_VALUE</td><td>13</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 8 <code>D-TOT-008</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 38 <code>D-PRG-014</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code></td><td>226</td></tr>
<tr><td>40</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/fleet_one_fleet/Defect_Report.md">fleet_one_fleet</a></td><td>FLEET</td><td>15</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 6 <code>D-PRD-008</code> · 7 <code>D-LIF-013</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 19 <code>D-PRD-009</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code> · 48 <code>D-VI-057</code></td><td>176</td></tr>
<tr><td>41</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/fleetcor2_fleet/Defect_Report.md">fleetcor2_fleet</a></td><td>FLEET</td><td>15</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 6 <code>D-PRD-008</code> · 7 <code>D-LIF-013</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 19 <code>D-PRD-009</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code> · 48 <code>D-VI-057</code></td><td>161</td></tr>
<tr><td>42</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/fleetcor_fleet/Defect_Report.md">fleetcor_fleet</a></td><td>FLEET</td><td>15</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 6 <code>D-PRD-008</code> · 7 <code>D-LIF-013</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 19 <code>D-PRD-009</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code> · 48 <code>D-VI-057</code></td><td>188</td></tr>
<tr><td>43</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/gascard_fleet/Defect_Report.md">gascard_fleet</a></td><td>FLEET</td><td>15</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 6 <code>D-PRD-008</code> · 7 <code>D-LIF-013</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 19 <code>D-PRD-009</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code> · 48 <code>D-VI-057</code></td><td>149</td></tr>
<tr><td>44</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/hrs_stored_value/Defect_Report.md">hrs_stored_value</a></td><td>STORED_VALUE</td><td>13</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 8 <code>D-TOT-008</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 38 <code>D-PRG-014</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code></td><td>226</td></tr>
<tr><td>45</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/hsbc_direct_proprietary/Defect_Report.md">hsbc_direct_proprietary</a></td><td>PROPRIETARY</td><td>16</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 5 <code>D-EMV-003</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 16 <code>D-EMV-011</code> · 17 <code>D-EMV-010</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 33 <code>D-MSG-009</code> · 35 <code>D-PRS-007</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code></td><td>340</td></tr>
<tr><td>46</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/hsbc_paypoint_proprietary/Defect_Report.md">hsbc_paypoint_proprietary</a></td><td>PROPRIETARY</td><td>16</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 5 <code>D-EMV-003</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 16 <code>D-EMV-011</code> · 17 <code>D-EMV-010</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 33 <code>D-MSG-009</code> · 35 <code>D-PRS-007</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code></td><td>340</td></tr>
<tr><td>47</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/incomm_stored_value/Defect_Report.md">incomm_stored_value</a></td><td>STORED_VALUE</td><td>13</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 8 <code>D-TOT-008</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 38 <code>D-PRG-014</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code></td><td>236</td></tr>
<tr><td>48</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/interlink_debit/Defect_Report.md">interlink_debit</a></td><td>DEBIT</td><td>19</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 5 <code>D-EMV-003</code> · 9 <code>D-PRG-004</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 16 <code>D-EMV-011</code> · 18 <code>D-LIF-008</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 29 <code>D-PRG-007</code> · 30 <code>D-PRG-008</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code> · 48 <code>D-VI-057</code> · 49 <code>D-LIF-019</code></td><td>398</td></tr>
<tr><td>49</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/interlink_pinless_debit/Defect_Report.md">interlink_pinless_debit</a></td><td>PINLESS_DEBIT</td><td>2</td><td>31 <code>D-PRG-010</code> · 32 <code>D-PRG-011</code></td><td>158</td></tr>
<tr><td>50</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/jeanie_direct_debit/Defect_Report.md">jeanie_direct_debit</a></td><td>DEBIT</td><td>16</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 18 <code>D-LIF-008</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 29 <code>D-PRG-007</code> · 30 <code>D-PRG-008</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code> · 48 <code>D-VI-057</code> · 49 <code>D-LIF-019</code></td><td>183</td></tr>
<tr><td>51</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/jeanie_direct_pinless_debit/Defect_Report.md">jeanie_direct_pinless_debit</a></td><td>PINLESS_DEBIT</td><td>2</td><td>31 <code>D-PRG-010</code> · 32 <code>D-PRG-011</code></td><td>67</td></tr>
<tr><td>52</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/kentucky_ebt/Defect_Report.md">kentucky_ebt</a></td><td>EBT</td><td>12</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 6 <code>D-PRD-008</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 19 <code>D-PRD-009</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 34 <code>D-PRG-009</code> · 46 <code>D-VI-054</code></td><td>183</td></tr>
<tr><td>53</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/lml_check_service_check/Defect_Report.md">lml_check_service_check</a></td><td>CHECK</td><td>14</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 39 <code>D-PRG-015</code> · 40 <code>D-PRS-009</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code> · 50 <code>D-FLD-009</code> · 51 <code>D-PRS-010</code></td><td>105</td></tr>
<tr><td>54</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/lockheed_martin_ins_ebt/Defect_Report.md">lockheed_martin_ins_ebt</a></td><td>EBT</td><td>14</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 34 <code>D-PRG-009</code> · 36 <code>D-FLD-011</code> · 37 <code>D-FLD-012</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code></td><td>147</td></tr>
<tr><td>55</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/maestro_direct_debit/Defect_Report.md">maestro_direct_debit</a></td><td>DEBIT</td><td>19</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 5 <code>D-EMV-003</code> · 9 <code>D-PRG-004</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 16 <code>D-EMV-011</code> · 18 <code>D-LIF-008</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 29 <code>D-PRG-007</code> · 30 <code>D-PRG-008</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code> · 48 <code>D-VI-057</code> · 49 <code>D-LIF-019</code></td><td>398</td></tr>
<tr><td>56</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/maestro_direct_pinless_debit/Defect_Report.md">maestro_direct_pinless_debit</a></td><td>PINLESS_DEBIT</td><td>2</td><td>31 <code>D-PRG-010</code> · 32 <code>D-PRG-011</code></td><td>163</td></tr>
<tr><td>57</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/mastercard_credit/Defect_Report.md">mastercard_credit</a></td><td>CREDIT</td><td>21</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 5 <code>D-EMV-003</code> · 6 <code>D-PRD-008</code> · 10 <code>D-PRG-002</code> · 12 <code>D-VI-001</code> · 13 <code>D-PRS-004</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 18 <code>D-LIF-008</code> · 19 <code>D-PRD-009</code> · 20 <code>D-FLD-008</code> · 21 <code>D-LIF-007</code> · 22 <code>D-VI-012</code> · 23 <code>D-VI-009</code> · 24 <code>D-VI-011</code> · 25 <code>D-DSN-002</code> · 46 <code>D-VI-054</code> · 48 <code>D-VI-057</code></td><td>599</td></tr>
<tr><td>58</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/mastercard_fleet/Defect_Report.md">mastercard_fleet</a></td><td>FLEET</td><td>24</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 5 <code>D-EMV-003</code> · 6 <code>D-PRD-008</code> · 7 <code>D-LIF-013</code> · 11 <code>D-DSN-005</code> · 12 <code>D-VI-001</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 16 <code>D-EMV-011</code> · 17 <code>D-EMV-010</code> · 19 <code>D-PRD-009</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 33 <code>D-MSG-009</code> · 35 <code>D-PRS-007</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code> · 48 <code>D-VI-057</code> · 52 <code>D-PRG-016</code> · 56 <code>D-PRS-013</code></td><td>410</td></tr>
<tr><td>59</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/moneris_canada_credit/Defect_Report.md">moneris_canada_credit</a></td><td>CREDIT</td><td>22</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 5 <code>D-EMV-003</code> · 6 <code>D-PRD-008</code> · 10 <code>D-PRG-002</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 16 <code>D-EMV-011</code> · 17 <code>D-EMV-010</code> · 18 <code>D-LIF-008</code> · 19 <code>D-PRD-009</code> · 20 <code>D-FLD-008</code> · 21 <code>D-LIF-007</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 41 <code>D-FLD-010</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code> · 48 <code>D-VI-057</code></td><td>427</td></tr>
<tr><td>60</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/netspend_stored_value/Defect_Report.md">netspend_stored_value</a></td><td>STORED_VALUE</td><td>13</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 8 <code>D-TOT-008</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 38 <code>D-PRG-014</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code></td><td>226</td></tr>
<tr><td>61</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/nevada_ebt/Defect_Report.md">nevada_ebt</a></td><td>EBT</td><td>12</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 6 <code>D-PRD-008</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 19 <code>D-PRD-009</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 34 <code>D-PRG-009</code> · 46 <code>D-VI-054</code></td><td>183</td></tr>
<tr><td>62</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/northeast_coalition_of_states_ebt/Defect_Report.md">northeast_coalition_of_states_ebt</a></td><td>EBT</td><td>14</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 34 <code>D-PRG-009</code> · 36 <code>D-FLD-011</code> · 37 <code>D-FLD-012</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code></td><td>147</td></tr>
<tr><td>63</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/nyce_debit/Defect_Report.md">nyce_debit</a></td><td>DEBIT</td><td>20</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 5 <code>D-EMV-003</code> · 9 <code>D-PRG-004</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 16 <code>D-EMV-011</code> · 17 <code>D-EMV-010</code> · 18 <code>D-LIF-008</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 29 <code>D-PRG-007</code> · 30 <code>D-PRG-008</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code> · 48 <code>D-VI-057</code> · 49 <code>D-LIF-019</code></td><td>377</td></tr>
<tr><td>64</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/nyce_pinless_debit/Defect_Report.md">nyce_pinless_debit</a></td><td>PINLESS_DEBIT</td><td>2</td><td>31 <code>D-PRG-010</code> · 32 <code>D-PRG-011</code></td><td>173</td></tr>
<tr><td>65</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/optis_omaha_cycle_debit/Defect_Report.md">optis_omaha_cycle_debit</a></td><td>DEBIT</td><td>16</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 18 <code>D-LIF-008</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 29 <code>D-PRG-007</code> · 30 <code>D-PRG-008</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code> · 48 <code>D-VI-057</code> · 49 <code>D-LIF-019</code></td><td>183</td></tr>
<tr><td>66</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/optis_omaha_cycle_pinless_debit/Defect_Report.md">optis_omaha_cycle_pinless_debit</a></td><td>PINLESS_DEBIT</td><td>2</td><td>31 <code>D-PRG-010</code> · 32 <code>D-PRG-011</code></td><td>67</td></tr>
<tr><td>67</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/optum_proprietary/Defect_Report.md">optum_proprietary</a></td><td>PROPRIETARY</td><td>16</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 5 <code>D-EMV-003</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 16 <code>D-EMV-011</code> · 17 <code>D-EMV-010</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 33 <code>D-MSG-009</code> · 35 <code>D-PRS-007</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code></td><td>340</td></tr>
<tr><td>68</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/paypoint_check/Defect_Report.md">paypoint_check</a></td><td>CHECK</td><td>14</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 39 <code>D-PRG-015</code> · 40 <code>D-PRS-009</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code> · 50 <code>D-FLD-009</code> · 51 <code>D-PRS-010</code></td><td>105</td></tr>
<tr><td>69</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/paypoint_stored_value/Defect_Report.md">paypoint_stored_value</a></td><td>STORED_VALUE</td><td>13</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 8 <code>D-TOT-008</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 38 <code>D-PRG-014</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code></td><td>226</td></tr>
<tr><td>70</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/pulse_debit/Defect_Report.md">pulse_debit</a></td><td>DEBIT</td><td>20</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 5 <code>D-EMV-003</code> · 9 <code>D-PRG-004</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 16 <code>D-EMV-011</code> · 17 <code>D-EMV-010</code> · 18 <code>D-LIF-008</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 29 <code>D-PRG-007</code> · 30 <code>D-PRG-008</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code> · 48 <code>D-VI-057</code> · 49 <code>D-LIF-019</code></td><td>377</td></tr>
<tr><td>71</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/pulse_pinless_debit/Defect_Report.md">pulse_pinless_debit</a></td><td>PINLESS_DEBIT</td><td>2</td><td>31 <code>D-PRG-010</code> · 32 <code>D-PRG-011</code></td><td>174</td></tr>
<tr><td>72</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/safeway_stored_value/Defect_Report.md">safeway_stored_value</a></td><td>STORED_VALUE</td><td>13</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 8 <code>D-TOT-008</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 38 <code>D-PRG-014</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code></td><td>226</td></tr>
<tr><td>73</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/shazam_debit/Defect_Report.md">shazam_debit</a></td><td>DEBIT</td><td>20</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 5 <code>D-EMV-003</code> · 9 <code>D-PRG-004</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 16 <code>D-EMV-011</code> · 17 <code>D-EMV-010</code> · 18 <code>D-LIF-008</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 29 <code>D-PRG-007</code> · 30 <code>D-PRG-008</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code> · 48 <code>D-VI-057</code> · 49 <code>D-LIF-019</code></td><td>370</td></tr>
<tr><td>74</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/shazam_pinless_debit/Defect_Report.md">shazam_pinless_debit</a></td><td>PINLESS_DEBIT</td><td>2</td><td>31 <code>D-PRG-010</code> · 32 <code>D-PRG-011</code></td><td>158</td></tr>
<tr><td>75</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/sinclair_proprietary/Defect_Report.md">sinclair_proprietary</a></td><td>PROPRIETARY</td><td>16</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 5 <code>D-EMV-003</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 16 <code>D-EMV-011</code> · 17 <code>D-EMV-010</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 33 <code>D-MSG-009</code> · 35 <code>D-PRS-007</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code></td><td>312</td></tr>
<tr><td>76</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/southern_alliance_of_states_ebt/Defect_Report.md">southern_alliance_of_states_ebt</a></td><td>EBT</td><td>14</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 34 <code>D-PRG-009</code> · 36 <code>D-FLD-011</code> · 37 <code>D-FLD-012</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code></td><td>147</td></tr>
<tr><td>77</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/star_debit/Defect_Report.md">star_debit</a></td><td>DEBIT</td><td>21</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 5 <code>D-EMV-003</code> · 9 <code>D-PRG-004</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 16 <code>D-EMV-011</code> · 17 <code>D-EMV-010</code> · 18 <code>D-LIF-008</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 29 <code>D-PRG-007</code> · 30 <code>D-PRG-008</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code> · 48 <code>D-VI-057</code> · 49 <code>D-LIF-019</code> · 54 <code>D-VI-055</code></td><td>407</td></tr>
<tr><td>78</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/star_pinless_debit/Defect_Report.md">star_pinless_debit</a></td><td>PINLESS_DEBIT</td><td>2</td><td>31 <code>D-PRG-010</code> · 32 <code>D-PRG-011</code></td><td>163</td></tr>
<tr><td>79</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/star_signature_debit_signature_debit/Defect_Report.md">star_signature_debit_signature_debit</a></td><td>SIGNATURE_DEBIT</td><td>2</td><td>42 <code>D-PRG-012</code> · 43 <code>D-PRG-013</code></td><td>304</td></tr>
<tr><td>80</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/stored_value_systems_stored_value/Defect_Report.md">stored_value_systems_stored_value</a></td><td>STORED_VALUE</td><td>13</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 8 <code>D-TOT-008</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 38 <code>D-PRG-014</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code></td><td>226</td></tr>
<tr><td>81</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/sun_oil_proprietary/Defect_Report.md">sun_oil_proprietary</a></td><td>PROPRIETARY</td><td>16</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 5 <code>D-EMV-003</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 16 <code>D-EMV-011</code> · 17 <code>D-EMV-010</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 33 <code>D-MSG-009</code> · 35 <code>D-PRS-007</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code></td><td>340</td></tr>
<tr><td>82</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/texaco_proprietary/Defect_Report.md">texaco_proprietary</a></td><td>PROPRIETARY</td><td>16</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 5 <code>D-EMV-003</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 16 <code>D-EMV-011</code> · 17 <code>D-EMV-010</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 33 <code>D-MSG-009</code> · 35 <code>D-PRS-007</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code></td><td>340</td></tr>
<tr><td>83</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/the_home_depot_gift_card_stored_value/Defect_Report.md">the_home_depot_gift_card_stored_value</a></td><td>STORED_VALUE</td><td>13</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 8 <code>D-TOT-008</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 38 <code>D-PRG-014</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code></td><td>226</td></tr>
<tr><td>84</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/transactive_ebt_illinois_ebt/Defect_Report.md">transactive_ebt_illinois_ebt</a></td><td>EBT</td><td>14</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 34 <code>D-PRG-009</code> · 36 <code>D-FLD-011</code> · 37 <code>D-FLD-012</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code></td><td>147</td></tr>
<tr><td>85</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/transactive_ebt_texas_ebt/Defect_Report.md">transactive_ebt_texas_ebt</a></td><td>EBT</td><td>14</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 34 <code>D-PRG-009</code> · 36 <code>D-FLD-011</code> · 37 <code>D-FLD-012</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code></td><td>147</td></tr>
<tr><td>86</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/unocal_corporation_proprietary/Defect_Report.md">unocal_corporation_proprietary</a></td><td>PROPRIETARY</td><td>16</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 5 <code>D-EMV-003</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 16 <code>D-EMV-011</code> · 17 <code>D-EMV-010</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 33 <code>D-MSG-009</code> · 35 <code>D-PRS-007</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code></td><td>340</td></tr>
<tr><td>87</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/valero_fleet/Defect_Report.md">valero_fleet</a></td><td>FLEET</td><td>15</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 6 <code>D-PRD-008</code> · 7 <code>D-LIF-013</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 19 <code>D-PRD-009</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code> · 48 <code>D-VI-057</code></td><td>149</td></tr>
<tr><td>88</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/valero_proprietary/Defect_Report.md">valero_proprietary</a></td><td>PROPRIETARY</td><td>16</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 5 <code>D-EMV-003</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 16 <code>D-EMV-011</code> · 17 <code>D-EMV-010</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 33 <code>D-MSG-009</code> · 35 <code>D-PRS-007</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code></td><td>340</td></tr>
<tr><td>89</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/visa_credit/Defect_Report.md">visa_credit</a></td><td>CREDIT</td><td>21</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 5 <code>D-EMV-003</code> · 6 <code>D-PRD-008</code> · 10 <code>D-PRG-002</code> · 12 <code>D-VI-001</code> · 13 <code>D-PRS-004</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 18 <code>D-LIF-008</code> · 19 <code>D-PRD-009</code> · 20 <code>D-FLD-008</code> · 21 <code>D-LIF-007</code> · 22 <code>D-VI-012</code> · 23 <code>D-VI-009</code> · 25 <code>D-DSN-002</code> · 45 <code>D-VI-056</code> · 46 <code>D-VI-054</code> · 48 <code>D-VI-057</code></td><td>653</td></tr>
<tr><td>90</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/voyager_fleet/Defect_Report.md">voyager_fleet</a></td><td>FLEET</td><td>23</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 5 <code>D-EMV-003</code> · 6 <code>D-PRD-008</code> · 7 <code>D-LIF-013</code> · 9 <code>D-PRG-004</code> · 11 <code>D-DSN-005</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 16 <code>D-EMV-011</code> · 17 <code>D-EMV-010</code> · 19 <code>D-PRD-009</code> · 25 <code>D-DSN-002</code> · 26 <code>D-CIT-001</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 33 <code>D-MSG-009</code> · 35 <code>D-PRS-007</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code> · 48 <code>D-VI-057</code></td><td>288</td></tr>
<tr><td>91</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/walmart_mdex_ebt/Defect_Report.md">walmart_mdex_ebt</a></td><td>EBT</td><td>14</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 34 <code>D-PRG-009</code> · 36 <code>D-FLD-011</code> · 37 <code>D-FLD-012</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code></td><td>147</td></tr>
<tr><td>92</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/wells_fargo_direct_debit/Defect_Report.md">wells_fargo_direct_debit</a></td><td>DEBIT</td><td>16</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 18 <code>D-LIF-008</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 29 <code>D-PRG-007</code> · 30 <code>D-PRG-008</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code> · 48 <code>D-VI-057</code> · 49 <code>D-LIF-019</code></td><td>183</td></tr>
<tr><td>93</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/wells_fargo_direct_pinless_debit/Defect_Report.md">wells_fargo_direct_pinless_debit</a></td><td>PINLESS_DEBIT</td><td>2</td><td>31 <code>D-PRG-010</code> · 32 <code>D-PRG-011</code></td><td>67</td></tr>
<tr><td>94</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/wells_fargo_paypoint_debit/Defect_Report.md">wells_fargo_paypoint_debit</a></td><td>DEBIT</td><td>16</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 18 <code>D-LIF-008</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 29 <code>D-PRG-007</code> · 30 <code>D-PRG-008</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code> · 48 <code>D-VI-057</code> · 49 <code>D-LIF-019</code></td><td>183</td></tr>
<tr><td>95</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/wells_fargo_paypoint_pinless_debit/Defect_Report.md">wells_fargo_paypoint_pinless_debit</a></td><td>PINLESS_DEBIT</td><td>2</td><td>31 <code>D-PRG-010</code> · 32 <code>D-PRG-011</code></td><td>67</td></tr>
<tr><td>96</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/western_states_ebt_association_ebt/Defect_Report.md">western_states_ebt_association_ebt</a></td><td>EBT</td><td>14</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 34 <code>D-PRG-009</code> · 36 <code>D-FLD-011</code> · 37 <code>D-FLD-012</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code></td><td>147</td></tr>
<tr><td>97</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/wex_iso_fleet/Defect_Report.md">wex_iso_fleet</a></td><td>FLEET</td><td>15</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 6 <code>D-PRD-008</code> · 7 <code>D-LIF-013</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 19 <code>D-PRD-009</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code> · 48 <code>D-VI-057</code></td><td>161</td></tr>
<tr><td>98</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/wex_otr_fleet_fleet/Defect_Report.md">wex_otr_fleet_fleet</a></td><td>FLEET</td><td>15</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 6 <code>D-PRD-008</code> · 7 <code>D-LIF-013</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 19 <code>D-PRD-009</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code> · 48 <code>D-VI-057</code></td><td>188</td></tr>
<tr><td>99</td><td><a href="../Full-run-11_Dec_2026-12-13_ext/wright_express_fleet/Defect_Report.md">wright_express_fleet</a></td><td>FLEET</td><td>22</td><td>1 <code>D-TOT-010</code> · 2 <code>D-VI-002</code> · 3 <code>D-MSG-007</code> · 4 <code>D-PRS-002</code> · 5 <code>D-EMV-003</code> · 6 <code>D-PRD-008</code> · 7 <code>D-LIF-013</code> · 9 <code>D-PRG-004</code> · 11 <code>D-DSN-005</code> · 14 <code>D-VI-034</code> · 15 <code>D-LIF-015</code> · 16 <code>D-EMV-011</code> · 17 <code>D-EMV-010</code> · 19 <code>D-PRD-009</code> · 25 <code>D-DSN-002</code> · 27 <code>D-FLD-013</code> · 28 <code>D-MSG-008</code> · 33 <code>D-MSG-009</code> · 35 <code>D-PRS-007</code> · 46 <code>D-VI-054</code> · 47 <code>D-PRS-006</code> · 48 <code>D-VI-057</code></td><td>260</td></tr>
<tr><td></td><td><b>Total (99 BRs)</b></td><td></td><td><b>1,288</b></td><td><b>56 unique defect numbers</b></td><td><b>21,757</b></td></tr>
</tbody>
</table>

---

## Defect 1: Totals Request is sent without the merchant password

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Test cases / test data included</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Description</th>
<th align="left" valign="top">Example test data</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

1

</td>
<td align="left" valign="top">

**80 of 99 BRs; 3,177 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 3,177 · `needs_client_input` 2,187 · `requires_review` 3,177 · `blocked_verification` 108<br>• `a_toda_hora_banco_popular_debit` - 27 TC / 27 TD: TC-012360..TC-012362, TC-012402..TC-012404, TC-012442..TC-012444, TC-012463..TC-012465, TC-012481..TC-012483, TC-012499..TC-012501, TC-012508..TC-012509, TC-012515..TC-012516, TC-012522..TC-012523, TC-012528, TC-012533, TC-012538 ([BR sheet](<a_toda_hora_banco_popular_debit/Defect_Report.md>))<br>• `a_toda_hora_banco_popular_ebt` - 24 TC / 24 TD: TC-012649..TC-012651, TC-012687..TC-012689, TC-012721..TC-012723, TC-012755..TC-012757, TC-012766..TC-012767, TC-012772..TC-012773, TC-012778..TC-012779, TC-012784..TC-012785, TC-012789, TC-012793, TC-012797, TC-012801 ([BR sheet](<a_toda_hora_banco_popular_ebt/Defect_Report.md>))<br>• `a_toda_hora_global_debit` - 27 TC / 27 TD: TC-019334..TC-019336, TC-019376..TC-019378, TC-019416..TC-019418, TC-019437..TC-019439, TC-019455..TC-019457, TC-019473..TC-019475, TC-019482..TC-019483, TC-019489..TC-019490, TC-019496..TC-019497, TC-019502, TC-019507, TC-019512 ([BR sheet](<a_toda_hora_global_debit/Defect_Report.md>))<br>• `a_toda_hora_global_ebt` - 24 TC / 24 TD: TC-019623..TC-019625, TC-019661..TC-019663, TC-019695..TC-019697, TC-019729..TC-019731, TC-019740..TC-019741, TC-019746..TC-019747, TC-019752..TC-019753, TC-019758..TC-019759, TC-019763, TC-019767, TC-019771, TC-019775 ([BR sheet](<a_toda_hora_global_ebt/Defect_Report.md>))<br>• `accel_debit` - 57 TC / 57 TD: TC-007131..TC-007133, TC-007181..TC-007183, TC-007220..TC-007222, TC-007259..TC-007261, TC-007298..TC-007300, TC-007337..TC-007339, TC-007377..TC-007379, TC-007400..TC-007402, TC-007422..TC-007424, TC-007441..TC-007443, TC-007459..TC-007461, TC-007477..TC-007479, TC-007495..TC-007497, TC-007504..TC-007505, TC-007513..TC-007514, TC-007521..TC-007522, TC-007528..TC-007529, TC-007535..TC-007536, TC-007542..TC-007543, TC-007548, TC-007555, TC-007561, TC-007566, TC-007571, TC-007576 ([BR sheet](<accel_debit/Defect_Report.md>))<br>• `acormida_bp_paypoint_fleet` - 20 TC / 20 TD: TC-010112..TC-010113, TC-010149..TC-010150, TC-010182..TC-010183, TC-010214..TC-010215, TC-010229..TC-010230, TC-010241..TC-010242, TC-010252..TC-010253, TC-010264..TC-010265, TC-010272, TC-010279, TC-010285, TC-010291 ([BR sheet](<acormida_bp_paypoint_fleet/Defect_Report.md>))<br>• `acs_direct_ebt` - 24 TC / 24 TD: TC-022474..TC-022476, TC-022512..TC-022514, TC-022546..TC-022548, TC-022580..TC-022582, TC-022591..TC-022592, TC-022597..TC-022598, TC-022603..TC-022604, TC-022609..TC-022610, TC-022614, TC-022618, TC-022622, TC-022626 ([BR sheet](<acs_direct_ebt/Defect_Report.md>))<br>• `acs_wic_ebt` - 36 TC / 36 TD: TC-023225..TC-023227, TC-023258..TC-023260, TC-023289..TC-023291, TC-023319..TC-023321, TC-023336..TC-023338, TC-023350..TC-023352, TC-023364..TC-023366, TC-023378..TC-023380, TC-023385..TC-023386, TC-023390..TC-023391, TC-023395..TC-023396, TC-023400..TC-023401, TC-023404, TC-023407, TC-023410, TC-023413 ([BR sheet](<acs_wic_ebt/Defect_Report.md>))<br>• `alliance_data_systems_proprietary` - 59 TC / 59 TD: TC-024625..TC-024627, TC-024657..TC-024659, TC-024691..TC-024693, TC-024724..TC-024726, TC-024756..TC-024758, TC-024787..TC-024789, TC-024819..TC-024821, TC-024834..TC-024836, TC-024848..TC-024849, TC-024862..TC-024863, TC-024874..TC-024875, TC-024885..TC-024886, TC-024896..TC-024897, TC-024907..TC-024908, TC-024918..TC-024919, TC-024925..TC-024926, TC-024939..TC-024940, TC-024946..TC-024947, TC-024953..TC-024954, TC-024959..TC-024960, TC-024965..TC-024966, TC-024971..TC-024972, TC-024977..TC-024978, TC-024982, TC-024988, TC-024992, TC-024996, TC-025000 ([BR sheet](<alliance_data_systems_proprietary/Defect_Report.md>))<br>• `american_express_credit` - 84 TC / 84 TD: **TC-000033**..TC-000035, TC-000073..TC-000075, TC-000115..TC-000117, TC-000162..TC-000164, TC-000201..TC-000203, TC-000240..TC-000242, TC-000278..TC-000280, TC-000318..TC-000320, TC-000332..TC-000334, TC-000342..TC-000344, TC-000360..TC-000362, TC-000379..TC-000381, TC-000396..TC-000398, TC-000412..TC-000414, TC-000428..TC-000430, TC-000444..TC-000446, TC-000460..TC-000462, TC-000476..TC-000478, TC-000486..TC-000488, TC-000503..TC-000505, TC-000511..TC-000512, TC-000517..TC-000518, TC-000523..TC-000524, TC-000528..TC-000529, TC-000533..TC-000534, TC-000538..TC-000539, TC-000543..TC-000544, TC-000548..TC-000549, TC-000552, TC-000556, TC-000560, TC-000563, TC-000566, TC-000569, TC-000572, TC-000575 ([BR sheet](<american_express_credit/Defect_Report.md>))<br>• `bank_of_america_deluxe_ebt` - 24 TC / 24 TD: TC-016812..TC-016814, TC-016850..TC-016852, TC-016884..TC-016886, TC-016918..TC-016920, TC-016929..TC-016930, TC-016935..TC-016936, TC-016941..TC-016942, TC-016947..TC-016948, TC-016952, TC-016956, TC-016960, TC-016964 ([BR sheet](<bank_of_america_deluxe_ebt/Defect_Report.md>))<br>• `bank_of_america_direct_debit` - 27 TC / 27 TD: TC-014444..TC-014446, TC-014486..TC-014488, TC-014526..TC-014528, TC-014547..TC-014549, TC-014565..TC-014567, TC-014583..TC-014585, TC-014592..TC-014593, TC-014599..TC-014600, TC-014606..TC-014607, TC-014612, TC-014617, TC-014622 ([BR sheet](<bank_of_america_direct_debit/Defect_Report.md>))<br>• `bank_of_america_paypoint_debit` - 27 TC / 27 TD: TC-013854..TC-013856, TC-013896..TC-013898, TC-013936..TC-013938, TC-013957..TC-013959, TC-013975..TC-013977, TC-013993..TC-013995, TC-014002..TC-014003, TC-014009..TC-014010, TC-014016..TC-014017, TC-014022, TC-014027, TC-014032 ([BR sheet](<bank_of_america_paypoint_debit/Defect_Report.md>))<br>• `buycheck_check` - 12 TC / 12 TD: TC-022651, TC-022683, TC-022708, TC-022733, TC-022744..TC-022745, TC-022752..TC-022753, TC-022760..TC-022761, TC-022768..TC-022769 ([BR sheet](<buycheck_check/Defect_Report.md>))<br>• `buypass_fleet` - 20 TC / 20 TD: TC-006166..TC-006167, TC-006202..TC-006203, TC-006234..TC-006235, TC-006265..TC-006266, TC-006279..TC-006280, TC-006290..TC-006291, TC-006300..TC-006301, TC-006311..TC-006312, TC-006318, TC-006324, TC-006329, TC-006334 ([BR sheet](<buypass_fleet/Defect_Report.md>))<br>• `car_care_proprietary` - 59 TC / 59 TD: TC-012829..TC-012831, TC-012860..TC-012862, TC-012893..TC-012895, TC-012925..TC-012927, TC-012956..TC-012958, TC-012986..TC-012988, TC-013017..TC-013019, TC-013031..TC-013033, TC-013044..TC-013045, TC-013057..TC-013058, TC-013068..TC-013069, TC-013078..TC-013079, TC-013088..TC-013089, TC-013098..TC-013099, TC-013108..TC-013109, TC-013114..TC-013115, TC-013127..TC-013128, TC-013133..TC-013134, TC-013139..TC-013140, TC-013144..TC-013145, TC-013149..TC-013150, TC-013154..TC-013155, TC-013159..TC-013160, TC-013163, TC-013168, TC-013171, TC-013174, TC-013177 ([BR sheet](<car_care_proprietary/Defect_Report.md>))<br>• `cardlock_bp_paypoint_fleet` - 20 TC / 20 TD: TC-009899..TC-009900, TC-009936..TC-009937, TC-009969..TC-009970, TC-010001..TC-010002, TC-010016..TC-010017, TC-010028..TC-010029, TC-010039..TC-010040, TC-010051..TC-010052, TC-010059, TC-010066, TC-010072, TC-010078 ([BR sheet](<cardlock_bp_paypoint_fleet/Defect_Report.md>))<br>• `certegy_check` - 12 TC / 12 TD: TC-005332, TC-005364, TC-005389, TC-005414, TC-005425..TC-005426, TC-005433..TC-005434, TC-005441..TC-005442, TC-005449..TC-005450 ([BR sheet](<certegy_check/Defect_Report.md>))<br>• `citi_proprietary` - 59 TC / 59 TD: TC-010322..TC-010324, TC-010354..TC-010356, TC-010388..TC-010390, TC-010421..TC-010423, TC-010453..TC-010455, TC-010484..TC-010486, TC-010516..TC-010518, TC-010531..TC-010533, TC-010545..TC-010546, TC-010559..TC-010560, TC-010571..TC-010572, TC-010582..TC-010583, TC-010593..TC-010594, TC-010604..TC-010605, TC-010615..TC-010616, TC-010622..TC-010623, TC-010636..TC-010637, TC-010643..TC-010644, TC-010650..TC-010651, TC-010656..TC-010657, TC-010662..TC-010663, TC-010668..TC-010669, TC-010674..TC-010675, TC-010679, TC-010685, TC-010689, TC-010693, TC-010697 ([BR sheet](<citi_proprietary/Defect_Report.md>))<br>• `comdata_corporation_proprietary` - 59 TC / 59 TD: TC-023779..TC-023781, TC-023811..TC-023813, TC-023845..TC-023847, TC-023878..TC-023880, TC-023910..TC-023912, TC-023941..TC-023943, TC-023973..TC-023975, TC-023988..TC-023990, TC-024002..TC-024003, TC-024016..TC-024017, TC-024028..TC-024029, TC-024039..TC-024040, TC-024050..TC-024051, TC-024061..TC-024062, TC-024072..TC-024073, TC-024079..TC-024080, TC-024093..TC-024094, TC-024100..TC-024101, TC-024107..TC-024108, TC-024113..TC-024114, TC-024119..TC-024120, TC-024125..TC-024126, TC-024131..TC-024132, TC-024136, TC-024142, TC-024146, TC-024150, TC-024154 ([BR sheet](<comdata_corporation_proprietary/Defect_Report.md>))<br>• `connectpay_debit` - 27 TC / 27 TD: TC-014739..TC-014741, TC-014781..TC-014783, TC-014821..TC-014823, TC-014842..TC-014844, TC-014860..TC-014862, TC-014878..TC-014880, TC-014887..TC-014888, TC-014894..TC-014895, TC-014901..TC-014902, TC-014907, TC-014912, TC-014917 ([BR sheet](<connectpay_debit/Defect_Report.md>))<br>• `credit_union_24_fid_debit` - 27 TC / 27 TD: TC-020554..TC-020556, TC-020596..TC-020598, TC-020636..TC-020638, TC-020657..TC-020659, TC-020675..TC-020677, TC-020693..TC-020695, TC-020702..TC-020703, TC-020709..TC-020710, TC-020716..TC-020717, TC-020722, TC-020727, TC-020732 ([BR sheet](<credit_union_24_fid_debit/Defect_Report.md>))<br>• `deluxe_ebt` - 24 TC / 24 TD: TC-018958..TC-018960, TC-018996..TC-018998, TC-019030..TC-019032, TC-019064..TC-019066, TC-019075..TC-019076, TC-019081..TC-019082, TC-019087..TC-019088, TC-019093..TC-019094, TC-019098, TC-019102, TC-019106, TC-019110 ([BR sheet](<deluxe_ebt/Defect_Report.md>))<br>• `discover_network_credit` - 84 TC / 84 TD: TC-002727..TC-002729, TC-002768..TC-002770, TC-002811..TC-002813, TC-002862..TC-002864, TC-002902..TC-002904, TC-002942..TC-002944, TC-002981..TC-002983, TC-003023..TC-003025, TC-003038..TC-003040, TC-003048..TC-003050, TC-003066..TC-003068, TC-003085..TC-003087, TC-003102..TC-003104, TC-003118..TC-003120, TC-003134..TC-003136, TC-003150..TC-003152, TC-003166..TC-003168, TC-003182..TC-003184, TC-003192..TC-003194, TC-003209..TC-003211, TC-003217..TC-003218, TC-003223..TC-003224, TC-003229..TC-003230, TC-003234..TC-003235, TC-003239..TC-003240, TC-003244..TC-003245, TC-003249..TC-003250, TC-003254..TC-003255, TC-003258, TC-003262, TC-003266, TC-003269, TC-003272, TC-003275, TC-003278, TC-003281 ([BR sheet](<discover_network_credit/Defect_Report.md>))<br>• `eca_telecheck_debit_proprietary` - 59 TC / 59 TD: TC-011534..TC-011536, TC-011566..TC-011568, TC-011600..TC-011602, TC-011633..TC-011635, TC-011665..TC-011667, TC-011696..TC-011698, TC-011728..TC-011730, TC-011743..TC-011745, TC-011757..TC-011758, TC-011771..TC-011772, TC-011783..TC-011784, TC-011794..TC-011795, TC-011805..TC-011806, TC-011816..TC-011817, TC-011827..TC-011828, TC-011834..TC-011835, TC-011848..TC-011849, TC-011855..TC-011856, TC-011862..TC-011863, TC-011868..TC-011869, TC-011874..TC-011875, TC-011880..TC-011881, TC-011886..TC-011887, TC-011891, TC-011897, TC-011901, TC-011905, TC-011909 ([BR sheet](<eca_telecheck_debit_proprietary/Defect_Report.md>))<br>• `eca_telecheck_service_check` - 12 TC / 12 TD: TC-005477, TC-005511, TC-005538, TC-005564, TC-005575..TC-005576, TC-005583..TC-005584, TC-005591..TC-005592, TC-005599..TC-005600 ([BR sheet](<eca_telecheck_service_check/Defect_Report.md>))<br>• `eds_ebt` - 24 TC / 24 TD: TC-023043..TC-023045, TC-023081..TC-023083, TC-023115..TC-023117, TC-023149..TC-023151, TC-023160..TC-023161, TC-023166..TC-023167, TC-023172..TC-023173, TC-023178..TC-023179, TC-023183, TC-023187, TC-023191, TC-023195 ([BR sheet](<eds_ebt/Defect_Report.md>))<br>• `esi_loyalty_canada_stored_value` - 52 TC / 52 TD: TC-008693..TC-008695, TC-008704..TC-008706, TC-008716..TC-008718, TC-008727..TC-008729, TC-008756..TC-008758, TC-008790..TC-008792, TC-008822..TC-008824, TC-008854..TC-008856, TC-008864, TC-008868, TC-008871, TC-008874, TC-008877, TC-008880, TC-008883, TC-008886, TC-008889, TC-008892, TC-008895, TC-008898, TC-008901, TC-008904, TC-008907, TC-008910, TC-008913, TC-008916, TC-008919, TC-008922, TC-008925, TC-008928, TC-008931, TC-008934, TC-008937, TC-008940, TC-008943, TC-008946 ([BR sheet](<esi_loyalty_canada_stored_value/Defect_Report.md>))<br>• `everywhere_gift_card_stored_value` - 52 TC / 52 TD: TC-008959..TC-008961, TC-008970..TC-008972, TC-008982..TC-008984, TC-008993..TC-008995, TC-009022..TC-009024, TC-009056..TC-009058, TC-009088..TC-009090, TC-009120..TC-009122, TC-009130, TC-009134, TC-009137, TC-009140, TC-009143, TC-009146, TC-009149, TC-009152, TC-009155, TC-009158, TC-009161, TC-009164, TC-009167, TC-009170, TC-009173, TC-009176, TC-009179, TC-009182, TC-009185, TC-009188, TC-009191, TC-009194, TC-009197, TC-009200, TC-009203, TC-009206, TC-009209, TC-009212 ([BR sheet](<everywhere_gift_card_stored_value/Defect_Report.md>))<br>• `first_data_loyalty_solutions_loyalty` - 16 TC / 16 TD: TC-011389..TC-011391, TC-011427..TC-011429, TC-011459..TC-011461, TC-011490..TC-011492, TC-011498, TC-011501, TC-011505, TC-011508 ([BR sheet](<first_data_loyalty_solutions_loyalty/Defect_Report.md>))<br>• `first_data_standard_gift_card_stored_value` - 52 TC / 52 TD: TC-017427..TC-017429, TC-017438..TC-017440, TC-017450..TC-017452, TC-017461..TC-017463, TC-017490..TC-017492, TC-017524..TC-017526, TC-017556..TC-017558, TC-017588..TC-017590, TC-017598, TC-017602, TC-017605, TC-017608, TC-017611, TC-017614, TC-017617, TC-017620, TC-017623, TC-017626, TC-017629, TC-017632, TC-017635, TC-017638, TC-017641, TC-017644, TC-017647, TC-017650, TC-017653, TC-017656, TC-017659, TC-017662, TC-017665, TC-017668, TC-017671, TC-017674, TC-017677, TC-017680 ([BR sheet](<first_data_standard_gift_card_stored_value/Defect_Report.md>))<br>• `fleet_one_fleet` - 24 TC / 24 TD: TC-025830..TC-025832, TC-025871..TC-025873, TC-025909..TC-025911, TC-025946..TC-025948, TC-025962..TC-025963, TC-025974..TC-025975, TC-025985..TC-025986, TC-025997..TC-025998, TC-026004, TC-026010, TC-026015, TC-026020 ([BR sheet](<fleet_one_fleet/Defect_Report.md>))<br>• `fleetcor2_fleet` - 20 TC / 20 TD: TC-006368..TC-006369, TC-006405..TC-006406, TC-006438..TC-006439, TC-006470..TC-006471, TC-006485..TC-006486, TC-006497..TC-006498, TC-006508..TC-006509, TC-006520..TC-006521, TC-006528, TC-006535, TC-006541, TC-006547 ([BR sheet](<fleetcor2_fleet/Defect_Report.md>))<br>• `fleetcor_fleet` - 24 TC / 24 TD: TC-008212..TC-008214, TC-008254..TC-008256, TC-008293..TC-008295, TC-008331..TC-008333, TC-008348..TC-008349, TC-008361..TC-008362, TC-008373..TC-008374, TC-008386..TC-008387, TC-008394, TC-008401, TC-008407, TC-008413 ([BR sheet](<fleetcor_fleet/Defect_Report.md>))<br>• `gascard_fleet` - 20 TC / 20 TD: TC-021461..TC-021462, TC-021497..TC-021498, TC-021529..TC-021530, TC-021560..TC-021561, TC-021574..TC-021575, TC-021585..TC-021586, TC-021595..TC-021596, TC-021606..TC-021607, TC-021613, TC-021619, TC-021624, TC-021629 ([BR sheet](<gascard_fleet/Defect_Report.md>))<br>• `hrs_stored_value` - 52 TC / 52 TD: TC-016340..TC-016342, TC-016351..TC-016353, TC-016363..TC-016365, TC-016374..TC-016376, TC-016403..TC-016405, TC-016437..TC-016439, TC-016469..TC-016471, TC-016501..TC-016503, TC-016511, TC-016515, TC-016518, TC-016521, TC-016524, TC-016527, TC-016530, TC-016533, TC-016536, TC-016539, TC-016542, TC-016545, TC-016548, TC-016551, TC-016554, TC-016557, TC-016560, TC-016563, TC-016566, TC-016569, TC-016572, TC-016575, TC-016578, TC-016581, TC-016584, TC-016587, TC-016590, TC-016593 ([BR sheet](<hrs_stored_value/Defect_Report.md>))<br>• `hsbc_direct_proprietary` - 59 TC / 59 TD: TC-011942..TC-011944, TC-011974..TC-011976, TC-012008..TC-012010, TC-012041..TC-012043, TC-012073..TC-012075, TC-012104..TC-012106, TC-012136..TC-012138, TC-012151..TC-012153, TC-012165..TC-012166, TC-012179..TC-012180, TC-012191..TC-012192, TC-012202..TC-012203, TC-012213..TC-012214, TC-012224..TC-012225, TC-012235..TC-012236, TC-012242..TC-012243, TC-012256..TC-012257, TC-012263..TC-012264, TC-012270..TC-012271, TC-012276..TC-012277, TC-012282..TC-012283, TC-012288..TC-012289, TC-012294..TC-012295, TC-012299, TC-012305, TC-012309, TC-012313, TC-012317 ([BR sheet](<hsbc_direct_proprietary/Defect_Report.md>))<br>• `hsbc_paypoint_proprietary` - 59 TC / 59 TD: TC-017710..TC-017712, TC-017742..TC-017744, TC-017776..TC-017778, TC-017809..TC-017811, TC-017841..TC-017843, TC-017872..TC-017874, TC-017904..TC-017906, TC-017919..TC-017921, TC-017933..TC-017934, TC-017947..TC-017948, TC-017959..TC-017960, TC-017970..TC-017971, TC-017981..TC-017982, TC-017992..TC-017993, TC-018003..TC-018004, TC-018010..TC-018011, TC-018024..TC-018025, TC-018031..TC-018032, TC-018038..TC-018039, TC-018044..TC-018045, TC-018050..TC-018051, TC-018056..TC-018057, TC-018062..TC-018063, TC-018067, TC-018073, TC-018077, TC-018081, TC-018085 ([BR sheet](<hsbc_paypoint_proprietary/Defect_Report.md>))<br>• `incomm_stored_value` - 56 TC / 56 TD: TC-006561..TC-006563, TC-006572..TC-006574, TC-006584..TC-006586, TC-006595..TC-006597, TC-006624..TC-006626, TC-006657..TC-006659, TC-006689..TC-006691, TC-006721..TC-006723, TC-006731, TC-006735, TC-006738, TC-006741, TC-006744, TC-006747, TC-006750, TC-006753, TC-006756, TC-006759, TC-006762, TC-006765, TC-006768, TC-006771, TC-006774, TC-006777, TC-006780, TC-006783, TC-006786, TC-006789, TC-006792, TC-006795, TC-006798, TC-006801, TC-006804, TC-006807, TC-006810, TC-006813, TC-006816, TC-006819, TC-006822, TC-006825 ([BR sheet](<incomm_stored_value/Defect_Report.md>))<br>• `interlink_debit` - 54 TC / 54 TD: TC-015740..TC-015742, TC-015783..TC-015785, TC-015822..TC-015824, TC-015861..TC-015863, TC-015900..TC-015902, TC-015940..TC-015942, TC-015964..TC-015966, TC-015986..TC-015988, TC-016006..TC-016008, TC-016025..TC-016027, TC-016044..TC-016046, TC-016063..TC-016065, TC-016072..TC-016073, TC-016080..TC-016081, TC-016088..TC-016089, TC-016095..TC-016096, TC-016102..TC-016103, TC-016109..TC-016110, TC-016115, TC-016121, TC-016127, TC-016132, TC-016137, TC-016142 ([BR sheet](<interlink_debit/Defect_Report.md>))<br>• `jeanie_direct_debit` - 27 TC / 27 TD: TC-026061..TC-026063, TC-026103..TC-026105, TC-026143..TC-026145, TC-026164..TC-026166, TC-026182..TC-026184, TC-026200..TC-026202, TC-026209..TC-026210, TC-026216..TC-026217, TC-026223..TC-026224, TC-026229, TC-026234, TC-026239 ([BR sheet](<jeanie_direct_debit/Defect_Report.md>))<br>• `kentucky_ebt` - 36 TC / 36 TD: TC-021876..TC-021878, TC-021909..TC-021911, TC-021940..TC-021942, TC-021970..TC-021972, TC-021987..TC-021989, TC-022001..TC-022003, TC-022015..TC-022017, TC-022029..TC-022031, TC-022036..TC-022037, TC-022041..TC-022042, TC-022046..TC-022047, TC-022051..TC-022052, TC-022055, TC-022058, TC-022061, TC-022064 ([BR sheet](<kentucky_ebt/Defect_Report.md>))<br>• `lml_check_service_check` - 12 TC / 12 TD: TC-024478, TC-024510, TC-024535, TC-024560, TC-024571..TC-024572, TC-024579..TC-024580, TC-024587..TC-024588, TC-024595..TC-024596 ([BR sheet](<lml_check_service_check/Defect_Report.md>))<br>• `lockheed_martin_ins_ebt` - 24 TC / 24 TD: TC-020363..TC-020365, TC-020401..TC-020403, TC-020435..TC-020437, TC-020469..TC-020471, TC-020480..TC-020481, TC-020486..TC-020487, TC-020492..TC-020493, TC-020498..TC-020499, TC-020503, TC-020507, TC-020511, TC-020515 ([BR sheet](<lockheed_martin_ins_ebt/Defect_Report.md>))<br>• `maestro_direct_debit` - 54 TC / 54 TD: TC-013223..TC-013225, TC-013267..TC-013269, TC-013307..TC-013309, TC-013347..TC-013349, TC-013387..TC-013389, TC-013428..TC-013430, TC-013451..TC-013453, TC-013472..TC-013474, TC-013491..TC-013493, TC-013509..TC-013511, TC-013527..TC-013529, TC-013545..TC-013547, TC-013554..TC-013555, TC-013562..TC-013563, TC-013570..TC-013571, TC-013577..TC-013578, TC-013584..TC-013585, TC-013591..TC-013592, TC-013597, TC-013603, TC-013609, TC-013614, TC-013619, TC-013624 ([BR sheet](<maestro_direct_debit/Defect_Report.md>))<br>• `mastercard_credit` - 84 TC / 84 TD: TC-001447..TC-001449, TC-001489..TC-001491, TC-001533..TC-001535, TC-001600..TC-001602, TC-001641..TC-001643, TC-001682..TC-001684, TC-001729..TC-001731, TC-001770..TC-001772, TC-001786..TC-001788, TC-001796..TC-001798, TC-001814..TC-001816, TC-001833..TC-001835, TC-001850..TC-001852, TC-001866..TC-001868, TC-001882..TC-001884, TC-001898..TC-001900, TC-001914..TC-001916, TC-001930..TC-001932, TC-001940..TC-001942, TC-001957..TC-001959, TC-001965..TC-001966, TC-001971..TC-001972, TC-001977..TC-001978, TC-001982..TC-001983, TC-001987..TC-001988, TC-001992..TC-001993, TC-001997..TC-001998, TC-002002..TC-002003, TC-002006, TC-002010, TC-002014, TC-002017, TC-002020, TC-002023, TC-002026, TC-002029 ([BR sheet](<mastercard_credit/Defect_Report.md>))<br>• `mastercard_fleet` - 42 TC / 42 TD: TC-002158..TC-002160, TC-002204..TC-002206, TC-002253..TC-002255, TC-002328..TC-002330, TC-002374..TC-002376, TC-002419..TC-002421, TC-002465..TC-002467, TC-002485..TC-002486, TC-002500..TC-002501, TC-002512..TC-002513, TC-002524..TC-002525, TC-002535..TC-002536, TC-002547..TC-002548, TC-002558..TC-002559, TC-002565, TC-002571, TC-002577, TC-002582, TC-002587, TC-002593, TC-002598 ([BR sheet](<mastercard_fleet/Defect_Report.md>))<br>• `moneris_canada_credit` - 69 TC / 69 TD: TC-005634..TC-005636, TC-005668..TC-005670, TC-005704..TC-005706, TC-005738..TC-005740, TC-005771..TC-005773, TC-005804..TC-005806, TC-005838..TC-005840, TC-005851..TC-005853, TC-005869..TC-005871, TC-005888..TC-005890, TC-005905..TC-005907, TC-005921..TC-005923, TC-005937..TC-005939, TC-005953..TC-005955, TC-005969..TC-005971, TC-005979..TC-005981, TC-005993..TC-005994, TC-005999..TC-006000, TC-006005..TC-006006, TC-006010..TC-006011, TC-006015..TC-006016, TC-006020..TC-006021, TC-006025..TC-006026, TC-006029, TC-006033, TC-006037, TC-006040, TC-006043, TC-006046, TC-006049 ([BR sheet](<moneris_canada_credit/Defect_Report.md>))<br>• `netspend_stored_value` - 52 TC / 52 TD: TC-008427..TC-008429, TC-008438..TC-008440, TC-008450..TC-008452, TC-008461..TC-008463, TC-008490..TC-008492, TC-008524..TC-008526, TC-008556..TC-008558, TC-008588..TC-008590, TC-008598, TC-008602, TC-008605, TC-008608, TC-008611, TC-008614, TC-008617, TC-008620, TC-008623, TC-008626, TC-008629, TC-008632, TC-008635, TC-008638, TC-008641, TC-008644, TC-008647, TC-008650, TC-008653, TC-008656, TC-008659, TC-008662, TC-008665, TC-008668, TC-008671, TC-008674, TC-008677, TC-008680 ([BR sheet](<netspend_stored_value/Defect_Report.md>))<br>• `nevada_ebt` - 36 TC / 36 TD: TC-021661..TC-021663, TC-021694..TC-021696, TC-021725..TC-021727, TC-021755..TC-021757, TC-021772..TC-021774, TC-021786..TC-021788, TC-021800..TC-021802, TC-021814..TC-021816, TC-021821..TC-021822, TC-021826..TC-021827, TC-021831..TC-021832, TC-021836..TC-021837, TC-021840, TC-021843, TC-021846, TC-021849 ([BR sheet](<nevada_ebt/Defect_Report.md>))<br>• `northeast_coalition_of_states_ebt` - 24 TC / 24 TD: TC-019808..TC-019810, TC-019846..TC-019848, TC-019880..TC-019882, TC-019914..TC-019916, TC-019925..TC-019926, TC-019931..TC-019932, TC-019937..TC-019938, TC-019943..TC-019944, TC-019948, TC-019952, TC-019956, TC-019960 ([BR sheet](<northeast_coalition_of_states_ebt/Defect_Report.md>))<br>• `nyce_debit` - 54 TC / 54 TD: TC-009254..TC-009256, TC-009308..TC-009310, TC-009348..TC-009350, TC-009388..TC-009390, TC-009428..TC-009430, TC-009469..TC-009471, TC-009493..TC-009495, TC-009514..TC-009516, TC-009533..TC-009535, TC-009551..TC-009553, TC-009569..TC-009571, TC-009587..TC-009589, TC-009596..TC-009597, TC-009604..TC-009605, TC-009612..TC-009613, TC-009619..TC-009620, TC-009626..TC-009627, TC-009633..TC-009634, TC-009639, TC-009645, TC-009651, TC-009656, TC-009661, TC-009666 ([BR sheet](<nyce_debit/Defect_Report.md>))<br>• `optis_omaha_cycle_debit` - 27 TC / 27 TD: TC-024197..TC-024199, TC-024239..TC-024241, TC-024279..TC-024281, TC-024300..TC-024302, TC-024318..TC-024320, TC-024336..TC-024338, TC-024345..TC-024346, TC-024352..TC-024353, TC-024359..TC-024360, TC-024365, TC-024370, TC-024375 ([BR sheet](<optis_omaha_cycle_debit/Defect_Report.md>))<br>• `optum_proprietary` - 59 TC / 59 TD: TC-026346..TC-026348, TC-026378..TC-026380, TC-026412..TC-026414, TC-026445..TC-026447, TC-026477..TC-026479, TC-026508..TC-026510, TC-026540..TC-026542, TC-026555..TC-026557, TC-026569..TC-026570, TC-026583..TC-026584, TC-026595..TC-026596, TC-026606..TC-026607, TC-026617..TC-026618, TC-026628..TC-026629, TC-026639..TC-026640, TC-026646..TC-026647, TC-026660..TC-026661, TC-026667..TC-026668, TC-026674..TC-026675, TC-026680..TC-026681, TC-026686..TC-026687, TC-026692..TC-026693, TC-026698..TC-026699, TC-026703, TC-026709, TC-026713, TC-026717, TC-026721 ([BR sheet](<optum_proprietary/Defect_Report.md>))<br>• `paypoint_check` - 12 TC / 12 TD: TC-015581, TC-015613, TC-015638, TC-015663, TC-015674..TC-015675, TC-015682..TC-015683, TC-015690..TC-015691, TC-015698..TC-015699 ([BR sheet](<paypoint_check/Defect_Report.md>))<br>• `paypoint_stored_value` - 52 TC / 52 TD: TC-015302..TC-015304, TC-015313..TC-015315, TC-015325..TC-015327, TC-015336..TC-015338, TC-015365..TC-015367, TC-015399..TC-015401, TC-015431..TC-015433, TC-015463..TC-015465, TC-015473, TC-015477, TC-015480, TC-015483, TC-015486, TC-015489, TC-015492, TC-015495, TC-015498, TC-015501, TC-015504, TC-015507, TC-015510, TC-015513, TC-015516, TC-015519, TC-015522, TC-015525, TC-015528, TC-015531, TC-015534, TC-015537, TC-015540, TC-015543, TC-015546, TC-015549, TC-015552, TC-015555 ([BR sheet](<paypoint_stored_value/Defect_Report.md>))<br>• `pulse_debit` - 54 TC / 54 TD: TC-004017..TC-004019, TC-004072..TC-004074, TC-004112..TC-004114, TC-004152..TC-004154, TC-004192..TC-004194, TC-004233..TC-004235, TC-004257..TC-004259, TC-004278..TC-004280, TC-004297..TC-004299, TC-004315..TC-004317, TC-004333..TC-004335, TC-004351..TC-004353, TC-004360..TC-004361, TC-004368..TC-004369, TC-004376..TC-004377, TC-004383..TC-004384, TC-004390..TC-004391, TC-004397..TC-004398, TC-004403, TC-004409, TC-004415, TC-004420, TC-004425, TC-004430 ([BR sheet](<pulse_debit/Defect_Report.md>))<br>• `safeway_stored_value` - 52 TC / 52 TD: TC-006836..TC-006838, TC-006847..TC-006849, TC-006859..TC-006861, TC-006870..TC-006872, TC-006899..TC-006901, TC-006933..TC-006935, TC-006965..TC-006967, TC-006997..TC-006999, TC-007007, TC-007011, TC-007014, TC-007017, TC-007020, TC-007023, TC-007026, TC-007029, TC-007032, TC-007035, TC-007038, TC-007041, TC-007044, TC-007047, TC-007050, TC-007053, TC-007056, TC-007059, TC-007062, TC-007065, TC-007068, TC-007071, TC-007074, TC-007077, TC-007080, TC-007083, TC-007086, TC-007089 ([BR sheet](<safeway_stored_value/Defect_Report.md>))<br>• `shazam_debit` - 54 TC / 54 TD: TC-018343..TC-018345, TC-018386..TC-018388, TC-018425..TC-018427, TC-018464..TC-018466, TC-018503..TC-018505, TC-018543..TC-018545, TC-018566..TC-018568, TC-018587..TC-018589, TC-018606..TC-018608, TC-018624..TC-018626, TC-018642..TC-018644, TC-018660..TC-018662, TC-018669..TC-018670, TC-018677..TC-018678, TC-018685..TC-018686, TC-018692..TC-018693, TC-018699..TC-018700, TC-018706..TC-018707, TC-018712, TC-018718, TC-018724, TC-018729, TC-018734, TC-018739 ([BR sheet](<shazam_debit/Defect_Report.md>))<br>• `sinclair_proprietary` - 59 TC / 59 TD: TC-022089..TC-022091, TC-022120..TC-022122, TC-022153..TC-022155, TC-022185..TC-022187, TC-022216..TC-022218, TC-022246..TC-022248, TC-022277..TC-022279, TC-022291..TC-022293, TC-022304..TC-022305, TC-022317..TC-022318, TC-022328..TC-022329, TC-022338..TC-022339, TC-022348..TC-022349, TC-022358..TC-022359, TC-022368..TC-022369, TC-022374..TC-022375, TC-022387..TC-022388, TC-022393..TC-022394, TC-022399..TC-022400, TC-022404..TC-022405, TC-022409..TC-022410, TC-022414..TC-022415, TC-022419..TC-022420, TC-022423, TC-022428, TC-022431, TC-022434, TC-022437 ([BR sheet](<sinclair_proprietary/Defect_Report.md>))<br>• `southern_alliance_of_states_ebt` - 24 TC / 24 TD: TC-020178..TC-020180, TC-020216..TC-020218, TC-020250..TC-020252, TC-020284..TC-020286, TC-020295..TC-020296, TC-020301..TC-020302, TC-020307..TC-020308, TC-020313..TC-020314, TC-020318, TC-020322, TC-020326, TC-020330 ([BR sheet](<southern_alliance_of_states_ebt/Defect_Report.md>))<br>• `star_debit` - 57 TC / 57 TD: TC-004673..TC-004675, TC-004717..TC-004719, TC-004757..TC-004759, TC-004797..TC-004799, TC-004837..TC-004839, TC-004877..TC-004879, TC-004918..TC-004920, TC-004942..TC-004944, TC-004964..TC-004966, TC-004983..TC-004985, TC-005001..TC-005003, TC-005019..TC-005021, TC-005037..TC-005039, TC-005046..TC-005047, TC-005055..TC-005056, TC-005063..TC-005064, TC-005070..TC-005071, TC-005077..TC-005078, TC-005084..TC-005085, TC-005090, TC-005097, TC-005103, TC-005108, TC-005113, TC-005118 ([BR sheet](<star_debit/Defect_Report.md>))<br>• `stored_value_systems_stored_value` - 52 TC / 52 TD: TC-020822..TC-020824, TC-020833..TC-020835, TC-020845..TC-020847, TC-020856..TC-020858, TC-020885..TC-020887, TC-020919..TC-020921, TC-020951..TC-020953, TC-020983..TC-020985, TC-020993, TC-020997, TC-021000, TC-021003, TC-021006, TC-021009, TC-021012, TC-021015, TC-021018, TC-021021, TC-021024, TC-021027, TC-021030, TC-021033, TC-021036, TC-021039, TC-021042, TC-021045, TC-021048, TC-021051, TC-021054, TC-021057, TC-021060, TC-021063, TC-021066, TC-021069, TC-021072, TC-021075 ([BR sheet](<stored_value_systems_stored_value/Defect_Report.md>))<br>• `sun_oil_proprietary` - 59 TC / 59 TD: TC-010978..TC-010980, TC-011010..TC-011012, TC-011044..TC-011046, TC-011077..TC-011079, TC-011109..TC-011111, TC-011140..TC-011142, TC-011172..TC-011174, TC-011187..TC-011189, TC-011201..TC-011202, TC-011215..TC-011216, TC-011227..TC-011228, TC-011238..TC-011239, TC-011249..TC-011250, TC-011260..TC-011261, TC-011271..TC-011272, TC-011278..TC-011279, TC-011292..TC-011293, TC-011299..TC-011300, TC-011306..TC-011307, TC-011312..TC-011313, TC-011318..TC-011319, TC-011324..TC-011325, TC-011330..TC-011331, TC-011335, TC-011341, TC-011345, TC-011349, TC-011353 ([BR sheet](<sun_oil_proprietary/Defect_Report.md>))<br>• `texaco_proprietary` - 59 TC / 59 TD: TC-007796..TC-007798, TC-007828..TC-007830, TC-007862..TC-007864, TC-007895..TC-007897, TC-007927..TC-007929, TC-007958..TC-007960, TC-007990..TC-007992, TC-008005..TC-008007, TC-008019..TC-008020, TC-008033..TC-008034, TC-008045..TC-008046, TC-008056..TC-008057, TC-008067..TC-008068, TC-008078..TC-008079, TC-008089..TC-008090, TC-008096..TC-008097, TC-008110..TC-008111, TC-008117..TC-008118, TC-008124..TC-008125, TC-008130..TC-008131, TC-008136..TC-008137, TC-008142..TC-008143, TC-008148..TC-008149, TC-008153, TC-008159, TC-008163, TC-008167, TC-008171 ([BR sheet](<texaco_proprietary/Defect_Report.md>))<br>• `the_home_depot_gift_card_stored_value` - 52 TC / 52 TD: TC-017161..TC-017163, TC-017172..TC-017174, TC-017184..TC-017186, TC-017195..TC-017197, TC-017224..TC-017226, TC-017258..TC-017260, TC-017290..TC-017292, TC-017322..TC-017324, TC-017332, TC-017336, TC-017339, TC-017342, TC-017345, TC-017348, TC-017351, TC-017354, TC-017357, TC-017360, TC-017363, TC-017366, TC-017369, TC-017372, TC-017375, TC-017378, TC-017381, TC-017384, TC-017387, TC-017390, TC-017393, TC-017396, TC-017399, TC-017402, TC-017405, TC-017408, TC-017411, TC-017414 ([BR sheet](<the_home_depot_gift_card_stored_value/Defect_Report.md>))<br>• `transactive_ebt_illinois_ebt` - 24 TC / 24 TD: TC-019143..TC-019145, TC-019181..TC-019183, TC-019215..TC-019217, TC-019249..TC-019251, TC-019260..TC-019261, TC-019266..TC-019267, TC-019272..TC-019273, TC-019278..TC-019279, TC-019283, TC-019287, TC-019291, TC-019295 ([BR sheet](<transactive_ebt_illinois_ebt/Defect_Report.md>))<br>• `transactive_ebt_texas_ebt` - 24 TC / 24 TD: TC-016997..TC-016999, TC-017035..TC-017037, TC-017069..TC-017071, TC-017103..TC-017105, TC-017114..TC-017115, TC-017120..TC-017121, TC-017126..TC-017127, TC-017132..TC-017133, TC-017137, TC-017141, TC-017145, TC-017149 ([BR sheet](<transactive_ebt_texas_ebt/Defect_Report.md>))<br>• `unocal_corporation_proprietary` - 59 TC / 59 TD: TC-025415..TC-025417, TC-025447..TC-025449, TC-025481..TC-025483, TC-025514..TC-025516, TC-025546..TC-025548, TC-025577..TC-025579, TC-025609..TC-025611, TC-025624..TC-025626, TC-025638..TC-025639, TC-025652..TC-025653, TC-025664..TC-025665, TC-025675..TC-025676, TC-025686..TC-025687, TC-025697..TC-025698, TC-025708..TC-025709, TC-025715..TC-025716, TC-025729..TC-025730, TC-025736..TC-025737, TC-025743..TC-025744, TC-025749..TC-025750, TC-025755..TC-025756, TC-025761..TC-025762, TC-025767..TC-025768, TC-025772, TC-025778, TC-025782, TC-025786, TC-025790 ([BR sheet](<unocal_corporation_proprietary/Defect_Report.md>))<br>• `valero_fleet` - 20 TC / 20 TD: TC-003398..TC-003399, TC-003434..TC-003435, TC-003466..TC-003467, TC-003497..TC-003498, TC-003511..TC-003512, TC-003522..TC-003523, TC-003532..TC-003533, TC-003543..TC-003544, TC-003550, TC-003556, TC-003561, TC-003566 ([BR sheet](<valero_fleet/Defect_Report.md>))<br>• `valero_proprietary` - 59 TC / 59 TD: TC-003597..TC-003599, TC-003629..TC-003631, TC-003663..TC-003665, TC-003696..TC-003698, TC-003728..TC-003730, TC-003759..TC-003761, TC-003791..TC-003793, TC-003806..TC-003808, TC-003820..TC-003821, TC-003834..TC-003835, TC-003846..TC-003847, TC-003857..TC-003858, TC-003868..TC-003869, TC-003879..TC-003880, TC-003890..TC-003891, TC-003897..TC-003898, TC-003911..TC-003912, TC-003918..TC-003919, TC-003925..TC-003926, TC-003931..TC-003932, TC-003937..TC-003938, TC-003943..TC-003944, TC-003949..TC-003950, TC-003954, TC-003960, TC-003964, TC-003968, TC-003972 ([BR sheet](<valero_proprietary/Defect_Report.md>))<br>• `visa_credit` - 84 TC / 84 TD: TC-000700..TC-000702, TC-000746..TC-000748, TC-000794..TC-000796, TC-000853..TC-000855, TC-000898..TC-000900, TC-000943..TC-000945, TC-000992..TC-000994, TC-001038..TC-001040, TC-001056..TC-001058, TC-001066..TC-001068, TC-001086..TC-001088, TC-001107..TC-001109, TC-001126..TC-001128, TC-001144..TC-001146, TC-001162..TC-001164, TC-001180..TC-001182, TC-001198..TC-001200, TC-001216..TC-001218, TC-001226..TC-001228, TC-001243..TC-001245, TC-001251..TC-001252, TC-001257..TC-001258, TC-001263..TC-001264, TC-001268..TC-001269, TC-001273..TC-001274, TC-001278..TC-001279, TC-001283..TC-001284, TC-001288..TC-001289, TC-001292, TC-001296, TC-001300, TC-001303, TC-001306, TC-001309, TC-001312, TC-001315 ([BR sheet](<visa_credit/Defect_Report.md>))<br>• `voyager_fleet` - 42 TC / 42 TD: TC-025017..TC-025019, TC-025030..TC-025032, TC-025044..TC-025046, TC-025055..TC-025057, TC-025068..TC-025070, TC-025079..TC-025081, TC-025090..TC-025092, TC-025126..TC-025127, TC-025167..TC-025168, TC-025200..TC-025201, TC-025233..TC-025234, TC-025267..TC-025268, TC-025300..TC-025301, TC-025334..TC-025335, TC-025345, TC-025352, TC-025358, TC-025363, TC-025368, TC-025373, TC-025378 ([BR sheet](<voyager_fleet/Defect_Report.md>))<br>• `walmart_mdex_ebt` - 24 TC / 24 TD: TC-016627..TC-016629, TC-016665..TC-016667, TC-016699..TC-016701, TC-016733..TC-016735, TC-016744..TC-016745, TC-016750..TC-016751, TC-016756..TC-016757, TC-016762..TC-016763, TC-016767, TC-016771, TC-016775, TC-016779 ([BR sheet](<walmart_mdex_ebt/Defect_Report.md>))<br>• `wells_fargo_direct_debit` - 27 TC / 27 TD: TC-015034..TC-015036, TC-015076..TC-015078, TC-015116..TC-015118, TC-015137..TC-015139, TC-015155..TC-015157, TC-015173..TC-015175, TC-015182..TC-015183, TC-015189..TC-015190, TC-015196..TC-015197, TC-015202, TC-015207, TC-015212 ([BR sheet](<wells_fargo_direct_debit/Defect_Report.md>))<br>• `wells_fargo_paypoint_debit` - 27 TC / 27 TD: TC-014149..TC-014151, TC-014191..TC-014193, TC-014231..TC-014233, TC-014252..TC-014254, TC-014270..TC-014272, TC-014288..TC-014290, TC-014297..TC-014298, TC-014304..TC-014305, TC-014311..TC-014312, TC-014317, TC-014322, TC-014327 ([BR sheet](<wells_fargo_paypoint_debit/Defect_Report.md>))<br>• `western_states_ebt_association_ebt` - 24 TC / 24 TD: TC-019993..TC-019995, TC-020031..TC-020033, TC-020065..TC-020067, TC-020099..TC-020101, TC-020110..TC-020111, TC-020116..TC-020117, TC-020122..TC-020123, TC-020128..TC-020129, TC-020133, TC-020137, TC-020141, TC-020145 ([BR sheet](<western_states_ebt_association_ebt/Defect_Report.md>))<br>• `wex_iso_fleet` - 20 TC / 20 TD: TC-018121..TC-018122, TC-018158..TC-018159, TC-018191..TC-018192, TC-018223..TC-018224, TC-018238..TC-018239, TC-018250..TC-018251, TC-018261..TC-018262, TC-018273..TC-018274, TC-018281, TC-018288, TC-018294, TC-018300 ([BR sheet](<wex_iso_fleet/Defect_Report.md>))<br>• `wex_otr_fleet_fleet` - 24 TC / 24 TD: TC-022806..TC-022808, TC-022848..TC-022850, TC-022887..TC-022889, TC-022925..TC-022927, TC-022942..TC-022943, TC-022955..TC-022956, TC-022967..TC-022968, TC-022980..TC-022981, TC-022988, TC-022995, TC-023001, TC-023007 ([BR sheet](<wex_otr_fleet_fleet/Defect_Report.md>))<br>• `wright_express_fleet` - 35 TC / 35 TD: TC-021109..TC-021110, TC-021146..TC-021147, TC-021177..TC-021178, TC-021207..TC-021208, TC-021239..TC-021240, TC-021269..TC-021270, TC-021300..TC-021301, TC-021316..TC-021317, TC-021330..TC-021331, TC-021341..TC-021342, TC-021352..TC-021353, TC-021362..TC-021363, TC-021373..TC-021374, TC-021383..TC-021384, TC-021390, TC-021397, TC-021403, TC-021408, TC-021413, TC-021418, TC-021423 ([BR sheet](<wright_express_fleet/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 105 Totals data)<br>`D-TOT-010` · High

</td>
<td align="left" valign="top">

**Every Totals Request carries the merchant's totals password: up to six digits, right-aligned with spaces when shorter.**<br><br>**Why this is a defect:** ATL105 2026-5 states that the password is required for a totals request and is matched against the password in the merchant profile at BUYPASS.<br><br>**Effect:** Without the password the host cannot match the merchant profile, so the approved totals the test expects cannot be returned.<br><br>**Fix:** Populate Password with the merchant profile password, right-aligned with spaces to six characters.<br><br>**Review:** ❌ confirmed - The Totals Request has no Password although Element 65 (p.396) requires it for a totals request.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.396 (13-56)**, 13.2 Element 65 Password: "Password required for totals request or electronic mail request. This is matched against the password defined in the merchant's profile at BUYPASS. If entry is less than six characters long, right-align the entry using spaces." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=396>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.77 (9-13)**, 9.3 Host Totals: "When requesting host totals, the device displays a prompt for entering a password and date. The password must match the data in the BUYPASS merchant profile that is obtained via a Table Load." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=77>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.235 (12-18)**, 12.6 Totals Data Segment: "7 65 Password 6 C Identifies the end-of-day function's password." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=235>)

</td>
<td align="left" valign="top">

**BR `american_express_credit`**<br>**Worked example - TC-000033** (BR1_TS1_TC34) · Positive · running_total<br>**Name:** *BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request; step 2 reversal (Transaction Type 8, entry mode 05) → Financial Transaction Request; step 3 totals (Transaction Type None, entry mode None) → Totals Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-000033.step1.purchase.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/american_express_credit/test_data/TD-TC-000033.step1.purchase.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "120",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "342742425512526",
      "CardDiscretionaryBlockData": "300420184319859",
      "EncryptedPINBlockData": "7AD71EBCF6ADDC08BFC5B7A9A3EB6D919B55",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "000331",
      "ApprovalNumber": "93PM8H",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "042",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0202",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "290",
      "EMVChipData": "01435F2A0208405F340101820258008406A00000002501950580000080009A032601289C01099F02060000000015039F03060000000000019F0606A000000025019F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26088A5DF5705ECC8ED69F2701809F3303E0F0C89F34035E03029F3501229F3602B3A09F37043B46BB209F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

<br>**Step 2 - reversal - Financial Transaction Request** ([TD-TC-000033.step2.reversal.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/american_express_credit/test_data/TD-TC-000033.step2.reversal.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "120",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "8",
        "CardType": "020"
      },
      "AccountNumber": "342742425512526",
      "CardDiscretionaryBlockData": "300420184319859",
      "EncryptedPINBlockData": "FBA8C089B855C115E25F0F7EFD649A5883F2",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "000331",
      "ApprovalNumber": "S97BNA",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

<br>**Step 3 - totals - Totals Request** ([TD-TC-000033.step3.totals.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/american_express_credit/test_data/TD-TC-000033.step3.totals.json>))

```jsonc
{
  "Totals Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "01",
    "Totals Data Segment": {
      "SegmentType": "105",
      "SegmentLength": "101",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": "990",
      "EmployeeNumber": "",
      "Password": "",  // ❌ ACTUAL "" → ✅ EXPECTED: merchant password: up to 6 digits, right-aligned with spaces to 6  [D-TOT-010]
      "TotalsDate": "111111",
      "HardwareVersion": "BY307DL6",
      "SoftwareVersion": "AZQ36IAR",
      "FirmwareVersion": "TUGUHX8B",
      "SequenceNumber": "000332",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "5164",
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

**What is wrong:** Step 3 **Totals Data Segment → Password**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = merchant password: up to 6 digits, right-aligned with spaces to 6 ✅<br>• **Note**: Password is required for a Totals Request<br><br>**Check by hand:** [TD-TC-000033.step3.totals.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/american_express_credit/test_data/TD-TC-000033.step3.totals.json>) → `/Totals Request/Totals Data Segment/Password` → [PDF p.396](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=396>)

</td>
</tr>
</tbody>
</table>

---

## Defect 2: Variable Information Length is not the 3-digit length of its Variable Information

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Test cases / test data included</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Description</th>
<th align="left" valign="top">Example test data</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**79 of 99 BRs; 459 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 459 · `needs_client_input` 459 · `requires_review` 459 · `blocked_verification` 82<br>• `a_toda_hora_banco_popular_debit` - 3 TC / 3 TD: TC-012367, TC-012409, TC-012449 ([BR sheet](<a_toda_hora_banco_popular_debit/Defect_Report.md>))<br>• `a_toda_hora_banco_popular_ebt` - 4 TC / 4 TD: TC-012656, TC-012694, TC-012728, TC-012762 ([BR sheet](<a_toda_hora_banco_popular_ebt/Defect_Report.md>))<br>• `a_toda_hora_global_debit` - 3 TC / 3 TD: TC-019341, TC-019383, TC-019423 ([BR sheet](<a_toda_hora_global_debit/Defect_Report.md>))<br>• `a_toda_hora_global_ebt` - 4 TC / 4 TD: TC-019630, TC-019668, TC-019702, TC-019736 ([BR sheet](<a_toda_hora_global_ebt/Defect_Report.md>))<br>• `accel_debit` - 7 TC / 7 TD: TC-007138, TC-007188, TC-007227, TC-007266, TC-007305, TC-007344, TC-007384 ([BR sheet](<accel_debit/Defect_Report.md>))<br>• `acormida_bp_paypoint_fleet` - 4 TC / 4 TD: TC-010119, TC-010156, TC-010189, TC-010221 ([BR sheet](<acormida_bp_paypoint_fleet/Defect_Report.md>))<br>• `acs_direct_ebt` - 4 TC / 4 TD: TC-022481, TC-022519, TC-022553, TC-022587 ([BR sheet](<acs_direct_ebt/Defect_Report.md>))<br>• `acs_wic_ebt` - 4 TC / 4 TD: TC-023232, TC-023265, TC-023296, TC-023326 ([BR sheet](<acs_wic_ebt/Defect_Report.md>))<br>• `alliance_data_systems_proprietary` - 7 TC / 7 TD: TC-024633, TC-024665, TC-024699, TC-024732, TC-024764, TC-024795, TC-024827 ([BR sheet](<alliance_data_systems_proprietary/Defect_Report.md>))<br>• `american_express_credit` - 20 TC / 20 TD: **TC-000019**..TC-000020, TC-000040..TC-000041, TC-000060..TC-000061, TC-000080..TC-000081, TC-000101..TC-000102, TC-000150..TC-000151, TC-000189..TC-000190, TC-000228..TC-000229, TC-000266..TC-000267, TC-000305..TC-000306 ([BR sheet](<american_express_credit/Defect_Report.md>))<br>• `bank_of_america_deluxe_ebt` - 4 TC / 4 TD: TC-016819, TC-016857, TC-016891, TC-016925 ([BR sheet](<bank_of_america_deluxe_ebt/Defect_Report.md>))<br>• `bank_of_america_direct_debit` - 3 TC / 3 TD: TC-014451, TC-014493, TC-014533 ([BR sheet](<bank_of_america_direct_debit/Defect_Report.md>))<br>• `bank_of_america_paypoint_debit` - 3 TC / 3 TD: TC-013861, TC-013903, TC-013943 ([BR sheet](<bank_of_america_paypoint_debit/Defect_Report.md>))<br>• `buycheck_check` - 4 TC / 4 TD: TC-022657, TC-022689, TC-022714, TC-022739 ([BR sheet](<buycheck_check/Defect_Report.md>))<br>• `buypass_fleet` - 4 TC / 4 TD: TC-006173, TC-006209, TC-006241, TC-006272 ([BR sheet](<buypass_fleet/Defect_Report.md>))<br>• `car_care_proprietary` - 7 TC / 7 TD: TC-012837, TC-012868, TC-012901, TC-012933, TC-012964, TC-012994, TC-013025 ([BR sheet](<car_care_proprietary/Defect_Report.md>))<br>• `cardlock_bp_paypoint_fleet` - 4 TC / 4 TD: TC-009906, TC-009943, TC-009976, TC-010008 ([BR sheet](<cardlock_bp_paypoint_fleet/Defect_Report.md>))<br>• `certegy_check` - 4 TC / 4 TD: TC-005338, TC-005370, TC-005395, TC-005420 ([BR sheet](<certegy_check/Defect_Report.md>))<br>• `citi_proprietary` - 7 TC / 7 TD: TC-010330, TC-010362, TC-010396, TC-010429, TC-010461, TC-010492, TC-010524 ([BR sheet](<citi_proprietary/Defect_Report.md>))<br>• `comdata_corporation_proprietary` - 7 TC / 7 TD: TC-023787, TC-023819, TC-023853, TC-023886, TC-023918, TC-023949, TC-023981 ([BR sheet](<comdata_corporation_proprietary/Defect_Report.md>))<br>• `connectpay_debit` - 3 TC / 3 TD: TC-014746, TC-014788, TC-014828 ([BR sheet](<connectpay_debit/Defect_Report.md>))<br>• `credit_union_24_fid_debit` - 3 TC / 3 TD: TC-020561, TC-020603, TC-020643 ([BR sheet](<credit_union_24_fid_debit/Defect_Report.md>))<br>• `deluxe_ebt` - 4 TC / 4 TD: TC-018965, TC-019003, TC-019037, TC-019071 ([BR sheet](<deluxe_ebt/Defect_Report.md>))<br>• `discover_network_credit` - 16 TC / 16 TD: TC-002713..TC-002714, TC-002755..TC-002756, TC-002797..TC-002798, TC-002850..TC-002851, TC-002890..TC-002891, TC-002930..TC-002931, TC-002969..TC-002970, TC-003010..TC-003011 ([BR sheet](<discover_network_credit/Defect_Report.md>))<br>• `eca_telecheck_debit_proprietary` - 7 TC / 7 TD: TC-011542, TC-011574, TC-011608, TC-011641, TC-011673, TC-011704, TC-011736 ([BR sheet](<eca_telecheck_debit_proprietary/Defect_Report.md>))<br>• `eca_telecheck_service_check` - 4 TC / 4 TD: TC-005483, TC-005517, TC-005544, TC-005570 ([BR sheet](<eca_telecheck_service_check/Defect_Report.md>))<br>• `eds_ebt` - 4 TC / 4 TD: TC-023050, TC-023088, TC-023122, TC-023156 ([BR sheet](<eds_ebt/Defect_Report.md>))<br>• `esi_loyalty_canada_stored_value` - 4 TC / 4 TD: TC-008764, TC-008798, TC-008830, TC-008862 ([BR sheet](<esi_loyalty_canada_stored_value/Defect_Report.md>))<br>• `everywhere_gift_card_stored_value` - 4 TC / 4 TD: TC-009030, TC-009064, TC-009096, TC-009128 ([BR sheet](<everywhere_gift_card_stored_value/Defect_Report.md>))<br>• `first_data_standard_gift_card_stored_value` - 4 TC / 4 TD: TC-017498, TC-017532, TC-017564, TC-017596 ([BR sheet](<first_data_standard_gift_card_stored_value/Defect_Report.md>))<br>• `fleet_one_fleet` - 4 TC / 4 TD: TC-025838, TC-025879, TC-025917, TC-025954 ([BR sheet](<fleet_one_fleet/Defect_Report.md>))<br>• `fleetcor2_fleet` - 4 TC / 4 TD: TC-006375, TC-006412, TC-006445, TC-006477 ([BR sheet](<fleetcor2_fleet/Defect_Report.md>))<br>• `fleetcor_fleet` - 4 TC / 4 TD: TC-008220, TC-008262, TC-008301, TC-008339 ([BR sheet](<fleetcor_fleet/Defect_Report.md>))<br>• `gascard_fleet` - 4 TC / 4 TD: TC-021468, TC-021504, TC-021536, TC-021567 ([BR sheet](<gascard_fleet/Defect_Report.md>))<br>• `hrs_stored_value` - 4 TC / 4 TD: TC-016411, TC-016445, TC-016477, TC-016509 ([BR sheet](<hrs_stored_value/Defect_Report.md>))<br>• `hsbc_direct_proprietary` - 7 TC / 7 TD: TC-011950, TC-011982, TC-012016, TC-012049, TC-012081, TC-012112, TC-012144 ([BR sheet](<hsbc_direct_proprietary/Defect_Report.md>))<br>• `hsbc_paypoint_proprietary` - 7 TC / 7 TD: TC-017718, TC-017750, TC-017784, TC-017817, TC-017849, TC-017880, TC-017912 ([BR sheet](<hsbc_paypoint_proprietary/Defect_Report.md>))<br>• `incomm_stored_value` - 4 TC / 4 TD: TC-006632, TC-006665, TC-006697, TC-006729 ([BR sheet](<incomm_stored_value/Defect_Report.md>))<br>• `interlink_debit` - 6 TC / 6 TD: TC-015747, TC-015790, TC-015829, TC-015868, TC-015907, TC-015947 ([BR sheet](<interlink_debit/Defect_Report.md>))<br>• `jeanie_direct_debit` - 3 TC / 3 TD: TC-026068, TC-026110, TC-026150 ([BR sheet](<jeanie_direct_debit/Defect_Report.md>))<br>• `kentucky_ebt` - 4 TC / 4 TD: TC-021883, TC-021916, TC-021947, TC-021977 ([BR sheet](<kentucky_ebt/Defect_Report.md>))<br>• `lml_check_service_check` - 4 TC / 4 TD: TC-024484, TC-024516, TC-024541, TC-024566 ([BR sheet](<lml_check_service_check/Defect_Report.md>))<br>• `lockheed_martin_ins_ebt` - 4 TC / 4 TD: TC-020370, TC-020408, TC-020442, TC-020476 ([BR sheet](<lockheed_martin_ins_ebt/Defect_Report.md>))<br>• `maestro_direct_debit` - 6 TC / 6 TD: TC-013230, TC-013274, TC-013314, TC-013354, TC-013394, TC-013435 ([BR sheet](<maestro_direct_debit/Defect_Report.md>))<br>• `mastercard_credit` - 20 TC / 20 TD: TC-001435..TC-001436, TC-001456..TC-001457, TC-001478..TC-001479, TC-001498..TC-001499, TC-001521..TC-001522, TC-001590..TC-001591, TC-001631..TC-001632, TC-001672..TC-001673, TC-001717..TC-001718, TC-001759..TC-001760 ([BR sheet](<mastercard_credit/Defect_Report.md>))<br>• `mastercard_fleet` - 14 TC / 14 TD: TC-002142..TC-002143, TC-002189..TC-002190, TC-002237..TC-002238, TC-002314..TC-002315, TC-002360..TC-002361, TC-002405..TC-002406, TC-002450..TC-002451 ([BR sheet](<mastercard_fleet/Defect_Report.md>))<br>• `moneris_canada_credit` - 7 TC / 7 TD: TC-005641, TC-005675, TC-005711, TC-005745, TC-005778, TC-005811, TC-005845 ([BR sheet](<moneris_canada_credit/Defect_Report.md>))<br>• `netspend_stored_value` - 4 TC / 4 TD: TC-008498, TC-008532, TC-008564, TC-008596 ([BR sheet](<netspend_stored_value/Defect_Report.md>))<br>• `nevada_ebt` - 4 TC / 4 TD: TC-021668, TC-021701, TC-021732, TC-021762 ([BR sheet](<nevada_ebt/Defect_Report.md>))<br>• `northeast_coalition_of_states_ebt` - 4 TC / 4 TD: TC-019815, TC-019853, TC-019887, TC-019921 ([BR sheet](<northeast_coalition_of_states_ebt/Defect_Report.md>))<br>• `nyce_debit` - 12 TC / 12 TD: TC-009261..TC-009262, TC-009315..TC-009316, TC-009355..TC-009356, TC-009395..TC-009396, TC-009435..TC-009436, TC-009476..TC-009477 ([BR sheet](<nyce_debit/Defect_Report.md>))<br>• `optis_omaha_cycle_debit` - 3 TC / 3 TD: TC-024204, TC-024246, TC-024286 ([BR sheet](<optis_omaha_cycle_debit/Defect_Report.md>))<br>• `optum_proprietary` - 7 TC / 7 TD: TC-026354, TC-026386, TC-026420, TC-026453, TC-026485, TC-026516, TC-026548 ([BR sheet](<optum_proprietary/Defect_Report.md>))<br>• `paypoint_check` - 4 TC / 4 TD: TC-015587, TC-015619, TC-015644, TC-015669 ([BR sheet](<paypoint_check/Defect_Report.md>))<br>• `paypoint_stored_value` - 4 TC / 4 TD: TC-015373, TC-015407, TC-015439, TC-015471 ([BR sheet](<paypoint_stored_value/Defect_Report.md>))<br>• `pulse_debit` - 12 TC / 12 TD: TC-004024..TC-004025, TC-004079..TC-004080, TC-004119..TC-004120, TC-004159..TC-004160, TC-004199..TC-004200, TC-004240..TC-004241 ([BR sheet](<pulse_debit/Defect_Report.md>))<br>• `safeway_stored_value` - 4 TC / 4 TD: TC-006907, TC-006941, TC-006973, TC-007005 ([BR sheet](<safeway_stored_value/Defect_Report.md>))<br>• `shazam_debit` - 6 TC / 6 TD: TC-018350, TC-018393, TC-018432, TC-018471, TC-018510, TC-018550 ([BR sheet](<shazam_debit/Defect_Report.md>))<br>• `sinclair_proprietary` - 7 TC / 7 TD: TC-022097, TC-022128, TC-022161, TC-022193, TC-022224, TC-022254, TC-022285 ([BR sheet](<sinclair_proprietary/Defect_Report.md>))<br>• `southern_alliance_of_states_ebt` - 4 TC / 4 TD: TC-020185, TC-020223, TC-020257, TC-020291 ([BR sheet](<southern_alliance_of_states_ebt/Defect_Report.md>))<br>• `star_debit` - 14 TC / 14 TD: TC-004680..TC-004681, TC-004724..TC-004725, TC-004764..TC-004765, TC-004804..TC-004805, TC-004844..TC-004845, TC-004884..TC-004885, TC-004925..TC-004926 ([BR sheet](<star_debit/Defect_Report.md>))<br>• `stored_value_systems_stored_value` - 4 TC / 4 TD: TC-020893, TC-020927, TC-020959, TC-020991 ([BR sheet](<stored_value_systems_stored_value/Defect_Report.md>))<br>• `sun_oil_proprietary` - 7 TC / 7 TD: TC-010986, TC-011018, TC-011052, TC-011085, TC-011117, TC-011148, TC-011180 ([BR sheet](<sun_oil_proprietary/Defect_Report.md>))<br>• `texaco_proprietary` - 7 TC / 7 TD: TC-007804, TC-007836, TC-007870, TC-007903, TC-007935, TC-007966, TC-007998 ([BR sheet](<texaco_proprietary/Defect_Report.md>))<br>• `the_home_depot_gift_card_stored_value` - 4 TC / 4 TD: TC-017232, TC-017266, TC-017298, TC-017330 ([BR sheet](<the_home_depot_gift_card_stored_value/Defect_Report.md>))<br>• `transactive_ebt_illinois_ebt` - 4 TC / 4 TD: TC-019150, TC-019188, TC-019222, TC-019256 ([BR sheet](<transactive_ebt_illinois_ebt/Defect_Report.md>))<br>• `transactive_ebt_texas_ebt` - 4 TC / 4 TD: TC-017004, TC-017042, TC-017076, TC-017110 ([BR sheet](<transactive_ebt_texas_ebt/Defect_Report.md>))<br>• `unocal_corporation_proprietary` - 7 TC / 7 TD: TC-025423, TC-025455, TC-025489, TC-025522, TC-025554, TC-025585, TC-025617 ([BR sheet](<unocal_corporation_proprietary/Defect_Report.md>))<br>• `valero_fleet` - 4 TC / 4 TD: TC-003405, TC-003441, TC-003473, TC-003504 ([BR sheet](<valero_fleet/Defect_Report.md>))<br>• `valero_proprietary` - 7 TC / 7 TD: TC-003605, TC-003637, TC-003671, TC-003704, TC-003736, TC-003767, TC-003799 ([BR sheet](<valero_proprietary/Defect_Report.md>))<br>• `visa_credit` - 20 TC / 20 TD: TC-000686..TC-000687, TC-000711..TC-000712, TC-000733..TC-000734, TC-000757..TC-000758, TC-000780..TC-000781, TC-000841..TC-000842, TC-000886..TC-000887, TC-000931..TC-000932, TC-000980..TC-000981, TC-001025..TC-001026 ([BR sheet](<visa_credit/Defect_Report.md>))<br>• `voyager_fleet` - 7 TC / 7 TD: TC-025133, TC-025174, TC-025207, TC-025240, TC-025274, TC-025307, TC-025341 ([BR sheet](<voyager_fleet/Defect_Report.md>))<br>• `walmart_mdex_ebt` - 4 TC / 4 TD: TC-016634, TC-016672, TC-016706, TC-016740 ([BR sheet](<walmart_mdex_ebt/Defect_Report.md>))<br>• `wells_fargo_direct_debit` - 3 TC / 3 TD: TC-015041, TC-015083, TC-015123 ([BR sheet](<wells_fargo_direct_debit/Defect_Report.md>))<br>• `wells_fargo_paypoint_debit` - 3 TC / 3 TD: TC-014156, TC-014198, TC-014238 ([BR sheet](<wells_fargo_paypoint_debit/Defect_Report.md>))<br>• `western_states_ebt_association_ebt` - 4 TC / 4 TD: TC-020000, TC-020038, TC-020072, TC-020106 ([BR sheet](<western_states_ebt_association_ebt/Defect_Report.md>))<br>• `wex_iso_fleet` - 4 TC / 4 TD: TC-018128, TC-018165, TC-018198, TC-018230 ([BR sheet](<wex_iso_fleet/Defect_Report.md>))<br>• `wex_otr_fleet_fleet` - 4 TC / 4 TD: TC-022814, TC-022856, TC-022895, TC-022933 ([BR sheet](<wex_otr_fleet_fleet/Defect_Report.md>))<br>• `wright_express_fleet` - 7 TC / 7 TD: TC-021116, TC-021153, TC-021184, TC-021214, TC-021246, TC-021276, TC-021307 ([BR sheet](<wright_express_fleet/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-002` · High

</td>
<td align="left" valign="top">

**Each repetition's Variable Information Length must be exactly three digits equal to the number of characters of the Variable Information that follows it (for example 003 for a 3-character value).**<br><br>**Why this is a defect:** 2026-5 defines Element 112 as a fixed 3-byte field identifying the length of Variable Information (Element 113), and Segment 111 has no Field Separators between elements or repetitions, so the host finds each table's end only through this length.<br><br>**Effect:** A wrong or non-numeric length makes the host read too many or too few characters, so this table and every following table are misparsed and the request is rejected or processed with corrupted data.<br><br>**Fix:** Set Variable Information Length to the zero-padded character count of the Variable Information in the same repetition; never leave a placeholder there, because the length follows from the data. Then recompute the Segment Length.<br><br>**Review:** ❌ confirmed - Variable Information Length differs from the length of its own Variable Information (e.g. 002 for 4 characters).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Identifies the length of Variable Information (Element No. 113) in the Variable Information Data Segment." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.425 (13-85)**, 13.2 Element 112 Variable Information Length: "Fixed length of 3 bytes" ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=425>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.246 (12-29)**, 12.10 Variable Information Data Segment: "There is a Field Separator between Field Nos. 1 and 2 and between Field No. 2 and Variable Information Section.  Field Separators are not between the elements in Variable Information Section.  Field Separators are not between repetitions of Variable Information Section.  A Field Separator follows the final Variable Information Section." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=246>)

</td>
<td align="left" valign="top">

**BR `american_express_credit`**<br>**Worked example - TC-000019** (BR1_TS1_TC20) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvv2 = mismatch → approved (to confirm)*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-000019.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/american_express_credit/test_data/TD-TC-000019.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "120",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "341105186423989",
      "CardDiscretionaryBlockData": "300120135736707",
      "EncryptedPINBlockData": "3AC6B2FFE88991733F15F4DBBA515C0B2FFE",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "000191",
      "ApprovalNumber": "YAJCV7",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "052",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        },
        {
          "VariableInformationIndicator": "004",
          "VariableInformationLength": "002",  // ❌ ACTUAL "002" → ✅ EXPECTED: 004  [D-VI-002]
          "VariableInformation": "3460"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0202",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "290",
      "EMVChipData": "01435F2A0208405F340101820258008406A00000002501950580000080009A032601279C01099F02060000000015039F03060000000000019F0606A000000025019F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608D5C81583C434F2669F2701809F3303E0F0C89F34035E03029F3501229F36026C9D9F37044D43FEF89F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformationLength**<br>• **Actual** = `002` ❌<br>• **Expected** = 004 ✅<br>• **Corrected value** = `004`<br>• **Note**: Table 004: Variable Information has 4 character(s)<br><br>**Check by hand:** [TD-TC-000019.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/american_express_credit/test_data/TD-TC-000019.json>) → `/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformationLength` → [PDF p.425](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=425>)

</td>
</tr>
</tbody>
</table>

---

## Defect 3: Standard Message Data Segment length does not match its fields and separators

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Test cases / test data included</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Description</th>
<th align="left" valign="top">Example test data</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**78 of 99 BRs; 19,302 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 19,302 · `needs_client_input` 14,184 · `requires_review` 19,211 · `blocked_verification` 619<br>• `a_toda_hora_banco_popular_debit` - 183 TC / 279 TD: TC-012326..TC-012328, TC-012330..TC-012334, TC-012336..TC-012337, TC-012344..TC-012362, TC-012365, TC-012367..TC-012373, TC-012375..TC-012379, TC-012381..TC-012382, TC-012389..TC-012404, TC-012406..TC-012407, TC-012409..TC-012412, TC-012414..TC-012418, TC-012420..TC-012421, TC-012428..TC-012444, TC-012446..TC-012447, TC-012449..TC-012466, TC-012468..TC-012509, TC-012511..TC-012528, TC-012530..TC-012540, TC-012542..TC-012543 ([BR sheet](<a_toda_hora_banco_popular_debit/Defect_Report.md>))<br>• `a_toda_hora_banco_popular_ebt` - 147 TC / 207 TD: TC-012621..TC-012622, TC-012624..TC-012626, TC-012628..TC-012629, TC-012633..TC-012637, TC-012639..TC-012651, TC-012654, TC-012656..TC-012663, TC-012665..TC-012667, TC-012669..TC-012670, TC-012674..TC-012677, TC-012679..TC-012689, TC-012691..TC-012692, TC-012694..TC-012696, TC-012698..TC-012700, TC-012702..TC-012703, TC-012707..TC-012710, TC-012712..TC-012723, TC-012725..TC-012726, TC-012728..TC-012730, TC-012732..TC-012734, TC-012736..TC-012737, TC-012741..TC-012744, TC-012746..TC-012757, TC-012759..TC-012760, TC-012762..TC-012767, TC-012769..TC-012789, TC-012791..TC-012802 ([BR sheet](<a_toda_hora_banco_popular_ebt/Defect_Report.md>))<br>• `a_toda_hora_global_debit` - 183 TC / 279 TD: TC-019300..TC-019302, TC-019304..TC-019308, TC-019310..TC-019311, TC-019318..TC-019336, TC-019339, TC-019341..TC-019347, TC-019349..TC-019353, TC-019355..TC-019356, TC-019363..TC-019378, TC-019380..TC-019381, TC-019383..TC-019386, TC-019388..TC-019392, TC-019394..TC-019395, TC-019402..TC-019418, TC-019420..TC-019421, TC-019423..TC-019440, TC-019442..TC-019483, TC-019485..TC-019502, TC-019504..TC-019514, TC-019516..TC-019517 ([BR sheet](<a_toda_hora_global_debit/Defect_Report.md>))<br>• `a_toda_hora_global_ebt` - 147 TC / 207 TD: TC-019595..TC-019596, TC-019598..TC-019600, TC-019602..TC-019603, TC-019607..TC-019611, TC-019613..TC-019625, TC-019628, TC-019630..TC-019637, TC-019639..TC-019641, TC-019643..TC-019644, TC-019648..TC-019651, TC-019653..TC-019663, TC-019665..TC-019666, TC-019668..TC-019670, TC-019672..TC-019674, TC-019676..TC-019677, TC-019681..TC-019684, TC-019686..TC-019697, TC-019699..TC-019700, TC-019702..TC-019704, TC-019706..TC-019708, TC-019710..TC-019711, TC-019715..TC-019718, TC-019720..TC-019731, TC-019733..TC-019734, TC-019736..TC-019741, TC-019743..TC-019763, TC-019765..TC-019776 ([BR sheet](<a_toda_hora_global_ebt/Defect_Report.md>))<br>• `accel_debit` - 401 TC / 612 TD: TC-007095..TC-007097, TC-007099..TC-007103, TC-007105..TC-007106, TC-007113..TC-007117, TC-007119..TC-007133, TC-007136, TC-007138..TC-007139, TC-007146..TC-007151, TC-007153..TC-007157, TC-007159..TC-007160, TC-007167..TC-007169, TC-007171..TC-007183, TC-007186, TC-007188..TC-007191, TC-007193..TC-007197, TC-007199..TC-007200, TC-007207..TC-007222, TC-007225, TC-007227..TC-007230, TC-007232..TC-007236, TC-007238..TC-007239, TC-007246..TC-007261, TC-007263..TC-007264, TC-007266..TC-007269, TC-007271..TC-007275, TC-007277..TC-007278, TC-007285..TC-007300, TC-007302..TC-007303, TC-007305..TC-007308, TC-007310..TC-007314, TC-007316..TC-007317, TC-007324..TC-007339, TC-007342, TC-007344..TC-007347, TC-007349..TC-007353, TC-007355..TC-007356, TC-007363..TC-007379, TC-007381..TC-007382, TC-007384..TC-007404, TC-007406..TC-007426, TC-007428..TC-007444, TC-007446..TC-007506, TC-007508..TC-007515, TC-007517..TC-007522, TC-007524..TC-007549, TC-007551..TC-007556, TC-007558..TC-007561, TC-007563..TC-007586 ([BR sheet](<accel_debit/Defect_Report.md>))<br>• `acormida_bp_paypoint_fleet` - 157 TC / 210 TD: TC-010085..TC-010086, TC-010088..TC-010091, TC-010093..TC-010094, TC-010100..TC-010104, TC-010107..TC-010113, TC-010117, TC-010119..TC-010127, TC-010129..TC-010132, TC-010134..TC-010135, TC-010140..TC-010143, TC-010146..TC-010150, TC-010153..TC-010154, TC-010156..TC-010158, TC-010160..TC-010163, TC-010165..TC-010166, TC-010172..TC-010175, TC-010178..TC-010183, TC-010186..TC-010187, TC-010189..TC-010191, TC-010193..TC-010196, TC-010198..TC-010199, TC-010204..TC-010207, TC-010210..TC-010215, TC-010218..TC-010219, TC-010221..TC-010230, TC-010232, TC-010234..TC-010253, TC-010255..TC-010272, TC-010274..TC-010292 ([BR sheet](<acormida_bp_paypoint_fleet/Defect_Report.md>))<br>• `acs_direct_ebt` - 147 TC / 207 TD: TC-022446..TC-022447, TC-022449..TC-022451, TC-022453..TC-022454, TC-022458..TC-022462, TC-022464..TC-022476, TC-022479, TC-022481..TC-022488, TC-022490..TC-022492, TC-022494..TC-022495, TC-022499..TC-022502, TC-022504..TC-022514, TC-022516..TC-022517, TC-022519..TC-022521, TC-022523..TC-022525, TC-022527..TC-022528, TC-022532..TC-022535, TC-022537..TC-022548, TC-022550..TC-022551, TC-022553..TC-022555, TC-022557..TC-022559, TC-022561..TC-022562, TC-022566..TC-022569, TC-022571..TC-022582, TC-022584..TC-022585, TC-022587..TC-022592, TC-022594..TC-022614, TC-022616..TC-022627 ([BR sheet](<acs_direct_ebt/Defect_Report.md>))<br>• `acs_wic_ebt` - 183 TC / 295 TD: TC-023200, TC-023202..TC-023204, TC-023206..TC-023207, TC-023211..TC-023227, TC-023230, TC-023232..TC-023236, TC-023238..TC-023240, TC-023242..TC-023243, TC-023247..TC-023260, TC-023262..TC-023263, TC-023265..TC-023266, TC-023268..TC-023270, TC-023272..TC-023273, TC-023277..TC-023291, TC-023293..TC-023294, TC-023296..TC-023297, TC-023299..TC-023301, TC-023303..TC-023304, TC-023308..TC-023321, TC-023323..TC-023324, TC-023326..TC-023339, TC-023341..TC-023386, TC-023388..TC-023404, TC-023406..TC-023414 ([BR sheet](<acs_wic_ebt/Defect_Report.md>))<br>• `alliance_data_systems_proprietary` - 335 TC / 503 TD: TC-024601..TC-024602, TC-024604..TC-024606, TC-024608..TC-024609, TC-024613..TC-024616, TC-024618..TC-024627, TC-024631, TC-024633..TC-024635, TC-024637..TC-024639, TC-024641..TC-024642, TC-024646..TC-024648, TC-024650..TC-024659, TC-024663, TC-024665..TC-024667, TC-024669..TC-024671, TC-024673..TC-024674, TC-024678..TC-024693, TC-024697, TC-024699..TC-024703, TC-024705..TC-024707, TC-024709..TC-024710, TC-024714..TC-024726, TC-024729..TC-024730, TC-024732..TC-024734, TC-024736..TC-024738, TC-024740..TC-024741, TC-024745..TC-024758, TC-024761..TC-024762, TC-024764..TC-024766, TC-024768..TC-024770, TC-024772..TC-024773, TC-024777..TC-024789, TC-024792..TC-024793, TC-024795..TC-024797, TC-024799..TC-024801, TC-024803..TC-024804, TC-024808..TC-024821, TC-024824..TC-024825, TC-024827..TC-024851, TC-024853..TC-024865, TC-024867..TC-024876, TC-024878..TC-024941, TC-024943..TC-024948, TC-024950..TC-024954, TC-024956..TC-025001, TC-025006 ([BR sheet](<alliance_data_systems_proprietary/Defect_Report.md>))<br>• `american_express_credit` - 574 TC / 889 TD: TC-000001..TC-000082, TC-000084..TC-000087, TC-000089..TC-000090, TC-000096..TC-000117, TC-000119..TC-000120, TC-000124, TC-000131..TC-000132, TC-000134..TC-000137, TC-000139..TC-000140, TC-000146..TC-000164, TC-000166..TC-000167, TC-000171, TC-000173..TC-000176, TC-000178..TC-000179, TC-000185..TC-000203, TC-000205..TC-000206, TC-000210, TC-000212..TC-000215, TC-000217..TC-000218, TC-000224..TC-000242, TC-000244..TC-000245, TC-000249, TC-000251..TC-000254, TC-000256..TC-000257, TC-000263..TC-000280, TC-000282..TC-000283, TC-000287, TC-000289..TC-000292, TC-000294..TC-000295, TC-000301..TC-000306, TC-000308..TC-000320, TC-000322..TC-000323, TC-000327..TC-000578, TC-000580..TC-000584, TC-000586..TC-000589, TC-000592, TC-000594..TC-000595, TC-000598, TC-000600..TC-000601, TC-000604, TC-000606..TC-000657, TC-000663 ([BR sheet](<american_express_credit/Defect_Report.md>))<br>• `bank_of_america_deluxe_ebt` - 147 TC / 207 TD: TC-016784..TC-016785, TC-016787..TC-016789, TC-016791..TC-016792, TC-016796..TC-016800, TC-016802..TC-016814, TC-016817, TC-016819..TC-016826, TC-016828..TC-016830, TC-016832..TC-016833, TC-016837..TC-016840, TC-016842..TC-016852, TC-016854..TC-016855, TC-016857..TC-016859, TC-016861..TC-016863, TC-016865..TC-016866, TC-016870..TC-016873, TC-016875..TC-016886, TC-016888..TC-016889, TC-016891..TC-016893, TC-016895..TC-016897, TC-016899..TC-016900, TC-016904..TC-016907, TC-016909..TC-016920, TC-016922..TC-016923, TC-016925..TC-016930, TC-016932..TC-016952, TC-016954..TC-016965 ([BR sheet](<bank_of_america_deluxe_ebt/Defect_Report.md>))<br>• `bank_of_america_direct_debit` - 183 TC / 279 TD: TC-014410..TC-014412, TC-014414..TC-014418, TC-014420..TC-014421, TC-014428..TC-014446, TC-014449, TC-014451..TC-014457, TC-014459..TC-014463, TC-014465..TC-014466, TC-014473..TC-014488, TC-014490..TC-014491, TC-014493..TC-014496, TC-014498..TC-014502, TC-014504..TC-014505, TC-014512..TC-014528, TC-014530..TC-014531, TC-014533..TC-014550, TC-014552..TC-014593, TC-014595..TC-014612, TC-014614..TC-014624, TC-014626..TC-014627 ([BR sheet](<bank_of_america_direct_debit/Defect_Report.md>))<br>• `bank_of_america_paypoint_debit` - 183 TC / 279 TD: TC-013820..TC-013822, TC-013824..TC-013828, TC-013830..TC-013831, TC-013838..TC-013856, TC-013859, TC-013861..TC-013867, TC-013869..TC-013873, TC-013875..TC-013876, TC-013883..TC-013898, TC-013900..TC-013901, TC-013903..TC-013906, TC-013908..TC-013912, TC-013914..TC-013915, TC-013922..TC-013938, TC-013940..TC-013941, TC-013943..TC-013960, TC-013962..TC-014003, TC-014005..TC-014022, TC-014024..TC-014034, TC-014036..TC-014037 ([BR sheet](<bank_of_america_paypoint_debit/Defect_Report.md>))<br>• `buycheck_check` - 103 TC / 127 TD: TC-022631, TC-022633..TC-022635, TC-022637..TC-022638, TC-022643..TC-022651, TC-022655, TC-022657..TC-022666, TC-022668..TC-022670, TC-022672..TC-022673, TC-022678..TC-022683, TC-022686..TC-022687, TC-022689..TC-022690, TC-022692..TC-022694, TC-022696..TC-022697, TC-022702..TC-022708, TC-022711..TC-022712, TC-022714..TC-022715, TC-022717..TC-022719, TC-022721..TC-022722, TC-022727..TC-022733, TC-022736..TC-022737, TC-022739..TC-022746, TC-022748..TC-022771 ([BR sheet](<buycheck_check/Defect_Report.md>))<br>• `buypass_fleet` - 145 TC / 198 TD: TC-006140, TC-006142..TC-006145, TC-006147..TC-006148, TC-006154..TC-006158, TC-006161..TC-006167, TC-006171, TC-006173..TC-006180, TC-006182..TC-006185, TC-006187..TC-006188, TC-006193..TC-006196, TC-006199..TC-006203, TC-006206..TC-006207, TC-006209..TC-006210, TC-006212..TC-006215, TC-006217..TC-006218, TC-006224..TC-006227, TC-006230..TC-006235, TC-006238..TC-006239, TC-006241..TC-006242, TC-006244..TC-006247, TC-006249..TC-006250, TC-006255..TC-006258, TC-006261..TC-006266, TC-006269..TC-006270, TC-006272..TC-006280, TC-006282, TC-006284..TC-006301, TC-006303..TC-006318, TC-006320..TC-006335 ([BR sheet](<buypass_fleet/Defect_Report.md>))<br>• `car_care_proprietary` - 307 TC / 475 TD: TC-012806, TC-012808..TC-012810, TC-012812..TC-012813, TC-012817..TC-012820, TC-012822..TC-012831, TC-012835, TC-012837..TC-012838, TC-012840..TC-012842, TC-012844..TC-012845, TC-012849..TC-012851, TC-012853..TC-012862, TC-012866, TC-012868..TC-012869, TC-012871..TC-012873, TC-012875..TC-012876, TC-012880..TC-012895, TC-012899, TC-012901..TC-012904, TC-012906..TC-012908, TC-012910..TC-012911, TC-012915..TC-012927, TC-012930..TC-012931, TC-012933..TC-012934, TC-012936..TC-012938, TC-012940..TC-012941, TC-012945..TC-012958, TC-012961..TC-012962, TC-012964..TC-012965, TC-012967..TC-012969, TC-012971..TC-012972, TC-012976..TC-012988, TC-012991..TC-012992, TC-012994..TC-012995, TC-012997..TC-012999, TC-013001..TC-013002, TC-013006..TC-013019, TC-013022..TC-013023, TC-013025..TC-013047, TC-013049..TC-013060, TC-013062..TC-013070, TC-013072..TC-013129, TC-013131..TC-013135, TC-013137..TC-013140, TC-013142..TC-013178, TC-013183 ([BR sheet](<car_care_proprietary/Defect_Report.md>))<br>• `cardlock_bp_paypoint_fleet` - 157 TC / 210 TD: TC-009872..TC-009873, TC-009875..TC-009878, TC-009880..TC-009881, TC-009887..TC-009891, TC-009894..TC-009900, TC-009904, TC-009906..TC-009914, TC-009916..TC-009919, TC-009921..TC-009922, TC-009927..TC-009930, TC-009933..TC-009937, TC-009940..TC-009941, TC-009943..TC-009945, TC-009947..TC-009950, TC-009952..TC-009953, TC-009959..TC-009962, TC-009965..TC-009970, TC-009973..TC-009974, TC-009976..TC-009978, TC-009980..TC-009983, TC-009985..TC-009986, TC-009991..TC-009994, TC-009997..TC-010002, TC-010005..TC-010006, TC-010008..TC-010017, TC-010019, TC-010021..TC-010040, TC-010042..TC-010059, TC-010061..TC-010079 ([BR sheet](<cardlock_bp_paypoint_fleet/Defect_Report.md>))<br>• `certegy_check` - 105 TC / 129 TD: TC-005312, TC-005314..TC-005316, TC-005318..TC-005319, TC-005324..TC-005332, TC-005335..TC-005336, TC-005338..TC-005347, TC-005349..TC-005351, TC-005353..TC-005354, TC-005359..TC-005364, TC-005367..TC-005368, TC-005370..TC-005371, TC-005373..TC-005375, TC-005377..TC-005378, TC-005383..TC-005389, TC-005392..TC-005393, TC-005395..TC-005396, TC-005398..TC-005400, TC-005402..TC-005403, TC-005408..TC-005414, TC-005417..TC-005418, TC-005420..TC-005452 ([BR sheet](<certegy_check/Defect_Report.md>))<br>• `citi_proprietary` - 335 TC / 503 TD: TC-010298..TC-010299, TC-010301..TC-010303, TC-010305..TC-010306, TC-010310..TC-010313, TC-010315..TC-010324, TC-010328, TC-010330..TC-010332, TC-010334..TC-010336, TC-010338..TC-010339, TC-010343..TC-010345, TC-010347..TC-010356, TC-010360, TC-010362..TC-010364, TC-010366..TC-010368, TC-010370..TC-010371, TC-010375..TC-010390, TC-010394, TC-010396..TC-010400, TC-010402..TC-010404, TC-010406..TC-010407, TC-010411..TC-010423, TC-010426..TC-010427, TC-010429..TC-010431, TC-010433..TC-010435, TC-010437..TC-010438, TC-010442..TC-010455, TC-010458..TC-010459, TC-010461..TC-010463, TC-010465..TC-010467, TC-010469..TC-010470, TC-010474..TC-010486, TC-010489..TC-010490, TC-010492..TC-010494, TC-010496..TC-010498, TC-010500..TC-010501, TC-010505..TC-010518, TC-010521..TC-010522, TC-010524..TC-010548, TC-010550..TC-010562, TC-010564..TC-010573, TC-010575..TC-010638, TC-010640..TC-010645, TC-010647..TC-010651, TC-010653..TC-010698, TC-010703 ([BR sheet](<citi_proprietary/Defect_Report.md>))<br>• `comdata_corporation_proprietary` - 335 TC / 503 TD: TC-023755..TC-023756, TC-023758..TC-023760, TC-023762..TC-023763, TC-023767..TC-023770, TC-023772..TC-023781, TC-023785, TC-023787..TC-023789, TC-023791..TC-023793, TC-023795..TC-023796, TC-023800..TC-023802, TC-023804..TC-023813, TC-023817, TC-023819..TC-023821, TC-023823..TC-023825, TC-023827..TC-023828, TC-023832..TC-023847, TC-023851, TC-023853..TC-023857, TC-023859..TC-023861, TC-023863..TC-023864, TC-023868..TC-023880, TC-023883..TC-023884, TC-023886..TC-023888, TC-023890..TC-023892, TC-023894..TC-023895, TC-023899..TC-023912, TC-023915..TC-023916, TC-023918..TC-023920, TC-023922..TC-023924, TC-023926..TC-023927, TC-023931..TC-023943, TC-023946..TC-023947, TC-023949..TC-023951, TC-023953..TC-023955, TC-023957..TC-023958, TC-023962..TC-023975, TC-023978..TC-023979, TC-023981..TC-024005, TC-024007..TC-024019, TC-024021..TC-024030, TC-024032..TC-024095, TC-024097..TC-024102, TC-024104..TC-024108, TC-024110..TC-024155, TC-024160 ([BR sheet](<comdata_corporation_proprietary/Defect_Report.md>))<br>• `connectpay_debit` - 183 TC / 279 TD: TC-014705..TC-014707, TC-014709..TC-014713, TC-014715..TC-014716, TC-014723..TC-014741, TC-014744, TC-014746..TC-014752, TC-014754..TC-014758, TC-014760..TC-014761, TC-014768..TC-014783, TC-014785..TC-014786, TC-014788..TC-014791, TC-014793..TC-014797, TC-014799..TC-014800, TC-014807..TC-014823, TC-014825..TC-014826, TC-014828..TC-014845, TC-014847..TC-014888, TC-014890..TC-014907, TC-014909..TC-014919, TC-014921..TC-014922 ([BR sheet](<connectpay_debit/Defect_Report.md>))<br>• `credit_union_24_fid_debit` - 183 TC / 279 TD: TC-020520..TC-020522, TC-020524..TC-020528, TC-020530..TC-020531, TC-020538..TC-020556, TC-020559, TC-020561..TC-020567, TC-020569..TC-020573, TC-020575..TC-020576, TC-020583..TC-020598, TC-020600..TC-020601, TC-020603..TC-020606, TC-020608..TC-020612, TC-020614..TC-020615, TC-020622..TC-020638, TC-020640..TC-020641, TC-020643..TC-020660, TC-020662..TC-020703, TC-020705..TC-020722, TC-020724..TC-020734, TC-020736..TC-020737 ([BR sheet](<credit_union_24_fid_debit/Defect_Report.md>))<br>• `deluxe_ebt` - 147 TC / 207 TD: TC-018930..TC-018931, TC-018933..TC-018935, TC-018937..TC-018938, TC-018942..TC-018946, TC-018948..TC-018960, TC-018963, TC-018965..TC-018972, TC-018974..TC-018976, TC-018978..TC-018979, TC-018983..TC-018986, TC-018988..TC-018998, TC-019000..TC-019001, TC-019003..TC-019005, TC-019007..TC-019009, TC-019011..TC-019012, TC-019016..TC-019019, TC-019021..TC-019032, TC-019034..TC-019035, TC-019037..TC-019039, TC-019041..TC-019043, TC-019045..TC-019046, TC-019050..TC-019053, TC-019055..TC-019066, TC-019068..TC-019069, TC-019071..TC-019076, TC-019078..TC-019098, TC-019100..TC-019111 ([BR sheet](<deluxe_ebt/Defect_Report.md>))<br>• `discover_network_credit` - 555 TC / 870 TD: TC-002695, TC-002697..TC-002700, TC-002702..TC-002703, TC-002709..TC-002715, TC-002717..TC-002729, TC-002731..TC-002733, TC-002737, TC-002739..TC-002742, TC-002744..TC-002745, TC-002751..TC-002756, TC-002758..TC-002770, TC-002772..TC-002774, TC-002778, TC-002780..TC-002783, TC-002785..TC-002786, TC-002792..TC-002813, TC-002815..TC-002817, TC-002821, TC-002831..TC-002832, TC-002834..TC-002837, TC-002839..TC-002840, TC-002846..TC-002864, TC-002866..TC-002868, TC-002872, TC-002874..TC-002877, TC-002879..TC-002880, TC-002886..TC-002904, TC-002906..TC-002908, TC-002912, TC-002914..TC-002917, TC-002919..TC-002920, TC-002926..TC-002944, TC-002946..TC-002948, TC-002952, TC-002954..TC-002957, TC-002959..TC-002960, TC-002966..TC-002983, TC-002985..TC-002987, TC-002989, TC-002992, TC-002994..TC-002997, TC-002999..TC-003000, TC-003006..TC-003011, TC-003013..TC-003025, TC-003027..TC-003029, TC-003033..TC-003283, TC-003286, TC-003288..TC-003289, TC-003292, TC-003294..TC-003295, TC-003298, TC-003300..TC-003301, TC-003304, TC-003306..TC-003307, TC-003310, TC-003312..TC-003363, TC-003369 ([BR sheet](<discover_network_credit/Defect_Report.md>))<br>• `eca_telecheck_debit_proprietary` - 335 TC / 503 TD: TC-011510..TC-011511, TC-011513..TC-011515, TC-011517..TC-011518, TC-011522..TC-011525, TC-011527..TC-011536, TC-011540, TC-011542..TC-011544, TC-011546..TC-011548, TC-011550..TC-011551, TC-011555..TC-011557, TC-011559..TC-011568, TC-011572, TC-011574..TC-011576, TC-011578..TC-011580, TC-011582..TC-011583, TC-011587..TC-011602, TC-011606, TC-011608..TC-011612, TC-011614..TC-011616, TC-011618..TC-011619, TC-011623..TC-011635, TC-011638..TC-011639, TC-011641..TC-011643, TC-011645..TC-011647, TC-011649..TC-011650, TC-011654..TC-011667, TC-011670..TC-011671, TC-011673..TC-011675, TC-011677..TC-011679, TC-011681..TC-011682, TC-011686..TC-011698, TC-011701..TC-011702, TC-011704..TC-011706, TC-011708..TC-011710, TC-011712..TC-011713, TC-011717..TC-011730, TC-011733..TC-011734, TC-011736..TC-011760, TC-011762..TC-011774, TC-011776..TC-011785, TC-011787..TC-011850, TC-011852..TC-011857, TC-011859..TC-011863, TC-011865..TC-011910, TC-011915 ([BR sheet](<eca_telecheck_debit_proprietary/Defect_Report.md>))<br>• `eds_ebt` - 147 TC / 207 TD: TC-023015..TC-023016, TC-023018..TC-023020, TC-023022..TC-023023, TC-023027..TC-023031, TC-023033..TC-023045, TC-023048, TC-023050..TC-023057, TC-023059..TC-023061, TC-023063..TC-023064, TC-023068..TC-023071, TC-023073..TC-023083, TC-023085..TC-023086, TC-023088..TC-023090, TC-023092..TC-023094, TC-023096..TC-023097, TC-023101..TC-023104, TC-023106..TC-023117, TC-023119..TC-023120, TC-023122..TC-023124, TC-023126..TC-023128, TC-023130..TC-023131, TC-023135..TC-023138, TC-023140..TC-023151, TC-023153..TC-023154, TC-023156..TC-023161, TC-023163..TC-023183, TC-023185..TC-023196 ([BR sheet](<eds_ebt/Defect_Report.md>))<br>• `esi_loyalty_canada_stored_value` - 224 TC / 321 TD: TC-008686..TC-008695, TC-008697..TC-008706, TC-008708..TC-008731, TC-008733..TC-008735, TC-008737..TC-008738, TC-008742..TC-008758, TC-008760, TC-008762, TC-008764..TC-008768, TC-008770..TC-008772, TC-008774..TC-008775, TC-008779..TC-008792, TC-008794..TC-008796, TC-008798..TC-008799, TC-008801..TC-008803, TC-008805..TC-008806, TC-008810..TC-008824, TC-008826..TC-008828, TC-008830..TC-008831, TC-008833..TC-008835, TC-008837..TC-008838, TC-008842..TC-008856, TC-008858..TC-008860, TC-008862..TC-008864, TC-008866..TC-008877, TC-008879..TC-008889, TC-008891..TC-008901, TC-008903..TC-008913, TC-008915..TC-008925, TC-008927..TC-008937, TC-008939..TC-008947 ([BR sheet](<esi_loyalty_canada_stored_value/Defect_Report.md>))<br>• `everywhere_gift_card_stored_value` - 224 TC / 321 TD: TC-008952..TC-008961, TC-008963..TC-008972, TC-008974..TC-008997, TC-008999..TC-009001, TC-009003..TC-009004, TC-009008..TC-009024, TC-009026, TC-009028, TC-009030..TC-009034, TC-009036..TC-009038, TC-009040..TC-009041, TC-009045..TC-009058, TC-009060..TC-009062, TC-009064..TC-009065, TC-009067..TC-009069, TC-009071..TC-009072, TC-009076..TC-009090, TC-009092..TC-009094, TC-009096..TC-009097, TC-009099..TC-009101, TC-009103..TC-009104, TC-009108..TC-009122, TC-009124..TC-009126, TC-009128..TC-009130, TC-009132..TC-009143, TC-009145..TC-009155, TC-009157..TC-009167, TC-009169..TC-009179, TC-009181..TC-009191, TC-009193..TC-009203, TC-009205..TC-009213 ([BR sheet](<everywhere_gift_card_stored_value/Defect_Report.md>))<br>• `first_data_standard_gift_card_stored_value` - 224 TC / 321 TD: TC-017420..TC-017429, TC-017431..TC-017440, TC-017442..TC-017465, TC-017467..TC-017469, TC-017471..TC-017472, TC-017476..TC-017492, TC-017494, TC-017496, TC-017498..TC-017502, TC-017504..TC-017506, TC-017508..TC-017509, TC-017513..TC-017526, TC-017528..TC-017530, TC-017532..TC-017533, TC-017535..TC-017537, TC-017539..TC-017540, TC-017544..TC-017558, TC-017560..TC-017562, TC-017564..TC-017565, TC-017567..TC-017569, TC-017571..TC-017572, TC-017576..TC-017590, TC-017592..TC-017594, TC-017596..TC-017598, TC-017600..TC-017611, TC-017613..TC-017623, TC-017625..TC-017635, TC-017637..TC-017647, TC-017649..TC-017659, TC-017661..TC-017671, TC-017673..TC-017681 ([BR sheet](<first_data_standard_gift_card_stored_value/Defect_Report.md>))<br>• `fleet_one_fleet` - 172 TC / 269 TD: TC-025799, TC-025801..TC-025804, TC-025806..TC-025807, TC-025813..TC-025817, TC-025820..TC-025832, TC-025836, TC-025838..TC-025844, TC-025846..TC-025849, TC-025851..TC-025852, TC-025857..TC-025860, TC-025863..TC-025873, TC-025876..TC-025877, TC-025879..TC-025880, TC-025882..TC-025885, TC-025887..TC-025888, TC-025894..TC-025897, TC-025900..TC-025911, TC-025914..TC-025915, TC-025917..TC-025918, TC-025920..TC-025923, TC-025925..TC-025926, TC-025931..TC-025934, TC-025937..TC-025948, TC-025951..TC-025952, TC-025954..TC-025963, TC-025965, TC-025967..TC-025986, TC-025988..TC-026004, TC-026006..TC-026021 ([BR sheet](<fleet_one_fleet/Defect_Report.md>))<br>• `fleetcor2_fleet` - 157 TC / 210 TD: TC-006341..TC-006342, TC-006344..TC-006347, TC-006349..TC-006350, TC-006356..TC-006360, TC-006363..TC-006369, TC-006373, TC-006375..TC-006383, TC-006385..TC-006388, TC-006390..TC-006391, TC-006396..TC-006399, TC-006402..TC-006406, TC-006409..TC-006410, TC-006412..TC-006414, TC-006416..TC-006419, TC-006421..TC-006422, TC-006428..TC-006431, TC-006434..TC-006439, TC-006442..TC-006443, TC-006445..TC-006447, TC-006449..TC-006452, TC-006454..TC-006455, TC-006460..TC-006463, TC-006466..TC-006471, TC-006474..TC-006475, TC-006477..TC-006486, TC-006488, TC-006490..TC-006509, TC-006511..TC-006528, TC-006530..TC-006548 ([BR sheet](<fleetcor2_fleet/Defect_Report.md>))<br>• `fleetcor_fleet` - 184 TC / 281 TD: TC-008180..TC-008181, TC-008183..TC-008186, TC-008188..TC-008189, TC-008195..TC-008199, TC-008202..TC-008214, TC-008218, TC-008220..TC-008227, TC-008229..TC-008232, TC-008234..TC-008235, TC-008240..TC-008243, TC-008246..TC-008256, TC-008259..TC-008260, TC-008262..TC-008264, TC-008266..TC-008269, TC-008271..TC-008272, TC-008278..TC-008281, TC-008284..TC-008295, TC-008298..TC-008299, TC-008301..TC-008303, TC-008305..TC-008308, TC-008310..TC-008311, TC-008316..TC-008319, TC-008322..TC-008333, TC-008336..TC-008337, TC-008339..TC-008349, TC-008351, TC-008353..TC-008374, TC-008376..TC-008394, TC-008396..TC-008414 ([BR sheet](<fleetcor_fleet/Defect_Report.md>))<br>• `gascard_fleet` - 145 TC / 198 TD: TC-021435, TC-021437..TC-021440, TC-021442..TC-021443, TC-021449..TC-021453, TC-021456..TC-021462, TC-021466, TC-021468..TC-021475, TC-021477..TC-021480, TC-021482..TC-021483, TC-021488..TC-021491, TC-021494..TC-021498, TC-021501..TC-021502, TC-021504..TC-021505, TC-021507..TC-021510, TC-021512..TC-021513, TC-021519..TC-021522, TC-021525..TC-021530, TC-021533..TC-021534, TC-021536..TC-021537, TC-021539..TC-021542, TC-021544..TC-021545, TC-021550..TC-021553, TC-021556..TC-021561, TC-021564..TC-021565, TC-021567..TC-021575, TC-021577, TC-021579..TC-021596, TC-021598..TC-021613, TC-021615..TC-021630 ([BR sheet](<gascard_fleet/Defect_Report.md>))<br>• `hrs_stored_value` - 224 TC / 321 TD: TC-016333..TC-016342, TC-016344..TC-016353, TC-016355..TC-016378, TC-016380..TC-016382, TC-016384..TC-016385, TC-016389..TC-016405, TC-016407, TC-016409, TC-016411..TC-016415, TC-016417..TC-016419, TC-016421..TC-016422, TC-016426..TC-016439, TC-016441..TC-016443, TC-016445..TC-016446, TC-016448..TC-016450, TC-016452..TC-016453, TC-016457..TC-016471, TC-016473..TC-016475, TC-016477..TC-016478, TC-016480..TC-016482, TC-016484..TC-016485, TC-016489..TC-016503, TC-016505..TC-016507, TC-016509..TC-016511, TC-016513..TC-016524, TC-016526..TC-016536, TC-016538..TC-016548, TC-016550..TC-016560, TC-016562..TC-016572, TC-016574..TC-016584, TC-016586..TC-016594 ([BR sheet](<hrs_stored_value/Defect_Report.md>))<br>• `hsbc_direct_proprietary` - 335 TC / 503 TD: TC-011918..TC-011919, TC-011921..TC-011923, TC-011925..TC-011926, TC-011930..TC-011933, TC-011935..TC-011944, TC-011948, TC-011950..TC-011952, TC-011954..TC-011956, TC-011958..TC-011959, TC-011963..TC-011965, TC-011967..TC-011976, TC-011980, TC-011982..TC-011984, TC-011986..TC-011988, TC-011990..TC-011991, TC-011995..TC-012010, TC-012014, TC-012016..TC-012020, TC-012022..TC-012024, TC-012026..TC-012027, TC-012031..TC-012043, TC-012046..TC-012047, TC-012049..TC-012051, TC-012053..TC-012055, TC-012057..TC-012058, TC-012062..TC-012075, TC-012078..TC-012079, TC-012081..TC-012083, TC-012085..TC-012087, TC-012089..TC-012090, TC-012094..TC-012106, TC-012109..TC-012110, TC-012112..TC-012114, TC-012116..TC-012118, TC-012120..TC-012121, TC-012125..TC-012138, TC-012141..TC-012142, TC-012144..TC-012168, TC-012170..TC-012182, TC-012184..TC-012193, TC-012195..TC-012258, TC-012260..TC-012265, TC-012267..TC-012271, TC-012273..TC-012318, TC-012323 ([BR sheet](<hsbc_direct_proprietary/Defect_Report.md>))<br>• `hsbc_paypoint_proprietary` - 335 TC / 503 TD: TC-017686..TC-017687, TC-017689..TC-017691, TC-017693..TC-017694, TC-017698..TC-017701, TC-017703..TC-017712, TC-017716, TC-017718..TC-017720, TC-017722..TC-017724, TC-017726..TC-017727, TC-017731..TC-017733, TC-017735..TC-017744, TC-017748, TC-017750..TC-017752, TC-017754..TC-017756, TC-017758..TC-017759, TC-017763..TC-017778, TC-017782, TC-017784..TC-017788, TC-017790..TC-017792, TC-017794..TC-017795, TC-017799..TC-017811, TC-017814..TC-017815, TC-017817..TC-017819, TC-017821..TC-017823, TC-017825..TC-017826, TC-017830..TC-017843, TC-017846..TC-017847, TC-017849..TC-017851, TC-017853..TC-017855, TC-017857..TC-017858, TC-017862..TC-017874, TC-017877..TC-017878, TC-017880..TC-017882, TC-017884..TC-017886, TC-017888..TC-017889, TC-017893..TC-017906, TC-017909..TC-017910, TC-017912..TC-017936, TC-017938..TC-017950, TC-017952..TC-017961, TC-017963..TC-018026, TC-018028..TC-018033, TC-018035..TC-018039, TC-018041..TC-018086, TC-018091 ([BR sheet](<hsbc_paypoint_proprietary/Defect_Report.md>))<br>• `incomm_stored_value` - 235 TC / 332 TD: TC-006554..TC-006563, TC-006565..TC-006574, TC-006576..TC-006599, TC-006601..TC-006603, TC-006605..TC-006606, TC-006610..TC-006626, TC-006628, TC-006630, TC-006632..TC-006635, TC-006637..TC-006639, TC-006641..TC-006642, TC-006646..TC-006659, TC-006661..TC-006663, TC-006665..TC-006666, TC-006668..TC-006670, TC-006672..TC-006673, TC-006677..TC-006691, TC-006693..TC-006695, TC-006697..TC-006698, TC-006700..TC-006702, TC-006704..TC-006705, TC-006709..TC-006723, TC-006725..TC-006727, TC-006729..TC-006731, TC-006733..TC-006744, TC-006746..TC-006768, TC-006770..TC-006780, TC-006782..TC-006792, TC-006794..TC-006804, TC-006806..TC-006816, TC-006818..TC-006826 ([BR sheet](<incomm_stored_value/Defect_Report.md>))<br>• `interlink_debit` - 398 TC / 594 TD: TC-015704..TC-015743, TC-015745..TC-015786, TC-015788..TC-015793, TC-015795..TC-015799, TC-015801..TC-015802, TC-015809..TC-015824, TC-015827, TC-015829..TC-015832, TC-015834..TC-015838, TC-015840..TC-015841, TC-015848..TC-015863, TC-015865..TC-015866, TC-015868..TC-015871, TC-015873..TC-015877, TC-015879..TC-015880, TC-015887..TC-015902, TC-015904..TC-015905, TC-015907..TC-015910, TC-015912..TC-015916, TC-015918..TC-015919, TC-015926..TC-015942, TC-015944..TC-015945, TC-015947..TC-015968, TC-015970..TC-015990, TC-015992..TC-016009, TC-016011..TC-016074, TC-016076..TC-016082, TC-016084..TC-016089, TC-016091..TC-016116, TC-016118..TC-016122, TC-016124..TC-016127, TC-016129..TC-016145, TC-016147..TC-016154 ([BR sheet](<interlink_debit/Defect_Report.md>))<br>• `jeanie_direct_debit` - 183 TC / 279 TD: TC-026027..TC-026029, TC-026031..TC-026035, TC-026037..TC-026038, TC-026045..TC-026063, TC-026066, TC-026068..TC-026074, TC-026076..TC-026080, TC-026082..TC-026083, TC-026090..TC-026105, TC-026107..TC-026108, TC-026110..TC-026113, TC-026115..TC-026119, TC-026121..TC-026122, TC-026129..TC-026145, TC-026147..TC-026148, TC-026150..TC-026167, TC-026169..TC-026210, TC-026212..TC-026229, TC-026231..TC-026241, TC-026243..TC-026244 ([BR sheet](<jeanie_direct_debit/Defect_Report.md>))<br>• `kentucky_ebt` - 183 TC / 295 TD: TC-021851, TC-021853..TC-021855, TC-021857..TC-021858, TC-021862..TC-021878, TC-021881, TC-021883..TC-021887, TC-021889..TC-021891, TC-021893..TC-021894, TC-021898..TC-021911, TC-021913..TC-021914, TC-021916..TC-021917, TC-021919..TC-021921, TC-021923..TC-021924, TC-021928..TC-021942, TC-021944..TC-021945, TC-021947..TC-021948, TC-021950..TC-021952, TC-021954..TC-021955, TC-021959..TC-021972, TC-021974..TC-021975, TC-021977..TC-021990, TC-021992..TC-022037, TC-022039..TC-022055, TC-022057..TC-022065 ([BR sheet](<kentucky_ebt/Defect_Report.md>))<br>• `lml_check_service_check` - 103 TC / 127 TD: TC-024458, TC-024460..TC-024462, TC-024464..TC-024465, TC-024470..TC-024478, TC-024482, TC-024484..TC-024493, TC-024495..TC-024497, TC-024499..TC-024500, TC-024505..TC-024510, TC-024513..TC-024514, TC-024516..TC-024517, TC-024519..TC-024521, TC-024523..TC-024524, TC-024529..TC-024535, TC-024538..TC-024539, TC-024541..TC-024542, TC-024544..TC-024546, TC-024548..TC-024549, TC-024554..TC-024560, TC-024563..TC-024564, TC-024566..TC-024573, TC-024575..TC-024598 ([BR sheet](<lml_check_service_check/Defect_Report.md>))<br>• `lockheed_martin_ins_ebt` - 147 TC / 207 TD: TC-020335..TC-020336, TC-020338..TC-020340, TC-020342..TC-020343, TC-020347..TC-020351, TC-020353..TC-020365, TC-020368, TC-020370..TC-020377, TC-020379..TC-020381, TC-020383..TC-020384, TC-020388..TC-020391, TC-020393..TC-020403, TC-020405..TC-020406, TC-020408..TC-020410, TC-020412..TC-020414, TC-020416..TC-020417, TC-020421..TC-020424, TC-020426..TC-020437, TC-020439..TC-020440, TC-020442..TC-020444, TC-020446..TC-020448, TC-020450..TC-020451, TC-020455..TC-020458, TC-020460..TC-020471, TC-020473..TC-020474, TC-020476..TC-020481, TC-020483..TC-020503, TC-020505..TC-020516 ([BR sheet](<lockheed_martin_ins_ebt/Defect_Report.md>))<br>• `maestro_direct_debit` - 398 TC / 594 TD: TC-013186..TC-013226, TC-013228..TC-013270, TC-013272..TC-013277, TC-013279..TC-013283, TC-013285..TC-013286, TC-013293..TC-013309, TC-013312, TC-013314..TC-013317, TC-013319..TC-013323, TC-013325..TC-013326, TC-013333..TC-013349, TC-013351..TC-013352, TC-013354..TC-013357, TC-013359..TC-013363, TC-013365..TC-013366, TC-013373..TC-013389, TC-013391..TC-013392, TC-013394..TC-013397, TC-013399..TC-013403, TC-013405..TC-013406, TC-013413..TC-013430, TC-013432..TC-013433, TC-013435..TC-013455, TC-013457..TC-013476, TC-013478..TC-013494, TC-013496..TC-013556, TC-013558..TC-013564, TC-013566..TC-013571, TC-013573..TC-013598, TC-013600..TC-013604, TC-013606..TC-013609, TC-013611..TC-013627, TC-013629..TC-013636 ([BR sheet](<maestro_direct_debit/Defect_Report.md>))<br>• `mastercard_credit` - 592 TC / 908 TD: TC-001415..TC-001500, TC-001502..TC-001505, TC-001507..TC-001510, TC-001516..TC-001535, TC-001538..TC-001540, TC-001544, TC-001560, TC-001569..TC-001570, TC-001572..TC-001575, TC-001577..TC-001580, TC-001586..TC-001602, TC-001605..TC-001607, TC-001611, TC-001613..TC-001616, TC-001618..TC-001621, TC-001627..TC-001643, TC-001646..TC-001648, TC-001652, TC-001654..TC-001657, TC-001659..TC-001662, TC-001668..TC-001684, TC-001687..TC-001689, TC-001693..TC-001694, TC-001696..TC-001699, TC-001701..TC-001704, TC-001710..TC-001731, TC-001733..TC-001735, TC-001739, TC-001741..TC-001744, TC-001746..TC-001749, TC-001755..TC-001760, TC-001762..TC-001772, TC-001775..TC-001777, TC-001781..TC-002032, TC-002034..TC-002038, TC-002040..TC-002043, TC-002046, TC-002048..TC-002049, TC-002052, TC-002054..TC-002055, TC-002058, TC-002060..TC-002111, TC-002115 ([BR sheet](<mastercard_credit/Defect_Report.md>))<br>• `mastercard_fleet` - 398 TC / 590 TD: TC-002121, TC-002123..TC-002126, TC-002128..TC-002131, TC-002138..TC-002145, TC-002149..TC-002160, TC-002163..TC-002165, TC-002169, TC-002171..TC-002174, TC-002176..TC-002179, TC-002185..TC-002191, TC-002195..TC-002206, TC-002209..TC-002211, TC-002215, TC-002217..TC-002220, TC-002222..TC-002225, TC-002232..TC-002239, TC-002242..TC-002255, TC-002258..TC-002260, TC-002264, TC-002280, TC-002289..TC-002294, TC-002296..TC-002299, TC-002301..TC-002304, TC-002310..TC-002316, TC-002319..TC-002330, TC-002333..TC-002335, TC-002339, TC-002341..TC-002344, TC-002346..TC-002349, TC-002356..TC-002362, TC-002365..TC-002376, TC-002379..TC-002381, TC-002385, TC-002387..TC-002390, TC-002392..TC-002395, TC-002401..TC-002407, TC-002410..TC-002421, TC-002424..TC-002426, TC-002430, TC-002432..TC-002435, TC-002437..TC-002440, TC-002446..TC-002452, TC-002455..TC-002467, TC-002470..TC-002472, TC-002476..TC-002487, TC-002489..TC-002513, TC-002515..TC-002536, TC-002538..TC-002601, TC-002606, TC-002608..TC-002609, TC-002614, TC-002616..TC-002617, TC-002622, TC-002624, TC-002633..TC-002634, TC-002639, TC-002641..TC-002642, TC-002647, TC-002649..TC-002679, TC-002685 ([BR sheet](<mastercard_fleet/Defect_Report.md>))<br>• `moneris_canada_credit` - 420 TC / 693 TD: TC-005607, TC-005609..TC-005612, TC-005614..TC-005615, TC-005621..TC-005624, TC-005626..TC-005636, TC-005639, TC-005641..TC-005642, TC-005644..TC-005647, TC-005649..TC-005650, TC-005656..TC-005658, TC-005660..TC-005670, TC-005673, TC-005675..TC-005676, TC-005678..TC-005681, TC-005683..TC-005684, TC-005690..TC-005706, TC-005709, TC-005711..TC-005713, TC-005715..TC-005718, TC-005720..TC-005721, TC-005727..TC-005740, TC-005743, TC-005745..TC-005746, TC-005748..TC-005751, TC-005753..TC-005754, TC-005760..TC-005773, TC-005776, TC-005778..TC-005779, TC-005781..TC-005784, TC-005786..TC-005787, TC-005793..TC-005806, TC-005809, TC-005811..TC-005812, TC-005814..TC-005817, TC-005819..TC-005820, TC-005826..TC-005840, TC-005842..TC-005843, TC-005845..TC-005853, TC-005855..TC-005873, TC-005875..TC-005892, TC-005894..TC-005908, TC-005910..TC-005924, TC-005926..TC-005940, TC-005942..TC-005956, TC-005958..TC-005982, TC-005984..TC-005995, TC-005997..TC-006001, TC-006003..TC-006006, TC-006008..TC-006011, TC-006013..TC-006016, TC-006018..TC-006021, TC-006023..TC-006030, TC-006032..TC-006034, TC-006036..TC-006037, TC-006039..TC-006040, TC-006042..TC-006043, TC-006045..TC-006046, TC-006048..TC-006051, TC-006054, TC-006056..TC-006057, TC-006060, TC-006062..TC-006063, TC-006066, TC-006068..TC-006069, TC-006072, TC-006074..TC-006075, TC-006078, TC-006080..TC-006131, TC-006137 ([BR sheet](<moneris_canada_credit/Defect_Report.md>))<br>• `netspend_stored_value` - 224 TC / 321 TD: TC-008420..TC-008429, TC-008431..TC-008440, TC-008442..TC-008465, TC-008467..TC-008469, TC-008471..TC-008472, TC-008476..TC-008492, TC-008494, TC-008496, TC-008498..TC-008502, TC-008504..TC-008506, TC-008508..TC-008509, TC-008513..TC-008526, TC-008528..TC-008530, TC-008532..TC-008533, TC-008535..TC-008537, TC-008539..TC-008540, TC-008544..TC-008558, TC-008560..TC-008562, TC-008564..TC-008565, TC-008567..TC-008569, TC-008571..TC-008572, TC-008576..TC-008590, TC-008592..TC-008594, TC-008596..TC-008598, TC-008600..TC-008611, TC-008613..TC-008623, TC-008625..TC-008635, TC-008637..TC-008647, TC-008649..TC-008659, TC-008661..TC-008671, TC-008673..TC-008681 ([BR sheet](<netspend_stored_value/Defect_Report.md>))<br>• `nevada_ebt` - 183 TC / 295 TD: TC-021636, TC-021638..TC-021640, TC-021642..TC-021643, TC-021647..TC-021663, TC-021666, TC-021668..TC-021672, TC-021674..TC-021676, TC-021678..TC-021679, TC-021683..TC-021696, TC-021698..TC-021699, TC-021701..TC-021702, TC-021704..TC-021706, TC-021708..TC-021709, TC-021713..TC-021727, TC-021729..TC-021730, TC-021732..TC-021733, TC-021735..TC-021737, TC-021739..TC-021740, TC-021744..TC-021757, TC-021759..TC-021760, TC-021762..TC-021775, TC-021777..TC-021822, TC-021824..TC-021840, TC-021842..TC-021850 ([BR sheet](<nevada_ebt/Defect_Report.md>))<br>• `northeast_coalition_of_states_ebt` - 147 TC / 207 TD: TC-019780..TC-019781, TC-019783..TC-019785, TC-019787..TC-019788, TC-019792..TC-019796, TC-019798..TC-019810, TC-019813, TC-019815..TC-019822, TC-019824..TC-019826, TC-019828..TC-019829, TC-019833..TC-019836, TC-019838..TC-019848, TC-019850..TC-019851, TC-019853..TC-019855, TC-019857..TC-019859, TC-019861..TC-019862, TC-019866..TC-019869, TC-019871..TC-019882, TC-019884..TC-019885, TC-019887..TC-019889, TC-019891..TC-019893, TC-019895..TC-019896, TC-019900..TC-019903, TC-019905..TC-019916, TC-019918..TC-019919, TC-019921..TC-019926, TC-019928..TC-019948, TC-019950..TC-019961 ([BR sheet](<northeast_coalition_of_states_ebt/Defect_Report.md>))<br>• `nyce_debit` - 377 TC / 573 TD: TC-009218..TC-009220, TC-009222..TC-009226, TC-009228..TC-009229, TC-009236..TC-009240, TC-009242..TC-009256, TC-009259, TC-009261..TC-009263, TC-009273..TC-009278, TC-009280..TC-009284, TC-009286..TC-009287, TC-009294..TC-009296, TC-009298..TC-009310, TC-009313, TC-009315..TC-009319, TC-009321..TC-009325, TC-009327..TC-009328, TC-009335..TC-009350, TC-009353, TC-009355..TC-009359, TC-009361..TC-009365, TC-009367..TC-009368, TC-009375..TC-009390, TC-009392..TC-009393, TC-009395..TC-009399, TC-009401..TC-009405, TC-009407..TC-009408, TC-009415..TC-009430, TC-009432..TC-009433, TC-009435..TC-009439, TC-009441..TC-009445, TC-009447..TC-009448, TC-009455..TC-009471, TC-009473..TC-009474, TC-009476..TC-009497, TC-009499..TC-009518, TC-009520..TC-009536, TC-009538..TC-009598, TC-009600..TC-009606, TC-009608..TC-009613, TC-009615..TC-009640, TC-009642..TC-009646, TC-009648..TC-009651, TC-009653..TC-009669, TC-009671..TC-009678 ([BR sheet](<nyce_debit/Defect_Report.md>))<br>• `optis_omaha_cycle_debit` - 183 TC / 279 TD: TC-024163..TC-024165, TC-024167..TC-024171, TC-024173..TC-024174, TC-024181..TC-024199, TC-024202, TC-024204..TC-024210, TC-024212..TC-024216, TC-024218..TC-024219, TC-024226..TC-024241, TC-024243..TC-024244, TC-024246..TC-024249, TC-024251..TC-024255, TC-024257..TC-024258, TC-024265..TC-024281, TC-024283..TC-024284, TC-024286..TC-024303, TC-024305..TC-024346, TC-024348..TC-024365, TC-024367..TC-024377, TC-024379..TC-024380 ([BR sheet](<optis_omaha_cycle_debit/Defect_Report.md>))<br>• `optum_proprietary` - 335 TC / 503 TD: TC-026322..TC-026323, TC-026325..TC-026327, TC-026329..TC-026330, TC-026334..TC-026337, TC-026339..TC-026348, TC-026352, TC-026354..TC-026356, TC-026358..TC-026360, TC-026362..TC-026363, TC-026367..TC-026369, TC-026371..TC-026380, TC-026384, TC-026386..TC-026388, TC-026390..TC-026392, TC-026394..TC-026395, TC-026399..TC-026414, TC-026418, TC-026420..TC-026424, TC-026426..TC-026428, TC-026430..TC-026431, TC-026435..TC-026447, TC-026450..TC-026451, TC-026453..TC-026455, TC-026457..TC-026459, TC-026461..TC-026462, TC-026466..TC-026479, TC-026482..TC-026483, TC-026485..TC-026487, TC-026489..TC-026491, TC-026493..TC-026494, TC-026498..TC-026510, TC-026513..TC-026514, TC-026516..TC-026518, TC-026520..TC-026522, TC-026524..TC-026525, TC-026529..TC-026542, TC-026545..TC-026546, TC-026548..TC-026572, TC-026574..TC-026586, TC-026588..TC-026597, TC-026599..TC-026662, TC-026664..TC-026669, TC-026671..TC-026675, TC-026677..TC-026722, TC-026727 ([BR sheet](<optum_proprietary/Defect_Report.md>))<br>• `paypoint_check` - 103 TC / 127 TD: TC-015561, TC-015563..TC-015565, TC-015567..TC-015568, TC-015573..TC-015581, TC-015585, TC-015587..TC-015596, TC-015598..TC-015600, TC-015602..TC-015603, TC-015608..TC-015613, TC-015616..TC-015617, TC-015619..TC-015620, TC-015622..TC-015624, TC-015626..TC-015627, TC-015632..TC-015638, TC-015641..TC-015642, TC-015644..TC-015645, TC-015647..TC-015649, TC-015651..TC-015652, TC-015657..TC-015663, TC-015666..TC-015667, TC-015669..TC-015676, TC-015678..TC-015701 ([BR sheet](<paypoint_check/Defect_Report.md>))<br>• `paypoint_stored_value` - 224 TC / 321 TD: TC-015295..TC-015304, TC-015306..TC-015315, TC-015317..TC-015340, TC-015342..TC-015344, TC-015346..TC-015347, TC-015351..TC-015367, TC-015369, TC-015371, TC-015373..TC-015377, TC-015379..TC-015381, TC-015383..TC-015384, TC-015388..TC-015401, TC-015403..TC-015405, TC-015407..TC-015408, TC-015410..TC-015412, TC-015414..TC-015415, TC-015419..TC-015433, TC-015435..TC-015437, TC-015439..TC-015440, TC-015442..TC-015444, TC-015446..TC-015447, TC-015451..TC-015465, TC-015467..TC-015469, TC-015471..TC-015473, TC-015475..TC-015486, TC-015488..TC-015498, TC-015500..TC-015510, TC-015512..TC-015522, TC-015524..TC-015534, TC-015536..TC-015546, TC-015548..TC-015556 ([BR sheet](<paypoint_stored_value/Defect_Report.md>))<br>• `pulse_debit` - 377 TC / 573 TD: TC-003981..TC-003983, TC-003985..TC-003989, TC-003991..TC-003992, TC-003999..TC-004003, TC-004005..TC-004019, TC-004022, TC-004024..TC-004026, TC-004037..TC-004042, TC-004044..TC-004048, TC-004050..TC-004051, TC-004058..TC-004060, TC-004062..TC-004074, TC-004077, TC-004079..TC-004083, TC-004085..TC-004089, TC-004091..TC-004092, TC-004099..TC-004114, TC-004117, TC-004119..TC-004123, TC-004125..TC-004129, TC-004131..TC-004132, TC-004139..TC-004154, TC-004156..TC-004157, TC-004159..TC-004163, TC-004165..TC-004169, TC-004171..TC-004172, TC-004179..TC-004194, TC-004196..TC-004197, TC-004199..TC-004203, TC-004205..TC-004209, TC-004211..TC-004212, TC-004219..TC-004235, TC-004237..TC-004238, TC-004240..TC-004261, TC-004263..TC-004282, TC-004284..TC-004300, TC-004302..TC-004362, TC-004364..TC-004370, TC-004372..TC-004377, TC-004379..TC-004404, TC-004406..TC-004410, TC-004412..TC-004415, TC-004417..TC-004433, TC-004435..TC-004442 ([BR sheet](<pulse_debit/Defect_Report.md>))<br>• `safeway_stored_value` - 224 TC / 321 TD: TC-006829..TC-006838, TC-006840..TC-006849, TC-006851..TC-006874, TC-006876..TC-006878, TC-006880..TC-006881, TC-006885..TC-006901, TC-006903, TC-006905, TC-006907..TC-006911, TC-006913..TC-006915, TC-006917..TC-006918, TC-006922..TC-006935, TC-006937..TC-006939, TC-006941..TC-006942, TC-006944..TC-006946, TC-006948..TC-006949, TC-006953..TC-006967, TC-006969..TC-006971, TC-006973..TC-006974, TC-006976..TC-006978, TC-006980..TC-006981, TC-006985..TC-006999, TC-007001..TC-007003, TC-007005..TC-007007, TC-007009..TC-007020, TC-007022..TC-007032, TC-007034..TC-007044, TC-007046..TC-007056, TC-007058..TC-007068, TC-007070..TC-007080, TC-007082..TC-007090 ([BR sheet](<safeway_stored_value/Defect_Report.md>))<br>• `shazam_debit` - 370 TC / 566 TD: TC-018307..TC-018309, TC-018311..TC-018315, TC-018317..TC-018318, TC-018325..TC-018329, TC-018331..TC-018345, TC-018348, TC-018350..TC-018356, TC-018358..TC-018362, TC-018364..TC-018365, TC-018372..TC-018374, TC-018376..TC-018388, TC-018391, TC-018393..TC-018396, TC-018398..TC-018402, TC-018404..TC-018405, TC-018412..TC-018427, TC-018430, TC-018432..TC-018435, TC-018437..TC-018441, TC-018443..TC-018444, TC-018451..TC-018466, TC-018468..TC-018469, TC-018471..TC-018474, TC-018476..TC-018480, TC-018482..TC-018483, TC-018490..TC-018505, TC-018507..TC-018508, TC-018510..TC-018513, TC-018515..TC-018519, TC-018521..TC-018522, TC-018529..TC-018545, TC-018547..TC-018548, TC-018550..TC-018570, TC-018572..TC-018591, TC-018593..TC-018609, TC-018611..TC-018671, TC-018673..TC-018679, TC-018681..TC-018686, TC-018688..TC-018713, TC-018715..TC-018719, TC-018721..TC-018724, TC-018726..TC-018742, TC-018744..TC-018751 ([BR sheet](<shazam_debit/Defect_Report.md>))<br>• `sinclair_proprietary` - 307 TC / 475 TD: TC-022066, TC-022068..TC-022070, TC-022072..TC-022073, TC-022077..TC-022080, TC-022082..TC-022091, TC-022095, TC-022097..TC-022098, TC-022100..TC-022102, TC-022104..TC-022105, TC-022109..TC-022111, TC-022113..TC-022122, TC-022126, TC-022128..TC-022129, TC-022131..TC-022133, TC-022135..TC-022136, TC-022140..TC-022155, TC-022159, TC-022161..TC-022164, TC-022166..TC-022168, TC-022170..TC-022171, TC-022175..TC-022187, TC-022190..TC-022191, TC-022193..TC-022194, TC-022196..TC-022198, TC-022200..TC-022201, TC-022205..TC-022218, TC-022221..TC-022222, TC-022224..TC-022225, TC-022227..TC-022229, TC-022231..TC-022232, TC-022236..TC-022248, TC-022251..TC-022252, TC-022254..TC-022255, TC-022257..TC-022259, TC-022261..TC-022262, TC-022266..TC-022279, TC-022282..TC-022283, TC-022285..TC-022307, TC-022309..TC-022320, TC-022322..TC-022330, TC-022332..TC-022389, TC-022391..TC-022395, TC-022397..TC-022400, TC-022402..TC-022438, TC-022443 ([BR sheet](<sinclair_proprietary/Defect_Report.md>))<br>• `southern_alliance_of_states_ebt` - 147 TC / 207 TD: TC-020150..TC-020151, TC-020153..TC-020155, TC-020157..TC-020158, TC-020162..TC-020166, TC-020168..TC-020180, TC-020183, TC-020185..TC-020192, TC-020194..TC-020196, TC-020198..TC-020199, TC-020203..TC-020206, TC-020208..TC-020218, TC-020220..TC-020221, TC-020223..TC-020225, TC-020227..TC-020229, TC-020231..TC-020232, TC-020236..TC-020239, TC-020241..TC-020252, TC-020254..TC-020255, TC-020257..TC-020259, TC-020261..TC-020263, TC-020265..TC-020266, TC-020270..TC-020273, TC-020275..TC-020286, TC-020288..TC-020289, TC-020291..TC-020296, TC-020298..TC-020318, TC-020320..TC-020331 ([BR sheet](<southern_alliance_of_states_ebt/Defect_Report.md>))<br>• `star_debit` - 407 TC / 618 TD: TC-004637..TC-004639, TC-004641..TC-004645, TC-004647..TC-004648, TC-004655..TC-004659, TC-004661..TC-004675, TC-004678, TC-004680..TC-004687, TC-004689..TC-004693, TC-004695..TC-004696, TC-004703..TC-004705, TC-004707..TC-004719, TC-004722, TC-004724..TC-004728, TC-004730..TC-004734, TC-004736..TC-004737, TC-004744..TC-004759, TC-004762, TC-004764..TC-004768, TC-004770..TC-004774, TC-004776..TC-004777, TC-004784..TC-004799, TC-004801..TC-004802, TC-004804..TC-004808, TC-004810..TC-004814, TC-004816..TC-004817, TC-004824..TC-004839, TC-004841..TC-004842, TC-004844..TC-004848, TC-004850..TC-004854, TC-004856..TC-004857, TC-004864..TC-004879, TC-004882, TC-004884..TC-004888, TC-004890..TC-004894, TC-004896..TC-004897, TC-004904..TC-004920, TC-004922..TC-004923, TC-004925..TC-004946, TC-004948..TC-004968, TC-004970..TC-004986, TC-004988..TC-005048, TC-005050..TC-005057, TC-005059..TC-005064, TC-005066..TC-005091, TC-005093..TC-005098, TC-005100..TC-005103, TC-005105..TC-005128 ([BR sheet](<star_debit/Defect_Report.md>))<br>• `stored_value_systems_stored_value` - 224 TC / 321 TD: TC-020815..TC-020824, TC-020826..TC-020835, TC-020837..TC-020860, TC-020862..TC-020864, TC-020866..TC-020867, TC-020871..TC-020887, TC-020889, TC-020891, TC-020893..TC-020897, TC-020899..TC-020901, TC-020903..TC-020904, TC-020908..TC-020921, TC-020923..TC-020925, TC-020927..TC-020928, TC-020930..TC-020932, TC-020934..TC-020935, TC-020939..TC-020953, TC-020955..TC-020957, TC-020959..TC-020960, TC-020962..TC-020964, TC-020966..TC-020967, TC-020971..TC-020985, TC-020987..TC-020989, TC-020991..TC-020993, TC-020995..TC-021006, TC-021008..TC-021018, TC-021020..TC-021030, TC-021032..TC-021042, TC-021044..TC-021054, TC-021056..TC-021066, TC-021068..TC-021076 ([BR sheet](<stored_value_systems_stored_value/Defect_Report.md>))<br>• `sun_oil_proprietary` - 335 TC / 503 TD: TC-010954..TC-010955, TC-010957..TC-010959, TC-010961..TC-010962, TC-010966..TC-010969, TC-010971..TC-010980, TC-010984, TC-010986..TC-010988, TC-010990..TC-010992, TC-010994..TC-010995, TC-010999..TC-011001, TC-011003..TC-011012, TC-011016, TC-011018..TC-011020, TC-011022..TC-011024, TC-011026..TC-011027, TC-011031..TC-011046, TC-011050, TC-011052..TC-011056, TC-011058..TC-011060, TC-011062..TC-011063, TC-011067..TC-011079, TC-011082..TC-011083, TC-011085..TC-011087, TC-011089..TC-011091, TC-011093..TC-011094, TC-011098..TC-011111, TC-011114..TC-011115, TC-011117..TC-011119, TC-011121..TC-011123, TC-011125..TC-011126, TC-011130..TC-011142, TC-011145..TC-011146, TC-011148..TC-011150, TC-011152..TC-011154, TC-011156..TC-011157, TC-011161..TC-011174, TC-011177..TC-011178, TC-011180..TC-011204, TC-011206..TC-011218, TC-011220..TC-011229, TC-011231..TC-011294, TC-011296..TC-011301, TC-011303..TC-011307, TC-011309..TC-011354, TC-011359 ([BR sheet](<sun_oil_proprietary/Defect_Report.md>))<br>• `texaco_proprietary` - 335 TC / 503 TD: TC-007772..TC-007773, TC-007775..TC-007777, TC-007779..TC-007780, TC-007784..TC-007787, TC-007789..TC-007798, TC-007802, TC-007804..TC-007806, TC-007808..TC-007810, TC-007812..TC-007813, TC-007817..TC-007819, TC-007821..TC-007830, TC-007834, TC-007836..TC-007838, TC-007840..TC-007842, TC-007844..TC-007845, TC-007849..TC-007864, TC-007868, TC-007870..TC-007874, TC-007876..TC-007878, TC-007880..TC-007881, TC-007885..TC-007897, TC-007900..TC-007901, TC-007903..TC-007905, TC-007907..TC-007909, TC-007911..TC-007912, TC-007916..TC-007929, TC-007932..TC-007933, TC-007935..TC-007937, TC-007939..TC-007941, TC-007943..TC-007944, TC-007948..TC-007960, TC-007963..TC-007964, TC-007966..TC-007968, TC-007970..TC-007972, TC-007974..TC-007975, TC-007979..TC-007992, TC-007995..TC-007996, TC-007998..TC-008022, TC-008024..TC-008036, TC-008038..TC-008047, TC-008049..TC-008112, TC-008114..TC-008119, TC-008121..TC-008125, TC-008127..TC-008172, TC-008177 ([BR sheet](<texaco_proprietary/Defect_Report.md>))<br>• `the_home_depot_gift_card_stored_value` - 224 TC / 321 TD: TC-017154..TC-017163, TC-017165..TC-017174, TC-017176..TC-017199, TC-017201..TC-017203, TC-017205..TC-017206, TC-017210..TC-017226, TC-017228, TC-017230, TC-017232..TC-017236, TC-017238..TC-017240, TC-017242..TC-017243, TC-017247..TC-017260, TC-017262..TC-017264, TC-017266..TC-017267, TC-017269..TC-017271, TC-017273..TC-017274, TC-017278..TC-017292, TC-017294..TC-017296, TC-017298..TC-017299, TC-017301..TC-017303, TC-017305..TC-017306, TC-017310..TC-017324, TC-017326..TC-017328, TC-017330..TC-017332, TC-017334..TC-017345, TC-017347..TC-017357, TC-017359..TC-017369, TC-017371..TC-017381, TC-017383..TC-017393, TC-017395..TC-017405, TC-017407..TC-017415 ([BR sheet](<the_home_depot_gift_card_stored_value/Defect_Report.md>))<br>• `transactive_ebt_illinois_ebt` - 147 TC / 207 TD: TC-019115..TC-019116, TC-019118..TC-019120, TC-019122..TC-019123, TC-019127..TC-019131, TC-019133..TC-019145, TC-019148, TC-019150..TC-019157, TC-019159..TC-019161, TC-019163..TC-019164, TC-019168..TC-019171, TC-019173..TC-019183, TC-019185..TC-019186, TC-019188..TC-019190, TC-019192..TC-019194, TC-019196..TC-019197, TC-019201..TC-019204, TC-019206..TC-019217, TC-019219..TC-019220, TC-019222..TC-019224, TC-019226..TC-019228, TC-019230..TC-019231, TC-019235..TC-019238, TC-019240..TC-019251, TC-019253..TC-019254, TC-019256..TC-019261, TC-019263..TC-019283, TC-019285..TC-019296 ([BR sheet](<transactive_ebt_illinois_ebt/Defect_Report.md>))<br>• `transactive_ebt_texas_ebt` - 147 TC / 207 TD: TC-016969..TC-016970, TC-016972..TC-016974, TC-016976..TC-016977, TC-016981..TC-016985, TC-016987..TC-016999, TC-017002, TC-017004..TC-017011, TC-017013..TC-017015, TC-017017..TC-017018, TC-017022..TC-017025, TC-017027..TC-017037, TC-017039..TC-017040, TC-017042..TC-017044, TC-017046..TC-017048, TC-017050..TC-017051, TC-017055..TC-017058, TC-017060..TC-017071, TC-017073..TC-017074, TC-017076..TC-017078, TC-017080..TC-017082, TC-017084..TC-017085, TC-017089..TC-017092, TC-017094..TC-017105, TC-017107..TC-017108, TC-017110..TC-017115, TC-017117..TC-017137, TC-017139..TC-017150 ([BR sheet](<transactive_ebt_texas_ebt/Defect_Report.md>))<br>• `unocal_corporation_proprietary` - 335 TC / 503 TD: TC-025391..TC-025392, TC-025394..TC-025396, TC-025398..TC-025399, TC-025403..TC-025406, TC-025408..TC-025417, TC-025421, TC-025423..TC-025425, TC-025427..TC-025429, TC-025431..TC-025432, TC-025436..TC-025438, TC-025440..TC-025449, TC-025453, TC-025455..TC-025457, TC-025459..TC-025461, TC-025463..TC-025464, TC-025468..TC-025483, TC-025487, TC-025489..TC-025493, TC-025495..TC-025497, TC-025499..TC-025500, TC-025504..TC-025516, TC-025519..TC-025520, TC-025522..TC-025524, TC-025526..TC-025528, TC-025530..TC-025531, TC-025535..TC-025548, TC-025551..TC-025552, TC-025554..TC-025556, TC-025558..TC-025560, TC-025562..TC-025563, TC-025567..TC-025579, TC-025582..TC-025583, TC-025585..TC-025587, TC-025589..TC-025591, TC-025593..TC-025594, TC-025598..TC-025611, TC-025614..TC-025615, TC-025617..TC-025641, TC-025643..TC-025655, TC-025657..TC-025666, TC-025668..TC-025731, TC-025733..TC-025738, TC-025740..TC-025744, TC-025746..TC-025791, TC-025796 ([BR sheet](<unocal_corporation_proprietary/Defect_Report.md>))<br>• `valero_fleet` - 145 TC / 198 TD: TC-003372, TC-003374..TC-003377, TC-003379..TC-003380, TC-003386..TC-003390, TC-003393..TC-003399, TC-003403, TC-003405..TC-003412, TC-003414..TC-003417, TC-003419..TC-003420, TC-003425..TC-003428, TC-003431..TC-003435, TC-003438..TC-003439, TC-003441..TC-003442, TC-003444..TC-003447, TC-003449..TC-003450, TC-003456..TC-003459, TC-003462..TC-003467, TC-003470..TC-003471, TC-003473..TC-003474, TC-003476..TC-003479, TC-003481..TC-003482, TC-003487..TC-003490, TC-003493..TC-003498, TC-003501..TC-003502, TC-003504..TC-003512, TC-003514, TC-003516..TC-003533, TC-003535..TC-003550, TC-003552..TC-003567 ([BR sheet](<valero_fleet/Defect_Report.md>))<br>• `valero_proprietary` - 335 TC / 503 TD: TC-003573..TC-003574, TC-003576..TC-003578, TC-003580..TC-003581, TC-003585..TC-003588, TC-003590..TC-003599, TC-003603, TC-003605..TC-003607, TC-003609..TC-003611, TC-003613..TC-003614, TC-003618..TC-003620, TC-003622..TC-003631, TC-003635, TC-003637..TC-003639, TC-003641..TC-003643, TC-003645..TC-003646, TC-003650..TC-003665, TC-003669, TC-003671..TC-003675, TC-003677..TC-003679, TC-003681..TC-003682, TC-003686..TC-003698, TC-003701..TC-003702, TC-003704..TC-003706, TC-003708..TC-003710, TC-003712..TC-003713, TC-003717..TC-003730, TC-003733..TC-003734, TC-003736..TC-003738, TC-003740..TC-003742, TC-003744..TC-003745, TC-003749..TC-003761, TC-003764..TC-003765, TC-003767..TC-003769, TC-003771..TC-003773, TC-003775..TC-003776, TC-003780..TC-003793, TC-003796..TC-003797, TC-003799..TC-003823, TC-003825..TC-003837, TC-003839..TC-003848, TC-003850..TC-003913, TC-003915..TC-003920, TC-003922..TC-003926, TC-003928..TC-003973, TC-003978 ([BR sheet](<valero_proprietary/Defect_Report.md>))<br>• `visa_credit` - 649 TC / 990 TD: **TC-000666**..TC-000759, TC-000761..TC-000765, TC-000767..TC-000770, TC-000776..TC-000796, TC-000798..TC-000802, TC-000804, TC-000807, TC-000814, TC-000820..TC-000821, TC-000823..TC-000827, TC-000829..TC-000832, TC-000838..TC-000855, TC-000857..TC-000861, TC-000863, TC-000866, TC-000868..TC-000872, TC-000874..TC-000877, TC-000883..TC-000900, TC-000902..TC-000906, TC-000908, TC-000911, TC-000913..TC-000917, TC-000919..TC-000922, TC-000928..TC-000945, TC-000947..TC-000951, TC-000953, TC-000956, TC-000958..TC-000962, TC-000964..TC-000967, TC-000973..TC-000994, TC-000996..TC-001000, TC-001002, TC-001005, TC-001007..TC-001011, TC-001013..TC-001016, TC-001022..TC-001026, TC-001028..TC-001040, TC-001042..TC-001046, TC-001048, TC-001051..TC-001318, TC-001321..TC-001325, TC-001328..TC-001331, TC-001335, TC-001337..TC-001338, TC-001342, TC-001344..TC-001345, TC-001349, TC-001351..TC-001407, TC-001414 ([BR sheet](<visa_credit/Defect_Report.md>))<br>• `voyager_fleet` - 278 TC / 437 TD: TC-025009, TC-025012..TC-025020, TC-025023, TC-025025..TC-025033, TC-025036, TC-025039..TC-025046, TC-025048, TC-025050..TC-025057, TC-025059..TC-025060, TC-025063..TC-025072, TC-025074..TC-025083, TC-025085..TC-025094, TC-025096..TC-025099, TC-025101..TC-025102, TC-025107..TC-025112, TC-025116..TC-025127, TC-025129, TC-025131, TC-025133..TC-025139, TC-025141..TC-025144, TC-025146..TC-025147, TC-025152..TC-025155, TC-025159..TC-025168, TC-025170, TC-025172, TC-025174..TC-025175, TC-025177..TC-025180, TC-025182..TC-025183, TC-025188..TC-025191, TC-025194..TC-025201, TC-025203, TC-025205, TC-025207..TC-025208, TC-025210..TC-025213, TC-025215..TC-025216, TC-025221..TC-025224, TC-025227..TC-025234, TC-025236..TC-025238, TC-025240..TC-025241, TC-025243..TC-025246, TC-025248..TC-025249, TC-025254..TC-025257, TC-025260..TC-025268, TC-025270..TC-025272, TC-025274..TC-025275, TC-025277..TC-025280, TC-025282..TC-025283, TC-025288..TC-025291, TC-025294..TC-025301, TC-025303..TC-025305, TC-025307..TC-025308, TC-025310..TC-025313, TC-025315..TC-025316, TC-025321..TC-025324, TC-025327..TC-025335, TC-025337..TC-025339, TC-025341..TC-025346, TC-025348..TC-025353, TC-025355..TC-025358, TC-025360..TC-025379, TC-025388 ([BR sheet](<voyager_fleet/Defect_Report.md>))<br>• `walmart_mdex_ebt` - 147 TC / 207 TD: TC-016599..TC-016600, TC-016602..TC-016604, TC-016606..TC-016607, TC-016611..TC-016615, TC-016617..TC-016629, TC-016632, TC-016634..TC-016641, TC-016643..TC-016645, TC-016647..TC-016648, TC-016652..TC-016655, TC-016657..TC-016667, TC-016669..TC-016670, TC-016672..TC-016674, TC-016676..TC-016678, TC-016680..TC-016681, TC-016685..TC-016688, TC-016690..TC-016701, TC-016703..TC-016704, TC-016706..TC-016708, TC-016710..TC-016712, TC-016714..TC-016715, TC-016719..TC-016722, TC-016724..TC-016735, TC-016737..TC-016738, TC-016740..TC-016745, TC-016747..TC-016767, TC-016769..TC-016780 ([BR sheet](<walmart_mdex_ebt/Defect_Report.md>))<br>• `wells_fargo_direct_debit` - 183 TC / 279 TD: TC-015000..TC-015002, TC-015004..TC-015008, TC-015010..TC-015011, TC-015018..TC-015036, TC-015039, TC-015041..TC-015047, TC-015049..TC-015053, TC-015055..TC-015056, TC-015063..TC-015078, TC-015080..TC-015081, TC-015083..TC-015086, TC-015088..TC-015092, TC-015094..TC-015095, TC-015102..TC-015118, TC-015120..TC-015121, TC-015123..TC-015140, TC-015142..TC-015183, TC-015185..TC-015202, TC-015204..TC-015214, TC-015216..TC-015217 ([BR sheet](<wells_fargo_direct_debit/Defect_Report.md>))<br>• `wells_fargo_paypoint_debit` - 183 TC / 279 TD: TC-014115..TC-014117, TC-014119..TC-014123, TC-014125..TC-014126, TC-014133..TC-014151, TC-014154, TC-014156..TC-014162, TC-014164..TC-014168, TC-014170..TC-014171, TC-014178..TC-014193, TC-014195..TC-014196, TC-014198..TC-014201, TC-014203..TC-014207, TC-014209..TC-014210, TC-014217..TC-014233, TC-014235..TC-014236, TC-014238..TC-014255, TC-014257..TC-014298, TC-014300..TC-014317, TC-014319..TC-014329, TC-014331..TC-014332 ([BR sheet](<wells_fargo_paypoint_debit/Defect_Report.md>))<br>• `western_states_ebt_association_ebt` - 147 TC / 207 TD: TC-019965..TC-019966, TC-019968..TC-019970, TC-019972..TC-019973, TC-019977..TC-019981, TC-019983..TC-019995, TC-019998, TC-020000..TC-020007, TC-020009..TC-020011, TC-020013..TC-020014, TC-020018..TC-020021, TC-020023..TC-020033, TC-020035..TC-020036, TC-020038..TC-020040, TC-020042..TC-020044, TC-020046..TC-020047, TC-020051..TC-020054, TC-020056..TC-020067, TC-020069..TC-020070, TC-020072..TC-020074, TC-020076..TC-020078, TC-020080..TC-020081, TC-020085..TC-020088, TC-020090..TC-020101, TC-020103..TC-020104, TC-020106..TC-020111, TC-020113..TC-020133, TC-020135..TC-020146 ([BR sheet](<western_states_ebt_association_ebt/Defect_Report.md>))<br>• `wex_iso_fleet` - 157 TC / 210 TD: TC-018094..TC-018095, TC-018097..TC-018100, TC-018102..TC-018103, TC-018109..TC-018113, TC-018116..TC-018122, TC-018126, TC-018128..TC-018136, TC-018138..TC-018141, TC-018143..TC-018144, TC-018149..TC-018152, TC-018155..TC-018159, TC-018162..TC-018163, TC-018165..TC-018167, TC-018169..TC-018172, TC-018174..TC-018175, TC-018181..TC-018184, TC-018187..TC-018192, TC-018195..TC-018196, TC-018198..TC-018200, TC-018202..TC-018205, TC-018207..TC-018208, TC-018213..TC-018216, TC-018219..TC-018224, TC-018227..TC-018228, TC-018230..TC-018239, TC-018241, TC-018243..TC-018262, TC-018264..TC-018281, TC-018283..TC-018301 ([BR sheet](<wex_iso_fleet/Defect_Report.md>))<br>• `wex_otr_fleet_fleet` - 184 TC / 281 TD: TC-022774..TC-022775, TC-022777..TC-022780, TC-022782..TC-022783, TC-022789..TC-022793, TC-022796..TC-022808, TC-022812, TC-022814..TC-022821, TC-022823..TC-022826, TC-022828..TC-022829, TC-022834..TC-022837, TC-022840..TC-022850, TC-022853..TC-022854, TC-022856..TC-022858, TC-022860..TC-022863, TC-022865..TC-022866, TC-022872..TC-022875, TC-022878..TC-022889, TC-022892..TC-022893, TC-022895..TC-022897, TC-022899..TC-022902, TC-022904..TC-022905, TC-022910..TC-022913, TC-022916..TC-022927, TC-022930..TC-022931, TC-022933..TC-022943, TC-022945, TC-022947..TC-022968, TC-022970..TC-022988, TC-022990..TC-023008 ([BR sheet](<wex_otr_fleet_fleet/Defect_Report.md>))<br>• `wright_express_fleet` - 251 TC / 347 TD: TC-021081, TC-021083..TC-021086, TC-021088..TC-021089, TC-021095..TC-021100, TC-021104..TC-021110, TC-021114, TC-021116..TC-021123, TC-021125..TC-021128, TC-021130..TC-021131, TC-021136..TC-021139, TC-021143..TC-021147, TC-021151, TC-021153..TC-021154, TC-021156..TC-021159, TC-021161..TC-021162, TC-021168..TC-021171, TC-021174..TC-021178, TC-021182, TC-021184..TC-021185, TC-021187..TC-021190, TC-021192..TC-021193, TC-021198..TC-021201, TC-021204..TC-021208, TC-021211..TC-021212, TC-021214..TC-021215, TC-021217..TC-021220, TC-021222..TC-021223, TC-021229..TC-021232, TC-021235..TC-021240, TC-021243..TC-021244, TC-021246..TC-021247, TC-021249..TC-021252, TC-021254..TC-021255, TC-021260..TC-021263, TC-021266..TC-021270, TC-021273..TC-021274, TC-021276..TC-021277, TC-021279..TC-021282, TC-021284..TC-021285, TC-021290..TC-021293, TC-021296..TC-021301, TC-021304..TC-021305, TC-021307..TC-021318, TC-021320, TC-021322..TC-021333, TC-021335..TC-021342, TC-021344, TC-021346..TC-021363, TC-021365..TC-021391, TC-021393..TC-021398, TC-021400..TC-021403, TC-021405..TC-021424, TC-021432 ([BR sheet](<wright_express_fleet/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-007` · High

</td>
<td align="left" valign="top">

**The Segment Length of Segment 100 must equal the length of every transmitted field, including Segment Type and Segment Length, plus one Field Separator after each field; empty fields still count their separator.**<br><br>**Why this is a defect:** 2026-5 defines Segment Length as the length of all data elements plus all Field Separators, including the Segment Type length, and requires a separator even for fields that are not populated.<br><br>**Effect:** The host reads the segment boundary from this value; a wrong length makes the message structurally invalid and the request may be rejected or misparsed.<br><br>**Fix:** Recompute Segment Length from the fields as sent: add each field's length plus one separator per field, including Segment Type, Segment Length and empty fields, and write it as three digits.<br><br>**Review:** ❌ confirmed - Segment 100 Segment Length excludes the Field Separators that Element 84 (p.406) and the Segment 100 table (p.223) count.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.406 (13-66)**, 13.2 Element 84 Segment Length: "This figure is calculated using the lengths of all data elements in the segment plus all Field Separators/Product Data Field Delimiters related to those elements." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=406>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "Identifies the data segment's length, including Segment Type's length and Field Separators." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=223>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "only three fields should be transmitted with the third field followed by a Field Separator. The following table illustrates the layout of the Standard Message Data Segment: Note: All fields are separated by a Field Separator. When a field is not populated, still send the Field Separator." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=223>)

</td>
<td align="left" valign="top">

**BR `visa_credit`**<br>**Worked example - TC-000666** (BR2_TS1_TC2) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-000666.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/visa_credit/test_data/TD-TC-000666.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "121",  // ❌ ACTUAL "121" → ✅ EXPECTED: 139  [D-MSG-007]
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "4573946724549152",
      "CardDiscretionaryBlockData": "270220186604409",
      "EncryptedPINBlockData": "AB9A851361B9554A294729F32D6713236A36",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "006661",
      "ApprovalNumber": "CTVA7K",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "042",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "294",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000031010950580000080009A032601289C01099F02060000000015039F03060000000000019F0607A00000000310109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26085F7110D58ED6EAE19F2701809F3303E0F0C89F34035E03029F3501229F36024D3D9F3704D3F2FD049F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

**What is wrong:** Step 1 **Standard Message Data Segment → SegmentLength**<br>• **Actual** = `121` ❌<br>• **Expected** = 139 ✅<br>• **Corrected value** = `139`<br>• **Note**: fields+separators=139; field data only=122<br><br>**Check by hand:** [TD-TC-000666.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/visa_credit/test_data/TD-TC-000666.json>) → `/EMV Financial Transaction Request/Standard Message Data Segment/SegmentLength` → [PDF p.406](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=406>)

</td>
</tr>
</tbody>
</table>

---

## Defect 4: Approval Number sent on an original purchase request

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Test cases / test data included</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Description</th>
<th align="left" valign="top">Example test data</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**78 of 99 BRs; 9,692 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 9,692 · `needs_client_input` 6,916 · `requires_review` 9,692 · `blocked_verification` 358<br>• `a_toda_hora_banco_popular_debit` - 91 TC / 94 TD: TC-012326..TC-012328, TC-012330..TC-012334, TC-012336..TC-012337, TC-012344..TC-012362, TC-012365, TC-012367..TC-012368, TC-012371..TC-012373, TC-012375..TC-012379, TC-012381..TC-012382, TC-012389..TC-012404, TC-012406..TC-012407, TC-012409..TC-012412, TC-012414..TC-012418, TC-012420..TC-012421, TC-012428..TC-012444, TC-012446..TC-012447, TC-012449 ([BR sheet](<a_toda_hora_banco_popular_debit/Defect_Report.md>))<br>• `a_toda_hora_banco_popular_ebt` - 105 TC / 109 TD: TC-012621..TC-012622, TC-012624..TC-012626, TC-012628..TC-012629, TC-012633..TC-012637, TC-012639..TC-012651, TC-012654, TC-012656..TC-012657, TC-012662..TC-012663, TC-012665..TC-012667, TC-012669..TC-012670, TC-012674..TC-012677, TC-012679..TC-012689, TC-012691..TC-012692, TC-012694..TC-012696, TC-012698..TC-012700, TC-012702..TC-012703, TC-012707..TC-012710, TC-012712..TC-012723, TC-012725..TC-012726, TC-012728..TC-012730, TC-012732..TC-012734, TC-012736..TC-012737, TC-012741..TC-012744, TC-012746..TC-012757, TC-012759..TC-012760, TC-012762 ([BR sheet](<a_toda_hora_banco_popular_ebt/Defect_Report.md>))<br>• `a_toda_hora_global_debit` - 91 TC / 94 TD: TC-019300..TC-019302, TC-019304..TC-019308, TC-019310..TC-019311, TC-019318..TC-019336, TC-019339, TC-019341..TC-019342, TC-019345..TC-019347, TC-019349..TC-019353, TC-019355..TC-019356, TC-019363..TC-019378, TC-019380..TC-019381, TC-019383..TC-019386, TC-019388..TC-019392, TC-019394..TC-019395, TC-019402..TC-019418, TC-019420..TC-019421, TC-019423 ([BR sheet](<a_toda_hora_global_debit/Defect_Report.md>))<br>• `a_toda_hora_global_ebt` - 105 TC / 109 TD: TC-019595..TC-019596, TC-019598..TC-019600, TC-019602..TC-019603, TC-019607..TC-019611, TC-019613..TC-019625, TC-019628, TC-019630..TC-019631, TC-019636..TC-019637, TC-019639..TC-019641, TC-019643..TC-019644, TC-019648..TC-019651, TC-019653..TC-019663, TC-019665..TC-019666, TC-019668..TC-019670, TC-019672..TC-019674, TC-019676..TC-019677, TC-019681..TC-019684, TC-019686..TC-019697, TC-019699..TC-019700, TC-019702..TC-019704, TC-019706..TC-019708, TC-019710..TC-019711, TC-019715..TC-019718, TC-019720..TC-019731, TC-019733..TC-019734, TC-019736 ([BR sheet](<a_toda_hora_global_ebt/Defect_Report.md>))<br>• `accel_debit` - 207 TC / 214 TD: TC-007095..TC-007097, TC-007099..TC-007103, TC-007105..TC-007106, TC-007113..TC-007117, TC-007119..TC-007133, TC-007136, TC-007138..TC-007139, TC-007146, TC-007149..TC-007151, TC-007153..TC-007157, TC-007159..TC-007160, TC-007167..TC-007169, TC-007171..TC-007183, TC-007186, TC-007188..TC-007191, TC-007193..TC-007197, TC-007199..TC-007200, TC-007207..TC-007222, TC-007225, TC-007227..TC-007230, TC-007232..TC-007236, TC-007238..TC-007239, TC-007246..TC-007261, TC-007263..TC-007264, TC-007266..TC-007269, TC-007271..TC-007275, TC-007277..TC-007278, TC-007285..TC-007300, TC-007302..TC-007303, TC-007305..TC-007308, TC-007310..TC-007314, TC-007316..TC-007317, TC-007324..TC-007339, TC-007342, TC-007344..TC-007347, TC-007349..TC-007353, TC-007355..TC-007356, TC-007363..TC-007379, TC-007381..TC-007382, TC-007384, TC-007583 ([BR sheet](<accel_debit/Defect_Report.md>))<br>• `acormida_bp_paypoint_fleet` - 85 TC / 85 TD: TC-010085..TC-010086, TC-010088..TC-010091, TC-010093..TC-010094, TC-010100..TC-010104, TC-010107..TC-010113, TC-010117, TC-010119..TC-010120, TC-010126..TC-010127, TC-010129..TC-010132, TC-010134..TC-010135, TC-010140..TC-010143, TC-010146..TC-010150, TC-010153..TC-010154, TC-010156..TC-010158, TC-010160..TC-010163, TC-010165..TC-010166, TC-010172..TC-010175, TC-010178..TC-010183, TC-010186..TC-010187, TC-010189..TC-010191, TC-010193..TC-010196, TC-010198..TC-010199, TC-010204..TC-010207, TC-010210..TC-010215, TC-010218..TC-010219, TC-010221 ([BR sheet](<acormida_bp_paypoint_fleet/Defect_Report.md>))<br>• `acs_direct_ebt` - 105 TC / 109 TD: TC-022446..TC-022447, TC-022449..TC-022451, TC-022453..TC-022454, TC-022458..TC-022462, TC-022464..TC-022476, TC-022479, TC-022481..TC-022482, TC-022487..TC-022488, TC-022490..TC-022492, TC-022494..TC-022495, TC-022499..TC-022502, TC-022504..TC-022514, TC-022516..TC-022517, TC-022519..TC-022521, TC-022523..TC-022525, TC-022527..TC-022528, TC-022532..TC-022535, TC-022537..TC-022548, TC-022550..TC-022551, TC-022553..TC-022555, TC-022557..TC-022559, TC-022561..TC-022562, TC-022566..TC-022569, TC-022571..TC-022582, TC-022584..TC-022585, TC-022587 ([BR sheet](<acs_direct_ebt/Defect_Report.md>))<br>• `acs_wic_ebt` - 96 TC / 100 TD: TC-023200, TC-023202..TC-023204, TC-023206..TC-023207, TC-023211..TC-023227, TC-023230, TC-023232..TC-023233, TC-023236, TC-023238..TC-023240, TC-023242..TC-023243, TC-023247..TC-023260, TC-023262..TC-023263, TC-023265..TC-023266, TC-023268..TC-023270, TC-023272..TC-023273, TC-023277..TC-023291, TC-023293..TC-023294, TC-023296..TC-023297, TC-023299..TC-023301, TC-023303..TC-023304, TC-023308..TC-023321, TC-023323..TC-023324, TC-023326 ([BR sheet](<acs_wic_ebt/Defect_Report.md>))<br>• `alliance_data_systems_proprietary` - 176 TC / 177 TD: TC-024601..TC-024602, TC-024604..TC-024606, TC-024608..TC-024609, TC-024613..TC-024616, TC-024618..TC-024627, TC-024631, TC-024633..TC-024635, TC-024637..TC-024639, TC-024641..TC-024642, TC-024646..TC-024648, TC-024650..TC-024659, TC-024663, TC-024665..TC-024667, TC-024669..TC-024671, TC-024673..TC-024674, TC-024678..TC-024693, TC-024697, TC-024699, TC-024702..TC-024703, TC-024705..TC-024707, TC-024709..TC-024710, TC-024714..TC-024726, TC-024729..TC-024730, TC-024732..TC-024734, TC-024736..TC-024738, TC-024740..TC-024741, TC-024745..TC-024758, TC-024761..TC-024762, TC-024764..TC-024766, TC-024768..TC-024770, TC-024772..TC-024773, TC-024777..TC-024789, TC-024792..TC-024793, TC-024795..TC-024797, TC-024799..TC-024801, TC-024803..TC-024804, TC-024808..TC-024821, TC-024824..TC-024825, TC-024827..TC-024838, TC-025006 ([BR sheet](<alliance_data_systems_proprietary/Defect_Report.md>))<br>• `american_express_credit` - 294 TC / 296 TD: TC-000001..TC-000082, TC-000084..TC-000087, TC-000089..TC-000090, TC-000096..TC-000117, TC-000119..TC-000120, TC-000124, TC-000132, TC-000134..TC-000137, TC-000139..TC-000140, TC-000146..TC-000164, TC-000166..TC-000167, TC-000171, TC-000173..TC-000176, TC-000178..TC-000179, TC-000185..TC-000203, TC-000205..TC-000206, TC-000210, TC-000212..TC-000215, TC-000217..TC-000218, TC-000224..TC-000242, TC-000244..TC-000245, TC-000249, TC-000251..TC-000254, TC-000256..TC-000257, TC-000263..TC-000280, TC-000282..TC-000283, TC-000287, TC-000289..TC-000292, TC-000294..TC-000295, TC-000301..TC-000306, TC-000308..TC-000320, TC-000322..TC-000323, TC-000327..TC-000346, TC-000577..TC-000578, TC-000580..TC-000584, TC-000586..TC-000589, TC-000592, TC-000594..TC-000595, TC-000598, TC-000600..TC-000601, TC-000604, TC-000606, TC-000656..TC-000657, TC-000663 ([BR sheet](<american_express_credit/Defect_Report.md>))<br>• `bank_of_america_deluxe_ebt` - 105 TC / 109 TD: TC-016784..TC-016785, TC-016787..TC-016789, TC-016791..TC-016792, TC-016796..TC-016800, TC-016802..TC-016814, TC-016817, TC-016819..TC-016820, TC-016825..TC-016826, TC-016828..TC-016830, TC-016832..TC-016833, TC-016837..TC-016840, TC-016842..TC-016852, TC-016854..TC-016855, TC-016857..TC-016859, TC-016861..TC-016863, TC-016865..TC-016866, TC-016870..TC-016873, TC-016875..TC-016886, TC-016888..TC-016889, TC-016891..TC-016893, TC-016895..TC-016897, TC-016899..TC-016900, TC-016904..TC-016907, TC-016909..TC-016920, TC-016922..TC-016923, TC-016925 ([BR sheet](<bank_of_america_deluxe_ebt/Defect_Report.md>))<br>• `bank_of_america_direct_debit` - 91 TC / 94 TD: TC-014410..TC-014412, TC-014414..TC-014418, TC-014420..TC-014421, TC-014428..TC-014446, TC-014449, TC-014451..TC-014452, TC-014455..TC-014457, TC-014459..TC-014463, TC-014465..TC-014466, TC-014473..TC-014488, TC-014490..TC-014491, TC-014493..TC-014496, TC-014498..TC-014502, TC-014504..TC-014505, TC-014512..TC-014528, TC-014530..TC-014531, TC-014533 ([BR sheet](<bank_of_america_direct_debit/Defect_Report.md>))<br>• `bank_of_america_paypoint_debit` - 91 TC / 94 TD: TC-013820..TC-013822, TC-013824..TC-013828, TC-013830..TC-013831, TC-013838..TC-013856, TC-013859, TC-013861..TC-013862, TC-013865..TC-013867, TC-013869..TC-013873, TC-013875..TC-013876, TC-013883..TC-013898, TC-013900..TC-013901, TC-013903..TC-013906, TC-013908..TC-013912, TC-013914..TC-013915, TC-013922..TC-013938, TC-013940..TC-013941, TC-013943 ([BR sheet](<bank_of_america_paypoint_debit/Defect_Report.md>))<br>• `buycheck_check` - 65 TC / 65 TD: TC-022631, TC-022633..TC-022635, TC-022637..TC-022638, TC-022643..TC-022651, TC-022655, TC-022657..TC-022658, TC-022666, TC-022668..TC-022670, TC-022672..TC-022673, TC-022678..TC-022683, TC-022686..TC-022687, TC-022689..TC-022690, TC-022692..TC-022694, TC-022696..TC-022697, TC-022702..TC-022708, TC-022711..TC-022712, TC-022714..TC-022715, TC-022717..TC-022719, TC-022721..TC-022722, TC-022727..TC-022733, TC-022736..TC-022737, TC-022739 ([BR sheet](<buycheck_check/Defect_Report.md>))<br>• `buypass_fleet` - 81 TC / 81 TD: TC-006140, TC-006142..TC-006145, TC-006147..TC-006148, TC-006154..TC-006158, TC-006161..TC-006167, TC-006171, TC-006173..TC-006174, TC-006180, TC-006182..TC-006185, TC-006187..TC-006188, TC-006193..TC-006196, TC-006199..TC-006203, TC-006206..TC-006207, TC-006209..TC-006210, TC-006212..TC-006215, TC-006217..TC-006218, TC-006224..TC-006227, TC-006230..TC-006235, TC-006238..TC-006239, TC-006241..TC-006242, TC-006244..TC-006247, TC-006249..TC-006250, TC-006255..TC-006258, TC-006261..TC-006266, TC-006269..TC-006270, TC-006272 ([BR sheet](<buypass_fleet/Defect_Report.md>))<br>• `car_care_proprietary` - 168 TC / 169 TD: TC-012806, TC-012808..TC-012810, TC-012812..TC-012813, TC-012817..TC-012820, TC-012822..TC-012831, TC-012835, TC-012837..TC-012838, TC-012840..TC-012842, TC-012844..TC-012845, TC-012849..TC-012851, TC-012853..TC-012862, TC-012866, TC-012868..TC-012869, TC-012871..TC-012873, TC-012875..TC-012876, TC-012880..TC-012895, TC-012899, TC-012901, TC-012904, TC-012906..TC-012908, TC-012910..TC-012911, TC-012915..TC-012927, TC-012930..TC-012931, TC-012933..TC-012934, TC-012936..TC-012938, TC-012940..TC-012941, TC-012945..TC-012958, TC-012961..TC-012962, TC-012964..TC-012965, TC-012967..TC-012969, TC-012971..TC-012972, TC-012976..TC-012988, TC-012991..TC-012992, TC-012994..TC-012995, TC-012997..TC-012999, TC-013001..TC-013002, TC-013006..TC-013019, TC-013022..TC-013023, TC-013025..TC-013035, TC-013183 ([BR sheet](<car_care_proprietary/Defect_Report.md>))<br>• `cardlock_bp_paypoint_fleet` - 85 TC / 85 TD: TC-009872..TC-009873, TC-009875..TC-009878, TC-009880..TC-009881, TC-009887..TC-009891, TC-009894..TC-009900, TC-009904, TC-009906..TC-009907, TC-009913..TC-009914, TC-009916..TC-009919, TC-009921..TC-009922, TC-009927..TC-009930, TC-009933..TC-009937, TC-009940..TC-009941, TC-009943..TC-009945, TC-009947..TC-009950, TC-009952..TC-009953, TC-009959..TC-009962, TC-009965..TC-009970, TC-009973..TC-009974, TC-009976..TC-009978, TC-009980..TC-009983, TC-009985..TC-009986, TC-009991..TC-009994, TC-009997..TC-010002, TC-010005..TC-010006, TC-010008 ([BR sheet](<cardlock_bp_paypoint_fleet/Defect_Report.md>))<br>• `certegy_check` - 66 TC / 66 TD: TC-005312, TC-005314..TC-005316, TC-005318..TC-005319, TC-005324..TC-005332, TC-005335..TC-005336, TC-005338..TC-005339, TC-005347, TC-005349..TC-005351, TC-005353..TC-005354, TC-005359..TC-005364, TC-005367..TC-005368, TC-005370..TC-005371, TC-005373..TC-005375, TC-005377..TC-005378, TC-005383..TC-005389, TC-005392..TC-005393, TC-005395..TC-005396, TC-005398..TC-005400, TC-005402..TC-005403, TC-005408..TC-005414, TC-005417..TC-005418, TC-005420 ([BR sheet](<certegy_check/Defect_Report.md>))<br>• `citi_proprietary` - 176 TC / 177 TD: TC-010298..TC-010299, TC-010301..TC-010303, TC-010305..TC-010306, TC-010310..TC-010313, TC-010315..TC-010324, TC-010328, TC-010330..TC-010332, TC-010334..TC-010336, TC-010338..TC-010339, TC-010343..TC-010345, TC-010347..TC-010356, TC-010360, TC-010362..TC-010364, TC-010366..TC-010368, TC-010370..TC-010371, TC-010375..TC-010390, TC-010394, TC-010396, TC-010399..TC-010400, TC-010402..TC-010404, TC-010406..TC-010407, TC-010411..TC-010423, TC-010426..TC-010427, TC-010429..TC-010431, TC-010433..TC-010435, TC-010437..TC-010438, TC-010442..TC-010455, TC-010458..TC-010459, TC-010461..TC-010463, TC-010465..TC-010467, TC-010469..TC-010470, TC-010474..TC-010486, TC-010489..TC-010490, TC-010492..TC-010494, TC-010496..TC-010498, TC-010500..TC-010501, TC-010505..TC-010518, TC-010521..TC-010522, TC-010524..TC-010535, TC-010703 ([BR sheet](<citi_proprietary/Defect_Report.md>))<br>• `comdata_corporation_proprietary` - 176 TC / 177 TD: TC-023755..TC-023756, TC-023758..TC-023760, TC-023762..TC-023763, TC-023767..TC-023770, TC-023772..TC-023781, TC-023785, TC-023787..TC-023789, TC-023791..TC-023793, TC-023795..TC-023796, TC-023800..TC-023802, TC-023804..TC-023813, TC-023817, TC-023819..TC-023821, TC-023823..TC-023825, TC-023827..TC-023828, TC-023832..TC-023847, TC-023851, TC-023853, TC-023856..TC-023857, TC-023859..TC-023861, TC-023863..TC-023864, TC-023868..TC-023880, TC-023883..TC-023884, TC-023886..TC-023888, TC-023890..TC-023892, TC-023894..TC-023895, TC-023899..TC-023912, TC-023915..TC-023916, TC-023918..TC-023920, TC-023922..TC-023924, TC-023926..TC-023927, TC-023931..TC-023943, TC-023946..TC-023947, TC-023949..TC-023951, TC-023953..TC-023955, TC-023957..TC-023958, TC-023962..TC-023975, TC-023978..TC-023979, TC-023981..TC-023992, TC-024160 ([BR sheet](<comdata_corporation_proprietary/Defect_Report.md>))<br>• `connectpay_debit` - 91 TC / 94 TD: TC-014705..TC-014707, TC-014709..TC-014713, TC-014715..TC-014716, TC-014723..TC-014741, TC-014744, TC-014746..TC-014747, TC-014750..TC-014752, TC-014754..TC-014758, TC-014760..TC-014761, TC-014768..TC-014783, TC-014785..TC-014786, TC-014788..TC-014791, TC-014793..TC-014797, TC-014799..TC-014800, TC-014807..TC-014823, TC-014825..TC-014826, TC-014828 ([BR sheet](<connectpay_debit/Defect_Report.md>))<br>• `credit_union_24_fid_debit` - 91 TC / 94 TD: TC-020520..TC-020522, TC-020524..TC-020528, TC-020530..TC-020531, TC-020538..TC-020556, TC-020559, TC-020561..TC-020562, TC-020565..TC-020567, TC-020569..TC-020573, TC-020575..TC-020576, TC-020583..TC-020598, TC-020600..TC-020601, TC-020603..TC-020606, TC-020608..TC-020612, TC-020614..TC-020615, TC-020622..TC-020638, TC-020640..TC-020641, TC-020643 ([BR sheet](<credit_union_24_fid_debit/Defect_Report.md>))<br>• `deluxe_ebt` - 105 TC / 109 TD: TC-018930..TC-018931, TC-018933..TC-018935, TC-018937..TC-018938, TC-018942..TC-018946, TC-018948..TC-018960, TC-018963, TC-018965..TC-018966, TC-018971..TC-018972, TC-018974..TC-018976, TC-018978..TC-018979, TC-018983..TC-018986, TC-018988..TC-018998, TC-019000..TC-019001, TC-019003..TC-019005, TC-019007..TC-019009, TC-019011..TC-019012, TC-019016..TC-019019, TC-019021..TC-019032, TC-019034..TC-019035, TC-019037..TC-019039, TC-019041..TC-019043, TC-019045..TC-019046, TC-019050..TC-019053, TC-019055..TC-019066, TC-019068..TC-019069, TC-019071 ([BR sheet](<deluxe_ebt/Defect_Report.md>))<br>• `discover_network_credit` - 275 TC / 277 TD: TC-002695, TC-002697..TC-002700, TC-002702..TC-002703, TC-002709..TC-002715, TC-002717..TC-002729, TC-002731..TC-002733, TC-002737, TC-002739..TC-002742, TC-002744..TC-002745, TC-002751..TC-002756, TC-002758..TC-002770, TC-002772..TC-002774, TC-002778, TC-002780..TC-002783, TC-002785..TC-002786, TC-002792..TC-002813, TC-002815..TC-002817, TC-002821, TC-002832, TC-002834..TC-002837, TC-002839..TC-002840, TC-002846..TC-002864, TC-002866..TC-002868, TC-002872, TC-002874..TC-002877, TC-002879..TC-002880, TC-002886..TC-002904, TC-002906..TC-002908, TC-002912, TC-002914..TC-002917, TC-002919..TC-002920, TC-002926..TC-002944, TC-002946..TC-002948, TC-002952, TC-002954..TC-002957, TC-002959..TC-002960, TC-002966..TC-002983, TC-002985..TC-002987, TC-002989, TC-002992, TC-002994..TC-002997, TC-002999..TC-003000, TC-003006..TC-003011, TC-003013..TC-003025, TC-003027..TC-003029, TC-003033..TC-003052, TC-003283, TC-003286, TC-003288..TC-003289, TC-003292, TC-003294..TC-003295, TC-003298, TC-003300..TC-003301, TC-003304, TC-003306..TC-003307, TC-003310, TC-003312, TC-003362..TC-003363, TC-003369 ([BR sheet](<discover_network_credit/Defect_Report.md>))<br>• `eca_telecheck_debit_proprietary` - 176 TC / 177 TD: TC-011510..TC-011511, TC-011513..TC-011515, TC-011517..TC-011518, TC-011522..TC-011525, TC-011527..TC-011536, TC-011540, TC-011542..TC-011544, TC-011546..TC-011548, TC-011550..TC-011551, TC-011555..TC-011557, TC-011559..TC-011568, TC-011572, TC-011574..TC-011576, TC-011578..TC-011580, TC-011582..TC-011583, TC-011587..TC-011602, TC-011606, TC-011608, TC-011611..TC-011612, TC-011614..TC-011616, TC-011618..TC-011619, TC-011623..TC-011635, TC-011638..TC-011639, TC-011641..TC-011643, TC-011645..TC-011647, TC-011649..TC-011650, TC-011654..TC-011667, TC-011670..TC-011671, TC-011673..TC-011675, TC-011677..TC-011679, TC-011681..TC-011682, TC-011686..TC-011698, TC-011701..TC-011702, TC-011704..TC-011706, TC-011708..TC-011710, TC-011712..TC-011713, TC-011717..TC-011730, TC-011733..TC-011734, TC-011736..TC-011747, TC-011915 ([BR sheet](<eca_telecheck_debit_proprietary/Defect_Report.md>))<br>• `eds_ebt` - 105 TC / 109 TD: TC-023015..TC-023016, TC-023018..TC-023020, TC-023022..TC-023023, TC-023027..TC-023031, TC-023033..TC-023045, TC-023048, TC-023050..TC-023051, TC-023056..TC-023057, TC-023059..TC-023061, TC-023063..TC-023064, TC-023068..TC-023071, TC-023073..TC-023083, TC-023085..TC-023086, TC-023088..TC-023090, TC-023092..TC-023094, TC-023096..TC-023097, TC-023101..TC-023104, TC-023106..TC-023117, TC-023119..TC-023120, TC-023122..TC-023124, TC-023126..TC-023128, TC-023130..TC-023131, TC-023135..TC-023138, TC-023140..TC-023151, TC-023153..TC-023154, TC-023156 ([BR sheet](<eds_ebt/Defect_Report.md>))<br>• `esi_loyalty_canada_stored_value` - 44 TC / 48 TD: TC-008686..TC-008695, TC-008697..TC-008706, TC-008708..TC-008730, TC-008765 ([BR sheet](<esi_loyalty_canada_stored_value/Defect_Report.md>))<br>• `everywhere_gift_card_stored_value` - 44 TC / 48 TD: TC-008952..TC-008961, TC-008963..TC-008972, TC-008974..TC-008996, TC-009031 ([BR sheet](<everywhere_gift_card_stored_value/Defect_Report.md>))<br>• `first_data_standard_gift_card_stored_value` - 44 TC / 48 TD: TC-017420..TC-017429, TC-017431..TC-017440, TC-017442..TC-017464, TC-017499 ([BR sheet](<first_data_standard_gift_card_stored_value/Defect_Report.md>))<br>• `fleet_one_fleet` - 105 TC / 109 TD: TC-025799, TC-025801..TC-025804, TC-025806..TC-025807, TC-025813..TC-025817, TC-025820..TC-025832, TC-025836, TC-025838..TC-025839, TC-025844, TC-025846..TC-025849, TC-025851..TC-025852, TC-025857..TC-025860, TC-025863..TC-025873, TC-025876..TC-025877, TC-025879..TC-025880, TC-025882..TC-025885, TC-025887..TC-025888, TC-025894..TC-025897, TC-025900..TC-025911, TC-025914..TC-025915, TC-025917..TC-025918, TC-025920..TC-025923, TC-025925..TC-025926, TC-025931..TC-025934, TC-025937..TC-025948, TC-025951..TC-025952, TC-025954 ([BR sheet](<fleet_one_fleet/Defect_Report.md>))<br>• `fleetcor2_fleet` - 85 TC / 85 TD: TC-006341..TC-006342, TC-006344..TC-006347, TC-006349..TC-006350, TC-006356..TC-006360, TC-006363..TC-006369, TC-006373, TC-006375..TC-006376, TC-006382..TC-006383, TC-006385..TC-006388, TC-006390..TC-006391, TC-006396..TC-006399, TC-006402..TC-006406, TC-006409..TC-006410, TC-006412..TC-006414, TC-006416..TC-006419, TC-006421..TC-006422, TC-006428..TC-006431, TC-006434..TC-006439, TC-006442..TC-006443, TC-006445..TC-006447, TC-006449..TC-006452, TC-006454..TC-006455, TC-006460..TC-006463, TC-006466..TC-006471, TC-006474..TC-006475, TC-006477 ([BR sheet](<fleetcor2_fleet/Defect_Report.md>))<br>• `fleetcor_fleet` - 109 TC / 113 TD: TC-008180..TC-008181, TC-008183..TC-008186, TC-008188..TC-008189, TC-008195..TC-008199, TC-008202..TC-008214, TC-008218, TC-008220..TC-008221, TC-008226..TC-008227, TC-008229..TC-008232, TC-008234..TC-008235, TC-008240..TC-008243, TC-008246..TC-008256, TC-008259..TC-008260, TC-008262..TC-008264, TC-008266..TC-008269, TC-008271..TC-008272, TC-008278..TC-008281, TC-008284..TC-008295, TC-008298..TC-008299, TC-008301..TC-008303, TC-008305..TC-008308, TC-008310..TC-008311, TC-008316..TC-008319, TC-008322..TC-008333, TC-008336..TC-008337, TC-008339 ([BR sheet](<fleetcor_fleet/Defect_Report.md>))<br>• `gascard_fleet` - 81 TC / 81 TD: TC-021435, TC-021437..TC-021440, TC-021442..TC-021443, TC-021449..TC-021453, TC-021456..TC-021462, TC-021466, TC-021468..TC-021469, TC-021475, TC-021477..TC-021480, TC-021482..TC-021483, TC-021488..TC-021491, TC-021494..TC-021498, TC-021501..TC-021502, TC-021504..TC-021505, TC-021507..TC-021510, TC-021512..TC-021513, TC-021519..TC-021522, TC-021525..TC-021530, TC-021533..TC-021534, TC-021536..TC-021537, TC-021539..TC-021542, TC-021544..TC-021545, TC-021550..TC-021553, TC-021556..TC-021561, TC-021564..TC-021565, TC-021567 ([BR sheet](<gascard_fleet/Defect_Report.md>))<br>• `hrs_stored_value` - 44 TC / 48 TD: TC-016333..TC-016342, TC-016344..TC-016353, TC-016355..TC-016377, TC-016412 ([BR sheet](<hrs_stored_value/Defect_Report.md>))<br>• `hsbc_direct_proprietary` - 176 TC / 177 TD: TC-011918..TC-011919, TC-011921..TC-011923, TC-011925..TC-011926, TC-011930..TC-011933, TC-011935..TC-011944, TC-011948, TC-011950..TC-011952, TC-011954..TC-011956, TC-011958..TC-011959, TC-011963..TC-011965, TC-011967..TC-011976, TC-011980, TC-011982..TC-011984, TC-011986..TC-011988, TC-011990..TC-011991, TC-011995..TC-012010, TC-012014, TC-012016, TC-012019..TC-012020, TC-012022..TC-012024, TC-012026..TC-012027, TC-012031..TC-012043, TC-012046..TC-012047, TC-012049..TC-012051, TC-012053..TC-012055, TC-012057..TC-012058, TC-012062..TC-012075, TC-012078..TC-012079, TC-012081..TC-012083, TC-012085..TC-012087, TC-012089..TC-012090, TC-012094..TC-012106, TC-012109..TC-012110, TC-012112..TC-012114, TC-012116..TC-012118, TC-012120..TC-012121, TC-012125..TC-012138, TC-012141..TC-012142, TC-012144..TC-012155, TC-012323 ([BR sheet](<hsbc_direct_proprietary/Defect_Report.md>))<br>• `hsbc_paypoint_proprietary` - 176 TC / 177 TD: TC-017686..TC-017687, TC-017689..TC-017691, TC-017693..TC-017694, TC-017698..TC-017701, TC-017703..TC-017712, TC-017716, TC-017718..TC-017720, TC-017722..TC-017724, TC-017726..TC-017727, TC-017731..TC-017733, TC-017735..TC-017744, TC-017748, TC-017750..TC-017752, TC-017754..TC-017756, TC-017758..TC-017759, TC-017763..TC-017778, TC-017782, TC-017784, TC-017787..TC-017788, TC-017790..TC-017792, TC-017794..TC-017795, TC-017799..TC-017811, TC-017814..TC-017815, TC-017817..TC-017819, TC-017821..TC-017823, TC-017825..TC-017826, TC-017830..TC-017843, TC-017846..TC-017847, TC-017849..TC-017851, TC-017853..TC-017855, TC-017857..TC-017858, TC-017862..TC-017874, TC-017877..TC-017878, TC-017880..TC-017882, TC-017884..TC-017886, TC-017888..TC-017889, TC-017893..TC-017906, TC-017909..TC-017910, TC-017912..TC-017923, TC-018091 ([BR sheet](<hsbc_paypoint_proprietary/Defect_Report.md>))<br>• `incomm_stored_value` - 44 TC / 48 TD: TC-006554..TC-006563, TC-006565..TC-006574, TC-006576..TC-006598, TC-006633 ([BR sheet](<incomm_stored_value/Defect_Report.md>))<br>• `interlink_debit` - 200 TC / 206 TD: TC-015704..TC-015743, TC-015745..TC-015748, TC-015751..TC-015786, TC-015788..TC-015793, TC-015795..TC-015799, TC-015801..TC-015802, TC-015809..TC-015824, TC-015827, TC-015829..TC-015832, TC-015834..TC-015838, TC-015840..TC-015841, TC-015848..TC-015863, TC-015865..TC-015866, TC-015868..TC-015871, TC-015873..TC-015877, TC-015879..TC-015880, TC-015887..TC-015902, TC-015904..TC-015905, TC-015907..TC-015910, TC-015912..TC-015916, TC-015918..TC-015919, TC-015926..TC-015942, TC-015944..TC-015945, TC-015947, TC-016151 ([BR sheet](<interlink_debit/Defect_Report.md>))<br>• `jeanie_direct_debit` - 91 TC / 94 TD: TC-026027..TC-026029, TC-026031..TC-026035, TC-026037..TC-026038, TC-026045..TC-026063, TC-026066, TC-026068..TC-026069, TC-026072..TC-026074, TC-026076..TC-026080, TC-026082..TC-026083, TC-026090..TC-026105, TC-026107..TC-026108, TC-026110..TC-026113, TC-026115..TC-026119, TC-026121..TC-026122, TC-026129..TC-026145, TC-026147..TC-026148, TC-026150 ([BR sheet](<jeanie_direct_debit/Defect_Report.md>))<br>• `kentucky_ebt` - 96 TC / 100 TD: TC-021851, TC-021853..TC-021855, TC-021857..TC-021858, TC-021862..TC-021878, TC-021881, TC-021883..TC-021884, TC-021887, TC-021889..TC-021891, TC-021893..TC-021894, TC-021898..TC-021911, TC-021913..TC-021914, TC-021916..TC-021917, TC-021919..TC-021921, TC-021923..TC-021924, TC-021928..TC-021942, TC-021944..TC-021945, TC-021947..TC-021948, TC-021950..TC-021952, TC-021954..TC-021955, TC-021959..TC-021972, TC-021974..TC-021975, TC-021977 ([BR sheet](<kentucky_ebt/Defect_Report.md>))<br>• `lml_check_service_check` - 65 TC / 65 TD: TC-024458, TC-024460..TC-024462, TC-024464..TC-024465, TC-024470..TC-024478, TC-024482, TC-024484..TC-024485, TC-024493, TC-024495..TC-024497, TC-024499..TC-024500, TC-024505..TC-024510, TC-024513..TC-024514, TC-024516..TC-024517, TC-024519..TC-024521, TC-024523..TC-024524, TC-024529..TC-024535, TC-024538..TC-024539, TC-024541..TC-024542, TC-024544..TC-024546, TC-024548..TC-024549, TC-024554..TC-024560, TC-024563..TC-024564, TC-024566 ([BR sheet](<lml_check_service_check/Defect_Report.md>))<br>• `lockheed_martin_ins_ebt` - 105 TC / 109 TD: TC-020335..TC-020336, TC-020338..TC-020340, TC-020342..TC-020343, TC-020347..TC-020351, TC-020353..TC-020365, TC-020368, TC-020370..TC-020371, TC-020376..TC-020377, TC-020379..TC-020381, TC-020383..TC-020384, TC-020388..TC-020391, TC-020393..TC-020403, TC-020405..TC-020406, TC-020408..TC-020410, TC-020412..TC-020414, TC-020416..TC-020417, TC-020421..TC-020424, TC-020426..TC-020437, TC-020439..TC-020440, TC-020442..TC-020444, TC-020446..TC-020448, TC-020450..TC-020451, TC-020455..TC-020458, TC-020460..TC-020471, TC-020473..TC-020474, TC-020476 ([BR sheet](<lockheed_martin_ins_ebt/Defect_Report.md>))<br>• `maestro_direct_debit` - 206 TC / 212 TD: TC-013186..TC-013226, TC-013228..TC-013231, TC-013234..TC-013270, TC-013272..TC-013277, TC-013279..TC-013283, TC-013285..TC-013286, TC-013293..TC-013309, TC-013312, TC-013314..TC-013317, TC-013319..TC-013323, TC-013325..TC-013326, TC-013333..TC-013349, TC-013351..TC-013352, TC-013354..TC-013357, TC-013359..TC-013363, TC-013365..TC-013366, TC-013373..TC-013389, TC-013391..TC-013392, TC-013394..TC-013397, TC-013399..TC-013403, TC-013405..TC-013406, TC-013413..TC-013430, TC-013432..TC-013433, TC-013435, TC-013633 ([BR sheet](<maestro_direct_debit/Defect_Report.md>))<br>• `mastercard_credit` - 312 TC / 314 TD: TC-001415..TC-001500, TC-001502..TC-001505, TC-001507..TC-001510, TC-001516..TC-001535, TC-001538..TC-001540, TC-001544, TC-001560, TC-001570, TC-001572..TC-001575, TC-001577..TC-001580, TC-001586..TC-001602, TC-001605..TC-001607, TC-001611, TC-001613..TC-001616, TC-001618..TC-001621, TC-001627..TC-001643, TC-001646..TC-001648, TC-001652, TC-001654..TC-001657, TC-001659..TC-001662, TC-001668..TC-001684, TC-001687..TC-001689, TC-001693..TC-001694, TC-001696..TC-001699, TC-001701..TC-001704, TC-001710..TC-001731, TC-001733..TC-001735, TC-001739, TC-001741..TC-001744, TC-001746..TC-001749, TC-001755..TC-001760, TC-001762..TC-001772, TC-001775..TC-001777, TC-001781..TC-001800, TC-002031..TC-002032, TC-002034..TC-002038, TC-002040..TC-002043, TC-002046, TC-002048..TC-002049, TC-002052, TC-002054..TC-002055, TC-002058, TC-002060, TC-002110..TC-002111, TC-002115 ([BR sheet](<mastercard_credit/Defect_Report.md>))<br>• `mastercard_fleet` - 244 TC / 251 TD: TC-002121, TC-002123..TC-002126, TC-002128..TC-002131, TC-002138..TC-002145, TC-002149..TC-002160, TC-002163..TC-002165, TC-002169, TC-002171..TC-002174, TC-002176..TC-002179, TC-002185..TC-002191, TC-002195..TC-002206, TC-002209..TC-002211, TC-002215, TC-002217..TC-002220, TC-002222..TC-002225, TC-002232..TC-002239, TC-002242..TC-002255, TC-002258..TC-002260, TC-002264, TC-002280, TC-002289, TC-002294, TC-002296..TC-002299, TC-002301..TC-002304, TC-002310..TC-002316, TC-002319..TC-002330, TC-002333..TC-002335, TC-002339, TC-002341..TC-002344, TC-002346..TC-002349, TC-002356..TC-002362, TC-002365..TC-002376, TC-002379..TC-002381, TC-002385, TC-002387..TC-002390, TC-002392..TC-002395, TC-002401..TC-002407, TC-002410..TC-002421, TC-002424..TC-002426, TC-002430, TC-002432..TC-002435, TC-002437..TC-002440, TC-002446..TC-002452, TC-002455..TC-002467, TC-002470..TC-002472, TC-002600..TC-002601, TC-002606, TC-002608..TC-002609, TC-002614, TC-002616..TC-002617, TC-002622, TC-002624, TC-002633..TC-002634, TC-002639, TC-002641..TC-002642, TC-002647, TC-002678..TC-002679, TC-002685 ([BR sheet](<mastercard_fleet/Defect_Report.md>))<br>• `moneris_canada_credit` - 194 TC / 195 TD: TC-005607, TC-005609..TC-005612, TC-005614..TC-005615, TC-005621..TC-005624, TC-005626..TC-005636, TC-005639, TC-005641..TC-005642, TC-005644..TC-005647, TC-005649..TC-005650, TC-005656..TC-005658, TC-005660..TC-005670, TC-005673, TC-005675..TC-005676, TC-005678..TC-005681, TC-005683..TC-005684, TC-005690..TC-005706, TC-005709, TC-005711, TC-005713, TC-005715..TC-005718, TC-005720..TC-005721, TC-005727..TC-005740, TC-005743, TC-005745..TC-005746, TC-005748..TC-005751, TC-005753..TC-005754, TC-005760..TC-005773, TC-005776, TC-005778..TC-005779, TC-005781..TC-005784, TC-005786..TC-005787, TC-005793..TC-005806, TC-005809, TC-005811..TC-005812, TC-005814..TC-005817, TC-005819..TC-005820, TC-005826..TC-005840, TC-005842..TC-005843, TC-005845..TC-005853, TC-005855, TC-006051, TC-006054, TC-006056..TC-006057, TC-006060, TC-006062..TC-006063, TC-006066, TC-006068..TC-006069, TC-006072, TC-006074..TC-006075, TC-006078, TC-006080, TC-006130..TC-006131, TC-006137 ([BR sheet](<moneris_canada_credit/Defect_Report.md>))<br>• `netspend_stored_value` - 44 TC / 48 TD: TC-008420..TC-008429, TC-008431..TC-008440, TC-008442..TC-008464, TC-008499 ([BR sheet](<netspend_stored_value/Defect_Report.md>))<br>• `nevada_ebt` - 96 TC / 100 TD: TC-021636, TC-021638..TC-021640, TC-021642..TC-021643, TC-021647..TC-021663, TC-021666, TC-021668..TC-021669, TC-021672, TC-021674..TC-021676, TC-021678..TC-021679, TC-021683..TC-021696, TC-021698..TC-021699, TC-021701..TC-021702, TC-021704..TC-021706, TC-021708..TC-021709, TC-021713..TC-021727, TC-021729..TC-021730, TC-021732..TC-021733, TC-021735..TC-021737, TC-021739..TC-021740, TC-021744..TC-021757, TC-021759..TC-021760, TC-021762 ([BR sheet](<nevada_ebt/Defect_Report.md>))<br>• `northeast_coalition_of_states_ebt` - 105 TC / 109 TD: TC-019780..TC-019781, TC-019783..TC-019785, TC-019787..TC-019788, TC-019792..TC-019796, TC-019798..TC-019810, TC-019813, TC-019815..TC-019816, TC-019821..TC-019822, TC-019824..TC-019826, TC-019828..TC-019829, TC-019833..TC-019836, TC-019838..TC-019848, TC-019850..TC-019851, TC-019853..TC-019855, TC-019857..TC-019859, TC-019861..TC-019862, TC-019866..TC-019869, TC-019871..TC-019882, TC-019884..TC-019885, TC-019887..TC-019889, TC-019891..TC-019893, TC-019895..TC-019896, TC-019900..TC-019903, TC-019905..TC-019916, TC-019918..TC-019919, TC-019921 ([BR sheet](<northeast_coalition_of_states_ebt/Defect_Report.md>))<br>• `nyce_debit` - 185 TC / 191 TD: TC-009218..TC-009220, TC-009222..TC-009226, TC-009228..TC-009229, TC-009236..TC-009240, TC-009242..TC-009256, TC-009259, TC-009261..TC-009263, TC-009273, TC-009276..TC-009278, TC-009280..TC-009284, TC-009286..TC-009287, TC-009294..TC-009296, TC-009298..TC-009310, TC-009313, TC-009315..TC-009319, TC-009321..TC-009325, TC-009327..TC-009328, TC-009335..TC-009350, TC-009353, TC-009355..TC-009359, TC-009361..TC-009365, TC-009367..TC-009368, TC-009375..TC-009390, TC-009392..TC-009393, TC-009395..TC-009399, TC-009401..TC-009405, TC-009407..TC-009408, TC-009415..TC-009430, TC-009432..TC-009433, TC-009435..TC-009439, TC-009441..TC-009445, TC-009447..TC-009448, TC-009455..TC-009471, TC-009473..TC-009474, TC-009476..TC-009477, TC-009675 ([BR sheet](<nyce_debit/Defect_Report.md>))<br>• `optis_omaha_cycle_debit` - 91 TC / 94 TD: TC-024163..TC-024165, TC-024167..TC-024171, TC-024173..TC-024174, TC-024181..TC-024199, TC-024202, TC-024204..TC-024205, TC-024208..TC-024210, TC-024212..TC-024216, TC-024218..TC-024219, TC-024226..TC-024241, TC-024243..TC-024244, TC-024246..TC-024249, TC-024251..TC-024255, TC-024257..TC-024258, TC-024265..TC-024281, TC-024283..TC-024284, TC-024286 ([BR sheet](<optis_omaha_cycle_debit/Defect_Report.md>))<br>• `optum_proprietary` - 176 TC / 177 TD: TC-026322..TC-026323, TC-026325..TC-026327, TC-026329..TC-026330, TC-026334..TC-026337, TC-026339..TC-026348, TC-026352, TC-026354..TC-026356, TC-026358..TC-026360, TC-026362..TC-026363, TC-026367..TC-026369, TC-026371..TC-026380, TC-026384, TC-026386..TC-026388, TC-026390..TC-026392, TC-026394..TC-026395, TC-026399..TC-026414, TC-026418, TC-026420, TC-026423..TC-026424, TC-026426..TC-026428, TC-026430..TC-026431, TC-026435..TC-026447, TC-026450..TC-026451, TC-026453..TC-026455, TC-026457..TC-026459, TC-026461..TC-026462, TC-026466..TC-026479, TC-026482..TC-026483, TC-026485..TC-026487, TC-026489..TC-026491, TC-026493..TC-026494, TC-026498..TC-026510, TC-026513..TC-026514, TC-026516..TC-026518, TC-026520..TC-026522, TC-026524..TC-026525, TC-026529..TC-026542, TC-026545..TC-026546, TC-026548..TC-026559, TC-026727 ([BR sheet](<optum_proprietary/Defect_Report.md>))<br>• `paypoint_check` - 65 TC / 65 TD: TC-015561, TC-015563..TC-015565, TC-015567..TC-015568, TC-015573..TC-015581, TC-015585, TC-015587..TC-015588, TC-015596, TC-015598..TC-015600, TC-015602..TC-015603, TC-015608..TC-015613, TC-015616..TC-015617, TC-015619..TC-015620, TC-015622..TC-015624, TC-015626..TC-015627, TC-015632..TC-015638, TC-015641..TC-015642, TC-015644..TC-015645, TC-015647..TC-015649, TC-015651..TC-015652, TC-015657..TC-015663, TC-015666..TC-015667, TC-015669 ([BR sheet](<paypoint_check/Defect_Report.md>))<br>• `paypoint_stored_value` - 44 TC / 48 TD: TC-015295..TC-015304, TC-015306..TC-015315, TC-015317..TC-015339, TC-015374 ([BR sheet](<paypoint_stored_value/Defect_Report.md>))<br>• `pulse_debit` - 185 TC / 191 TD: TC-003981..TC-003983, TC-003985..TC-003989, TC-003991..TC-003992, TC-003999..TC-004003, TC-004005..TC-004019, TC-004022, TC-004024..TC-004026, TC-004037, TC-004040..TC-004042, TC-004044..TC-004048, TC-004050..TC-004051, TC-004058..TC-004060, TC-004062..TC-004074, TC-004077, TC-004079..TC-004083, TC-004085..TC-004089, TC-004091..TC-004092, TC-004099..TC-004114, TC-004117, TC-004119..TC-004123, TC-004125..TC-004129, TC-004131..TC-004132, TC-004139..TC-004154, TC-004156..TC-004157, TC-004159..TC-004163, TC-004165..TC-004169, TC-004171..TC-004172, TC-004179..TC-004194, TC-004196..TC-004197, TC-004199..TC-004203, TC-004205..TC-004209, TC-004211..TC-004212, TC-004219..TC-004235, TC-004237..TC-004238, TC-004240..TC-004241, TC-004439 ([BR sheet](<pulse_debit/Defect_Report.md>))<br>• `safeway_stored_value` - 44 TC / 48 TD: TC-006829..TC-006838, TC-006840..TC-006849, TC-006851..TC-006873, TC-006908 ([BR sheet](<safeway_stored_value/Defect_Report.md>))<br>• `shazam_debit` - 178 TC / 184 TD: TC-018307..TC-018309, TC-018311..TC-018315, TC-018317..TC-018318, TC-018325..TC-018329, TC-018331..TC-018345, TC-018348, TC-018350..TC-018351, TC-018354..TC-018356, TC-018358..TC-018362, TC-018364..TC-018365, TC-018372..TC-018374, TC-018376..TC-018388, TC-018391, TC-018393..TC-018396, TC-018398..TC-018402, TC-018404..TC-018405, TC-018412..TC-018427, TC-018430, TC-018432..TC-018435, TC-018437..TC-018441, TC-018443..TC-018444, TC-018451..TC-018466, TC-018468..TC-018469, TC-018471..TC-018474, TC-018476..TC-018480, TC-018482..TC-018483, TC-018490..TC-018505, TC-018507..TC-018508, TC-018510..TC-018513, TC-018515..TC-018519, TC-018521..TC-018522, TC-018529..TC-018545, TC-018547..TC-018548, TC-018550, TC-018748 ([BR sheet](<shazam_debit/Defect_Report.md>))<br>• `sinclair_proprietary` - 168 TC / 169 TD: TC-022066, TC-022068..TC-022070, TC-022072..TC-022073, TC-022077..TC-022080, TC-022082..TC-022091, TC-022095, TC-022097..TC-022098, TC-022100..TC-022102, TC-022104..TC-022105, TC-022109..TC-022111, TC-022113..TC-022122, TC-022126, TC-022128..TC-022129, TC-022131..TC-022133, TC-022135..TC-022136, TC-022140..TC-022155, TC-022159, TC-022161, TC-022164, TC-022166..TC-022168, TC-022170..TC-022171, TC-022175..TC-022187, TC-022190..TC-022191, TC-022193..TC-022194, TC-022196..TC-022198, TC-022200..TC-022201, TC-022205..TC-022218, TC-022221..TC-022222, TC-022224..TC-022225, TC-022227..TC-022229, TC-022231..TC-022232, TC-022236..TC-022248, TC-022251..TC-022252, TC-022254..TC-022255, TC-022257..TC-022259, TC-022261..TC-022262, TC-022266..TC-022279, TC-022282..TC-022283, TC-022285..TC-022295, TC-022443 ([BR sheet](<sinclair_proprietary/Defect_Report.md>))<br>• `southern_alliance_of_states_ebt` - 105 TC / 109 TD: TC-020150..TC-020151, TC-020153..TC-020155, TC-020157..TC-020158, TC-020162..TC-020166, TC-020168..TC-020180, TC-020183, TC-020185..TC-020186, TC-020191..TC-020192, TC-020194..TC-020196, TC-020198..TC-020199, TC-020203..TC-020206, TC-020208..TC-020218, TC-020220..TC-020221, TC-020223..TC-020225, TC-020227..TC-020229, TC-020231..TC-020232, TC-020236..TC-020239, TC-020241..TC-020252, TC-020254..TC-020255, TC-020257..TC-020259, TC-020261..TC-020263, TC-020265..TC-020266, TC-020270..TC-020273, TC-020275..TC-020286, TC-020288..TC-020289, TC-020291 ([BR sheet](<southern_alliance_of_states_ebt/Defect_Report.md>))<br>• `star_debit` - 213 TC / 220 TD: TC-004637..TC-004639, TC-004641..TC-004645, TC-004647..TC-004648, TC-004655..TC-004659, TC-004661..TC-004675, TC-004678, TC-004680..TC-004682, TC-004685..TC-004687, TC-004689..TC-004693, TC-004695..TC-004696, TC-004703..TC-004705, TC-004707..TC-004719, TC-004722, TC-004724..TC-004728, TC-004730..TC-004734, TC-004736..TC-004737, TC-004744..TC-004759, TC-004762, TC-004764..TC-004768, TC-004770..TC-004774, TC-004776..TC-004777, TC-004784..TC-004799, TC-004801..TC-004802, TC-004804..TC-004808, TC-004810..TC-004814, TC-004816..TC-004817, TC-004824..TC-004839, TC-004841..TC-004842, TC-004844..TC-004848, TC-004850..TC-004854, TC-004856..TC-004857, TC-004864..TC-004879, TC-004882, TC-004884..TC-004888, TC-004890..TC-004894, TC-004896..TC-004897, TC-004904..TC-004920, TC-004922..TC-004923, TC-004925..TC-004926, TC-005125 ([BR sheet](<star_debit/Defect_Report.md>))<br>• `stored_value_systems_stored_value` - 44 TC / 48 TD: TC-020815..TC-020824, TC-020826..TC-020835, TC-020837..TC-020859, TC-020894 ([BR sheet](<stored_value_systems_stored_value/Defect_Report.md>))<br>• `sun_oil_proprietary` - 176 TC / 177 TD: TC-010954..TC-010955, TC-010957..TC-010959, TC-010961..TC-010962, TC-010966..TC-010969, TC-010971..TC-010980, TC-010984, TC-010986..TC-010988, TC-010990..TC-010992, TC-010994..TC-010995, TC-010999..TC-011001, TC-011003..TC-011012, TC-011016, TC-011018..TC-011020, TC-011022..TC-011024, TC-011026..TC-011027, TC-011031..TC-011046, TC-011050, TC-011052, TC-011055..TC-011056, TC-011058..TC-011060, TC-011062..TC-011063, TC-011067..TC-011079, TC-011082..TC-011083, TC-011085..TC-011087, TC-011089..TC-011091, TC-011093..TC-011094, TC-011098..TC-011111, TC-011114..TC-011115, TC-011117..TC-011119, TC-011121..TC-011123, TC-011125..TC-011126, TC-011130..TC-011142, TC-011145..TC-011146, TC-011148..TC-011150, TC-011152..TC-011154, TC-011156..TC-011157, TC-011161..TC-011174, TC-011177..TC-011178, TC-011180..TC-011191, TC-011359 ([BR sheet](<sun_oil_proprietary/Defect_Report.md>))<br>• `texaco_proprietary` - 176 TC / 177 TD: TC-007772..TC-007773, TC-007775..TC-007777, TC-007779..TC-007780, TC-007784..TC-007787, TC-007789..TC-007798, TC-007802, TC-007804..TC-007806, TC-007808..TC-007810, TC-007812..TC-007813, TC-007817..TC-007819, TC-007821..TC-007830, TC-007834, TC-007836..TC-007838, TC-007840..TC-007842, TC-007844..TC-007845, TC-007849..TC-007864, TC-007868, TC-007870, TC-007873..TC-007874, TC-007876..TC-007878, TC-007880..TC-007881, TC-007885..TC-007897, TC-007900..TC-007901, TC-007903..TC-007905, TC-007907..TC-007909, TC-007911..TC-007912, TC-007916..TC-007929, TC-007932..TC-007933, TC-007935..TC-007937, TC-007939..TC-007941, TC-007943..TC-007944, TC-007948..TC-007960, TC-007963..TC-007964, TC-007966..TC-007968, TC-007970..TC-007972, TC-007974..TC-007975, TC-007979..TC-007992, TC-007995..TC-007996, TC-007998..TC-008009, TC-008177 ([BR sheet](<texaco_proprietary/Defect_Report.md>))<br>• `the_home_depot_gift_card_stored_value` - 44 TC / 48 TD: TC-017154..TC-017163, TC-017165..TC-017174, TC-017176..TC-017198, TC-017233 ([BR sheet](<the_home_depot_gift_card_stored_value/Defect_Report.md>))<br>• `transactive_ebt_illinois_ebt` - 105 TC / 109 TD: TC-019115..TC-019116, TC-019118..TC-019120, TC-019122..TC-019123, TC-019127..TC-019131, TC-019133..TC-019145, TC-019148, TC-019150..TC-019151, TC-019156..TC-019157, TC-019159..TC-019161, TC-019163..TC-019164, TC-019168..TC-019171, TC-019173..TC-019183, TC-019185..TC-019186, TC-019188..TC-019190, TC-019192..TC-019194, TC-019196..TC-019197, TC-019201..TC-019204, TC-019206..TC-019217, TC-019219..TC-019220, TC-019222..TC-019224, TC-019226..TC-019228, TC-019230..TC-019231, TC-019235..TC-019238, TC-019240..TC-019251, TC-019253..TC-019254, TC-019256 ([BR sheet](<transactive_ebt_illinois_ebt/Defect_Report.md>))<br>• `transactive_ebt_texas_ebt` - 105 TC / 109 TD: TC-016969..TC-016970, TC-016972..TC-016974, TC-016976..TC-016977, TC-016981..TC-016985, TC-016987..TC-016999, TC-017002, TC-017004..TC-017005, TC-017010..TC-017011, TC-017013..TC-017015, TC-017017..TC-017018, TC-017022..TC-017025, TC-017027..TC-017037, TC-017039..TC-017040, TC-017042..TC-017044, TC-017046..TC-017048, TC-017050..TC-017051, TC-017055..TC-017058, TC-017060..TC-017071, TC-017073..TC-017074, TC-017076..TC-017078, TC-017080..TC-017082, TC-017084..TC-017085, TC-017089..TC-017092, TC-017094..TC-017105, TC-017107..TC-017108, TC-017110 ([BR sheet](<transactive_ebt_texas_ebt/Defect_Report.md>))<br>• `unocal_corporation_proprietary` - 176 TC / 177 TD: TC-025391..TC-025392, TC-025394..TC-025396, TC-025398..TC-025399, TC-025403..TC-025406, TC-025408..TC-025417, TC-025421, TC-025423..TC-025425, TC-025427..TC-025429, TC-025431..TC-025432, TC-025436..TC-025438, TC-025440..TC-025449, TC-025453, TC-025455..TC-025457, TC-025459..TC-025461, TC-025463..TC-025464, TC-025468..TC-025483, TC-025487, TC-025489, TC-025492..TC-025493, TC-025495..TC-025497, TC-025499..TC-025500, TC-025504..TC-025516, TC-025519..TC-025520, TC-025522..TC-025524, TC-025526..TC-025528, TC-025530..TC-025531, TC-025535..TC-025548, TC-025551..TC-025552, TC-025554..TC-025556, TC-025558..TC-025560, TC-025562..TC-025563, TC-025567..TC-025579, TC-025582..TC-025583, TC-025585..TC-025587, TC-025589..TC-025591, TC-025593..TC-025594, TC-025598..TC-025611, TC-025614..TC-025615, TC-025617..TC-025628, TC-025796 ([BR sheet](<unocal_corporation_proprietary/Defect_Report.md>))<br>• `valero_fleet` - 81 TC / 81 TD: TC-003372, TC-003374..TC-003377, TC-003379..TC-003380, TC-003386..TC-003390, TC-003393..TC-003399, TC-003403, TC-003405..TC-003406, TC-003412, TC-003414..TC-003417, TC-003419..TC-003420, TC-003425..TC-003428, TC-003431..TC-003435, TC-003438..TC-003439, TC-003441..TC-003442, TC-003444..TC-003447, TC-003449..TC-003450, TC-003456..TC-003459, TC-003462..TC-003467, TC-003470..TC-003471, TC-003473..TC-003474, TC-003476..TC-003479, TC-003481..TC-003482, TC-003487..TC-003490, TC-003493..TC-003498, TC-003501..TC-003502, TC-003504 ([BR sheet](<valero_fleet/Defect_Report.md>))<br>• `valero_proprietary` - 176 TC / 177 TD: TC-003573..TC-003574, TC-003576..TC-003578, TC-003580..TC-003581, TC-003585..TC-003588, TC-003590..TC-003599, TC-003603, TC-003605..TC-003607, TC-003609..TC-003611, TC-003613..TC-003614, TC-003618..TC-003620, TC-003622..TC-003631, TC-003635, TC-003637..TC-003639, TC-003641..TC-003643, TC-003645..TC-003646, TC-003650..TC-003665, TC-003669, TC-003671, TC-003674..TC-003675, TC-003677..TC-003679, TC-003681..TC-003682, TC-003686..TC-003698, TC-003701..TC-003702, TC-003704..TC-003706, TC-003708..TC-003710, TC-003712..TC-003713, TC-003717..TC-003730, TC-003733..TC-003734, TC-003736..TC-003738, TC-003740..TC-003742, TC-003744..TC-003745, TC-003749..TC-003761, TC-003764..TC-003765, TC-003767..TC-003769, TC-003771..TC-003773, TC-003775..TC-003776, TC-003780..TC-003793, TC-003796..TC-003797, TC-003799..TC-003810, TC-003978 ([BR sheet](<valero_proprietary/Defect_Report.md>))<br>• `visa_credit` - 348 TC / 350 TD: **TC-000666**..TC-000759, TC-000761..TC-000765, TC-000767..TC-000770, TC-000776..TC-000796, TC-000798..TC-000802, TC-000804, TC-000807, TC-000814, TC-000821, TC-000823..TC-000827, TC-000829..TC-000832, TC-000838..TC-000855, TC-000857..TC-000861, TC-000863, TC-000866, TC-000868..TC-000872, TC-000874..TC-000877, TC-000883..TC-000900, TC-000902..TC-000906, TC-000908, TC-000911, TC-000913..TC-000917, TC-000919..TC-000922, TC-000928..TC-000945, TC-000947..TC-000951, TC-000953, TC-000956, TC-000958..TC-000962, TC-000964..TC-000967, TC-000973..TC-000994, TC-000996..TC-001000, TC-001002, TC-001005, TC-001007..TC-001011, TC-001013..TC-001016, TC-001022..TC-001026, TC-001028..TC-001040, TC-001042..TC-001046, TC-001048, TC-001051..TC-001070, TC-001317..TC-001318, TC-001321..TC-001325, TC-001328..TC-001331, TC-001335, TC-001337..TC-001338, TC-001342, TC-001344..TC-001345, TC-001349, TC-001351, TC-001406..TC-001407, TC-001414 ([BR sheet](<visa_credit/Defect_Report.md>))<br>• `voyager_fleet` - 71 TC / 78 TD: TC-025009, TC-025012..TC-025020, TC-025023, TC-025025..TC-025033, TC-025036, TC-025039..TC-025046, TC-025048, TC-025050..TC-025057, TC-025059..TC-025060, TC-025063..TC-025072, TC-025074..TC-025083, TC-025085..TC-025093, TC-025134, TC-025388 ([BR sheet](<voyager_fleet/Defect_Report.md>))<br>• `walmart_mdex_ebt` - 105 TC / 109 TD: TC-016599..TC-016600, TC-016602..TC-016604, TC-016606..TC-016607, TC-016611..TC-016615, TC-016617..TC-016629, TC-016632, TC-016634..TC-016635, TC-016640..TC-016641, TC-016643..TC-016645, TC-016647..TC-016648, TC-016652..TC-016655, TC-016657..TC-016667, TC-016669..TC-016670, TC-016672..TC-016674, TC-016676..TC-016678, TC-016680..TC-016681, TC-016685..TC-016688, TC-016690..TC-016701, TC-016703..TC-016704, TC-016706..TC-016708, TC-016710..TC-016712, TC-016714..TC-016715, TC-016719..TC-016722, TC-016724..TC-016735, TC-016737..TC-016738, TC-016740 ([BR sheet](<walmart_mdex_ebt/Defect_Report.md>))<br>• `wells_fargo_direct_debit` - 91 TC / 94 TD: TC-015000..TC-015002, TC-015004..TC-015008, TC-015010..TC-015011, TC-015018..TC-015036, TC-015039, TC-015041..TC-015042, TC-015045..TC-015047, TC-015049..TC-015053, TC-015055..TC-015056, TC-015063..TC-015078, TC-015080..TC-015081, TC-015083..TC-015086, TC-015088..TC-015092, TC-015094..TC-015095, TC-015102..TC-015118, TC-015120..TC-015121, TC-015123 ([BR sheet](<wells_fargo_direct_debit/Defect_Report.md>))<br>• `wells_fargo_paypoint_debit` - 91 TC / 94 TD: TC-014115..TC-014117, TC-014119..TC-014123, TC-014125..TC-014126, TC-014133..TC-014151, TC-014154, TC-014156..TC-014157, TC-014160..TC-014162, TC-014164..TC-014168, TC-014170..TC-014171, TC-014178..TC-014193, TC-014195..TC-014196, TC-014198..TC-014201, TC-014203..TC-014207, TC-014209..TC-014210, TC-014217..TC-014233, TC-014235..TC-014236, TC-014238 ([BR sheet](<wells_fargo_paypoint_debit/Defect_Report.md>))<br>• `western_states_ebt_association_ebt` - 105 TC / 109 TD: TC-019965..TC-019966, TC-019968..TC-019970, TC-019972..TC-019973, TC-019977..TC-019981, TC-019983..TC-019995, TC-019998, TC-020000..TC-020001, TC-020006..TC-020007, TC-020009..TC-020011, TC-020013..TC-020014, TC-020018..TC-020021, TC-020023..TC-020033, TC-020035..TC-020036, TC-020038..TC-020040, TC-020042..TC-020044, TC-020046..TC-020047, TC-020051..TC-020054, TC-020056..TC-020067, TC-020069..TC-020070, TC-020072..TC-020074, TC-020076..TC-020078, TC-020080..TC-020081, TC-020085..TC-020088, TC-020090..TC-020101, TC-020103..TC-020104, TC-020106 ([BR sheet](<western_states_ebt_association_ebt/Defect_Report.md>))<br>• `wex_iso_fleet` - 85 TC / 85 TD: TC-018094..TC-018095, TC-018097..TC-018100, TC-018102..TC-018103, TC-018109..TC-018113, TC-018116..TC-018122, TC-018126, TC-018128..TC-018129, TC-018135..TC-018136, TC-018138..TC-018141, TC-018143..TC-018144, TC-018149..TC-018152, TC-018155..TC-018159, TC-018162..TC-018163, TC-018165..TC-018167, TC-018169..TC-018172, TC-018174..TC-018175, TC-018181..TC-018184, TC-018187..TC-018192, TC-018195..TC-018196, TC-018198..TC-018200, TC-018202..TC-018205, TC-018207..TC-018208, TC-018213..TC-018216, TC-018219..TC-018224, TC-018227..TC-018228, TC-018230 ([BR sheet](<wex_iso_fleet/Defect_Report.md>))<br>• `wex_otr_fleet_fleet` - 109 TC / 113 TD: TC-022774..TC-022775, TC-022777..TC-022780, TC-022782..TC-022783, TC-022789..TC-022793, TC-022796..TC-022808, TC-022812, TC-022814..TC-022815, TC-022820..TC-022821, TC-022823..TC-022826, TC-022828..TC-022829, TC-022834..TC-022837, TC-022840..TC-022850, TC-022853..TC-022854, TC-022856..TC-022858, TC-022860..TC-022863, TC-022865..TC-022866, TC-022872..TC-022875, TC-022878..TC-022889, TC-022892..TC-022893, TC-022895..TC-022897, TC-022899..TC-022902, TC-022904..TC-022905, TC-022910..TC-022913, TC-022916..TC-022927, TC-022930..TC-022931, TC-022933 ([BR sheet](<wex_otr_fleet_fleet/Defect_Report.md>))<br>• `wright_express_fleet` - 138 TC / 138 TD: TC-021081, TC-021083..TC-021086, TC-021088..TC-021089, TC-021095..TC-021100, TC-021104..TC-021110, TC-021114, TC-021116..TC-021117, TC-021123, TC-021125..TC-021128, TC-021130..TC-021131, TC-021136..TC-021139, TC-021143..TC-021147, TC-021151, TC-021153..TC-021154, TC-021156..TC-021159, TC-021161..TC-021162, TC-021168..TC-021171, TC-021174..TC-021178, TC-021182, TC-021184..TC-021185, TC-021187..TC-021190, TC-021192..TC-021193, TC-021198..TC-021201, TC-021204..TC-021208, TC-021211..TC-021212, TC-021214..TC-021215, TC-021217..TC-021220, TC-021222..TC-021223, TC-021229..TC-021232, TC-021235..TC-021240, TC-021243..TC-021244, TC-021246..TC-021247, TC-021249..TC-021252, TC-021254..TC-021255, TC-021260..TC-021263, TC-021266..TC-021270, TC-021273..TC-021274, TC-021276..TC-021277, TC-021279..TC-021282, TC-021284..TC-021285, TC-021290..TC-021293, TC-021296..TC-021301, TC-021304..TC-021305, TC-021307, TC-021432 ([BR sheet](<wright_express_fleet/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-002` · High

</td>
<td align="left" valign="top">

**An original purchase request (not a completion of a prior authorization) must not carry an Approval Number.**<br><br>**Why this is a defect:** 2026-5 states that a Purchase Request that includes an Approval Number is considered preauthorized and BUYPASS does not go out for authorization.<br><br>**Effect:** The host treats the purchase as an already-approved completion, so the issuer authorization the test intends to exercise never happens.<br><br>**Fix:** Leave Approval Number empty (keep its Field Separator) on original purchase requests; populate it only on completions and reversals that reference a prior approval.<br><br>**Review:** ❌ confirmed - A new purchase carries an Approval Number, so per Element 5 (p.368) it is treated as preauthorized and is not authorized online.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.368 (13-28)**, 13.2 Element 5 Approval Number: "If it is included in a Purchase Request, then the Purchase Request is considered preauthorized, and BUYPASS does not go out for authorization." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=368>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "0 POS Purchase/Capture Point-of-sale purchase/preauthorized completion" ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=545>)

</td>
<td align="left" valign="top">

**BR `visa_credit`**<br>**Worked example - TC-000666** (BR2_TS1_TC2) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-000666.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/visa_credit/test_data/TD-TC-000666.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "121",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "4573946724549152",
      "CardDiscretionaryBlockData": "270220186604409",
      "EncryptedPINBlockData": "AB9A851361B9554A294729F32D6713236A36",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "006661",
      "ApprovalNumber": "CTVA7K",  // ❌ ACTUAL "CTVA7K" → ✅ EXPECTED: (not populated on an original Purchase request)  [D-PRS-002]
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "042",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "294",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000031010950580000080009A032601289C01099F02060000000015039F03060000000000019F0607A00000000310109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26085F7110D58ED6EAE19F2701809F3303E0F0C89F34035E03029F3501229F36024D3D9F3704D3F2FD049F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

**What is wrong:** Step 1 **Standard Message Data Segment → ApprovalNumber**<br>• **Actual** = `CTVA7K` ❌<br>• **Expected** = (not populated on an original Purchase request) ✅<br><br>**Check by hand:** [TD-TC-000666.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/visa_credit/test_data/TD-TC-000666.json>) → `/EMV Financial Transaction Request/Standard Message Data Segment/ApprovalNumber` → [PDF p.368](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=368>)

</td>
</tr>
</tbody>
</table>

---

## Defect 5: EMV Chip Data Length must equal the byte length of EMV Chip Data

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Test cases / test data included</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Description</th>
<th align="left" valign="top">Example test data</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**28 of 99 BRs; 3,300 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 3,300 · `needs_client_input` 2,872 · `requires_review` 3,127 · `blocked_verification` 24<br>• `accel_debit` - 138 TC / 144 TD: TC-007095..TC-007097, TC-007099..TC-007103, TC-007105..TC-007106, TC-007113..TC-007117, TC-007119..TC-007133, TC-007136, TC-007138..TC-007139, TC-007146..TC-007151, TC-007153..TC-007157, TC-007159..TC-007160, TC-007167..TC-007169, TC-007171..TC-007183, TC-007186, TC-007188, TC-007385..TC-007404, TC-007406..TC-007426, TC-007500..TC-007506, TC-007508..TC-007515, TC-007545..TC-007549, TC-007551..TC-007556, TC-007578..TC-007582, TC-007584..TC-007585 ([BR sheet](<accel_debit/Defect_Report.md>))<br>• `alliance_data_systems_proprietary` - 88 TC / 90 TD: TC-024601..TC-024602, TC-024604..TC-024606, TC-024608..TC-024609, TC-024613..TC-024616, TC-024618..TC-024627, TC-024631, TC-024633..TC-024635, TC-024637..TC-024639, TC-024641..TC-024642, TC-024646..TC-024648, TC-024650..TC-024659, TC-024663, TC-024665, TC-024839..TC-024851, TC-024853..TC-024865, TC-024936..TC-024941, TC-024943..TC-024948, TC-025003..TC-025005, TC-025007..TC-025008 ([BR sheet](<alliance_data_systems_proprietary/Defect_Report.md>))<br>• `american_express_credit` - 179 TC / 185 TD: TC-000001..TC-000081, TC-000347..TC-000384, TC-000509..TC-000520, TC-000551..TC-000558, TC-000577..TC-000578, TC-000580..TC-000584, TC-000586..TC-000588, TC-000607..TC-000628, TC-000656..TC-000659, TC-000661..TC-000662, TC-000664..TC-000665 ([BR sheet](<american_express_credit/Defect_Report.md>))<br>• `car_care_proprietary` - 82 TC / 84 TD: TC-012806, TC-012808..TC-012810, TC-012812..TC-012813, TC-012817..TC-012820, TC-012822..TC-012831, TC-012835, TC-012837..TC-012838, TC-012840..TC-012842, TC-012844..TC-012845, TC-012849..TC-012851, TC-012853..TC-012862, TC-012866, TC-012868, TC-013036..TC-013047, TC-013049..TC-013060, TC-013125..TC-013129, TC-013131..TC-013135, TC-013180..TC-013182, TC-013184..TC-013185 ([BR sheet](<car_care_proprietary/Defect_Report.md>))<br>• `citi_proprietary` - 88 TC / 90 TD: TC-010298..TC-010299, TC-010301..TC-010303, TC-010305..TC-010306, TC-010310..TC-010313, TC-010315..TC-010324, TC-010328, TC-010330..TC-010332, TC-010334..TC-010336, TC-010338..TC-010339, TC-010343..TC-010345, TC-010347..TC-010356, TC-010360, TC-010362, TC-010536..TC-010548, TC-010550..TC-010562, TC-010633..TC-010638, TC-010640..TC-010645, TC-010700..TC-010702, TC-010704..TC-010705 ([BR sheet](<citi_proprietary/Defect_Report.md>))<br>• `comdata_corporation_proprietary` - 88 TC / 90 TD: TC-023755..TC-023756, TC-023758..TC-023760, TC-023762..TC-023763, TC-023767..TC-023770, TC-023772..TC-023781, TC-023785, TC-023787..TC-023789, TC-023791..TC-023793, TC-023795..TC-023796, TC-023800..TC-023802, TC-023804..TC-023813, TC-023817, TC-023819, TC-023993..TC-024005, TC-024007..TC-024019, TC-024090..TC-024095, TC-024097..TC-024102, TC-024157..TC-024159, TC-024161..TC-024162 ([BR sheet](<comdata_corporation_proprietary/Defect_Report.md>))<br>• `discover_network_credit` - 153 TC / 159 TD: TC-002695, TC-002697..TC-002700, TC-002702..TC-002703, TC-002709..TC-002715, TC-002717..TC-002729, TC-002731..TC-002733, TC-002737, TC-002739..TC-002742, TC-002744..TC-002745, TC-002751..TC-002756, TC-002758..TC-002770, TC-002772..TC-002774, TC-003053..TC-003090, TC-003215..TC-003226, TC-003257..TC-003264, TC-003283, TC-003286, TC-003288..TC-003289, TC-003292, TC-003294, TC-003313..TC-003334, TC-003362..TC-003365, TC-003367..TC-003368, TC-003370..TC-003371 ([BR sheet](<discover_network_credit/Defect_Report.md>))<br>• `eca_telecheck_debit_proprietary` - 88 TC / 90 TD: TC-011510..TC-011511, TC-011513..TC-011515, TC-011517..TC-011518, TC-011522..TC-011525, TC-011527..TC-011536, TC-011540, TC-011542..TC-011544, TC-011546..TC-011548, TC-011550..TC-011551, TC-011555..TC-011557, TC-011559..TC-011568, TC-011572, TC-011574, TC-011748..TC-011760, TC-011762..TC-011774, TC-011845..TC-011850, TC-011852..TC-011857, TC-011912..TC-011914, TC-011916..TC-011917 ([BR sheet](<eca_telecheck_debit_proprietary/Defect_Report.md>))<br>• `hsbc_direct_proprietary` - 88 TC / 90 TD: TC-011918..TC-011919, TC-011921..TC-011923, TC-011925..TC-011926, TC-011930..TC-011933, TC-011935..TC-011944, TC-011948, TC-011950..TC-011952, TC-011954..TC-011956, TC-011958..TC-011959, TC-011963..TC-011965, TC-011967..TC-011976, TC-011980, TC-011982, TC-012156..TC-012168, TC-012170..TC-012182, TC-012253..TC-012258, TC-012260..TC-012265, TC-012320..TC-012322, TC-012324..TC-012325 ([BR sheet](<hsbc_direct_proprietary/Defect_Report.md>))<br>• `hsbc_paypoint_proprietary` - 88 TC / 90 TD: TC-017686..TC-017687, TC-017689..TC-017691, TC-017693..TC-017694, TC-017698..TC-017701, TC-017703..TC-017712, TC-017716, TC-017718..TC-017720, TC-017722..TC-017724, TC-017726..TC-017727, TC-017731..TC-017733, TC-017735..TC-017744, TC-017748, TC-017750, TC-017924..TC-017936, TC-017938..TC-017950, TC-018021..TC-018026, TC-018028..TC-018033, TC-018088..TC-018090, TC-018092..TC-018093 ([BR sheet](<hsbc_paypoint_proprietary/Defect_Report.md>))<br>• `interlink_debit` - 158 TC / 164 TD: TC-015704..TC-015743, TC-015745..TC-015786, TC-015788..TC-015790, TC-015948..TC-015968, TC-015970..TC-015990, TC-016068..TC-016074, TC-016076..TC-016082, TC-016112..TC-016116, TC-016118..TC-016122, TC-016144, TC-016147..TC-016150, TC-016152..TC-016153 ([BR sheet](<interlink_debit/Defect_Report.md>))<br>• `maestro_direct_debit` - 158 TC / 164 TD: TC-013186..TC-013226, TC-013228..TC-013270, TC-013272..TC-013274, TC-013436..TC-013455, TC-013457..TC-013476, TC-013550..TC-013556, TC-013558..TC-013564, TC-013594..TC-013598, TC-013600..TC-013604, TC-013626, TC-013629..TC-013632, TC-013634..TC-013635 ([BR sheet](<maestro_direct_debit/Defect_Report.md>))<br>• `mastercard_credit` - 184 TC / 190 TD: TC-001415..TC-001499, TC-001801..TC-001838, TC-001963..TC-001974, TC-002005..TC-002012, TC-002031..TC-002032, TC-002034..TC-002038, TC-002040..TC-002042, TC-002061..TC-002082, TC-002110..TC-002113, TC-002116..TC-002120 ([BR sheet](<mastercard_credit/Defect_Report.md>))<br>• `mastercard_fleet` - 136 TC / 140 TD: TC-002121, TC-002123..TC-002126, TC-002128..TC-002131, TC-002138..TC-002145, TC-002149..TC-002160, TC-002163..TC-002165, TC-002169, TC-002171..TC-002174, TC-002176..TC-002179, TC-002185..TC-002191, TC-002195..TC-002206, TC-002209..TC-002211, TC-002476..TC-002487, TC-002489..TC-002504, TC-002562..TC-002573, TC-002600..TC-002601, TC-002606, TC-002608..TC-002609, TC-002614, TC-002649..TC-002662, TC-002678..TC-002684, TC-002686..TC-002687, TC-002689, TC-002691..TC-002693 ([BR sheet](<mastercard_fleet/Defect_Report.md>))<br>• `moneris_canada_credit` - 135 TC / 141 TD: TC-005607, TC-005609..TC-005612, TC-005614..TC-005615, TC-005621..TC-005624, TC-005626..TC-005636, TC-005639, TC-005641..TC-005642, TC-005644..TC-005647, TC-005649..TC-005650, TC-005656..TC-005658, TC-005660..TC-005670, TC-005673, TC-005675, TC-005856..TC-005873, TC-005875..TC-005892, TC-005991..TC-005995, TC-005997..TC-006001, TC-006028..TC-006030, TC-006032..TC-006034, TC-006051, TC-006054, TC-006056..TC-006057, TC-006060, TC-006062, TC-006081..TC-006102, TC-006130..TC-006134, TC-006136, TC-006138..TC-006139 ([BR sheet](<moneris_canada_credit/Defect_Report.md>))<br>• `nyce_debit` - 137 TC / 143 TD: TC-009218..TC-009220, TC-009222..TC-009226, TC-009228..TC-009229, TC-009236..TC-009240, TC-009242..TC-009256, TC-009259, TC-009261..TC-009263, TC-009273..TC-009278, TC-009280..TC-009284, TC-009286..TC-009287, TC-009294..TC-009296, TC-009298..TC-009310, TC-009313, TC-009315..TC-009316, TC-009478..TC-009497, TC-009499..TC-009518, TC-009592..TC-009598, TC-009600..TC-009606, TC-009636..TC-009640, TC-009642..TC-009646, TC-009668, TC-009671..TC-009674, TC-009676..TC-009677 ([BR sheet](<nyce_debit/Defect_Report.md>))<br>• `optum_proprietary` - 88 TC / 90 TD: TC-026322..TC-026323, TC-026325..TC-026327, TC-026329..TC-026330, TC-026334..TC-026337, TC-026339..TC-026348, TC-026352, TC-026354..TC-026356, TC-026358..TC-026360, TC-026362..TC-026363, TC-026367..TC-026369, TC-026371..TC-026380, TC-026384, TC-026386, TC-026560..TC-026572, TC-026574..TC-026586, TC-026657..TC-026662, TC-026664..TC-026669, TC-026724..TC-026726, TC-026728..TC-026729 ([BR sheet](<optum_proprietary/Defect_Report.md>))<br>• `pulse_debit` - 137 TC / 143 TD: TC-003981..TC-003983, TC-003985..TC-003989, TC-003991..TC-003992, TC-003999..TC-004003, TC-004005..TC-004019, TC-004022, TC-004024..TC-004026, TC-004037..TC-004042, TC-004044..TC-004048, TC-004050..TC-004051, TC-004058..TC-004060, TC-004062..TC-004074, TC-004077, TC-004079..TC-004080, TC-004242..TC-004261, TC-004263..TC-004282, TC-004356..TC-004362, TC-004364..TC-004370, TC-004400..TC-004404, TC-004406..TC-004410, TC-004432, TC-004435..TC-004438, TC-004440..TC-004441 ([BR sheet](<pulse_debit/Defect_Report.md>))<br>• `shazam_debit` - 134 TC / 140 TD: TC-018307..TC-018309, TC-018311..TC-018315, TC-018317..TC-018318, TC-018325..TC-018329, TC-018331..TC-018345, TC-018348, TC-018350..TC-018356, TC-018358..TC-018362, TC-018364..TC-018365, TC-018372..TC-018374, TC-018376..TC-018388, TC-018391, TC-018393, TC-018551..TC-018570, TC-018572..TC-018591, TC-018665..TC-018671, TC-018673..TC-018679, TC-018709..TC-018713, TC-018715..TC-018719, TC-018741, TC-018744..TC-018747, TC-018749..TC-018750 ([BR sheet](<shazam_debit/Defect_Report.md>))<br>• `sinclair_proprietary` - 82 TC / 84 TD: TC-022066, TC-022068..TC-022070, TC-022072..TC-022073, TC-022077..TC-022080, TC-022082..TC-022091, TC-022095, TC-022097..TC-022098, TC-022100..TC-022102, TC-022104..TC-022105, TC-022109..TC-022111, TC-022113..TC-022122, TC-022126, TC-022128, TC-022296..TC-022307, TC-022309..TC-022320, TC-022385..TC-022389, TC-022391..TC-022395, TC-022440..TC-022442, TC-022444..TC-022445 ([BR sheet](<sinclair_proprietary/Defect_Report.md>))<br>• `star_debit` - 139 TC / 145 TD: TC-004637..TC-004639, TC-004641..TC-004645, TC-004647..TC-004648, TC-004655..TC-004659, TC-004661..TC-004675, TC-004678, TC-004680..TC-004687, TC-004689..TC-004693, TC-004695..TC-004696, TC-004703..TC-004705, TC-004707..TC-004719, TC-004722, TC-004724..TC-004725, TC-004927..TC-004946, TC-004948..TC-004968, TC-005042..TC-005048, TC-005050..TC-005057, TC-005087..TC-005091, TC-005093..TC-005098, TC-005120..TC-005124, TC-005126..TC-005127 ([BR sheet](<star_debit/Defect_Report.md>))<br>• `sun_oil_proprietary` - 88 TC / 90 TD: TC-010954..TC-010955, TC-010957..TC-010959, TC-010961..TC-010962, TC-010966..TC-010969, TC-010971..TC-010980, TC-010984, TC-010986..TC-010988, TC-010990..TC-010992, TC-010994..TC-010995, TC-010999..TC-011001, TC-011003..TC-011012, TC-011016, TC-011018, TC-011192..TC-011204, TC-011206..TC-011218, TC-011289..TC-011294, TC-011296..TC-011301, TC-011356..TC-011358, TC-011360..TC-011361 ([BR sheet](<sun_oil_proprietary/Defect_Report.md>))<br>• `texaco_proprietary` - 88 TC / 90 TD: TC-007772..TC-007773, TC-007775..TC-007777, TC-007779..TC-007780, TC-007784..TC-007787, TC-007789..TC-007798, TC-007802, TC-007804..TC-007806, TC-007808..TC-007810, TC-007812..TC-007813, TC-007817..TC-007819, TC-007821..TC-007830, TC-007834, TC-007836, TC-008010..TC-008022, TC-008024..TC-008036, TC-008107..TC-008112, TC-008114..TC-008119, TC-008174..TC-008176, TC-008178..TC-008179 ([BR sheet](<texaco_proprietary/Defect_Report.md>))<br>• `unocal_corporation_proprietary` - 88 TC / 90 TD: TC-025391..TC-025392, TC-025394..TC-025396, TC-025398..TC-025399, TC-025403..TC-025406, TC-025408..TC-025417, TC-025421, TC-025423..TC-025425, TC-025427..TC-025429, TC-025431..TC-025432, TC-025436..TC-025438, TC-025440..TC-025449, TC-025453, TC-025455, TC-025629..TC-025641, TC-025643..TC-025655, TC-025726..TC-025731, TC-025733..TC-025738, TC-025793..TC-025795, TC-025797..TC-025798 ([BR sheet](<unocal_corporation_proprietary/Defect_Report.md>))<br>• `valero_proprietary` - 88 TC / 90 TD: TC-003573..TC-003574, TC-003576..TC-003578, TC-003580..TC-003581, TC-003585..TC-003588, TC-003590..TC-003599, TC-003603, TC-003605..TC-003607, TC-003609..TC-003611, TC-003613..TC-003614, TC-003618..TC-003620, TC-003622..TC-003631, TC-003635, TC-003637, TC-003811..TC-003823, TC-003825..TC-003837, TC-003908..TC-003913, TC-003915..TC-003920, TC-003975..TC-003977, TC-003979..TC-003980 ([BR sheet](<valero_proprietary/Defect_Report.md>))<br>• `visa_credit` - 195 TC / 205 TD: **TC-000666**..TC-000758, TC-001071..TC-001112, TC-001249..TC-001260, TC-001291..TC-001298, TC-001317..TC-001318, TC-001321..TC-001325, TC-001328..TC-001330, TC-001352..TC-001375, TC-001406..TC-001407, TC-001409, TC-001411..TC-001413 ([BR sheet](<visa_credit/Defect_Report.md>))<br>• `voyager_fleet` - 97 TC / 101 TD: TC-025009, TC-025012..TC-025020, TC-025023, TC-025025..TC-025033, TC-025094, TC-025096..TC-025099, TC-025101..TC-025102, TC-025107..TC-025112, TC-025116..TC-025127, TC-025129, TC-025131, TC-025133..TC-025135, TC-025137..TC-025139, TC-025141..TC-025144, TC-025146..TC-025147, TC-025152..TC-025155, TC-025159..TC-025168, TC-025170, TC-025172, TC-025174, TC-025342..TC-025346, TC-025348..TC-025353, TC-025380..TC-025387, TC-025389..TC-025390 ([BR sheet](<voyager_fleet/Defect_Report.md>))<br>• `wright_express_fleet` - 88 TC / 90 TD: TC-021081, TC-021083..TC-021086, TC-021088..TC-021089, TC-021095..TC-021100, TC-021104..TC-021110, TC-021114, TC-021116..TC-021118, TC-021121..TC-021123, TC-021125..TC-021128, TC-021130..TC-021131, TC-021136..TC-021139, TC-021143..TC-021147, TC-021151, TC-021153, TC-021308..TC-021318, TC-021320, TC-021322..TC-021333, TC-021387..TC-021391, TC-021393..TC-021398, TC-021425..TC-021431, TC-021433..TC-021434 ([BR sheet](<wright_express_fleet/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 130 EMV data)<br>`D-EMV-003` · High

</td>
<td align="left" valign="top">

**EMV Chip Data Length is three digits and equals the number of bytes in EMV Chip Data, including its 2-byte table length. In the JSON hex rendering that is the number of hex characters divided by two.**<br><br>**Why this is a defect:** 2026-5 defines EMV Chip Data Length as the length of the following field, EMV Chip Data, which holds at most 999 bytes and is binary after its table length; each byte appears as two hex characters in the JSON.<br><br>**Effect:** The host reads as many bytes as the length announces. A length counting hex characters makes it read past the chip data into the next fields, so the EMV request cannot be parsed.<br><br>**Fix:** Set EMV Chip Data Length to the byte count of EMV Chip Data (hex characters divided by two) as three digits.<br><br>**Review:** ❌ confirmed - EMV Chip Data Length carries the hex character count instead of the byte length of the binary chip data (Elements 189/190, pp.477-478); the same file's Segment 130 length counts bytes.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.477 (13-137)**, 13.2 Element 189 EMV Chip Data Length: "Identifies the length of the following field, EMV Chip Data, in an EMV transaction request and response." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=477>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.477 (13-137)**, 13.2 Element 189 EMV Chip Data Length: "Number: 189 Name: EMV Chip Data Length Character Type: N Maximum Length: 3 bytes Representation: Fixed length of three digits" ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=477>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.478 (13-138)**, 13.2 Element 190 EMV Chip Data: "Character Type: ANSB Maximum Length: 999 bytes Representation: Variable length of 999 characters, preceded by three digit length indicator All fields after the table length are in binary format." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=478>)

</td>
<td align="left" valign="top">

**BR `visa_credit`**<br>**Worked example - TC-000666** (BR2_TS1_TC2) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-000666.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/visa_credit/test_data/TD-TC-000666.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "121",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "4573946724549152",
      "CardDiscretionaryBlockData": "270220186604409",
      "EncryptedPINBlockData": "AB9A851361B9554A294729F32D6713236A36",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "006661",
      "ApprovalNumber": "CTVA7K",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "042",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "294",  // ❌ ACTUAL "294" → ✅ EXPECTED: 147  [D-EMV-003]
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000031010950580000080009A032601289C01099F02060000000015039F03060000000000019F0607A00000000310109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26085F7110D58ED6EAE19F2701809F3303E0F0C89F34035E03029F3501229F36024D3D9F3704D3F2FD049F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

**What is wrong:** Step 1 **EMV Request Data Segment → EMVChipDataLength**<br>• **Actual** = `294` ❌<br>• **Expected** = 147 ✅<br>• **Corrected value** = `147`<br>• **Note**: EMV Chip Data has 294 hex characters = 147 bytes<br><br>**Check by hand:** [TD-TC-000666.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/visa_credit/test_data/TD-TC-000666.json>) → `/EMV Financial Transaction Request/EMV Request Data Segment/EMVChipDataLength` → [PDF p.477](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=477>)

</td>
</tr>
</tbody>
</table>

---

## Defect 6: Product amounts do not add up to the Standard Message amounts

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Test cases / test data included</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Description</th>
<th align="left" valign="top">Example test data</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**21 of 99 BRs; 220 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 220 · `needs_client_input` 220 · `requires_review` 220 · `blocked_verification` 36<br>• `acormida_bp_paypoint_fleet` - 8 TC / 8 TD: TC-010110..TC-010111, TC-010147..TC-010148, TC-010180..TC-010181, TC-010212..TC-010213 ([BR sheet](<acormida_bp_paypoint_fleet/Defect_Report.md>))<br>• `acs_wic_ebt` - 12 TC / 12 TD: TC-023219..TC-023221, TC-023252..TC-023254, TC-023283..TC-023285, TC-023313..TC-023315 ([BR sheet](<acs_wic_ebt/Defect_Report.md>))<br>• `american_express_credit` - 10 TC / 10 TD: TC-000613..TC-000614, TC-000624..TC-000625, TC-000635..TC-000636, TC-000644..TC-000645, TC-000653..TC-000654 ([BR sheet](<american_express_credit/Defect_Report.md>))<br>• `buypass_fleet` - 8 TC / 8 TD: TC-006164..TC-006165, TC-006200..TC-006201, TC-006232..TC-006233, TC-006263..TC-006264 ([BR sheet](<buypass_fleet/Defect_Report.md>))<br>• `cardlock_bp_paypoint_fleet` - 8 TC / 8 TD: TC-009897..TC-009898, TC-009934..TC-009935, TC-009967..TC-009968, TC-009999..TC-010000 ([BR sheet](<cardlock_bp_paypoint_fleet/Defect_Report.md>))<br>• `discover_network_credit` - 10 TC / 10 TD: TC-003319..TC-003320, TC-003330..TC-003331, TC-003341..TC-003342, TC-003350..TC-003351, TC-003359..TC-003360 ([BR sheet](<discover_network_credit/Defect_Report.md>))<br>• `fleet_one_fleet` - 12 TC / 12 TD: TC-025824..TC-025826, TC-025865..TC-025867, TC-025903..TC-025905, TC-025940..TC-025942 ([BR sheet](<fleet_one_fleet/Defect_Report.md>))<br>• `fleetcor2_fleet` - 8 TC / 8 TD: TC-006366..TC-006367, TC-006403..TC-006404, TC-006436..TC-006437, TC-006468..TC-006469 ([BR sheet](<fleetcor2_fleet/Defect_Report.md>))<br>• `fleetcor_fleet` - 12 TC / 12 TD: TC-008206..TC-008208, TC-008248..TC-008250, TC-008287..TC-008289, TC-008325..TC-008327 ([BR sheet](<fleetcor_fleet/Defect_Report.md>))<br>• `gascard_fleet` - 8 TC / 8 TD: TC-021459..TC-021460, TC-021495..TC-021496, TC-021527..TC-021528, TC-021558..TC-021559 ([BR sheet](<gascard_fleet/Defect_Report.md>))<br>• `kentucky_ebt` - 12 TC / 12 TD: TC-021870..TC-021872, TC-021903..TC-021905, TC-021934..TC-021936, TC-021964..TC-021966 ([BR sheet](<kentucky_ebt/Defect_Report.md>))<br>• `mastercard_credit` - 10 TC / 10 TD: TC-002067..TC-002068, TC-002078..TC-002079, TC-002089..TC-002090, TC-002098..TC-002099, TC-002107..TC-002108 ([BR sheet](<mastercard_credit/Defect_Report.md>))<br>• `mastercard_fleet` - 21 TC / 21 TD: **TC-002152**..TC-002154, TC-002198..TC-002200, TC-002247..TC-002249, TC-002322..TC-002324, TC-002368..TC-002370, TC-002413..TC-002415, TC-002459..TC-002461 ([BR sheet](<mastercard_fleet/Defect_Report.md>))<br>• `moneris_canada_credit` - 10 TC / 10 TD: TC-006087..TC-006088, TC-006098..TC-006099, TC-006109..TC-006110, TC-006118..TC-006119, TC-006127..TC-006128 ([BR sheet](<moneris_canada_credit/Defect_Report.md>))<br>• `nevada_ebt` - 12 TC / 12 TD: TC-021655..TC-021657, TC-021688..TC-021690, TC-021719..TC-021721, TC-021749..TC-021751 ([BR sheet](<nevada_ebt/Defect_Report.md>))<br>• `valero_fleet` - 8 TC / 8 TD: TC-003396..TC-003397, TC-003432..TC-003433, TC-003464..TC-003465, TC-003495..TC-003496 ([BR sheet](<valero_fleet/Defect_Report.md>))<br>• `visa_credit` - 10 TC / 10 TD: TC-001358..TC-001359, TC-001370..TC-001371, TC-001382..TC-001383, TC-001392..TC-001393, TC-001402..TC-001403 ([BR sheet](<visa_credit/Defect_Report.md>))<br>• `voyager_fleet` - 7 TC / 7 TD: TC-025123, TC-025164, TC-025199, TC-025232, TC-025266, TC-025299, TC-025333 ([BR sheet](<voyager_fleet/Defect_Report.md>))<br>• `wex_iso_fleet` - 8 TC / 8 TD: TC-018119..TC-018120, TC-018156..TC-018157, TC-018189..TC-018190, TC-018221..TC-018222 ([BR sheet](<wex_iso_fleet/Defect_Report.md>))<br>• `wex_otr_fleet_fleet` - 12 TC / 12 TD: TC-022800..TC-022802, TC-022842..TC-022844, TC-022881..TC-022883, TC-022919..TC-022921 ([BR sheet](<wex_otr_fleet_fleet/Defect_Report.md>))<br>• `wright_express_fleet` - 14 TC / 14 TD: TC-021107..TC-021108, TC-021144..TC-021145, TC-021175..TC-021176, TC-021205..TC-021206, TC-021237..TC-021238, TC-021267..TC-021268, TC-021298..TC-021299 ([BR sheet](<wright_express_fleet/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 102 Product Code data)<br>`D-PRD-008` · High

</td>
<td align="left" valign="top">

**The Product Amounts in the Product Code Data Segment, with negative codes subtracted, add up to the sum of Fuel Purchase Amount, Nonfuel Amount, Tax Amount and Cash Amount in the Standard Message Data Segment.**<br><br>**Why this is a defect:** ATL105 2026-5 requires the total of product amounts in the segment to equal the total of the fuel, nonfuel, tax and cash amounts in the Standard Message Data Segment.<br><br>**Effect:** The request contradicts itself, so the host can reject it and the transaction amount under test is not the one described by the product data.<br><br>**Fix:** Align the product lines with the Standard Message amounts so that both totals are equal.<br><br>**Review:** ❌ confirmed - On follow-up steps the DEV fills Nonfuel Amount and the single Product Amount from the same response value (runtime link, provisional) but keeps Fuel Purchase, Tax and Cash Amount at the literal value 1, so the product total is 3 short of the Segment 100 total whatever the response value is (p.229).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.229 (12-12)**, 12.3 Product Code Data Segment: "The total of product amounts in the segment must equal the total of the amounts [Element No. 41 (Fuel Purchase Amount), Element No. 58 (Nonfuel Amount), Element No. 99 (Tax Amount) and Element No. 17 (Cash Amount)] in the Standard Message Data Segment (Data Segment No. 100)." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=229>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.230 (12-13)**, 12.3 Product Code Data Segment: "5 77 Product Code 3 R Identifies the type of product sold or applicable discounts and/or coupons (negative Product Codes)." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=230>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.543 (F-21)**, Appendix F. Valid Payment Systems Product Codes: "Negative Codes (Code Nos. 900-949)" ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=543>)

</td>
<td align="left" valign="top">

**BR `mastercard_fleet`**<br>**Worked example - TC-002152** (BR4_TS1_TC24) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal (partially approved, then Purchase Reversal for the approved amount) → approved (to confirm)*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request; step 2 void (Transaction Type 8, entry mode 05) → Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-002152.step1.purchase.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/mastercard_fleet/test_data/TD-TC-002152.step1.purchase.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "05",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "126",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "080"
      },
      "AccountNumber": "5533402964972031",
      "CardDiscretionaryBlockData": "28122018642340413612",
      "EncryptedPINBlockData": "65A1DC054FA55ADEF1CFEA8F94978C439ABC",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "021521",
      "ApprovalNumber": "WOUZY9",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "042",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "1168",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "025",
      "EMVChipDataLength": "266",
      "EMVChipData": "01315F2A02000082020000840700000000000000950500000000009A030000009C01009F02060000000000009F03060000000000009F100800000000000000009F1A0200009F1E0800000000000000009F260800000000000000009F2701009F33030000009F34030000009F3501009F360200009F3704000000009F41030000009F530100",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "984",
      "EMVAdditionalInformation": "ULG2A9QQN0GI03OD6D3L36TKZLQHSRT8OOSG1DAY0YAOU1EREHMQEOF72F8ZYH4SEAOHP3L3CG6YS3QBZXDKE9R8NBX2O4MUV3KKOAZF6O5P9BT5M1DC3W3QNYNTPGMXZ34B4TRQQ56SCF8UABVXTY3CHDMT8IVUA7WK8EJ40N6W3SULNPMLFGD3XZA07P2C2A78A6E6P3XJO3S9AROFICE09D9PLJ23IJ1OLXW7VWRKWWMIZDPQOEVZMCL7EVZR9Y5RFCD732YHP7CEAABGIKS5KFL3MDXHVSLLL3763U0UU0TPEYM1DNBX3KRU2EPJM20TW9Q8ASS2XJJMZHS3WJHEQC2UBFICAP3O8DPKO66X0W50FY8X8OVC4R4TQ4JRZEOSB3RSZ5WW8F48E0EKG96A86B2PXWPXL9NW8JF9GW6RS640XSKWIL8MEC2E583ANZXP7TPMNVNRCVRN9VFD09UQM8OKLVTBVEWUF09SYL789MAW2P8YEEQV3KZ521LGSE46X05N6JCRR8G37R2O51LFL7IOJRVUSFYN1C7L33NV5T52MS4CFHR2N1YJHPIM4SLWSOJY7NHBOTS5SFWE82NUJU9LHGKA2OMPMOKL49F7ET9ILCO8H8CP6SXVMJTOH0MTJS7GVZ40E4J81XPHMWNY7AZ05BQNJH7MOVNJXWEGPIRJO11UJH5PSF8ZBZ4RV85JR2F20P8OPDN72QSSB9PV9RL8AMBHYVJ1UFR1EQBSNE35AG6JXHTVZBHC3MH5JUUCITBW48A50U5J0DH1B1KK6H2IAO82TQE41I3863N47QYY2SDYIHBD2VZNLYG5O4329MRQWVFI5VXW0MF1C3QYGGXPJC74ZESDBLYTSLYZZUEYOKY7OXA3H16GQK5T1JX3ZQ6L0VTLOJTSCJ0GCZKK3AZOKIB274ZQ8UP19PKMIWFDVXTC5AU6NI85ICV9IQHYB32AD12PY7CTXM8TQ9P"
    }
  }
}
```

<br>**Step 2 - void - Financial Transaction Request** ([TD-TC-002152.step2.void.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/mastercard_fleet/test_data/TD-TC-002152.step2.void.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "125",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "8",
        "CardType": "080"
      },
      "AccountNumber": "5533402964972031",
      "CardDiscretionaryBlockData": "28122018642340413612",
      "EncryptedPINBlockData": "A19001E4499DAE3414FCF13E3BFFED0DF4C6",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "750",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "021521",
      "ApprovalNumber": "OJI59M",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "027",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "2750",
      "ProductAmount": "750"  // ❌ ACTUAL "750" → ✅ EXPECTED: 753  [D-PRD-008]
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

**What is wrong:** Step 2 **Product Code Data Segment → ProductAmount**<br>• **Actual** = `750` ❌<br>• **Expected** = 753 ✅<br>• **Note**: sum of product amounts 750 vs Segment 100 FuelPurchaseAmount=1 + NonfuelAmount=750 + TaxAmount=1 + CashAmount=1 = 753; the runtime-linked amounts are filled from the same response value on both sides and cancel out, so the request is off by -3 whatever that value is<br><br>**Check by hand:** [TD-TC-002152.step2.void.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/mastercard_fleet/test_data/TD-TC-002152.step2.void.json>) → `/Financial Transaction Request/Product Code Data Segment/ProductAmount` → [PDF p.229](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=229>)

</td>
</tr>
</tbody>
</table>

---

## Defect 7: Follow-up references an original transaction of the wrong type

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Test cases / test data included</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Description</th>
<th align="left" valign="top">Example test data</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**13 of 99 BRs; 122 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 122 · `needs_client_input` 114 · `requires_review` 122<br>• `acormida_bp_paypoint_fleet` - 8 TC / 0 TD: TC-010270..TC-010271, TC-010277..TC-010278, TC-010283..TC-010284, TC-010289..TC-010290 ([BR sheet](<acormida_bp_paypoint_fleet/Defect_Report.md>))<br>• `buypass_fleet` - 8 TC / 0 TD: TC-006316..TC-006317, TC-006322..TC-006323, TC-006327..TC-006328, TC-006332..TC-006333 ([BR sheet](<buypass_fleet/Defect_Report.md>))<br>• `cardlock_bp_paypoint_fleet` - 8 TC / 0 TD: TC-010057..TC-010058, TC-010064..TC-010065, TC-010070..TC-010071, TC-010076..TC-010077 ([BR sheet](<cardlock_bp_paypoint_fleet/Defect_Report.md>))<br>• `fleet_one_fleet` - 8 TC / 0 TD: TC-026002..TC-026003, TC-026008..TC-026009, TC-026013..TC-026014, TC-026018..TC-026019 ([BR sheet](<fleet_one_fleet/Defect_Report.md>))<br>• `fleetcor2_fleet` - 8 TC / 0 TD: TC-006526..TC-006527, TC-006533..TC-006534, TC-006539..TC-006540, TC-006545..TC-006546 ([BR sheet](<fleetcor2_fleet/Defect_Report.md>))<br>• `fleetcor_fleet` - 8 TC / 0 TD: TC-008392..TC-008393, TC-008399..TC-008400, TC-008405..TC-008406, TC-008411..TC-008412 ([BR sheet](<fleetcor_fleet/Defect_Report.md>))<br>• `gascard_fleet` - 8 TC / 0 TD: TC-021611..TC-021612, TC-021617..TC-021618, TC-021622..TC-021623, TC-021627..TC-021628 ([BR sheet](<gascard_fleet/Defect_Report.md>))<br>• `mastercard_fleet` - 14 TC / 0 TD: **TC-002563**..TC-002564, TC-002569..TC-002570, TC-002575..TC-002576, TC-002580..TC-002581, TC-002585..TC-002586, TC-002591..TC-002592, TC-002596..TC-002597 ([BR sheet](<mastercard_fleet/Defect_Report.md>))<br>• `valero_fleet` - 8 TC / 0 TD: TC-003548..TC-003549, TC-003554..TC-003555, TC-003559..TC-003560, TC-003564..TC-003565 ([BR sheet](<valero_fleet/Defect_Report.md>))<br>• `voyager_fleet` - 14 TC / 0 TD: TC-025343..TC-025344, TC-025350..TC-025351, TC-025356..TC-025357, TC-025361..TC-025362, TC-025366..TC-025367, TC-025371..TC-025372, TC-025376..TC-025377 ([BR sheet](<voyager_fleet/Defect_Report.md>))<br>• `wex_iso_fleet` - 8 TC / 0 TD: TC-018279..TC-018280, TC-018286..TC-018287, TC-018292..TC-018293, TC-018298..TC-018299 ([BR sheet](<wex_iso_fleet/Defect_Report.md>))<br>• `wex_otr_fleet_fleet` - 8 TC / 0 TD: TC-022986..TC-022987, TC-022993..TC-022994, TC-022999..TC-023000, TC-023005..TC-023006 ([BR sheet](<wex_otr_fleet_fleet/Defect_Report.md>))<br>• `wright_express_fleet` - 14 TC / 0 TD: TC-021388..TC-021389, TC-021395..TC-021396, TC-021401..TC-021402, TC-021406..TC-021407, TC-021411..TC-021412, TC-021416..TC-021417, TC-021421..TC-021422 ([BR sheet](<wright_express_fleet/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test design defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-013` · High

</td>
<td align="left" valign="top">

**A Cancellation (S) and a preauthorized completion must follow an Authorization Only (3, 5 or B); a purchase reversal or void (8) a purchase or completion; a mail/phone reversal (C) a mail/phone purchase; a void of merchandise return (U) a merchandise return.**<br><br>**Why this is a defect:** ATL105 2026-5 Appendix G and the Authorization Only Reversal rules define which original each follow-up type cancels, reverses or completes.<br><br>**Effect:** The host cannot apply the follow-up to the original, so the flow is not a valid lifecycle.<br><br>**Fix:** Use the follow-up transaction type that matches the original (S for authorizations, 8 for purchases, C for mail/phone purchases, U for returns).<br><br>**Review:** ❌ confirmed - A follow-up references an original of the wrong type (e.g. Purchase Reversal 8 after a Merchandise Return 7, whose void is type U per Appendix G).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.546 (G-2)**, Appendix G Valid Transaction Type Codes: "Cancels a stored value card, credit Authorization Only transaction, and debit Authorization Only transaction." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=546>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.409 (13-69)**, 13.2 Element 86 Sequence Number: "The Authorization Only Reversal transaction enables a merchant to reverse the following credit card transactions within required timeframes: POS Authorization Only [Transaction Type code “3”]); POS Mail/Phone Authorization Only [Transaction Type code “B”]); and CAT Authorization Only [Transaction Type code “5”])." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=409>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.409 (13-69)**, 13.2 Element 86 Sequence Number: "In the case of a preauthorized transaction, the Sequence Number in the Purchase/Capture is the same Sequence Number as in the transaction’s Authorization Only request." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=409>)

</td>
<td align="left" valign="top">

**BR `mastercard_fleet`**<br>**Worked example - TC-002563** (BR4_TS15_TC3) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Purchase Reversal (authored flow FLOW-EMV-RETURN-VOID) → approved*<br>**Test case design:** RETURN / EMV_CONTACT; step 1 return (Transaction Type 7, entry mode 05) → EMV Financial Transaction Request; step 2 reversal (Transaction Type 8, entry mode 05) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/1):**

```jsonc
{
  "step": 2,
  "category": "REVERSAL",
  "category_label": "Purchase Reversal",
  "role": "reversal",
  "message": "Purchase Reversal",
  "code": "8",  // ❌ ACTUAL "reversal/void 8 (Purchase reversal) at step 2 follows step 1 7 (Merchandise return)" → ✅ EXPECTED: reversal/void of a Purchase/Capture (0, 4 or 6) or a preauthorized completion  [D-LIF-013]
  "prompt_code": null,
  "entry_code": "05",
  "of": 1,
  "links": "gen:FLOW-EMV-RETURN-VOID:2",
  "amount": null,
  "follow_on": true,
  "independent": false,
  "required_segments": [
    "100",
    "102"
  ],
  "link_defs": [
    {
      "type": "carry_request_field",
      "element_name": "Sequence Number",
      "source_rule_id": "BR-84-9",
      "source_page": 84,
      "rule": "The Sequence Number must be the Sequence Number contained in the original transaction.",
      "source_rule_ids": [
        "BR-84-9",
        "BR-89-8",
        "BR-98-4",
        "BR-102-13"
      ],
      "from_step": 1
    },
    {
      "type": "carry_request_field",
      "element_name": "Terminal Identifier",
      "source_rule_id": "BR-40-5",
      "source_page": 40,
      "rule": "Plan v7 W2: a follow-on of the same transaction is sent by the same device as its original (stated for TOR p.40 'A TOR must be sent from the same device as the original financial transaction request'; applied to every follow-on for matching).",
      "source_rule_ids": [
        "BR-40-5",
        "BR-45-1"
      ],
      "from_step": 1
    },
    {
      "type": "amount_relation",
      "element_name": "Nonfuel Amount",
      "source_rule_id": "BR-84-6",
      "source_page": 84,
      "rule": "Plan v7 W2: p.84 'The amount in a Reversal (Void) request must be the amount approved in the original transaction response' (full approval: equal to the original requested amount).",
      "relation": "equal",
      "source_rule_ids": [
        "BR-84-6",
        "BR-89-7",
        "BR-98-2",
        "BR-102-7"
      ],
      "from_step": 1
    }
  ],
  "settings": {},
  "execution": [],
  "harness": null,
  "harness_directive": null,
  "generated_tables": {},
  "response_tables": [],
  "outcome_profile": null,
  "unmatched_reference": null,
  "requires_prior_outcome": "any",
  "prior_outcome_basis": {
    "why": "the spec states no outcome this step needs from the one it follows"
  },
  "subtype": null,
  "context": null,
  "element_parts": null,
  "expect": {
    "tier": "ASSERT",
    "page": 403,
    "response_code": "0",
    "note": "the operation's applicable approved Response Code"
  }
}
```

<br>**Step 1 - return - EMV Financial Transaction Request** ([TD-TC-002563.step1.return.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/mastercard_fleet/test_data/TD-TC-002563.step1.return.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "05",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "126",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "7",
        "CardType": "080"
      },
      "AccountNumber": "5560897883164675",
      "CardDiscretionaryBlockData": "32022012980345789112",
      "EncryptedPINBlockData": "B864183B15972FDA71CEF1E9D82CB5B2E775",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "025631",
      "ApprovalNumber": "DHIFFS",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "042",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "1168",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "025",
      "EMVChipDataLength": "266",
      "EMVChipData": "01315F2A02000082020000840700000000000000950500000000009A030000009C01009F02060000000000009F03060000000000009F100800000000000000009F1A0200009F1E0800000000000000009F260800000000000000009F2701009F33030000009F34030000009F3501009F360200009F3704000000009F41030000009F530100",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "984",
      "EMVAdditionalInformation": "BZXRVC4TLLIHVS9X5PM2VNK2APDK0JK027JK8K0N0117U6UTF3IMWXH7B9AXZKYOD6PP1OP9UXMB1GQFVUQ8JNP5XU42KEGSEMPJUZ81Z36Y3YQX4OVO2S2KXT3686CJFB53KT4RPJWCXLIIKI0EH8TSQCBJOLBRAXX77956H1SLZVUYXLCUJHBTZRR8SDKK6AD1DMV9ORWAT4ID56JF0GMSP2AYQ3P9A5QZ424ME5SN5Z7CKYKMCG7J8E86JI7OPDJ74BEZDFXLMWTVEJKR7EIU8AHWA45GSKAA7KLJ1NSVVF6QLUUPH7Q51TOQ4NBG0FZ417DKSET7HSQ2BE5AFTFXGJTFYQIZJFLMST47QIOKW03W7DB8S149P9XFWFRRBMMQ54CSPKMQOE2Z4KLIBGT94DOUR4NEGDW5J1TFYZ6I45R53T0A93XFBUSGL10K9M084V3I1CR63EYVJJID3SJFWWGU0BUR4F6JXT3QJXSY7GJ7UGVB7G94CRT78RA67WXYFJDT1Z1MSYASEUMXEF6YQMXR45MJWQA1N6W5NEZSBKWKHF90X9Y6K0TQPNHNSN9DSS8KF6T8YFQ12GOJ04IGMLWSDVQ4EFKJ2A3HBBGDVRG3MKSIJ62F09OWXB3R8DUJNIFVBHEBBYG7RILN0F99843G9UWYDPM6XX3TBAN3LKCQOBYQ42YFHJJ0VKR1RO7131QI0UT9GBW6RYV9DFOWFRDAL2RQFQ4WCTU1SHWUUM411A9BI2YLE6W3OUQAURDGSMI66PR1F11ID469VJ37ZVFXC339QEJ1XIA7KVNVBZ5BSC6Y0V95G8JOF9CN92EFQEU7XCLVOF3YY4NFFGY47VR6UW02C5JO6RG5UITU0J58J66DXIEBYA91RSEBSKYH5RCB5561QRU3B6SWN5Z20PWLL5WMMNCX6MDQCRRDB924IKNKWN84QG78ZH768WD88LIYCSF3B1LWI56FVFM0"
    }
  }
}
```

<br>**Step 2 - reversal - Financial Transaction Request** ([TD-TC-002563.step2.reversal.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/mastercard_fleet/test_data/TD-TC-002563.step2.reversal.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "126",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "8",
        "CardType": "080"
      },
      "AccountNumber": "5560897883164675",
      "CardDiscretionaryBlockData": "32022012980345789112",
      "EncryptedPINBlockData": "3A7EAD99A3B3057FD16DBC31B96C65D47348",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "025631",
      "ApprovalNumber": "HDZTOJ",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

**What is wrong:** `/tx_legs/1/code`<br>• **Actual** = `reversal/void 8 (Purchase reversal) at step 2 follows step 1 7 (Merchandise return)` ❌<br>• **Expected** = reversal/void of a Purchase/Capture (0, 4 or 6) or a preauthorized completion ✅<br>• **Note**: follow-up type does not match its original<br><br>**Check by hand:** [test_cases.jsonl](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/mastercard_fleet/test_cases/test_cases.jsonl>) → `/tx_legs/1/code` → [PDF p.546](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=546>)

</td>
</tr>
</tbody>
</table>

---

## Defect 8: Card Label is not a listed code of four characters

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Test cases / test data included</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Description</th>
<th align="left" valign="top">Example test data</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**13 of 99 BRs; 228 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 228 · `needs_client_input` 228 · `requires_review` 228<br>• `american_express_credit` - 64 TC / 64 TD: **TC-000033**..TC-000035, TC-000073..TC-000075, TC-000115..TC-000117, TC-000162..TC-000164, TC-000201..TC-000203, TC-000240..TC-000242, TC-000278..TC-000280, TC-000318..TC-000320, TC-000332..TC-000334, TC-000342..TC-000344, TC-000361, TC-000380, TC-000397, TC-000413, TC-000429, TC-000445, TC-000461, TC-000477, TC-000487, TC-000504, TC-000511..TC-000512, TC-000517..TC-000518, TC-000523..TC-000524, TC-000528..TC-000529, TC-000533..TC-000534, TC-000538..TC-000539, TC-000543..TC-000544, TC-000548..TC-000549, TC-000552, TC-000556, TC-000560, TC-000563, TC-000566, TC-000569, TC-000572, TC-000575 ([BR sheet](<american_express_credit/Defect_Report.md>))<br>• `discover_network_credit` - 64 TC / 64 TD: TC-002727..TC-002729, TC-002768..TC-002770, TC-002811..TC-002813, TC-002862..TC-002864, TC-002902..TC-002904, TC-002942..TC-002944, TC-002981..TC-002983, TC-003023..TC-003025, TC-003038..TC-003040, TC-003048..TC-003050, TC-003067, TC-003086, TC-003103, TC-003119, TC-003135, TC-003151, TC-003167, TC-003183, TC-003193, TC-003210, TC-003217..TC-003218, TC-003223..TC-003224, TC-003229..TC-003230, TC-003234..TC-003235, TC-003239..TC-003240, TC-003244..TC-003245, TC-003249..TC-003250, TC-003254..TC-003255, TC-003258, TC-003262, TC-003266, TC-003269, TC-003272, TC-003275, TC-003278, TC-003281 ([BR sheet](<discover_network_credit/Defect_Report.md>))<br>• `esi_loyalty_canada_stored_value` - 8 TC / 8 TD: TC-008757, TC-008791, TC-008823, TC-008855, TC-008877, TC-008880, TC-008883, TC-008886 ([BR sheet](<esi_loyalty_canada_stored_value/Defect_Report.md>))<br>• `everywhere_gift_card_stored_value` - 8 TC / 8 TD: TC-009023, TC-009057, TC-009089, TC-009121, TC-009143, TC-009146, TC-009149, TC-009152 ([BR sheet](<everywhere_gift_card_stored_value/Defect_Report.md>))<br>• `first_data_loyalty_solutions_loyalty` - 16 TC / 16 TD: TC-011389..TC-011391, TC-011427..TC-011429, TC-011459..TC-011461, TC-011490..TC-011492, TC-011498, TC-011501, TC-011505, TC-011508 ([BR sheet](<first_data_loyalty_solutions_loyalty/Defect_Report.md>))<br>• `first_data_standard_gift_card_stored_value` - 8 TC / 8 TD: TC-017491, TC-017525, TC-017557, TC-017589, TC-017611, TC-017614, TC-017617, TC-017620 ([BR sheet](<first_data_standard_gift_card_stored_value/Defect_Report.md>))<br>• `hrs_stored_value` - 8 TC / 8 TD: TC-016404, TC-016438, TC-016470, TC-016502, TC-016524, TC-016527, TC-016530, TC-016533 ([BR sheet](<hrs_stored_value/Defect_Report.md>))<br>• `incomm_stored_value` - 12 TC / 12 TD: TC-006625, TC-006658, TC-006690, TC-006722, TC-006744, TC-006747, TC-006750, TC-006753, TC-006756, TC-006759, TC-006762, TC-006765 ([BR sheet](<incomm_stored_value/Defect_Report.md>))<br>• `netspend_stored_value` - 8 TC / 8 TD: TC-008491, TC-008525, TC-008557, TC-008589, TC-008611, TC-008614, TC-008617, TC-008620 ([BR sheet](<netspend_stored_value/Defect_Report.md>))<br>• `paypoint_stored_value` - 8 TC / 8 TD: TC-015366, TC-015400, TC-015432, TC-015464, TC-015486, TC-015489, TC-015492, TC-015495 ([BR sheet](<paypoint_stored_value/Defect_Report.md>))<br>• `safeway_stored_value` - 8 TC / 8 TD: TC-006900, TC-006934, TC-006966, TC-006998, TC-007020, TC-007023, TC-007026, TC-007029 ([BR sheet](<safeway_stored_value/Defect_Report.md>))<br>• `stored_value_systems_stored_value` - 8 TC / 8 TD: TC-020886, TC-020920, TC-020952, TC-020984, TC-021006, TC-021009, TC-021012, TC-021015 ([BR sheet](<stored_value_systems_stored_value/Defect_Report.md>))<br>• `the_home_depot_gift_card_stored_value` - 8 TC / 8 TD: TC-017225, TC-017259, TC-017291, TC-017323, TC-017345, TC-017348, TC-017351, TC-017354 ([BR sheet](<the_home_depot_gift_card_stored_value/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 105 Totals data)<br>`D-TOT-008` · High

</td>
<td align="left" valign="top">

**Each category total starts with a listed Card Label, left-aligned and space-filled to four characters.**<br><br>**Why this is a defect:** ATL105 2026-5 lists the Card Labels that identify the total buckets and defines Card Label as four alphanumeric characters, left-aligned and space-filled.<br><br>**Effect:** A wrong or mis-padded label shifts the category totals and the host cannot assign the totals to a bucket.<br><br>**Fix:** Use the listed Card Label of the bucket, padded with spaces on the right to four characters.<br><br>**Review:** ❌ confirmed - Card Label must be one of the Card Labels that identify the total buckets (p.237), four alphanumeric characters left-aligned and space-filled (Element 13, p.372); the DEV put a stand-in such as 5164, 9300 or 4506 (awaiting_client_value, marked CARD_LABEL_MISSING), which is not a listed label.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.372 (13-32)**, 13.2 Element 13 Card Label: "Fixed length of four alphanumeric characters; left-aligned and space-filled" ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=372>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.237 (12-20)**, 12.6 Totals Data Segment: "1. MasterCardÂ®/VisaÂ® (CC) 2. AmexÂ® (TE) 3. DiscoverÂ® Network, Diners ClubÂ®, JCBÂ® (DS) 4. Preauthorization (AO) 5. Debit (DB) 6. Fleet (FL) 7. Cash (CS) 8. Proprietary Card (PR) 9. Check (CK) 10. EBT Food Stamp (EF) 11. EBT Cash Benefit (EC) 12. Stored Value Card Activation/Deactivation (SV1) 13. Stored Value Card Purchase/Capture /Merchandise Return (SV2) 14. Stored Value Card Replacement (SV3) 15. Stored Value Card Recharge (SV4) 16. ECA/ TeleCheckÂ® service (ECA) 17. EBT version of WIC (EWIC) 18. EBT child care (EK)" ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=237>)

</td>
<td align="left" valign="top">

**BR `american_express_credit`**<br>**Worked example - TC-000033** (BR1_TS1_TC34) · Positive · running_total<br>**Name:** *BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal, then Totals Request (totals before/after the flow) → approved*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request; step 2 reversal (Transaction Type 8, entry mode 05) → Financial Transaction Request; step 3 totals (Transaction Type None, entry mode None) → Totals Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-000033.step1.purchase.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/american_express_credit/test_data/TD-TC-000033.step1.purchase.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "120",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "342742425512526",
      "CardDiscretionaryBlockData": "300420184319859",
      "EncryptedPINBlockData": "7AD71EBCF6ADDC08BFC5B7A9A3EB6D919B55",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "000331",
      "ApprovalNumber": "93PM8H",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "042",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0202",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "290",
      "EMVChipData": "01435F2A0208405F340101820258008406A00000002501950580000080009A032601289C01099F02060000000015039F03060000000000019F0606A000000025019F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26088A5DF5705ECC8ED69F2701809F3303E0F0C89F34035E03029F3501229F3602B3A09F37043B46BB209F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

<br>**Step 2 - reversal - Financial Transaction Request** ([TD-TC-000033.step2.reversal.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/american_express_credit/test_data/TD-TC-000033.step2.reversal.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "120",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "8",
        "CardType": "020"
      },
      "AccountNumber": "342742425512526",
      "CardDiscretionaryBlockData": "300420184319859",
      "EncryptedPINBlockData": "FBA8C089B855C115E25F0F7EFD649A5883F2",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "000331",
      "ApprovalNumber": "S97BNA",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

<br>**Step 3 - totals - Totals Request** ([TD-TC-000033.step3.totals.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/american_express_credit/test_data/TD-TC-000033.step3.totals.json>))

```jsonc
{
  "Totals Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "01",
    "Totals Data Segment": {
      "SegmentType": "105",
      "SegmentLength": "101",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": "990",
      "EmployeeNumber": "",
      "Password": "",
      "TotalsDate": "111111",
      "HardwareVersion": "BY307DL6",
      "SoftwareVersion": "AZQ36IAR",
      "FirmwareVersion": "TUGUHX8B",
      "SequenceNumber": "000332",
      "CurrencyCode": "840",
      "GrandTotal": "00000000",
      "CardLabel": "5164",  // ❌ ACTUAL "5164" → ✅ EXPECTED: one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4  [D-TOT-008]
      "CardTypeTotalCount": "00001",
      "CardTypeTotalAmount": "00000000"
    }
  }
}
```

**What is wrong:** Step 3 **Totals Data Segment → CardLabel**<br>• **Actual** = `5164` ❌<br>• **Expected** = one of CC/TE/DS/AO/DB/FL/CS/PR/CK/EF/EC/SV1/SV2/SV3/SV4/ECA/EWIC/EK, left-aligned, space-filled to 4 ✅<br>• **Note**: category 1: '5164' is not a Card Label code<br><br>**Check by hand:** [TD-TC-000033.step3.totals.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/american_express_credit/test_data/TD-TC-000033.step3.totals.json>) → `/Totals Request/Totals Data Segment/CardLabel` → [PDF p.372](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=372>)

</td>
</tr>
</tbody>
</table>

---

## Defect 9: EMV request sent for a transaction type not supported for EMV

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Test cases / test data included</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Description</th>
<th align="left" valign="top">Example test data</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**9 of 99 BRs; 27 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 27 · `needs_client_input` 21 · `requires_review` 27<br>• `accel_debit` - 3 TC / 3 TD: **TC-007146**..TC-007148 ([BR sheet](<accel_debit/Defect_Report.md>))<br>• `interlink_debit` - 3 TC / 3 TD: TC-015748..TC-015750 ([BR sheet](<interlink_debit/Defect_Report.md>))<br>• `maestro_direct_debit` - 3 TC / 3 TD: TC-013231..TC-013233 ([BR sheet](<maestro_direct_debit/Defect_Report.md>))<br>• `nyce_debit` - 3 TC / 3 TD: TC-009273..TC-009275 ([BR sheet](<nyce_debit/Defect_Report.md>))<br>• `pulse_debit` - 3 TC / 3 TD: TC-004037..TC-004039 ([BR sheet](<pulse_debit/Defect_Report.md>))<br>• `shazam_debit` - 3 TC / 3 TD: TC-018351..TC-018353 ([BR sheet](<shazam_debit/Defect_Report.md>))<br>• `star_debit` - 3 TC / 3 TD: TC-004682..TC-004684 ([BR sheet](<star_debit/Defect_Report.md>))<br>• `voyager_fleet` - 3 TC / 3 TD: TC-025134..TC-025135, TC-025138 ([BR sheet](<voyager_fleet/Defect_Report.md>))<br>• `wright_express_fleet` - 3 TC / 3 TD: TC-021117..TC-021118, TC-021122 ([BR sheet](<wright_express_fleet/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test design defect**<br>(Card program support)<br>`D-PRG-004` · High

</td>
<td align="left" valign="top">

**An EMV Financial Transaction Request may carry only transaction types supported for EMV: Purchase/Capture, Authorization Only, Merchandise Return, Purchase Reversal, Balance Inquiry, Cancellation and Time-out Reversal.**<br><br>**Why this is a defect:** ATL105 2026-5 section 10.14.2.4 lists the transactions supported for EMV card processing; mail/phone transactions, void of merchandise return and account verification are not listed.<br><br>**Effect:** The host does not support the EMV request for that transaction type.<br><br>**Fix:** Send the step as a Financial Transaction Request without EMV data, or use a transaction type supported for EMV.<br><br>**Review:** ❌ confirmed - A mail/phone or account-verification transaction type is sent as an EMV chip-read request, which section 10.14 does not list as an EMV point-of-sale transaction.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.161 (10-82)**, 10.14.2.4 Supported Transaction Types: "The following point-of-sale transactions are supported for EMV card processing: • Purchase • Purchase/Capture • Authorization Only • Merchandise Return • Purchase Reversal • Balance Inquiry • Cancellation • Time-out Reversal (TOR)" ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=161>)

</td>
<td align="left" valign="top">

**BR `accel_debit`**<br>**Worked example - TC-007146** (BR19_TS1_TC35) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Mail/Phone Purchase (support to confirm) → outcome awaits SME*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 moto_purchase (Transaction Type 6, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - moto_purchase - EMV Financial Transaction Request** ([TD-TC-007146.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/accel_debit/test_data/TD-TC-007146.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "6",  // ❌ ACTUAL "6 (Mail/Phone Purchase)" → ✅ EXPECTED: a transaction type supported for EMV card processing (0, 3, 4, 5, 7, 8, E, S, Z)  [D-PRG-004]
        "CardType": "011"
      },
      "AccountNumber": "062147779918110325606687",
      "CardDiscretionaryBlockData": "925078593682390905146730060162819005172276251515452",
      "EncryptedPINBlockData": "AB7AF38B88F5C8D0B3CB13EE0AB523857ACD",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "071461",
      "ApprovalNumber": "BH6SLD",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "042",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0102100004"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "1168",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "025",
      "EMVChipDataLength": "266",
      "EMVChipData": "01315F2A02000082020000840700000000000000950500000000009A030000009C01009F02060000000000009F03060000000000009F100800000000000000009F1A0200009F1E0800000000000000009F260800000000000000009F2701009F33030000009F34030000009F3501009F360200009F3704000000009F41030000009F530100",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "984",
      "EMVAdditionalInformation": "ZMOX8VX3SV5SB7YR36F3NYVVSG7BI9COUYROT0YMTCK6LQYROZW06HCS4WS1NZBJDF4U71VAA7C9PZPF8HQ46CC485TFS11BJ72P7J0OBMFN1MH5LTSAURV6PZP39LC2L27WFX5ACW5NHYGQ888NK2JISO6LSB9UWMTT18H2D65K47N2JCW12HOQZE9PF1KPRW6EXIYKIGQ7TRW8HXXJUFDTR1SX4UO44M2MXVJMBN8IHZRX2VS6A7AS3Q9D67ILMLTSMTJULTTKTMON8YEMGFS1MJERAQZ5Z5JPG93AP3899MCAV0VW6QIXT1TFTSRWJ1O2EOR8RTFC6F5OBEVSBHLOKN0EM1XT2P4DIH6VLGCJV21CA8CTQC2I7D6RR5IVPXD6KPOZNFTEXAX5HY43278N98TLV0W67LV7264A4UBOU028CB89392LIG6P3TY2MLMWAV46INM1I5ON9ERT2ZVYWF2VXN6KNJ1D7J3WXIQ93QDSJVBUISOWO3QY4GLW5DVOOPGG5HWG1OYOOJJUV77DCY8MCQ9B344H5HOX9I3L335QRV289YJZZVE19NVPP2RWIS4CYYLHM20IRL5ILAWZAF92DGA70MK9FLYD35NUS2Z7K4ULLQELWGSDFB16ZU3THKNSVSJKGY0YN51A3DGMQEFYDJQR4TNQNM9CX3BNLZQUKUWA59LIMYBBHPUPS0MBBJAY1NB7JJTQY3DE7NIRD4X48IH1IPUON5PU99MDDIW8A8W4X1HGPMY61WAAN1Q2QWGR8XKQLEBFKV7P4GT8TSMKHY6ZT5YIGYD1DOGMZI41GY8Y1RMX3080AZNK1QQSWKQ86ZW39UNUMYP2D2OUDV5PI3YXZJLSLHH1PL4ITEIWD311RHOXE2UZ0TT4PVLDT89D54F9KOKX2BC9XM3URRXK6ZSHZTX7J2UGJ7PJKK6H885GLBXIRWHAPUQKT4S9NUDRBE3A2DR3SJYWDUWU"
    }
  }
}
```

**What is wrong:** Step 1 **Standard Message Data Segment → TransactionType**<br>• **Actual** = `6 (Mail/Phone Purchase)` ❌<br>• **Expected** = a transaction type supported for EMV card processing (0, 3, 4, 5, 7, 8, E, S, Z) ✅<br>• **Note**: EMV Financial Transaction Request at step 1<br><br>**Check by hand:** [TD-TC-007146.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/accel_debit/test_data/TD-TC-007146.json>) → `/EMV Financial Transaction Request/Standard Message Data Segment/PromptCode/TransactionType` → [PDF p.161](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=161>)

</td>
</tr>
</tbody>
</table>

---

## Defect 10: Transaction type not supported for credit card processing

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Test cases / test data included</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Description</th>
<th align="left" valign="top">Example test data</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**5 of 99 BRs; 5 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 5 · `requires_review` 5<br>• `american_express_credit` - 1 TC / 1 TD: **TC-000131** ([BR sheet](<american_express_credit/Defect_Report.md>))<br>• `discover_network_credit` - 1 TC / 1 TD: TC-002831 ([BR sheet](<discover_network_credit/Defect_Report.md>))<br>• `mastercard_credit` - 1 TC / 1 TD: TC-001569 ([BR sheet](<mastercard_credit/Defect_Report.md>))<br>• `moneris_canada_credit` - 1 TC / 1 TD: TC-005712 ([BR sheet](<moneris_canada_credit/Defect_Report.md>))<br>• `visa_credit` - 1 TC / 1 TD: TC-000820 ([BR sheet](<visa_credit/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test design defect**<br>(Card program support)<br>`D-PRG-002` · High

</td>
<td align="left" valign="top">

**Each financial step of a credit card test case must use a Transaction Type that section 10.1.2 lists as supported for credit (0, 3, 4, 5, 6, 7, 8, B, C, E, S, U, Z).**<br><br>**Why this is a defect:** ATL105 2026-5 section 10.1.2 lists the point-of-sale and customer-activated transactions supported for credit card processing; other Appendix G types, such as Account Verification, are not listed for credit.<br><br>**Effect:** The host does not support the request for a credit card, so the test cannot exercise its intent.<br><br>**Fix:** Use a supported credit transaction type, or move the scenario to a program that supports it.<br><br>**Review:** ❌ confirmed - The transaction type is not in the list of point-of-sale transactions supported for credit card processing (p.83).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.83 (10-4)**, 10.1.2 Supported Transaction Types: "The following point-of-sale transactions are supported for credit card processing: • Purchase/Capture • Purchase Reversal • Authorization Only • Merchandise Return • Time-out Reversal • Mail/Phone Purchase • Mail/Phone Authorization Only • Mail/Phone Reversal • Void of Merchandise Return • Balance Inquiry • Partial Approval • Authorization Only Reversal" ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=83>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.546 (G-2)**, Appendix G Valid Transaction Type Codes: "A Account Verification Account verification" ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=546>)

</td>
<td align="left" valign="top">

**BR `american_express_credit`**<br>**Worked example - TC-000131** (BR1_TS3_TC33) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 American Express Credit MERCHANT 01 POS Magnetic Stripe Account Verification (support to confirm) → outcome awaits SME*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 account_verification (Transaction Type A, entry mode 90) → Financial Transaction Request<br>**Step 1 - account_verification - Financial Transaction Request** ([TD-TC-000131.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/american_express_credit/test_data/TD-TC-000131.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "120",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "A",  // ❌ ACTUAL "A (Account Verification)" → ✅ EXPECTED: a transaction type supported for credit card processing (0, 3, 4, 5, 6, 7, 8, B, C, E, S, U, Z)  [D-PRG-002]
        "CardType": "020"
      },
      "AccountNumber": "340570082470585",
      "CardDiscretionaryBlockData": "290610138629707",
      "EncryptedPINBlockData": "755556C551B0682BDA7D249F722E78C44176",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "001311",
      "ApprovalNumber": "ZVAP01",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "901"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Standard Message Data Segment → TransactionType**<br>• **Actual** = `A (Account Verification)` ❌<br>• **Expected** = a transaction type supported for credit card processing (0, 3, 4, 5, 6, 7, 8, B, C, E, S, U, Z) ✅<br>• **Note**: step 1<br><br>**Check by hand:** [TD-TC-000131.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/american_express_credit/test_data/TD-TC-000131.json>) → `/Financial Transaction Request/Standard Message Data Segment/PromptCode/TransactionType` → [PDF p.83](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=83>)

</td>
</tr>
</tbody>
</table>

---

## Defect 11: Negative test does not actually break the constraint it targets

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Test cases / test data included</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Description</th>
<th align="left" valign="top">Example test data</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**4 of 99 BRs; 4 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 4 · `needs_client_input` 4<br>• `comdata_fleet_fleet` - 1 TC / 1 TD: **TC-010952** ([BR sheet](<comdata_fleet_fleet/Defect_Report.md>))<br>• `mastercard_fleet` - 1 TC / 1 TD: TC-002684 ([BR sheet](<mastercard_fleet/Defect_Report.md>))<br>• `voyager_fleet` - 1 TC / 1 TD: TC-025385 ([BR sheet](<voyager_fleet/Defect_Report.md>))<br>• `wright_express_fleet` - 1 TC / 1 TD: TC-021429 ([BR sheet](<wright_express_fleet/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test design defect**<br>(Test case design)<br>`D-DSN-005` · High

</td>
<td align="left" valign="top">

**The value a negative test sends for its declared target must really break the declared 2026-5 constraint (length, empty, character type, missing field or missing segment).**<br><br>**Why this is a defect:** 2026-5 Chapter 13 fixes each element's character type and maximum length; a negative test only tests that limit if the sent value is outside it.<br><br>**Effect:** The negative test sends a valid request and cannot prove the host rejects the targeted violation.<br><br>**Fix:** Change the target value in the test data so it breaks the declared 2026-5 limit, or correct the declared violation.<br><br>**Review:** ❌ confirmed - The negative test's declared target is not present in the test data, so the test does not contain its own negative condition.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.361 (13-21)**, 13.2 element information legend: "Maximum data length in bytes" ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=361>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.223 (12-6)**, 12.1 Standard Message Data Segment: "When a field is not populated, still send the Field Separator." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=223>)

</td>
<td align="left" valign="top">

**BR `comdata_fleet_fleet`**<br>**Worked example - TC-010952** (BR31_TS70_TC1) · Negative · N-C4 · negative class empty_value<br>**Name:** *BUYPASS ATL105 COMDATA Fleet Fleet SAMPLE Petroleum POS Contactless Magnetic Stripe Authorization Only Required field Product Code sent empty → declined (support to confirm)*<br>**Test case design:** AUTH_ONLY / CONTACTLESS_MAGSTRIPE; step 1 None (Transaction Type None, entry mode None) → Financial Transaction Request<br>**Step 1 -  - Financial Transaction Request** ([TD-TC-010952.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/comdata_fleet_fleet/test_data/TD-TC-010952.json>)) 🎯 negative target: Product Code Data Segment/ProductCode

```jsonc
{
  "Financial Transaction Request": {  // ❌ MISSING  → ✅ EXPECTED: present and ""
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "127",
      "InformationByte": "0",
      "TerminalIdentifier": "KC47645707001",
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "053"
      },
      "AccountNumber": "101961489654974073668572",
      "CardDiscretionaryBlockData": "017006656129780421597288491433742626395727444060248",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "109521",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "5683394261",
      "JobNumber": "4328996703",
      "DriverIdentificationNumber": "4996731176",
      "FleetEmployeeNumber": "7741752442",
      "License": "0724263853",
      "JobID": "198710916079",
      "Department": "155072552082",
      "CustomerData": "881538334374",
      "UserID": "343388583800",
      "VehicleID": "82633756",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "911"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 ** → **<br>• **Actual** = `(absent)` ❌<br>• **Expected** = present and "" ✅<br>• **Note**: Product Code: declared deliberate_violation_empty is not present in the test data<br><br>**Check by hand:** [TD-TC-010952.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/comdata_fleet_fleet/test_data/TD-TC-010952.json>) → `/Financial Transaction Request/Product Code Data Segment` → [PDF p.361](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=361>)

</td>
</tr>
</tbody>
</table>

---

## Defect 12: Segment 111 Segment Length does not match the segment's actual content

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Test cases / test data included</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Description</th>
<th align="left" valign="top">Example test data</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**4 of 99 BRs; 70 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 70 · `needs_client_input` 70 · `requires_review` 70 · `blocked_verification` 70<br>• `discover_network_credit` - 16 TC / 16 TD: TC-002713..TC-002714, TC-002755..TC-002756, TC-002797..TC-002798, TC-002850..TC-002851, TC-002890..TC-002891, TC-002930..TC-002931, TC-002969..TC-002970, TC-003010..TC-003011 ([BR sheet](<discover_network_credit/Defect_Report.md>))<br>• `mastercard_credit` - 20 TC / 20 TD: **TC-001435**..TC-001436, TC-001456..TC-001457, TC-001478..TC-001479, TC-001498..TC-001499, TC-001521..TC-001522, TC-001590..TC-001591, TC-001631..TC-001632, TC-001672..TC-001673, TC-001717..TC-001718, TC-001759..TC-001760 ([BR sheet](<mastercard_credit/Defect_Report.md>))<br>• `mastercard_fleet` - 14 TC / 14 TD: TC-002142..TC-002143, TC-002189..TC-002190, TC-002237..TC-002238, TC-002314..TC-002315, TC-002360..TC-002361, TC-002405..TC-002406, TC-002450..TC-002451 ([BR sheet](<mastercard_fleet/Defect_Report.md>))<br>• `visa_credit` - 20 TC / 20 TD: TC-000686..TC-000687, TC-000711..TC-000712, TC-000733..TC-000734, TC-000757..TC-000758, TC-000780..TC-000781, TC-000841..TC-000842, TC-000886..TC-000887, TC-000931..TC-000932, TC-000980..TC-000981, TC-001025..TC-001026 ([BR sheet](<visa_credit/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-001` · High

</td>
<td align="left" valign="top">

**Segment Length of Segment 111 must equal 3 (Segment Type) + 1 (Field Separator) + 3 (Segment Length) + 1 (Field Separator) + the indicator, length and data characters of every repetition + 1 (Field Separator after the last repetition), written as three zero-padded digits.**<br><br>**Why this is a defect:** 2026-5 computes Segment Length from the lengths of all data elements plus their Field Separators, places separators only after Segment Type, after Segment Length and after the final repetition, and allows four digits only for the listed segments, which excludes Segment 111.<br><br>**Effect:** The host finds the end of the segment through Segment Length; a wrong value shifts or truncates the variable information, so the request is rejected or its tables are misread.<br><br>**Fix:** Recompute Segment Length from the current repetitions with the formula and write it as three zero-padded digits; recompute it whenever a table, length or data value in Segment 111 changes.<br><br>**Review:** ❌ confirmed - Segment 111 Segment Length does not count all indicator, length and data characters plus separators (p.246, p.406).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.246 (12-29)**, 12.10 Variable Information Data Segment: "There is a Field Separator between Field Nos. 1 and 2 and between Field No. 2 and Variable Information Section.  Field Separators are not between the elements in Variable Information Section.  Field Separators are not between repetitions of Variable Information Section.  A Field Separator follows the final Variable Information Section." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=246>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.406 (13-66)**, 13.2 Element 84 Segment Length: "This figure is calculated using the lengths of all data elements in the segment plus all Field Separators/Product Data Field Delimiters related to those elements." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=406>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.406 (13-66)**, 13.2 Element 84 Segment Length: "Segment Length can only have a length of 4 digits when transmitting the following Data Segments.  It cannot have a length of 4 digits when sending any other segment." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=406>)

</td>
<td align="left" valign="top">

**BR `mastercard_credit`**<br>**Worked example - TC-001435** (BR3_TS1_TC22) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with cvv2 = mismatch → approved (to confirm)*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-001435.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/mastercard_credit/test_data/TD-TC-001435.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "121",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "5116415707786596",
      "CardDiscretionaryBlockData": "270120124537253",
      "EncryptedPINBlockData": "3409BF254DF4272400501C07377821DAF306",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "014351",
      "ApprovalNumber": "0CI2N6",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "048",  // ❌ ACTUAL "048" → ✅ EXPECTED: 051  [D-VI-001]
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        },
        {
          "VariableInformationIndicator": "004",
          "VariableInformationLength": "<AWAITING:VariableInformationLength[4]>",
          "VariableInformation": "040"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "294",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000041010950580000080009A032601209C01099F02060000000015039F03060000000000019F0607A00000000410109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260805E4A33742C763D29F2701809F3303E0F0C89F34035E03029F3501229F360276959F37047DD401099F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → SegmentLength**<br>• **Actual** = `048` ❌<br>• **Expected** = 051 ✅<br>• **Corrected value** = `051`<br>• **Note**: expected 8 (Segment Type + FS + Segment Length + FS) + 42 (repetitions: indicator + length + data) + 1 (final FS) = 51; placeholder values counted at their fixed 3-character width<br><br>**Check by hand:** [TD-TC-001435.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/mastercard_credit/test_data/TD-TC-001435.json>) → `/EMV Financial Transaction Request/Variable Information Data Segment/SegmentLength` → [PDF p.246](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=246>)

</td>
</tr>
</tbody>
</table>

---

## Defect 13: Cash back amount sent on a Visa or MasterCard credit transaction

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Test cases / test data included</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Description</th>
<th align="left" valign="top">Example test data</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**2 of 99 BRs; 1,241 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 1,241 · `needs_client_input` 739 · `requires_review` 1,241 · `blocked_verification` 40<br>• `mastercard_credit` - 592 TC / 908 TD: TC-001415..TC-001500, TC-001502..TC-001505, TC-001507..TC-001510, TC-001516..TC-001535, TC-001538..TC-001540, TC-001544, TC-001560, TC-001569..TC-001570, TC-001572..TC-001575, TC-001577..TC-001580, TC-001586..TC-001602, TC-001605..TC-001607, TC-001611, TC-001613..TC-001616, TC-001618..TC-001621, TC-001627..TC-001643, TC-001646..TC-001648, TC-001652, TC-001654..TC-001657, TC-001659..TC-001662, TC-001668..TC-001684, TC-001687..TC-001689, TC-001693..TC-001694, TC-001696..TC-001699, TC-001701..TC-001704, TC-001710..TC-001731, TC-001733..TC-001735, TC-001739, TC-001741..TC-001744, TC-001746..TC-001749, TC-001755..TC-001760, TC-001762..TC-001772, TC-001775..TC-001777, TC-001781..TC-002032, TC-002034..TC-002038, TC-002040..TC-002043, TC-002046, TC-002048..TC-002049, TC-002052, TC-002054..TC-002055, TC-002058, TC-002060..TC-002111, TC-002115 ([BR sheet](<mastercard_credit/Defect_Report.md>))<br>• `visa_credit` - 649 TC / 990 TD: **TC-000666**..TC-000759, TC-000761..TC-000765, TC-000767..TC-000770, TC-000776..TC-000796, TC-000798..TC-000802, TC-000804, TC-000807, TC-000814, TC-000820..TC-000821, TC-000823..TC-000827, TC-000829..TC-000832, TC-000838..TC-000855, TC-000857..TC-000861, TC-000863, TC-000866, TC-000868..TC-000872, TC-000874..TC-000877, TC-000883..TC-000900, TC-000902..TC-000906, TC-000908, TC-000911, TC-000913..TC-000917, TC-000919..TC-000922, TC-000928..TC-000945, TC-000947..TC-000951, TC-000953, TC-000956, TC-000958..TC-000962, TC-000964..TC-000967, TC-000973..TC-000994, TC-000996..TC-001000, TC-001002, TC-001005, TC-001007..TC-001011, TC-001013..TC-001016, TC-001022..TC-001026, TC-001028..TC-001040, TC-001042..TC-001046, TC-001048, TC-001051..TC-001318, TC-001321..TC-001325, TC-001328..TC-001331, TC-001335, TC-001337..TC-001338, TC-001342, TC-001344..TC-001345, TC-001349, TC-001351..TC-001407, TC-001414 ([BR sheet](<visa_credit/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-004` · High

</td>
<td align="left" valign="top">

**Visa and MasterCard credit (card type 020) requests must not carry a Cash Amount, because cash back is not supported for these transactions.**<br><br>**Why this is a defect:** 2026-5 defines Cash Amount as the cash back amount and states that cash back is not supported for Visa or MasterCard credit and signature debit transactions.<br><br>**Effect:** The request asks for an unsupported cash-back credit transaction and its total differs from the intended amount, so the intended credit transaction cannot be exercised as designed.<br><br>**Fix:** Leave Cash Amount empty (keep its Field Separator) on Visa and MasterCard credit requests.<br><br>**Review:** ❌ confirmed - Cash Amount is sent on Visa/MasterCard credit, which First Data does not support (p.160).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.160 (10-81)**, 10.14.1 Process Overview: "First Data does not support cashback for Visa or MasterCard credit / Signature Debit transactions." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=160>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.375 (13-35)**, 13.2 Element 17 Cash Amount: "Identifies the cash back amount of a transaction." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=375>)

</td>
<td align="left" valign="top">

**BR `visa_credit`**<br>**Worked example - TC-000666** (BR2_TS1_TC2) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-000666.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/visa_credit/test_data/TD-TC-000666.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "121",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "4573946724549152",
      "CardDiscretionaryBlockData": "270220186604409",
      "EncryptedPINBlockData": "AB9A851361B9554A294729F32D6713236A36",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",  // ❌ ACTUAL "1" → ✅ EXPECTED: (not populated: cash back is not supported for Visa/MasterCard credit)  [D-PRS-004]
      "SequenceNumber": "006661",
      "ApprovalNumber": "CTVA7K",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "042",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "294",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000031010950580000080009A032601289C01099F02060000000015039F03060000000000019F0607A00000000310109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26085F7110D58ED6EAE19F2701809F3303E0F0C89F34035E03029F3501229F36024D3D9F3704D3F2FD049F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

**What is wrong:** Step 1 **Standard Message Data Segment → CashAmount**<br>• **Actual** = `1` ❌<br>• **Expected** = (not populated: cash back is not supported for Visa/MasterCard credit) ✅<br><br>**Check by hand:** [TD-TC-000666.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/visa_credit/test_data/TD-TC-000666.json>) → `/EMV Financial Transaction Request/Standard Message Data Segment/CashAmount` → [PDF p.160](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=160>)

</td>
</tr>
</tbody>
</table>

---

## Defect 14: Fraud Enhanced Data (Table 039) is not a valid DDMMCCYY date

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Test cases / test data included</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Description</th>
<th align="left" valign="top">Example test data</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**79 of 99 BRs; 371 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 371 · `needs_client_input` 371 · `requires_review` 371 · `blocked_verification` 10<br>• `a_toda_hora_banco_popular_debit` - 3 TC / 3 TD: TC-012336, TC-012381, TC-012420 ([BR sheet](<a_toda_hora_banco_popular_debit/Defect_Report.md>))<br>• `a_toda_hora_banco_popular_ebt` - 4 TC / 4 TD: TC-012628, TC-012669, TC-012702, TC-012736 ([BR sheet](<a_toda_hora_banco_popular_ebt/Defect_Report.md>))<br>• `a_toda_hora_global_debit` - 3 TC / 3 TD: TC-019310, TC-019355, TC-019394 ([BR sheet](<a_toda_hora_global_debit/Defect_Report.md>))<br>• `a_toda_hora_global_ebt` - 4 TC / 4 TD: TC-019602, TC-019643, TC-019676, TC-019710 ([BR sheet](<a_toda_hora_global_ebt/Defect_Report.md>))<br>• `accel_debit` - 7 TC / 7 TD: TC-007105, TC-007159, TC-007199, TC-007238, TC-007277, TC-007316, TC-007355 ([BR sheet](<accel_debit/Defect_Report.md>))<br>• `acormida_bp_paypoint_fleet` - 4 TC / 4 TD: TC-010093, TC-010134, TC-010165, TC-010198 ([BR sheet](<acormida_bp_paypoint_fleet/Defect_Report.md>))<br>• `acs_direct_ebt` - 4 TC / 4 TD: TC-022453, TC-022494, TC-022527, TC-022561 ([BR sheet](<acs_direct_ebt/Defect_Report.md>))<br>• `acs_wic_ebt` - 3 TC / 3 TD: TC-023206, TC-023242, TC-023272 ([BR sheet](<acs_wic_ebt/Defect_Report.md>))<br>• `alliance_data_systems_proprietary` - 6 TC / 6 TD: TC-024608, TC-024641, TC-024673, TC-024709, TC-024740, TC-024772 ([BR sheet](<alliance_data_systems_proprietary/Defect_Report.md>))<br>• `american_express_credit` - 8 TC / 8 TD: **TC-000008**, TC-000049, TC-000089, TC-000139, TC-000178, TC-000217, TC-000256, TC-000294 ([BR sheet](<american_express_credit/Defect_Report.md>))<br>• `bank_of_america_deluxe_ebt` - 4 TC / 4 TD: TC-016791, TC-016832, TC-016865, TC-016899 ([BR sheet](<bank_of_america_deluxe_ebt/Defect_Report.md>))<br>• `bank_of_america_direct_debit` - 3 TC / 3 TD: TC-014420, TC-014465, TC-014504 ([BR sheet](<bank_of_america_direct_debit/Defect_Report.md>))<br>• `bank_of_america_paypoint_debit` - 3 TC / 3 TD: TC-013830, TC-013875, TC-013914 ([BR sheet](<bank_of_america_paypoint_debit/Defect_Report.md>))<br>• `buycheck_check` - 4 TC / 4 TD: TC-022637, TC-022672, TC-022696, TC-022721 ([BR sheet](<buycheck_check/Defect_Report.md>))<br>• `buypass_fleet` - 4 TC / 4 TD: TC-006147, TC-006187, TC-006217, TC-006249 ([BR sheet](<buypass_fleet/Defect_Report.md>))<br>• `car_care_proprietary` - 7 TC / 7 TD: TC-012812, TC-012844, TC-012875, TC-012910, TC-012940, TC-012971, TC-013001 ([BR sheet](<car_care_proprietary/Defect_Report.md>))<br>• `cardlock_bp_paypoint_fleet` - 3 TC / 3 TD: TC-009880, TC-009921, TC-009985 ([BR sheet](<cardlock_bp_paypoint_fleet/Defect_Report.md>))<br>• `certegy_check` - 4 TC / 4 TD: TC-005318, TC-005353, TC-005377, TC-005402 ([BR sheet](<certegy_check/Defect_Report.md>))<br>• `citi_proprietary` - 7 TC / 7 TD: TC-010305, TC-010338, TC-010370, TC-010406, TC-010437, TC-010469, TC-010500 ([BR sheet](<citi_proprietary/Defect_Report.md>))<br>• `comdata_corporation_proprietary` - 7 TC / 7 TD: TC-023762, TC-023795, TC-023827, TC-023863, TC-023894, TC-023926, TC-023957 ([BR sheet](<comdata_corporation_proprietary/Defect_Report.md>))<br>• `connectpay_debit` - 3 TC / 3 TD: TC-014715, TC-014760, TC-014799 ([BR sheet](<connectpay_debit/Defect_Report.md>))<br>• `credit_union_24_fid_debit` - 3 TC / 3 TD: TC-020530, TC-020575, TC-020614 ([BR sheet](<credit_union_24_fid_debit/Defect_Report.md>))<br>• `deluxe_ebt` - 3 TC / 3 TD: TC-018937, TC-018978, TC-019045 ([BR sheet](<deluxe_ebt/Defect_Report.md>))<br>• `discover_network_credit` - 8 TC / 8 TD: TC-002702, TC-002744, TC-002785, TC-002839, TC-002879, TC-002919, TC-002959, TC-002999 ([BR sheet](<discover_network_credit/Defect_Report.md>))<br>• `eca_telecheck_debit_proprietary` - 6 TC / 6 TD: TC-011517, TC-011550, TC-011582, TC-011618, TC-011649, TC-011712 ([BR sheet](<eca_telecheck_debit_proprietary/Defect_Report.md>))<br>• `eca_telecheck_service_check` - 4 TC / 4 TD: TC-005461, TC-005498, TC-005524, TC-005551 ([BR sheet](<eca_telecheck_service_check/Defect_Report.md>))<br>• `eds_ebt` - 4 TC / 4 TD: TC-023022, TC-023063, TC-023096, TC-023130 ([BR sheet](<eds_ebt/Defect_Report.md>))<br>• `esi_loyalty_canada_stored_value` - 3 TC / 3 TD: TC-008737, TC-008805, TC-008837 ([BR sheet](<esi_loyalty_canada_stored_value/Defect_Report.md>))<br>• `everywhere_gift_card_stored_value` - 4 TC / 4 TD: TC-009003, TC-009040, TC-009071, TC-009103 ([BR sheet](<everywhere_gift_card_stored_value/Defect_Report.md>))<br>• `first_data_standard_gift_card_stored_value` - 4 TC / 4 TD: TC-017471, TC-017508, TC-017539, TC-017571 ([BR sheet](<first_data_standard_gift_card_stored_value/Defect_Report.md>))<br>• `fleet_one_fleet` - 4 TC / 4 TD: TC-025806, TC-025851, TC-025887, TC-025925 ([BR sheet](<fleet_one_fleet/Defect_Report.md>))<br>• `fleetcor2_fleet` - 4 TC / 4 TD: TC-006349, TC-006390, TC-006421, TC-006454 ([BR sheet](<fleetcor2_fleet/Defect_Report.md>))<br>• `fleetcor_fleet` - 4 TC / 4 TD: TC-008188, TC-008234, TC-008271, TC-008310 ([BR sheet](<fleetcor_fleet/Defect_Report.md>))<br>• `gascard_fleet` - 4 TC / 4 TD: TC-021442, TC-021482, TC-021512, TC-021544 ([BR sheet](<gascard_fleet/Defect_Report.md>))<br>• `hrs_stored_value` - 3 TC / 3 TD: TC-016384, TC-016452, TC-016484 ([BR sheet](<hrs_stored_value/Defect_Report.md>))<br>• `hsbc_direct_proprietary` - 7 TC / 7 TD: TC-011925, TC-011958, TC-011990, TC-012026, TC-012057, TC-012089, TC-012120 ([BR sheet](<hsbc_direct_proprietary/Defect_Report.md>))<br>• `hsbc_paypoint_proprietary` - 7 TC / 7 TD: TC-017693, TC-017726, TC-017758, TC-017794, TC-017825, TC-017857, TC-017888 ([BR sheet](<hsbc_paypoint_proprietary/Defect_Report.md>))<br>• `incomm_stored_value` - 4 TC / 4 TD: TC-006605, TC-006641, TC-006672, TC-006704 ([BR sheet](<incomm_stored_value/Defect_Report.md>))<br>• `interlink_debit` - 6 TC / 6 TD: TC-015714, TC-015761, TC-015801, TC-015840, TC-015879, TC-015918 ([BR sheet](<interlink_debit/Defect_Report.md>))<br>• `jeanie_direct_debit` - 3 TC / 3 TD: TC-026037, TC-026082, TC-026121 ([BR sheet](<jeanie_direct_debit/Defect_Report.md>))<br>• `kentucky_ebt` - 3 TC / 3 TD: TC-021857, TC-021893, TC-021923 ([BR sheet](<kentucky_ebt/Defect_Report.md>))<br>• `lml_check_service_check` - 4 TC / 4 TD: TC-024464, TC-024499, TC-024523, TC-024548 ([BR sheet](<lml_check_service_check/Defect_Report.md>))<br>• `lockheed_martin_ins_ebt` - 4 TC / 4 TD: TC-020342, TC-020383, TC-020416, TC-020450 ([BR sheet](<lockheed_martin_ins_ebt/Defect_Report.md>))<br>• `maestro_direct_debit` - 5 TC / 5 TD: TC-013196, TC-013285, TC-013325, TC-013365, TC-013405 ([BR sheet](<maestro_direct_debit/Defect_Report.md>))<br>• `mastercard_credit` - 8 TC / 8 TD: TC-001422, TC-001465, TC-001507, TC-001577, TC-001618, TC-001659, TC-001701, TC-001746 ([BR sheet](<mastercard_credit/Defect_Report.md>))<br>• `mastercard_fleet` - 5 TC / 5 TD: TC-002128, TC-002176, TC-002222, TC-002301, TC-002392 ([BR sheet](<mastercard_fleet/Defect_Report.md>))<br>• `moneris_canada_credit` - 7 TC / 7 TD: TC-005614, TC-005649, TC-005683, TC-005720, TC-005753, TC-005786, TC-005819 ([BR sheet](<moneris_canada_credit/Defect_Report.md>))<br>• `netspend_stored_value` - 3 TC / 3 TD: TC-008471, TC-008539, TC-008571 ([BR sheet](<netspend_stored_value/Defect_Report.md>))<br>• `nevada_ebt` - 4 TC / 4 TD: TC-021642, TC-021678, TC-021708, TC-021739 ([BR sheet](<nevada_ebt/Defect_Report.md>))<br>• `northeast_coalition_of_states_ebt` - 4 TC / 4 TD: TC-019787, TC-019828, TC-019861, TC-019895 ([BR sheet](<northeast_coalition_of_states_ebt/Defect_Report.md>))<br>• `nyce_debit` - 4 TC / 4 TD: TC-009228, TC-009286, TC-009367, TC-009407 ([BR sheet](<nyce_debit/Defect_Report.md>))<br>• `optis_omaha_cycle_debit` - 3 TC / 3 TD: TC-024173, TC-024218, TC-024257 ([BR sheet](<optis_omaha_cycle_debit/Defect_Report.md>))<br>• `optum_proprietary` - 6 TC / 6 TD: TC-026329, TC-026362, TC-026394, TC-026461, TC-026493, TC-026524 ([BR sheet](<optum_proprietary/Defect_Report.md>))<br>• `paypoint_check` - 4 TC / 4 TD: TC-015567, TC-015602, TC-015626, TC-015651 ([BR sheet](<paypoint_check/Defect_Report.md>))<br>• `paypoint_stored_value` - 4 TC / 4 TD: TC-015346, TC-015383, TC-015414, TC-015446 ([BR sheet](<paypoint_stored_value/Defect_Report.md>))<br>• `pulse_debit` - 6 TC / 6 TD: TC-003991, TC-004050, TC-004091, TC-004131, TC-004171, TC-004211 ([BR sheet](<pulse_debit/Defect_Report.md>))<br>• `safeway_stored_value` - 4 TC / 4 TD: TC-006880, TC-006917, TC-006948, TC-006980 ([BR sheet](<safeway_stored_value/Defect_Report.md>))<br>• `shazam_debit` - 6 TC / 6 TD: TC-018317, TC-018364, TC-018404, TC-018443, TC-018482, TC-018521 ([BR sheet](<shazam_debit/Defect_Report.md>))<br>• `sinclair_proprietary` - 7 TC / 7 TD: TC-022072, TC-022104, TC-022135, TC-022170, TC-022200, TC-022231, TC-022261 ([BR sheet](<sinclair_proprietary/Defect_Report.md>))<br>• `southern_alliance_of_states_ebt` - 4 TC / 4 TD: TC-020157, TC-020198, TC-020231, TC-020265 ([BR sheet](<southern_alliance_of_states_ebt/Defect_Report.md>))<br>• `star_debit` - 7 TC / 7 TD: TC-004647, TC-004695, TC-004736, TC-004776, TC-004816, TC-004856, TC-004896 ([BR sheet](<star_debit/Defect_Report.md>))<br>• `stored_value_systems_stored_value` - 4 TC / 4 TD: TC-020866, TC-020903, TC-020934, TC-020966 ([BR sheet](<stored_value_systems_stored_value/Defect_Report.md>))<br>• `sun_oil_proprietary` - 7 TC / 7 TD: TC-010961, TC-010994, TC-011026, TC-011062, TC-011093, TC-011125, TC-011156 ([BR sheet](<sun_oil_proprietary/Defect_Report.md>))<br>• `texaco_proprietary` - 7 TC / 7 TD: TC-007779, TC-007812, TC-007844, TC-007880, TC-007911, TC-007943, TC-007974 ([BR sheet](<texaco_proprietary/Defect_Report.md>))<br>• `the_home_depot_gift_card_stored_value` - 4 TC / 4 TD: TC-017205, TC-017242, TC-017273, TC-017305 ([BR sheet](<the_home_depot_gift_card_stored_value/Defect_Report.md>))<br>• `transactive_ebt_illinois_ebt` - 4 TC / 4 TD: TC-019122, TC-019163, TC-019196, TC-019230 ([BR sheet](<transactive_ebt_illinois_ebt/Defect_Report.md>))<br>• `transactive_ebt_texas_ebt` - 4 TC / 4 TD: TC-016976, TC-017017, TC-017050, TC-017084 ([BR sheet](<transactive_ebt_texas_ebt/Defect_Report.md>))<br>• `unocal_corporation_proprietary` - 7 TC / 7 TD: TC-025398, TC-025431, TC-025463, TC-025499, TC-025530, TC-025562, TC-025593 ([BR sheet](<unocal_corporation_proprietary/Defect_Report.md>))<br>• `valero_fleet` - 4 TC / 4 TD: TC-003379, TC-003419, TC-003449, TC-003481 ([BR sheet](<valero_fleet/Defect_Report.md>))<br>• `valero_proprietary` - 7 TC / 7 TD: TC-003580, TC-003613, TC-003645, TC-003681, TC-003712, TC-003744, TC-003775 ([BR sheet](<valero_proprietary/Defect_Report.md>))<br>• `visa_credit` - 8 TC / 8 TD: TC-000674, TC-000721, TC-000767, TC-000829, TC-000874, TC-000919, TC-000964, TC-001013 ([BR sheet](<visa_credit/Defect_Report.md>))<br>• `voyager_fleet` - 7 TC / 7 TD: TC-025101, TC-025146, TC-025182, TC-025215, TC-025248, TC-025282, TC-025315 ([BR sheet](<voyager_fleet/Defect_Report.md>))<br>• `walmart_mdex_ebt` - 3 TC / 3 TD: TC-016606, TC-016680, TC-016714 ([BR sheet](<walmart_mdex_ebt/Defect_Report.md>))<br>• `wells_fargo_direct_debit` - 3 TC / 3 TD: TC-015010, TC-015055, TC-015094 ([BR sheet](<wells_fargo_direct_debit/Defect_Report.md>))<br>• `wells_fargo_paypoint_debit` - 3 TC / 3 TD: TC-014125, TC-014170, TC-014209 ([BR sheet](<wells_fargo_paypoint_debit/Defect_Report.md>))<br>• `western_states_ebt_association_ebt` - 4 TC / 4 TD: TC-019972, TC-020013, TC-020046, TC-020080 ([BR sheet](<western_states_ebt_association_ebt/Defect_Report.md>))<br>• `wex_iso_fleet` - 3 TC / 3 TD: TC-018143, TC-018174, TC-018207 ([BR sheet](<wex_iso_fleet/Defect_Report.md>))<br>• `wex_otr_fleet_fleet` - 4 TC / 4 TD: TC-022782, TC-022828, TC-022865, TC-022904 ([BR sheet](<wex_otr_fleet_fleet/Defect_Report.md>))<br>• `wright_express_fleet` - 6 TC / 6 TD: TC-021088, TC-021130, TC-021161, TC-021192, TC-021222, TC-021284 ([BR sheet](<wright_express_fleet/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-034` · Medium

</td>
<td align="left" valign="top">

**Table 039 data must be 8 digits forming a real calendar date in DDMMCCYY order.**<br><br>**Why this is a defect:** Appendix I defines Fraud Enhanced Data as an 8-byte field holding the last registered user profile change date and states that it must be in DDMMCCYY format.<br><br>**Effect:** A value that is not a valid date cannot be used for fraud scoring, so the network may reject the field.<br><br>**Fix:** Send a real date in DDMMCCYY form (for example 15012025) and keep Variable Information Length 008.<br><br>**Review:** ❌ confirmed - Table 039 value is not a valid DDMMCCYY date (p.583).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.582 (I-33)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Fixed length of 8 bytes." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=582>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.583 (I-34)**, Appendix I Variable Information Data Layouts - Fraud Enhanced Data (Table 039): "Last registered user profile change date. It must be in DDMMCCYY format." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=583>)

</td>
<td align="left" valign="top">

**BR `american_express_credit`**<br>**Worked example - TC-000008** (BR1_TS1_TC9) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Fraud Enhanced Data → approved*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-000008.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/american_express_credit/test_data/TD-TC-000008.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "120",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "341105186423989",
      "CardDiscretionaryBlockData": "300120135736707",
      "EncryptedPINBlockData": "3AC6B2FFE88991733F15F4DBBA515C0B2FFE",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "000081",
      "ApprovalNumber": "YAJCV7",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "056",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        },
        {
          "VariableInformationIndicator": "039",
          "VariableInformationLength": "008",
          "VariableInformation": "53172108"  // ❌ ACTUAL "53172108" → ✅ EXPECTED: valid DDMMCCYY date  [D-VI-034]
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0202",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "290",
      "EMVChipData": "01435F2A0208405F340101820258008406A00000002501950580000080009A032601069C01099F02060000000015039F03060000000000019F0606A000000025019F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608198805E8798F68569F2701809F3303E0F0C89F34035E03029F3501229F360272CA9F3704400ECEA99F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `53172108` ❌<br>• **Expected** = valid DDMMCCYY date ✅<br>• **Note**: Table 039: '53172108' is not a valid DDMMCCYY date<br><br>**Check by hand:** [TD-TC-000008.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/american_express_credit/test_data/TD-TC-000008.json>) → `/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformation` → [PDF p.582](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=582>)

</td>
</tr>
</tbody>
</table>

---

## Defect 15: Local Date and Local Time sent on a transaction that does not carry it

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Test cases / test data included</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Description</th>
<th align="left" valign="top">Example test data</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**78 of 99 BRs; 10,858 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 10,858 · `needs_client_input` 7,965 · `requires_review` 10,858 · `blocked_verification` 300<br>• `a_toda_hora_banco_popular_debit` - 99 TC / 111 TD: TC-012351, TC-012353, TC-012360, TC-012368..TC-012370, TC-012393, TC-012395, TC-012402, TC-012433, TC-012435, TC-012442, TC-012450..TC-012466, TC-012468..TC-012509, TC-012511..TC-012528, TC-012530..TC-012539 ([BR sheet](<a_toda_hora_banco_popular_debit/Defect_Report.md>))<br>• `a_toda_hora_banco_popular_ebt` - 55 TC / 63 TD: TC-012641, TC-012643, TC-012649, TC-012657..TC-012661, TC-012679, TC-012681, TC-012687, TC-012713, TC-012715, TC-012721, TC-012747, TC-012749, TC-012755, TC-012763..TC-012767, TC-012769..TC-012789, TC-012791..TC-012802 ([BR sheet](<a_toda_hora_banco_popular_ebt/Defect_Report.md>))<br>• `a_toda_hora_global_debit` - 99 TC / 111 TD: TC-019325, TC-019327, TC-019334, TC-019342..TC-019344, TC-019367, TC-019369, TC-019376, TC-019407, TC-019409, TC-019416, TC-019424..TC-019440, TC-019442..TC-019483, TC-019485..TC-019502, TC-019504..TC-019513 ([BR sheet](<a_toda_hora_global_debit/Defect_Report.md>))<br>• `a_toda_hora_global_ebt` - 55 TC / 63 TD: TC-019615, TC-019617, TC-019623, TC-019631..TC-019635, TC-019653, TC-019655, TC-019661, TC-019687, TC-019689, TC-019695, TC-019721, TC-019723, TC-019729, TC-019737..TC-019741, TC-019743..TC-019763, TC-019765..TC-019776 ([BR sheet](<a_toda_hora_global_ebt/Defect_Report.md>))<br>• `accel_debit` - 208 TC / 232 TD: TC-007122, TC-007124, TC-007131, TC-007146..TC-007148, TC-007172, TC-007174, TC-007181, TC-007211, TC-007213, TC-007220, TC-007250, TC-007252, TC-007259, TC-007289, TC-007291, TC-007298, TC-007328, TC-007330, TC-007337, TC-007368, TC-007370, TC-007377, TC-007385..TC-007404, TC-007406..TC-007426, TC-007428..TC-007444, TC-007446..TC-007506, TC-007508..TC-007515, TC-007517..TC-007522, TC-007524..TC-007549, TC-007551..TC-007556, TC-007558..TC-007561, TC-007563..TC-007577 ([BR sheet](<accel_debit/Defect_Report.md>))<br>• `acormida_bp_paypoint_fleet` - 84 TC / 97 TD: TC-010109..TC-010110, TC-010112, TC-010120..TC-010121, TC-010123..TC-010125, TC-010146..TC-010147, TC-010149, TC-010179..TC-010180, TC-010182, TC-010211..TC-010212, TC-010214, TC-010222..TC-010230, TC-010232, TC-010234..TC-010253, TC-010255..TC-010272, TC-010274..TC-010292 ([BR sheet](<acormida_bp_paypoint_fleet/Defect_Report.md>))<br>• `acs_direct_ebt` - 55 TC / 63 TD: TC-022466, TC-022468, TC-022474, TC-022482..TC-022486, TC-022504, TC-022506, TC-022512, TC-022538, TC-022540, TC-022546, TC-022572, TC-022574, TC-022580, TC-022588..TC-022592, TC-022594..TC-022614, TC-022616..TC-022627 ([BR sheet](<acs_direct_ebt/Defect_Report.md>))<br>• `acs_wic_ebt` - 100 TC / 128 TD: TC-023217, TC-023219, TC-023225, TC-023233..TC-023235, TC-023250, TC-023252, TC-023258, TC-023281, TC-023283, TC-023289, TC-023311, TC-023313, TC-023319, TC-023327..TC-023339, TC-023341..TC-023386, TC-023388..TC-023404, TC-023406..TC-023414 ([BR sheet](<acs_wic_ebt/Defect_Report.md>))<br>• `alliance_data_systems_proprietary` - 191 TC / 215 TD: TC-024618, TC-024620, TC-024625, TC-024650, TC-024652, TC-024657, TC-024684, TC-024686, TC-024691, TC-024700..TC-024701, TC-024717, TC-024719, TC-024724, TC-024749, TC-024751, TC-024756, TC-024780, TC-024782, TC-024787, TC-024812, TC-024814, TC-024819, TC-024828..TC-024851, TC-024853..TC-024865, TC-024867..TC-024876, TC-024878..TC-024941, TC-024943..TC-024948, TC-024950..TC-024954, TC-024956..TC-025001 ([BR sheet](<alliance_data_systems_proprietary/Defect_Report.md>))<br>• `american_express_credit` - 324 TC / 435 TD: TC-000026, TC-000028, TC-000033, TC-000066, TC-000068, TC-000073, TC-000108, TC-000110, TC-000115, TC-000131, TC-000155, TC-000157, TC-000162, TC-000194, TC-000196, TC-000201, TC-000233, TC-000235, TC-000240, TC-000271, TC-000273, TC-000278, TC-000311, TC-000313, TC-000318, TC-000327..TC-000576, TC-000607..TC-000655 ([BR sheet](<american_express_credit/Defect_Report.md>))<br>• `bank_of_america_deluxe_ebt` - 55 TC / 63 TD: TC-016804, TC-016806, TC-016812, TC-016820..TC-016824, TC-016842, TC-016844, TC-016850, TC-016876, TC-016878, TC-016884, TC-016910, TC-016912, TC-016918, TC-016926..TC-016930, TC-016932..TC-016952, TC-016954..TC-016965 ([BR sheet](<bank_of_america_deluxe_ebt/Defect_Report.md>))<br>• `bank_of_america_direct_debit` - 99 TC / 111 TD: TC-014435, TC-014437, TC-014444, TC-014452..TC-014454, TC-014477, TC-014479, TC-014486, TC-014517, TC-014519, TC-014526, TC-014534..TC-014550, TC-014552..TC-014593, TC-014595..TC-014612, TC-014614..TC-014623 ([BR sheet](<bank_of_america_direct_debit/Defect_Report.md>))<br>• `bank_of_america_paypoint_debit` - 99 TC / 111 TD: TC-013845, TC-013847, TC-013854, TC-013862..TC-013864, TC-013887, TC-013889, TC-013896, TC-013927, TC-013929, TC-013936, TC-013944..TC-013960, TC-013962..TC-014003, TC-014005..TC-014022, TC-014024..TC-014033 ([BR sheet](<bank_of_america_paypoint_debit/Defect_Report.md>))<br>• `buycheck_check` - 38 TC / 38 TD: TC-022658..TC-022661, TC-022663..TC-022665, TC-022740..TC-022746, TC-022748..TC-022771 ([BR sheet](<buycheck_check/Defect_Report.md>))<br>• `buypass_fleet` - 76 TC / 89 TD: TC-006163..TC-006164, TC-006166, TC-006174..TC-006175, TC-006177..TC-006179, TC-006199..TC-006200, TC-006202, TC-006231..TC-006232, TC-006234, TC-006262..TC-006263, TC-006265, TC-006273..TC-006280, TC-006282, TC-006284..TC-006301, TC-006303..TC-006318, TC-006320..TC-006335 ([BR sheet](<buypass_fleet/Defect_Report.md>))<br>• `car_care_proprietary` - 170 TC / 194 TD: TC-012822, TC-012824, TC-012829, TC-012853, TC-012855, TC-012860, TC-012886, TC-012888, TC-012893, TC-012902..TC-012903, TC-012918, TC-012920, TC-012925, TC-012949, TC-012951, TC-012956, TC-012979, TC-012981, TC-012986, TC-013010, TC-013012, TC-013017, TC-013026..TC-013047, TC-013049..TC-013060, TC-013062..TC-013070, TC-013072..TC-013129, TC-013131..TC-013135, TC-013137..TC-013140, TC-013142..TC-013178 ([BR sheet](<car_care_proprietary/Defect_Report.md>))<br>• `cardlock_bp_paypoint_fleet` - 84 TC / 97 TD: TC-009896..TC-009897, TC-009899, TC-009907..TC-009908, TC-009910..TC-009912, TC-009933..TC-009934, TC-009936, TC-009966..TC-009967, TC-009969, TC-009998..TC-009999, TC-010001, TC-010009..TC-010017, TC-010019, TC-010021..TC-010040, TC-010042..TC-010059, TC-010061..TC-010079 ([BR sheet](<cardlock_bp_paypoint_fleet/Defect_Report.md>))<br>• `certegy_check` - 39 TC / 39 TD: TC-005339..TC-005342, TC-005344..TC-005346, TC-005421..TC-005452 ([BR sheet](<certegy_check/Defect_Report.md>))<br>• `citi_proprietary` - 191 TC / 215 TD: TC-010315, TC-010317, TC-010322, TC-010347, TC-010349, TC-010354, TC-010381, TC-010383, TC-010388, TC-010397..TC-010398, TC-010414, TC-010416, TC-010421, TC-010446, TC-010448, TC-010453, TC-010477, TC-010479, TC-010484, TC-010509, TC-010511, TC-010516, TC-010525..TC-010548, TC-010550..TC-010562, TC-010564..TC-010573, TC-010575..TC-010638, TC-010640..TC-010645, TC-010647..TC-010651, TC-010653..TC-010698 ([BR sheet](<citi_proprietary/Defect_Report.md>))<br>• `comdata_corporation_proprietary` - 191 TC / 215 TD: TC-023772, TC-023774, TC-023779, TC-023804, TC-023806, TC-023811, TC-023838, TC-023840, TC-023845, TC-023854..TC-023855, TC-023871, TC-023873, TC-023878, TC-023903, TC-023905, TC-023910, TC-023934, TC-023936, TC-023941, TC-023966, TC-023968, TC-023973, TC-023982..TC-024005, TC-024007..TC-024019, TC-024021..TC-024030, TC-024032..TC-024095, TC-024097..TC-024102, TC-024104..TC-024108, TC-024110..TC-024155 ([BR sheet](<comdata_corporation_proprietary/Defect_Report.md>))<br>• `connectpay_debit` - 99 TC / 111 TD: TC-014730, TC-014732, TC-014739, TC-014747..TC-014749, TC-014772, TC-014774, TC-014781, TC-014812, TC-014814, TC-014821, TC-014829..TC-014845, TC-014847..TC-014888, TC-014890..TC-014907, TC-014909..TC-014918 ([BR sheet](<connectpay_debit/Defect_Report.md>))<br>• `credit_union_24_fid_debit` - 99 TC / 111 TD: TC-020545, TC-020547, TC-020554, TC-020562..TC-020564, TC-020587, TC-020589, TC-020596, TC-020627, TC-020629, TC-020636, TC-020644..TC-020660, TC-020662..TC-020703, TC-020705..TC-020722, TC-020724..TC-020733 ([BR sheet](<credit_union_24_fid_debit/Defect_Report.md>))<br>• `deluxe_ebt` - 55 TC / 63 TD: TC-018950, TC-018952, TC-018958, TC-018966..TC-018970, TC-018988, TC-018990, TC-018996, TC-019022, TC-019024, TC-019030, TC-019056, TC-019058, TC-019064, TC-019072..TC-019076, TC-019078..TC-019098, TC-019100..TC-019111 ([BR sheet](<deluxe_ebt/Defect_Report.md>))<br>• `discover_network_credit` - 324 TC / 435 TD: TC-002720, TC-002722, TC-002727, TC-002761, TC-002763, TC-002768, TC-002804, TC-002806, TC-002811, TC-002831, TC-002855, TC-002857, TC-002862, TC-002895, TC-002897, TC-002902, TC-002935, TC-002937, TC-002942, TC-002974, TC-002976, TC-002981, TC-003016, TC-003018, TC-003023, TC-003033..TC-003282, TC-003313..TC-003361 ([BR sheet](<discover_network_credit/Defect_Report.md>))<br>• `eca_telecheck_debit_proprietary` - 191 TC / 215 TD: TC-011527, TC-011529, TC-011534, TC-011559, TC-011561, TC-011566, TC-011593, TC-011595, TC-011600, TC-011609..TC-011610, TC-011626, TC-011628, TC-011633, TC-011658, TC-011660, TC-011665, TC-011689, TC-011691, TC-011696, TC-011721, TC-011723, TC-011728, TC-011737..TC-011760, TC-011762..TC-011774, TC-011776..TC-011785, TC-011787..TC-011850, TC-011852..TC-011857, TC-011859..TC-011863, TC-011865..TC-011910 ([BR sheet](<eca_telecheck_debit_proprietary/Defect_Report.md>))<br>• `eds_ebt` - 55 TC / 63 TD: TC-023035, TC-023037, TC-023043, TC-023051..TC-023055, TC-023073, TC-023075, TC-023081, TC-023107, TC-023109, TC-023115, TC-023141, TC-023143, TC-023149, TC-023157..TC-023161, TC-023163..TC-023183, TC-023185..TC-023196 ([BR sheet](<eds_ebt/Defect_Report.md>))<br>• `esi_loyalty_canada_stored_value` - 189 TC / 214 TD: TC-008688, TC-008693, TC-008699, TC-008704, TC-008711, TC-008716, TC-008722, TC-008727, TC-008731, TC-008733..TC-008735, TC-008737..TC-008738, TC-008742..TC-008758, TC-008760, TC-008762, TC-008764..TC-008768, TC-008770..TC-008772, TC-008774..TC-008775, TC-008779..TC-008792, TC-008794..TC-008796, TC-008798..TC-008799, TC-008801..TC-008803, TC-008805..TC-008806, TC-008810..TC-008824, TC-008826..TC-008828, TC-008830..TC-008831, TC-008833..TC-008835, TC-008837..TC-008838, TC-008842..TC-008856, TC-008858..TC-008860, TC-008862..TC-008864, TC-008866..TC-008877, TC-008879..TC-008889, TC-008891..TC-008901, TC-008903..TC-008913, TC-008915..TC-008925, TC-008927..TC-008937, TC-008939..TC-008947 ([BR sheet](<esi_loyalty_canada_stored_value/Defect_Report.md>))<br>• `everywhere_gift_card_stored_value` - 189 TC / 214 TD: TC-008954, TC-008959, TC-008965, TC-008970, TC-008977, TC-008982, TC-008988, TC-008993, TC-008997, TC-008999..TC-009001, TC-009003..TC-009004, TC-009008..TC-009024, TC-009026, TC-009028, TC-009030..TC-009034, TC-009036..TC-009038, TC-009040..TC-009041, TC-009045..TC-009058, TC-009060..TC-009062, TC-009064..TC-009065, TC-009067..TC-009069, TC-009071..TC-009072, TC-009076..TC-009090, TC-009092..TC-009094, TC-009096..TC-009097, TC-009099..TC-009101, TC-009103..TC-009104, TC-009108..TC-009122, TC-009124..TC-009126, TC-009128..TC-009130, TC-009132..TC-009143, TC-009145..TC-009155, TC-009157..TC-009167, TC-009169..TC-009179, TC-009181..TC-009191, TC-009193..TC-009203, TC-009205..TC-009213 ([BR sheet](<everywhere_gift_card_stored_value/Defect_Report.md>))<br>• `first_data_standard_gift_card_stored_value` - 189 TC / 214 TD: TC-017422, TC-017427, TC-017433, TC-017438, TC-017445, TC-017450, TC-017456, TC-017461, TC-017465, TC-017467..TC-017469, TC-017471..TC-017472, TC-017476..TC-017492, TC-017494, TC-017496, TC-017498..TC-017502, TC-017504..TC-017506, TC-017508..TC-017509, TC-017513..TC-017526, TC-017528..TC-017530, TC-017532..TC-017533, TC-017535..TC-017537, TC-017539..TC-017540, TC-017544..TC-017558, TC-017560..TC-017562, TC-017564..TC-017565, TC-017567..TC-017569, TC-017571..TC-017572, TC-017576..TC-017590, TC-017592..TC-017594, TC-017596..TC-017598, TC-017600..TC-017611, TC-017613..TC-017623, TC-017625..TC-017635, TC-017637..TC-017647, TC-017649..TC-017659, TC-017661..TC-017671, TC-017673..TC-017681 ([BR sheet](<first_data_standard_gift_card_stored_value/Defect_Report.md>))<br>• `fleet_one_fleet` - 80 TC / 93 TD: TC-025822, TC-025824, TC-025830, TC-025839..TC-025843, TC-025863, TC-025865, TC-025871, TC-025901, TC-025903, TC-025909, TC-025938, TC-025940, TC-025946, TC-025955..TC-025963, TC-025965, TC-025967..TC-025986, TC-025988..TC-026004, TC-026006..TC-026021 ([BR sheet](<fleet_one_fleet/Defect_Report.md>))<br>• `fleetcor2_fleet` - 84 TC / 97 TD: TC-006365..TC-006366, TC-006368, TC-006376..TC-006377, TC-006379..TC-006381, TC-006402..TC-006403, TC-006405, TC-006435..TC-006436, TC-006438, TC-006467..TC-006468, TC-006470, TC-006478..TC-006486, TC-006488, TC-006490..TC-006509, TC-006511..TC-006528, TC-006530..TC-006548 ([BR sheet](<fleetcor2_fleet/Defect_Report.md>))<br>• `fleetcor_fleet` - 88 TC / 101 TD: TC-008204, TC-008206, TC-008212, TC-008221..TC-008225, TC-008246, TC-008248, TC-008254, TC-008285, TC-008287, TC-008293, TC-008323, TC-008325, TC-008331, TC-008340..TC-008349, TC-008351, TC-008353..TC-008374, TC-008376..TC-008394, TC-008396..TC-008414 ([BR sheet](<fleetcor_fleet/Defect_Report.md>))<br>• `gascard_fleet` - 76 TC / 89 TD: TC-021458..TC-021459, TC-021461, TC-021469..TC-021470, TC-021472..TC-021474, TC-021494..TC-021495, TC-021497, TC-021526..TC-021527, TC-021529, TC-021557..TC-021558, TC-021560, TC-021568..TC-021575, TC-021577, TC-021579..TC-021596, TC-021598..TC-021613, TC-021615..TC-021630 ([BR sheet](<gascard_fleet/Defect_Report.md>))<br>• `hrs_stored_value` - 189 TC / 214 TD: TC-016335, TC-016340, TC-016346, TC-016351, TC-016358, TC-016363, TC-016369, TC-016374, TC-016378, TC-016380..TC-016382, TC-016384..TC-016385, TC-016389..TC-016405, TC-016407, TC-016409, TC-016411..TC-016415, TC-016417..TC-016419, TC-016421..TC-016422, TC-016426..TC-016439, TC-016441..TC-016443, TC-016445..TC-016446, TC-016448..TC-016450, TC-016452..TC-016453, TC-016457..TC-016471, TC-016473..TC-016475, TC-016477..TC-016478, TC-016480..TC-016482, TC-016484..TC-016485, TC-016489..TC-016503, TC-016505..TC-016507, TC-016509..TC-016511, TC-016513..TC-016524, TC-016526..TC-016536, TC-016538..TC-016548, TC-016550..TC-016560, TC-016562..TC-016572, TC-016574..TC-016584, TC-016586..TC-016594 ([BR sheet](<hrs_stored_value/Defect_Report.md>))<br>• `hsbc_direct_proprietary` - 191 TC / 215 TD: TC-011935, TC-011937, TC-011942, TC-011967, TC-011969, TC-011974, TC-012001, TC-012003, TC-012008, TC-012017..TC-012018, TC-012034, TC-012036, TC-012041, TC-012066, TC-012068, TC-012073, TC-012097, TC-012099, TC-012104, TC-012129, TC-012131, TC-012136, TC-012145..TC-012168, TC-012170..TC-012182, TC-012184..TC-012193, TC-012195..TC-012258, TC-012260..TC-012265, TC-012267..TC-012271, TC-012273..TC-012318 ([BR sheet](<hsbc_direct_proprietary/Defect_Report.md>))<br>• `hsbc_paypoint_proprietary` - 191 TC / 215 TD: TC-017703, TC-017705, TC-017710, TC-017735, TC-017737, TC-017742, TC-017769, TC-017771, TC-017776, TC-017785..TC-017786, TC-017802, TC-017804, TC-017809, TC-017834, TC-017836, TC-017841, TC-017865, TC-017867, TC-017872, TC-017897, TC-017899, TC-017904, TC-017913..TC-017936, TC-017938..TC-017950, TC-017952..TC-017961, TC-017963..TC-018026, TC-018028..TC-018033, TC-018035..TC-018039, TC-018041..TC-018086 ([BR sheet](<hsbc_paypoint_proprietary/Defect_Report.md>))<br>• `incomm_stored_value` - 200 TC / 225 TD: TC-006556, TC-006561, TC-006567, TC-006572, TC-006579, TC-006584, TC-006590, TC-006595, TC-006599, TC-006601..TC-006603, TC-006605..TC-006606, TC-006610..TC-006626, TC-006628, TC-006630, TC-006632..TC-006635, TC-006637..TC-006639, TC-006641..TC-006642, TC-006646..TC-006659, TC-006661..TC-006663, TC-006665..TC-006666, TC-006668..TC-006670, TC-006672..TC-006673, TC-006677..TC-006691, TC-006693..TC-006695, TC-006697..TC-006698, TC-006700..TC-006702, TC-006704..TC-006705, TC-006709..TC-006723, TC-006725..TC-006727, TC-006729..TC-006731, TC-006733..TC-006744, TC-006746..TC-006768, TC-006770..TC-006780, TC-006782..TC-006792, TC-006794..TC-006804, TC-006806..TC-006816, TC-006818..TC-006826 ([BR sheet](<incomm_stored_value/Defect_Report.md>))<br>• `interlink_debit` - 208 TC / 232 TD: TC-015731, TC-015733, TC-015740, TC-015748..TC-015750, TC-015774, TC-015776, TC-015783, TC-015813, TC-015815, TC-015822, TC-015852, TC-015854, TC-015861, TC-015891, TC-015893, TC-015900, TC-015931, TC-015933, TC-015940, TC-015948..TC-015968, TC-015970..TC-015990, TC-015992..TC-016009, TC-016011..TC-016074, TC-016076..TC-016082, TC-016084..TC-016089, TC-016091..TC-016116, TC-016118..TC-016122, TC-016124..TC-016127, TC-016129..TC-016143 ([BR sheet](<interlink_debit/Defect_Report.md>))<br>• `jeanie_direct_debit` - 99 TC / 111 TD: TC-026052, TC-026054, TC-026061, TC-026069..TC-026071, TC-026094, TC-026096, TC-026103, TC-026134, TC-026136, TC-026143, TC-026151..TC-026167, TC-026169..TC-026210, TC-026212..TC-026229, TC-026231..TC-026240 ([BR sheet](<jeanie_direct_debit/Defect_Report.md>))<br>• `kentucky_ebt` - 100 TC / 128 TD: TC-021868, TC-021870, TC-021876, TC-021884..TC-021886, TC-021901, TC-021903, TC-021909, TC-021932, TC-021934, TC-021940, TC-021962, TC-021964, TC-021970, TC-021978..TC-021990, TC-021992..TC-022037, TC-022039..TC-022055, TC-022057..TC-022065 ([BR sheet](<kentucky_ebt/Defect_Report.md>))<br>• `lml_check_service_check` - 38 TC / 38 TD: TC-024485..TC-024488, TC-024490..TC-024492, TC-024567..TC-024573, TC-024575..TC-024598 ([BR sheet](<lml_check_service_check/Defect_Report.md>))<br>• `lockheed_martin_ins_ebt` - 55 TC / 63 TD: TC-020355, TC-020357, TC-020363, TC-020371..TC-020375, TC-020393, TC-020395, TC-020401, TC-020427, TC-020429, TC-020435, TC-020461, TC-020463, TC-020469, TC-020477..TC-020481, TC-020483..TC-020503, TC-020505..TC-020516 ([BR sheet](<lockheed_martin_ins_ebt/Defect_Report.md>))<br>• `maestro_direct_debit` - 202 TC / 226 TD: TC-013214, TC-013216, TC-013223, TC-013231..TC-013233, TC-013258, TC-013260, TC-013267, TC-013298, TC-013300, TC-013307, TC-013338, TC-013340, TC-013347, TC-013378, TC-013380, TC-013387, TC-013419, TC-013421, TC-013428, TC-013436..TC-013455, TC-013457..TC-013476, TC-013478..TC-013494, TC-013496..TC-013556, TC-013558..TC-013564, TC-013566..TC-013571, TC-013573..TC-013598, TC-013600..TC-013604, TC-013606..TC-013609, TC-013611..TC-013625 ([BR sheet](<maestro_direct_debit/Defect_Report.md>))<br>• `mastercard_credit` - 325 TC / 436 TD: TC-001440, TC-001442, TC-001447, TC-001482, TC-001484, TC-001489, TC-001526, TC-001528, TC-001533, TC-001569, TC-001593, TC-001595, TC-001600, TC-001634, TC-001636, TC-001641, TC-001675, TC-001677, TC-001682, TC-001693, TC-001722, TC-001724, TC-001729, TC-001763, TC-001765, TC-001770, TC-001781..TC-002030, TC-002061..TC-002109 ([BR sheet](<mastercard_credit/Defect_Report.md>))<br>• `mastercard_fleet` - 176 TC / 198 TD: TC-002150, TC-002152, TC-002158, TC-002196, TC-002198, TC-002204, TC-002245, TC-002247, TC-002253, TC-002289..TC-002293, TC-002320, TC-002322, TC-002328, TC-002366, TC-002368, TC-002374, TC-002411, TC-002413, TC-002419, TC-002457, TC-002459, TC-002465, TC-002476..TC-002487, TC-002489..TC-002513, TC-002515..TC-002536, TC-002538..TC-002599, TC-002649..TC-002677 ([BR sheet](<mastercard_fleet/Defect_Report.md>))<br>• `moneris_canada_credit` - 256 TC / 351 TD: TC-005627, TC-005629, TC-005634, TC-005661, TC-005663, TC-005668, TC-005697, TC-005699, TC-005704, TC-005712, TC-005731, TC-005733, TC-005738, TC-005764, TC-005766, TC-005771, TC-005797, TC-005799, TC-005804, TC-005831, TC-005833, TC-005838, TC-005846..TC-005853, TC-005855..TC-005873, TC-005875..TC-005892, TC-005894..TC-005908, TC-005910..TC-005924, TC-005926..TC-005940, TC-005942..TC-005956, TC-005958..TC-005982, TC-005984..TC-005995, TC-005997..TC-006001, TC-006003..TC-006006, TC-006008..TC-006011, TC-006013..TC-006016, TC-006018..TC-006021, TC-006023..TC-006030, TC-006032..TC-006034, TC-006036..TC-006037, TC-006039..TC-006040, TC-006042..TC-006043, TC-006045..TC-006046, TC-006048..TC-006050, TC-006081..TC-006129 ([BR sheet](<moneris_canada_credit/Defect_Report.md>))<br>• `netspend_stored_value` - 189 TC / 214 TD: TC-008422, TC-008427, TC-008433, TC-008438, TC-008445, TC-008450, TC-008456, TC-008461, TC-008465, TC-008467..TC-008469, TC-008471..TC-008472, TC-008476..TC-008492, TC-008494, TC-008496, TC-008498..TC-008502, TC-008504..TC-008506, TC-008508..TC-008509, TC-008513..TC-008526, TC-008528..TC-008530, TC-008532..TC-008533, TC-008535..TC-008537, TC-008539..TC-008540, TC-008544..TC-008558, TC-008560..TC-008562, TC-008564..TC-008565, TC-008567..TC-008569, TC-008571..TC-008572, TC-008576..TC-008590, TC-008592..TC-008594, TC-008596..TC-008598, TC-008600..TC-008611, TC-008613..TC-008623, TC-008625..TC-008635, TC-008637..TC-008647, TC-008649..TC-008659, TC-008661..TC-008671, TC-008673..TC-008681 ([BR sheet](<netspend_stored_value/Defect_Report.md>))<br>• `nevada_ebt` - 100 TC / 128 TD: TC-021653, TC-021655, TC-021661, TC-021669..TC-021671, TC-021686, TC-021688, TC-021694, TC-021717, TC-021719, TC-021725, TC-021747, TC-021749, TC-021755, TC-021763..TC-021775, TC-021777..TC-021822, TC-021824..TC-021840, TC-021842..TC-021850 ([BR sheet](<nevada_ebt/Defect_Report.md>))<br>• `northeast_coalition_of_states_ebt` - 55 TC / 63 TD: TC-019800, TC-019802, TC-019808, TC-019816..TC-019820, TC-019838, TC-019840, TC-019846, TC-019872, TC-019874, TC-019880, TC-019906, TC-019908, TC-019914, TC-019922..TC-019926, TC-019928..TC-019948, TC-019950..TC-019961 ([BR sheet](<northeast_coalition_of_states_ebt/Defect_Report.md>))<br>• `nyce_debit` - 202 TC / 226 TD: TC-009245, TC-009247, TC-009254, TC-009273..TC-009275, TC-009299, TC-009301, TC-009308, TC-009339, TC-009341, TC-009348, TC-009379, TC-009381, TC-009388, TC-009419, TC-009421, TC-009428, TC-009460, TC-009462, TC-009469, TC-009478..TC-009497, TC-009499..TC-009518, TC-009520..TC-009536, TC-009538..TC-009598, TC-009600..TC-009606, TC-009608..TC-009613, TC-009615..TC-009640, TC-009642..TC-009646, TC-009648..TC-009651, TC-009653..TC-009667 ([BR sheet](<nyce_debit/Defect_Report.md>))<br>• `optis_omaha_cycle_debit` - 99 TC / 111 TD: TC-024188, TC-024190, TC-024197, TC-024205..TC-024207, TC-024230, TC-024232, TC-024239, TC-024270, TC-024272, TC-024279, TC-024287..TC-024303, TC-024305..TC-024346, TC-024348..TC-024365, TC-024367..TC-024376 ([BR sheet](<optis_omaha_cycle_debit/Defect_Report.md>))<br>• `optum_proprietary` - 191 TC / 215 TD: TC-026339, TC-026341, TC-026346, TC-026371, TC-026373, TC-026378, TC-026405, TC-026407, TC-026412, TC-026421..TC-026422, TC-026438, TC-026440, TC-026445, TC-026470, TC-026472, TC-026477, TC-026501, TC-026503, TC-026508, TC-026533, TC-026535, TC-026540, TC-026549..TC-026572, TC-026574..TC-026586, TC-026588..TC-026597, TC-026599..TC-026662, TC-026664..TC-026669, TC-026671..TC-026675, TC-026677..TC-026722 ([BR sheet](<optum_proprietary/Defect_Report.md>))<br>• `paypoint_check` - 38 TC / 38 TD: TC-015588..TC-015591, TC-015593..TC-015595, TC-015670..TC-015676, TC-015678..TC-015701 ([BR sheet](<paypoint_check/Defect_Report.md>))<br>• `paypoint_stored_value` - 189 TC / 214 TD: TC-015297, TC-015302, TC-015308, TC-015313, TC-015320, TC-015325, TC-015331, TC-015336, TC-015340, TC-015342..TC-015344, TC-015346..TC-015347, TC-015351..TC-015367, TC-015369, TC-015371, TC-015373..TC-015377, TC-015379..TC-015381, TC-015383..TC-015384, TC-015388..TC-015401, TC-015403..TC-015405, TC-015407..TC-015408, TC-015410..TC-015412, TC-015414..TC-015415, TC-015419..TC-015433, TC-015435..TC-015437, TC-015439..TC-015440, TC-015442..TC-015444, TC-015446..TC-015447, TC-015451..TC-015465, TC-015467..TC-015469, TC-015471..TC-015473, TC-015475..TC-015486, TC-015488..TC-015498, TC-015500..TC-015510, TC-015512..TC-015522, TC-015524..TC-015534, TC-015536..TC-015546, TC-015548..TC-015556 ([BR sheet](<paypoint_stored_value/Defect_Report.md>))<br>• `pulse_debit` - 202 TC / 226 TD: TC-004008, TC-004010, TC-004017, TC-004037..TC-004039, TC-004063, TC-004065, TC-004072, TC-004103, TC-004105, TC-004112, TC-004143, TC-004145, TC-004152, TC-004183, TC-004185, TC-004192, TC-004224, TC-004226, TC-004233, TC-004242..TC-004261, TC-004263..TC-004282, TC-004284..TC-004300, TC-004302..TC-004362, TC-004364..TC-004370, TC-004372..TC-004377, TC-004379..TC-004404, TC-004406..TC-004410, TC-004412..TC-004415, TC-004417..TC-004431 ([BR sheet](<pulse_debit/Defect_Report.md>))<br>• `safeway_stored_value` - 189 TC / 214 TD: TC-006831, TC-006836, TC-006842, TC-006847, TC-006854, TC-006859, TC-006865, TC-006870, TC-006874, TC-006876..TC-006878, TC-006880..TC-006881, TC-006885..TC-006901, TC-006903, TC-006905, TC-006907..TC-006911, TC-006913..TC-006915, TC-006917..TC-006918, TC-006922..TC-006935, TC-006937..TC-006939, TC-006941..TC-006942, TC-006944..TC-006946, TC-006948..TC-006949, TC-006953..TC-006967, TC-006969..TC-006971, TC-006973..TC-006974, TC-006976..TC-006978, TC-006980..TC-006981, TC-006985..TC-006999, TC-007001..TC-007003, TC-007005..TC-007007, TC-007009..TC-007020, TC-007022..TC-007032, TC-007034..TC-007044, TC-007046..TC-007056, TC-007058..TC-007068, TC-007070..TC-007080, TC-007082..TC-007090 ([BR sheet](<safeway_stored_value/Defect_Report.md>))<br>• `shazam_debit` - 202 TC / 226 TD: TC-018334, TC-018336, TC-018343, TC-018351..TC-018353, TC-018377, TC-018379, TC-018386, TC-018416, TC-018418, TC-018425, TC-018455, TC-018457, TC-018464, TC-018494, TC-018496, TC-018503, TC-018534, TC-018536, TC-018543, TC-018551..TC-018570, TC-018572..TC-018591, TC-018593..TC-018609, TC-018611..TC-018671, TC-018673..TC-018679, TC-018681..TC-018686, TC-018688..TC-018713, TC-018715..TC-018719, TC-018721..TC-018724, TC-018726..TC-018740 ([BR sheet](<shazam_debit/Defect_Report.md>))<br>• `sinclair_proprietary` - 170 TC / 194 TD: TC-022082, TC-022084, TC-022089, TC-022113, TC-022115, TC-022120, TC-022146, TC-022148, TC-022153, TC-022162..TC-022163, TC-022178, TC-022180, TC-022185, TC-022209, TC-022211, TC-022216, TC-022239, TC-022241, TC-022246, TC-022270, TC-022272, TC-022277, TC-022286..TC-022307, TC-022309..TC-022320, TC-022322..TC-022330, TC-022332..TC-022389, TC-022391..TC-022395, TC-022397..TC-022400, TC-022402..TC-022438 ([BR sheet](<sinclair_proprietary/Defect_Report.md>))<br>• `southern_alliance_of_states_ebt` - 55 TC / 63 TD: TC-020170, TC-020172, TC-020178, TC-020186..TC-020190, TC-020208, TC-020210, TC-020216, TC-020242, TC-020244, TC-020250, TC-020276, TC-020278, TC-020284, TC-020292..TC-020296, TC-020298..TC-020318, TC-020320..TC-020331 ([BR sheet](<southern_alliance_of_states_ebt/Defect_Report.md>))<br>• `star_debit` - 208 TC / 232 TD: TC-004664, TC-004666, TC-004673, TC-004682..TC-004684, TC-004708, TC-004710, TC-004717, TC-004748, TC-004750, TC-004757, TC-004788, TC-004790, TC-004797, TC-004828, TC-004830, TC-004837, TC-004868, TC-004870, TC-004877, TC-004909, TC-004911, TC-004918, TC-004927..TC-004946, TC-004948..TC-004968, TC-004970..TC-004986, TC-004988..TC-005048, TC-005050..TC-005057, TC-005059..TC-005064, TC-005066..TC-005091, TC-005093..TC-005098, TC-005100..TC-005103, TC-005105..TC-005119 ([BR sheet](<star_debit/Defect_Report.md>))<br>• `stored_value_systems_stored_value` - 189 TC / 214 TD: TC-020817, TC-020822, TC-020828, TC-020833, TC-020840, TC-020845, TC-020851, TC-020856, TC-020860, TC-020862..TC-020864, TC-020866..TC-020867, TC-020871..TC-020887, TC-020889, TC-020891, TC-020893..TC-020897, TC-020899..TC-020901, TC-020903..TC-020904, TC-020908..TC-020921, TC-020923..TC-020925, TC-020927..TC-020928, TC-020930..TC-020932, TC-020934..TC-020935, TC-020939..TC-020953, TC-020955..TC-020957, TC-020959..TC-020960, TC-020962..TC-020964, TC-020966..TC-020967, TC-020971..TC-020985, TC-020987..TC-020989, TC-020991..TC-020993, TC-020995..TC-021006, TC-021008..TC-021018, TC-021020..TC-021030, TC-021032..TC-021042, TC-021044..TC-021054, TC-021056..TC-021066, TC-021068..TC-021076 ([BR sheet](<stored_value_systems_stored_value/Defect_Report.md>))<br>• `sun_oil_proprietary` - 191 TC / 215 TD: TC-010971, TC-010973, TC-010978, TC-011003, TC-011005, TC-011010, TC-011037, TC-011039, TC-011044, TC-011053..TC-011054, TC-011070, TC-011072, TC-011077, TC-011102, TC-011104, TC-011109, TC-011133, TC-011135, TC-011140, TC-011165, TC-011167, TC-011172, TC-011181..TC-011204, TC-011206..TC-011218, TC-011220..TC-011229, TC-011231..TC-011294, TC-011296..TC-011301, TC-011303..TC-011307, TC-011309..TC-011354 ([BR sheet](<sun_oil_proprietary/Defect_Report.md>))<br>• `texaco_proprietary` - 191 TC / 215 TD: TC-007789, TC-007791, TC-007796, TC-007821, TC-007823, TC-007828, TC-007855, TC-007857, TC-007862, TC-007871..TC-007872, TC-007888, TC-007890, TC-007895, TC-007920, TC-007922, TC-007927, TC-007951, TC-007953, TC-007958, TC-007983, TC-007985, TC-007990, TC-007999..TC-008022, TC-008024..TC-008036, TC-008038..TC-008047, TC-008049..TC-008112, TC-008114..TC-008119, TC-008121..TC-008125, TC-008127..TC-008172 ([BR sheet](<texaco_proprietary/Defect_Report.md>))<br>• `the_home_depot_gift_card_stored_value` - 189 TC / 214 TD: TC-017156, TC-017161, TC-017167, TC-017172, TC-017179, TC-017184, TC-017190, TC-017195, TC-017199, TC-017201..TC-017203, TC-017205..TC-017206, TC-017210..TC-017226, TC-017228, TC-017230, TC-017232..TC-017236, TC-017238..TC-017240, TC-017242..TC-017243, TC-017247..TC-017260, TC-017262..TC-017264, TC-017266..TC-017267, TC-017269..TC-017271, TC-017273..TC-017274, TC-017278..TC-017292, TC-017294..TC-017296, TC-017298..TC-017299, TC-017301..TC-017303, TC-017305..TC-017306, TC-017310..TC-017324, TC-017326..TC-017328, TC-017330..TC-017332, TC-017334..TC-017345, TC-017347..TC-017357, TC-017359..TC-017369, TC-017371..TC-017381, TC-017383..TC-017393, TC-017395..TC-017405, TC-017407..TC-017415 ([BR sheet](<the_home_depot_gift_card_stored_value/Defect_Report.md>))<br>• `transactive_ebt_illinois_ebt` - 55 TC / 63 TD: TC-019135, TC-019137, TC-019143, TC-019151..TC-019155, TC-019173, TC-019175, TC-019181, TC-019207, TC-019209, TC-019215, TC-019241, TC-019243, TC-019249, TC-019257..TC-019261, TC-019263..TC-019283, TC-019285..TC-019296 ([BR sheet](<transactive_ebt_illinois_ebt/Defect_Report.md>))<br>• `transactive_ebt_texas_ebt` - 55 TC / 63 TD: TC-016989, TC-016991, TC-016997, TC-017005..TC-017009, TC-017027, TC-017029, TC-017035, TC-017061, TC-017063, TC-017069, TC-017095, TC-017097, TC-017103, TC-017111..TC-017115, TC-017117..TC-017137, TC-017139..TC-017150 ([BR sheet](<transactive_ebt_texas_ebt/Defect_Report.md>))<br>• `unocal_corporation_proprietary` - 191 TC / 215 TD: TC-025408, TC-025410, TC-025415, TC-025440, TC-025442, TC-025447, TC-025474, TC-025476, TC-025481, TC-025490..TC-025491, TC-025507, TC-025509, TC-025514, TC-025539, TC-025541, TC-025546, TC-025570, TC-025572, TC-025577, TC-025602, TC-025604, TC-025609, TC-025618..TC-025641, TC-025643..TC-025655, TC-025657..TC-025666, TC-025668..TC-025731, TC-025733..TC-025738, TC-025740..TC-025744, TC-025746..TC-025791 ([BR sheet](<unocal_corporation_proprietary/Defect_Report.md>))<br>• `valero_fleet` - 76 TC / 89 TD: TC-003395..TC-003396, TC-003398, TC-003406..TC-003407, TC-003409..TC-003411, TC-003431..TC-003432, TC-003434, TC-003463..TC-003464, TC-003466, TC-003494..TC-003495, TC-003497, TC-003505..TC-003512, TC-003514, TC-003516..TC-003533, TC-003535..TC-003550, TC-003552..TC-003567 ([BR sheet](<valero_fleet/Defect_Report.md>))<br>• `valero_proprietary` - 191 TC / 215 TD: TC-003590, TC-003592, TC-003597, TC-003622, TC-003624, TC-003629, TC-003656, TC-003658, TC-003663, TC-003672..TC-003673, TC-003689, TC-003691, TC-003696, TC-003721, TC-003723, TC-003728, TC-003752, TC-003754, TC-003759, TC-003784, TC-003786, TC-003791, TC-003800..TC-003823, TC-003825..TC-003837, TC-003839..TC-003848, TC-003850..TC-003913, TC-003915..TC-003920, TC-003922..TC-003926, TC-003928..TC-003973 ([BR sheet](<valero_proprietary/Defect_Report.md>))<br>• `visa_credit` - 345 TC / 469 TD: **TC-001071**, TC-000693, TC-000695, TC-000700, TC-000739, TC-000741, TC-000746, TC-000787, TC-000789, TC-000794, TC-000820, TC-000846, TC-000848, TC-000853, TC-000891, TC-000893, TC-000898, TC-000936, TC-000938, TC-000943, TC-000985, TC-000987, TC-000992, TC-001031, TC-001033, TC-001038, TC-001051..TC-001316, TC-001352..TC-001405 ([BR sheet](<visa_credit/Defect_Report.md>))<br>• `voyager_fleet` - 222 TC / 251 TD: TC-025012, TC-025017, TC-025025, TC-025030, TC-025039, TC-025044, TC-025050, TC-025055, TC-025063, TC-025068, TC-025074, TC-025079, TC-025085, TC-025090, TC-025094, TC-025096..TC-025099, TC-025101..TC-025102, TC-025107..TC-025112, TC-025116..TC-025127, TC-025129, TC-025131, TC-025133..TC-025139, TC-025141..TC-025144, TC-025146..TC-025147, TC-025152..TC-025155, TC-025159..TC-025168, TC-025170, TC-025172, TC-025174..TC-025175, TC-025177..TC-025180, TC-025182..TC-025183, TC-025188..TC-025191, TC-025194..TC-025201, TC-025203, TC-025205, TC-025207..TC-025208, TC-025210..TC-025213, TC-025215..TC-025216, TC-025221..TC-025224, TC-025227..TC-025234, TC-025236..TC-025238, TC-025240..TC-025241, TC-025243..TC-025246, TC-025248..TC-025249, TC-025254..TC-025257, TC-025260..TC-025268, TC-025270..TC-025272, TC-025274..TC-025275, TC-025277..TC-025280, TC-025282..TC-025283, TC-025288..TC-025291, TC-025294..TC-025301, TC-025303..TC-025305, TC-025307..TC-025308, TC-025310..TC-025313, TC-025315..TC-025316, TC-025321..TC-025324, TC-025327..TC-025335, TC-025337..TC-025339, TC-025341..TC-025346, TC-025348..TC-025353, TC-025355..TC-025358, TC-025360..TC-025379 ([BR sheet](<voyager_fleet/Defect_Report.md>))<br>• `walmart_mdex_ebt` - 55 TC / 63 TD: TC-016619, TC-016621, TC-016627, TC-016635..TC-016639, TC-016657, TC-016659, TC-016665, TC-016691, TC-016693, TC-016699, TC-016725, TC-016727, TC-016733, TC-016741..TC-016745, TC-016747..TC-016767, TC-016769..TC-016780 ([BR sheet](<walmart_mdex_ebt/Defect_Report.md>))<br>• `wells_fargo_direct_debit` - 99 TC / 111 TD: TC-015025, TC-015027, TC-015034, TC-015042..TC-015044, TC-015067, TC-015069, TC-015076, TC-015107, TC-015109, TC-015116, TC-015124..TC-015140, TC-015142..TC-015183, TC-015185..TC-015202, TC-015204..TC-015213 ([BR sheet](<wells_fargo_direct_debit/Defect_Report.md>))<br>• `wells_fargo_paypoint_debit` - 99 TC / 111 TD: TC-014140, TC-014142, TC-014149, TC-014157..TC-014159, TC-014182, TC-014184, TC-014191, TC-014222, TC-014224, TC-014231, TC-014239..TC-014255, TC-014257..TC-014298, TC-014300..TC-014317, TC-014319..TC-014328 ([BR sheet](<wells_fargo_paypoint_debit/Defect_Report.md>))<br>• `western_states_ebt_association_ebt` - 55 TC / 63 TD: TC-019985, TC-019987, TC-019993, TC-020001..TC-020005, TC-020023, TC-020025, TC-020031, TC-020057, TC-020059, TC-020065, TC-020091, TC-020093, TC-020099, TC-020107..TC-020111, TC-020113..TC-020133, TC-020135..TC-020146 ([BR sheet](<western_states_ebt_association_ebt/Defect_Report.md>))<br>• `wex_iso_fleet` - 84 TC / 97 TD: TC-018118..TC-018119, TC-018121, TC-018129..TC-018130, TC-018132..TC-018134, TC-018155..TC-018156, TC-018158, TC-018188..TC-018189, TC-018191, TC-018220..TC-018221, TC-018223, TC-018231..TC-018239, TC-018241, TC-018243..TC-018262, TC-018264..TC-018281, TC-018283..TC-018301 ([BR sheet](<wex_iso_fleet/Defect_Report.md>))<br>• `wex_otr_fleet_fleet` - 88 TC / 101 TD: TC-022798, TC-022800, TC-022806, TC-022815..TC-022819, TC-022840, TC-022842, TC-022848, TC-022879, TC-022881, TC-022887, TC-022917, TC-022919, TC-022925, TC-022934..TC-022943, TC-022945, TC-022947..TC-022968, TC-022970..TC-022988, TC-022990..TC-023008 ([BR sheet](<wex_otr_fleet_fleet/Defect_Report.md>))<br>• `wright_express_fleet` - 134 TC / 156 TD: TC-021106..TC-021107, TC-021109, TC-021117..TC-021118, TC-021120..TC-021122, TC-021143..TC-021144, TC-021146, TC-021174..TC-021175, TC-021177, TC-021204..TC-021205, TC-021207, TC-021236..TC-021237, TC-021239, TC-021266..TC-021267, TC-021269, TC-021297..TC-021298, TC-021300, TC-021308..TC-021318, TC-021320, TC-021322..TC-021333, TC-021335..TC-021342, TC-021344, TC-021346..TC-021363, TC-021365..TC-021391, TC-021393..TC-021398, TC-021400..TC-021403, TC-021405..TC-021424 ([BR sheet](<wright_express_fleet/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-015` · Medium

</td>
<td align="left" valign="top">

**Local Date and Local Time is sent only on POS and customer-activated Capture transactions and on time-out reversals (and debit cancellations); it must be empty on authorizations, returns, reversals, cancellations, inquiries and similar requests.**<br><br>**Why this is a defect:** ATL105 2026-5 Element 49 says the local date and local time is only sent in a POS and CAT Capture transaction, and that merchants should also send it for Debit Cancellation and Time-out Reversal transactions.<br><br>**Effect:** The request carries a preauthorization date and time that does not apply to its transaction type.<br><br>**Fix:** Leave Local Date and Local Time empty on this step.<br><br>**Review:** ❌ confirmed - Local Date and Local Time is sent on a transaction type that is not a POS/CAT capture, time-out reversal or debit cancellation (Element 49, p.388).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "The local date and local time is only sent in a POS and CAT Capture transaction. Merchant should also send terminal local date and time for Debit Cancellation and Time out Reversal transactions." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=388>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.388 (13-48)**, 13.2 Element 49 Local Date and Local Time: "Identifies the local date (MMDDYY) and local time (HHMM) of a preauthorized transaction." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=388>)

</td>
<td align="left" valign="top">

**BR `visa_credit`**<br>**Worked example - TC-001071** (BR2_TS11_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Authorization Only → approved (to confirm)*<br>**Test case design:** AUTH_ONLY / EMV_CONTACT; step 1 auth_only (Transaction Type 3, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - auth_only - EMV Financial Transaction Request** ([TD-TC-001071.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/visa_credit/test_data/TD-TC-001071.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "121",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "020"
      },
      "AccountNumber": "4763723033910171",
      "CardDiscretionaryBlockData": "270920180114367",
      "EncryptedPINBlockData": "D420BA0431C06059DC39FD724DDB16B90263",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "010711",
      "ApprovalNumber": "T152UF",
      "LocalDateandLocalTime": "0615251430",  // ❌ ACTUAL "0615251430" → ✅ EXPECTED: empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals  [D-LIF-015]
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "042",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "294",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000031010950580000080009A032601089C01099F02060000000015039F03060000000000019F0607A00000000310109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F260849A0C3B5E406344B9F2701809F3303E0F0C89F34035E03029F3501229F360233539F370432287B859F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

**What is wrong:** Step 1 **Standard Message Data Segment → LocalDateandLocalTime**<br>• **Actual** = `0615251430` ❌<br>• **Expected** = empty: Local Date and Local Time is sent only in POS/CAT Capture transactions and time-out reversals ✅<br>• **Note**: new transaction at step 1 (3 (POS Authorization Only))<br><br>**Check by hand:** [TD-TC-001071.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/visa_credit/test_data/TD-TC-001071.json>) → `/EMV Financial Transaction Request/Standard Message Data Segment/LocalDateandLocalTime` → [PDF p.388](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=388>)

</td>
</tr>
</tbody>
</table>

---

## Defect 16: EMV Additional Information must use indicator 001 with EMVYES or EMVNOT

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Test cases / test data included</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Description</th>
<th align="left" valign="top">Example test data</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**25 of 99 BRs; 2,434 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 2,434 · `needs_client_input` 2,426 · `requires_review` 2,284 · `blocked_verification` 8<br>• `accel_debit` - 139 TC / 145 TD: TC-007095..TC-007097, TC-007099..TC-007103, TC-007105..TC-007106, TC-007113..TC-007117, TC-007119..TC-007133, TC-007136, TC-007138..TC-007139, TC-007146..TC-007151, TC-007153..TC-007157, TC-007159..TC-007160, TC-007167..TC-007169, TC-007171..TC-007183, TC-007186, TC-007188, TC-007385..TC-007404, TC-007406..TC-007426, TC-007500..TC-007506, TC-007508..TC-007515, TC-007545..TC-007549, TC-007551..TC-007556, TC-007578..TC-007582, TC-007584..TC-007586 ([BR sheet](<accel_debit/Defect_Report.md>))<br>• `alliance_data_systems_proprietary` - 88 TC / 90 TD: TC-024601..TC-024602, TC-024604..TC-024606, TC-024608..TC-024609, TC-024613..TC-024616, TC-024618..TC-024627, TC-024631, TC-024633..TC-024635, TC-024637..TC-024639, TC-024641..TC-024642, TC-024646..TC-024648, TC-024650..TC-024659, TC-024663, TC-024665, TC-024839..TC-024851, TC-024853..TC-024865, TC-024936..TC-024941, TC-024943..TC-024948, TC-025003..TC-025005, TC-025007..TC-025008 ([BR sheet](<alliance_data_systems_proprietary/Defect_Report.md>))<br>• `car_care_proprietary` - 82 TC / 84 TD: TC-012806, TC-012808..TC-012810, TC-012812..TC-012813, TC-012817..TC-012820, TC-012822..TC-012831, TC-012835, TC-012837..TC-012838, TC-012840..TC-012842, TC-012844..TC-012845, TC-012849..TC-012851, TC-012853..TC-012862, TC-012866, TC-012868, TC-013036..TC-013047, TC-013049..TC-013060, TC-013125..TC-013129, TC-013131..TC-013135, TC-013180..TC-013182, TC-013184..TC-013185 ([BR sheet](<car_care_proprietary/Defect_Report.md>))<br>• `citi_proprietary` - 88 TC / 90 TD: TC-010298..TC-010299, TC-010301..TC-010303, TC-010305..TC-010306, TC-010310..TC-010313, TC-010315..TC-010324, TC-010328, TC-010330..TC-010332, TC-010334..TC-010336, TC-010338..TC-010339, TC-010343..TC-010345, TC-010347..TC-010356, TC-010360, TC-010362, TC-010536..TC-010548, TC-010550..TC-010562, TC-010633..TC-010638, TC-010640..TC-010645, TC-010700..TC-010702, TC-010704..TC-010705 ([BR sheet](<citi_proprietary/Defect_Report.md>))<br>• `comdata_corporation_proprietary` - 88 TC / 90 TD: TC-023755..TC-023756, TC-023758..TC-023760, TC-023762..TC-023763, TC-023767..TC-023770, TC-023772..TC-023781, TC-023785, TC-023787..TC-023789, TC-023791..TC-023793, TC-023795..TC-023796, TC-023800..TC-023802, TC-023804..TC-023813, TC-023817, TC-023819, TC-023993..TC-024005, TC-024007..TC-024019, TC-024090..TC-024095, TC-024097..TC-024102, TC-024157..TC-024159, TC-024161..TC-024162 ([BR sheet](<comdata_corporation_proprietary/Defect_Report.md>))<br>• `discover_network_credit` - 153 TC / 159 TD: **TC-002695**, TC-002697..TC-002700, TC-002702..TC-002703, TC-002709..TC-002715, TC-002717..TC-002729, TC-002731..TC-002733, TC-002737, TC-002739..TC-002742, TC-002744..TC-002745, TC-002751..TC-002756, TC-002758..TC-002770, TC-002772..TC-002774, TC-003053..TC-003090, TC-003215..TC-003226, TC-003257..TC-003264, TC-003283, TC-003286, TC-003288..TC-003289, TC-003292, TC-003294, TC-003313..TC-003334, TC-003362..TC-003365, TC-003367..TC-003368, TC-003370..TC-003371 ([BR sheet](<discover_network_credit/Defect_Report.md>))<br>• `eca_telecheck_debit_proprietary` - 88 TC / 90 TD: TC-011510..TC-011511, TC-011513..TC-011515, TC-011517..TC-011518, TC-011522..TC-011525, TC-011527..TC-011536, TC-011540, TC-011542..TC-011544, TC-011546..TC-011548, TC-011550..TC-011551, TC-011555..TC-011557, TC-011559..TC-011568, TC-011572, TC-011574, TC-011748..TC-011760, TC-011762..TC-011774, TC-011845..TC-011850, TC-011852..TC-011857, TC-011912..TC-011914, TC-011916..TC-011917 ([BR sheet](<eca_telecheck_debit_proprietary/Defect_Report.md>))<br>• `hsbc_direct_proprietary` - 88 TC / 90 TD: TC-011918..TC-011919, TC-011921..TC-011923, TC-011925..TC-011926, TC-011930..TC-011933, TC-011935..TC-011944, TC-011948, TC-011950..TC-011952, TC-011954..TC-011956, TC-011958..TC-011959, TC-011963..TC-011965, TC-011967..TC-011976, TC-011980, TC-011982, TC-012156..TC-012168, TC-012170..TC-012182, TC-012253..TC-012258, TC-012260..TC-012265, TC-012320..TC-012322, TC-012324..TC-012325 ([BR sheet](<hsbc_direct_proprietary/Defect_Report.md>))<br>• `hsbc_paypoint_proprietary` - 88 TC / 90 TD: TC-017686..TC-017687, TC-017689..TC-017691, TC-017693..TC-017694, TC-017698..TC-017701, TC-017703..TC-017712, TC-017716, TC-017718..TC-017720, TC-017722..TC-017724, TC-017726..TC-017727, TC-017731..TC-017733, TC-017735..TC-017744, TC-017748, TC-017750, TC-017924..TC-017936, TC-017938..TC-017950, TC-018021..TC-018026, TC-018028..TC-018033, TC-018088..TC-018090, TC-018092..TC-018093 ([BR sheet](<hsbc_paypoint_proprietary/Defect_Report.md>))<br>• `interlink_debit` - 1 TC / 1 TD: TC-016154 ([BR sheet](<interlink_debit/Defect_Report.md>))<br>• `maestro_direct_debit` - 1 TC / 1 TD: TC-013636 ([BR sheet](<maestro_direct_debit/Defect_Report.md>))<br>• `mastercard_fleet` - 137 TC / 141 TD: TC-002121, TC-002123..TC-002126, TC-002128..TC-002131, TC-002138..TC-002145, TC-002149..TC-002160, TC-002163..TC-002165, TC-002169, TC-002171..TC-002174, TC-002176..TC-002179, TC-002185..TC-002191, TC-002195..TC-002206, TC-002209..TC-002211, TC-002476..TC-002487, TC-002489..TC-002504, TC-002562..TC-002573, TC-002600..TC-002601, TC-002606, TC-002608..TC-002609, TC-002614, TC-002649..TC-002662, TC-002678..TC-002684, TC-002686..TC-002687, TC-002689..TC-002693 ([BR sheet](<mastercard_fleet/Defect_Report.md>))<br>• `moneris_canada_credit` - 135 TC / 141 TD: TC-005607, TC-005609..TC-005612, TC-005614..TC-005615, TC-005621..TC-005624, TC-005626..TC-005636, TC-005639, TC-005641..TC-005642, TC-005644..TC-005647, TC-005649..TC-005650, TC-005656..TC-005658, TC-005660..TC-005670, TC-005673, TC-005675, TC-005856..TC-005873, TC-005875..TC-005892, TC-005991..TC-005995, TC-005997..TC-006001, TC-006028..TC-006030, TC-006032..TC-006034, TC-006051, TC-006054, TC-006056..TC-006057, TC-006060, TC-006062, TC-006081..TC-006102, TC-006130..TC-006134, TC-006136, TC-006138..TC-006139 ([BR sheet](<moneris_canada_credit/Defect_Report.md>))<br>• `nyce_debit` - 138 TC / 144 TD: TC-009218..TC-009220, TC-009222..TC-009226, TC-009228..TC-009229, TC-009236..TC-009240, TC-009242..TC-009256, TC-009259, TC-009261..TC-009263, TC-009273..TC-009278, TC-009280..TC-009284, TC-009286..TC-009287, TC-009294..TC-009296, TC-009298..TC-009310, TC-009313, TC-009315..TC-009316, TC-009478..TC-009497, TC-009499..TC-009518, TC-009592..TC-009598, TC-009600..TC-009606, TC-009636..TC-009640, TC-009642..TC-009646, TC-009668, TC-009671..TC-009674, TC-009676..TC-009678 ([BR sheet](<nyce_debit/Defect_Report.md>))<br>• `optum_proprietary` - 88 TC / 90 TD: TC-026322..TC-026323, TC-026325..TC-026327, TC-026329..TC-026330, TC-026334..TC-026337, TC-026339..TC-026348, TC-026352, TC-026354..TC-026356, TC-026358..TC-026360, TC-026362..TC-026363, TC-026367..TC-026369, TC-026371..TC-026380, TC-026384, TC-026386, TC-026560..TC-026572, TC-026574..TC-026586, TC-026657..TC-026662, TC-026664..TC-026669, TC-026724..TC-026726, TC-026728..TC-026729 ([BR sheet](<optum_proprietary/Defect_Report.md>))<br>• `pulse_debit` - 138 TC / 144 TD: TC-003981..TC-003983, TC-003985..TC-003989, TC-003991..TC-003992, TC-003999..TC-004003, TC-004005..TC-004019, TC-004022, TC-004024..TC-004026, TC-004037..TC-004042, TC-004044..TC-004048, TC-004050..TC-004051, TC-004058..TC-004060, TC-004062..TC-004074, TC-004077, TC-004079..TC-004080, TC-004242..TC-004261, TC-004263..TC-004282, TC-004356..TC-004362, TC-004364..TC-004370, TC-004400..TC-004404, TC-004406..TC-004410, TC-004432, TC-004435..TC-004438, TC-004440..TC-004442 ([BR sheet](<pulse_debit/Defect_Report.md>))<br>• `shazam_debit` - 135 TC / 141 TD: TC-018307..TC-018309, TC-018311..TC-018315, TC-018317..TC-018318, TC-018325..TC-018329, TC-018331..TC-018345, TC-018348, TC-018350..TC-018356, TC-018358..TC-018362, TC-018364..TC-018365, TC-018372..TC-018374, TC-018376..TC-018388, TC-018391, TC-018393, TC-018551..TC-018570, TC-018572..TC-018591, TC-018665..TC-018671, TC-018673..TC-018679, TC-018709..TC-018713, TC-018715..TC-018719, TC-018741, TC-018744..TC-018747, TC-018749..TC-018751 ([BR sheet](<shazam_debit/Defect_Report.md>))<br>• `sinclair_proprietary` - 82 TC / 84 TD: TC-022066, TC-022068..TC-022070, TC-022072..TC-022073, TC-022077..TC-022080, TC-022082..TC-022091, TC-022095, TC-022097..TC-022098, TC-022100..TC-022102, TC-022104..TC-022105, TC-022109..TC-022111, TC-022113..TC-022122, TC-022126, TC-022128, TC-022296..TC-022307, TC-022309..TC-022320, TC-022385..TC-022389, TC-022391..TC-022395, TC-022440..TC-022442, TC-022444..TC-022445 ([BR sheet](<sinclair_proprietary/Defect_Report.md>))<br>• `star_debit` - 140 TC / 146 TD: TC-004637..TC-004639, TC-004641..TC-004645, TC-004647..TC-004648, TC-004655..TC-004659, TC-004661..TC-004675, TC-004678, TC-004680..TC-004687, TC-004689..TC-004693, TC-004695..TC-004696, TC-004703..TC-004705, TC-004707..TC-004719, TC-004722, TC-004724..TC-004725, TC-004927..TC-004946, TC-004948..TC-004968, TC-005042..TC-005048, TC-005050..TC-005057, TC-005087..TC-005091, TC-005093..TC-005098, TC-005120..TC-005124, TC-005126..TC-005128 ([BR sheet](<star_debit/Defect_Report.md>))<br>• `sun_oil_proprietary` - 88 TC / 90 TD: TC-010954..TC-010955, TC-010957..TC-010959, TC-010961..TC-010962, TC-010966..TC-010969, TC-010971..TC-010980, TC-010984, TC-010986..TC-010988, TC-010990..TC-010992, TC-010994..TC-010995, TC-010999..TC-011001, TC-011003..TC-011012, TC-011016, TC-011018, TC-011192..TC-011204, TC-011206..TC-011218, TC-011289..TC-011294, TC-011296..TC-011301, TC-011356..TC-011358, TC-011360..TC-011361 ([BR sheet](<sun_oil_proprietary/Defect_Report.md>))<br>• `texaco_proprietary` - 88 TC / 90 TD: TC-007772..TC-007773, TC-007775..TC-007777, TC-007779..TC-007780, TC-007784..TC-007787, TC-007789..TC-007798, TC-007802, TC-007804..TC-007806, TC-007808..TC-007810, TC-007812..TC-007813, TC-007817..TC-007819, TC-007821..TC-007830, TC-007834, TC-007836, TC-008010..TC-008022, TC-008024..TC-008036, TC-008107..TC-008112, TC-008114..TC-008119, TC-008174..TC-008176, TC-008178..TC-008179 ([BR sheet](<texaco_proprietary/Defect_Report.md>))<br>• `unocal_corporation_proprietary` - 88 TC / 90 TD: TC-025391..TC-025392, TC-025394..TC-025396, TC-025398..TC-025399, TC-025403..TC-025406, TC-025408..TC-025417, TC-025421, TC-025423..TC-025425, TC-025427..TC-025429, TC-025431..TC-025432, TC-025436..TC-025438, TC-025440..TC-025449, TC-025453, TC-025455, TC-025629..TC-025641, TC-025643..TC-025655, TC-025726..TC-025731, TC-025733..TC-025738, TC-025793..TC-025795, TC-025797..TC-025798 ([BR sheet](<unocal_corporation_proprietary/Defect_Report.md>))<br>• `valero_proprietary` - 88 TC / 90 TD: TC-003573..TC-003574, TC-003576..TC-003578, TC-003580..TC-003581, TC-003585..TC-003588, TC-003590..TC-003599, TC-003603, TC-003605..TC-003607, TC-003609..TC-003611, TC-003613..TC-003614, TC-003618..TC-003620, TC-003622..TC-003631, TC-003635, TC-003637, TC-003811..TC-003823, TC-003825..TC-003837, TC-003908..TC-003913, TC-003915..TC-003920, TC-003975..TC-003977, TC-003979..TC-003980 ([BR sheet](<valero_proprietary/Defect_Report.md>))<br>• `voyager_fleet` - 97 TC / 101 TD: TC-025009, TC-025012..TC-025020, TC-025023, TC-025025..TC-025033, TC-025094, TC-025096..TC-025099, TC-025101..TC-025102, TC-025107..TC-025112, TC-025116..TC-025127, TC-025129, TC-025131, TC-025133..TC-025135, TC-025137..TC-025139, TC-025141..TC-025144, TC-025146..TC-025147, TC-025152..TC-025155, TC-025159..TC-025168, TC-025170, TC-025172, TC-025174, TC-025342..TC-025346, TC-025348..TC-025353, TC-025380..TC-025387, TC-025389..TC-025390 ([BR sheet](<voyager_fleet/Defect_Report.md>))<br>• `wright_express_fleet` - 88 TC / 90 TD: TC-021081, TC-021083..TC-021086, TC-021088..TC-021089, TC-021095..TC-021100, TC-021104..TC-021110, TC-021114, TC-021116..TC-021118, TC-021121..TC-021123, TC-021125..TC-021128, TC-021130..TC-021131, TC-021136..TC-021139, TC-021143..TC-021147, TC-021151, TC-021153, TC-021308..TC-021318, TC-021320, TC-021322..TC-021333, TC-021387..TC-021391, TC-021393..TC-021398, TC-021425..TC-021431, TC-021433..TC-021434 ([BR sheet](<wright_express_fleet/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 130 EMV data)<br>`D-EMV-011` · Medium

</td>
<td align="left" valign="top">

**Segment 130 carries the EMV Additional Information Section; each repetition has Indicator 001 (EMV table data) and then Information EMVYES or EMVNOT.**<br><br>**Why this is a defect:** 2026-5 marks the indicator, length and information fields as required, lists 001 (EMV table data) as the indicator value, and lists EMVYES and EMVNOT as the EMV table data values sent in a request.<br><br>**Effect:** A missing section, an unknown indicator or an unknown table value cannot be interpreted by the host, so the device's EMV table-data capability is not exercised.<br><br>**Fix:** Send Indicator 001 with EMVYES (device can receive EMV table data) or EMVNOT (it cannot).<br><br>**Review:** ❌ confirmed - With EMV Additional Information Indicator 001 (EMV table data, p.479) the request value must be EMVYES or EMVNOT (Appendix T, p.701, maximum length 6); the DEV sent a 984-character synthesized string (format_synthesis, marked EMV_PROFILE_MISSING), which is not a request value in any program.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.271 (12-54)**, 12.20 EMV Request Data Segment: "7 191 EMV Additional Information Indicator 3 R Identifies the type of EMV additional information being transmitted." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=271>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.479 (13-139)**, 13.2 Element 191 EMV Additional Information Indicator: "Valid Codes/Values: Code Description 001 EMV table data" ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=479>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.701 (T-1)**, Appendix T EMV Additional Information Data Layouts: "EMVYES This code indicates that the device is able to receive EMV Table Data. It is only sent in an EMV Transaction request. EMVNOT This code indicates that the device is unable to receive EMV Table Data. It is only sent in an EMV Transaction request." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=701>)

</td>
<td align="left" valign="top">

**BR `discover_network_credit`**<br>**Worked example - TC-002695** (BR5_TS1_TC2) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-002695.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/discover_network_credit/test_data/TD-TC-002695.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "121",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "6011227003631846",
      "CardDiscretionaryBlockData": "310820139008373",
      "EncryptedPINBlockData": "835FF272539A595B181C65496F4062DDB00C",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "026951",
      "ApprovalNumber": "DGEKNR",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "042",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "1168",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "025",
      "EMVChipDataLength": "266",
      "EMVChipData": "01315F2A02000082020000840700000000000000950500000000009A030000009C01009F02060000000000009F03060000000000009F100800000000000000009F1A0200009F1E0800000000000000009F260800000000000000009F2701009F33030000009F34030000009F3501009F360200009F3704000000009F41030000009F530100",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "984",
      "EMVAdditionalInformation": "548DMCVPYNDGX65UQISX7K786XIPNC1ZH8OW4AVNQEIJ4EDN96RTVQRF6A41G3NVC3QT971AOZZEMSLYIAA9C4X5JBXF3K2UKH9327ZDDPIPA99L69IHVHD7IMTCBYA96EYQ5X9TRT37YV8OXRW6EPN8QSEXM89XA9WFJX9ROA699LHJGZ35J8D0MG2O0L2S20NZ1TN0TCMNQF17K0Z3F9A87NEA9LTOWBOZSQ8FMVE6ELAF2CCSPV4XRDYHS14LUH7BGHRAFWCICMYC9OS7OAEEBA6BEUSCTQOGPEI18HCZZ1MF6V4APPJKY44EXGP9JCMX5OPXE6R10C99J3MZDM5BCUWS0NF7QPD925BEOQAEMXICJNUYHC5BALQODQ28F1QWW19S3UX8R0G4SQ568R502KWKS7NB3TW8X2P2ZJ8JMV8CNDUC9L15EEWZVN0H9QI67UC298QLB7NSYH28IGYA7LZ08R5DSIPZ8E2RSNJI41BC8E1B8AFV4MYE1ZQPC983DUKRVBTXIESSBJODHGVG99NIBGC7R7K7SF3S6K0KULXHEM9DBF7XHTVF6PMNA4PNCTQP90E9KGT9BFSNPKTWLS0OF24B89A9Z79J9PHVAIPB498BATSLQJGHZBVYSNIWB9Y9NGDONPN49NP5KYQLI3OODV9HTWWN4L23CDOH1MDE81D15AQ630KQGYAQYUUMEOICI2L7FD0UOGCL07B94ZYVPIQA4ICD6DU9BZVDWWE0P3MBMPL6B8RZWDCGQB9C4DK7JONJM1BWL3G0YS9F3MOAOMT8UFVYOCWJNW2TYV3ZD4MEJ45RBVQRAHFQJ9TZSOUWZDK6J053V46YIKJIO9DH8JCFO81P5991HK70EQD9UE0S0OP9KJNU9QXBOZOB6T96XAJ9MDLPI44K6NQG24NY9T76PYSMMRWSR26LHXL38HJ8ERHBD48MZ9WAC31JF5HEKEWLEYL91AHM1V8E"  // ❌ ACTUAL "548DMCVPYNDGX65UQISX7K786XIPNC1ZH8OW4AVNQEIJ4EDN96RTVQRF6A41G3NVC3QT971AOZZEMSLYIAA9C4X5JBXF3K2UKH9327ZDDPIPA99L69IHVHD7IMTCBYA96EYQ5X9TRT37YV8OXRW6EPN8QSEXM89XA9WFJX9ROA699LHJGZ35J8D0MG2O0L2S20NZ1TN0TCMNQF17K0Z3F9A87NEA9LTOWBOZSQ8FMVE6ELAF2CCSPV4XRDYHS14LUH7BGHRAFWCICMYC9OS7OAEEBA6BEUSCTQOGPEI18HCZZ1MF6V4APPJKY44EXGP9JCMX5OPXE6R10C99J3MZDM5BCUWS0NF7QPD925BEOQAEMXICJNUYHC5BALQODQ28F1QWW19S3UX8R0G4SQ568R502KWKS7NB3TW8X2P2ZJ8JMV8CNDUC9L15EEWZVN0H9QI67UC298QLB7NSYH28IGYA7LZ08R5DSIPZ8E2RSNJI41BC8E1B8AFV4MYE1ZQPC983DUKRVBTXIESSBJODHGVG99NIBGC7R7K7SF3S6K0KULXHEM9DBF7XHTVF6PMNA4PNCTQP90E9KGT9BFSNPKTWLS0OF24B89A9Z79J9PHVAIPB498BATSLQJGHZBVYSNIWB9Y9NGDONPN49NP5KYQLI3OODV9HTWWN4L23CDOH1MDE81D15AQ630KQGYAQYUUMEOICI2L7FD0UOGCL07B94ZYVPIQA4ICD6DU9BZVDWWE0P3MBMPL6B8RZWDCGQB9C4DK7JONJM1BWL3G0YS9F3MOAOMT8UFVYOCWJNW2TYV3ZD4MEJ45RBVQRAHFQJ9TZSOUWZDK6J053V46YIKJIO9DH8JCFO81P5991HK70EQD9UE0S0OP9KJNU9QXBOZOB6T96XAJ9MDLPI44K6NQG24NY9T76PYSMMRWSR26LHXL38HJ8ERHBD48MZ9WAC31JF5HEKEWLEYL91AHM1V8E" → ✅ EXPECTED: EMVYES or EMVNOT  [D-EMV-011]
    }
  }
}
```

**What is wrong:** Step 1 **EMV Request Data Segment → EMVAdditionalInformation**<br>• **Actual** = `548DMCVPYNDGX65UQISX7K786XIPNC1ZH8OW4AVNQEIJ4EDN96RTVQRF6A41G3NVC3QT971AOZZEMSLYIAA9C4X5JBXF3K2UKH9327ZDDPIPA99L69IHVHD7IMTCBYA96EYQ5X9TRT37YV8OXRW6EPN8QSEXM89XA9WFJX9ROA699LHJGZ35J8D0MG2O0L2S20NZ1TN0TCMNQF17K0Z3F9A87NEA9LTOWBOZSQ8FMVE6ELAF2CCSPV4XRDYHS14LUH7BGHRAFWCICMYC9OS7OAEEBA6BEUSCTQOGPEI18HCZZ1MF6V4APPJKY44EXGP9JCMX5OPXE6R10C99J3MZDM5BCUWS0NF7QPD925BEOQAEMXICJNUYHC5BALQODQ28F1QWW19S3UX8R0G4SQ568R502KWKS7NB3TW8X2P2ZJ8JMV8CNDUC9L15EEWZVN0H9QI67UC298QLB7NSYH28IGYA7LZ08R5DSIPZ8E2RSNJI41BC8E1B8AFV4MYE1ZQPC983DUKRVBTXIESSBJODHGVG99NIBGC7R7K7SF3S6K0KULXHEM9DBF7XHTVF6PMNA4PNCTQP90E9KGT9BFSNPKTWLS0OF24B89A9Z79J9PHVAIPB498BATSLQJGHZBVYSNIWB9Y9NGDONPN49NP5KYQLI3OODV9HTWWN4L23CDOH1MDE81D15AQ630KQGYAQYUUMEOICI2L7FD0UOGCL07B94ZYVPIQA4ICD6DU9BZVDWWE0P3MBMPL6B8RZWDCGQB9C4DK7JONJM1BWL3G0YS9F3MOAOMT8UFVYOCWJNW2TYV3ZD4MEJ45RBVQRAHFQJ9TZSOUWZDK6J053V46YIKJIO9DH8JCFO81P5991HK70EQD9UE0S0OP9KJNU9QXBOZOB6T96XAJ9MDLPI44K6NQG24NY9T76PYSMMRWSR26LHXL38HJ8ERHBD48MZ9WAC31JF5HEKEWLEYL91AHM1V8E` ❌<br>• **Expected** = EMVYES or EMVNOT ✅<br><br>**Check by hand:** [TD-TC-002695.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/discover_network_credit/test_data/TD-TC-002695.json>) → `/EMV Financial Transaction Request/EMV Request Data Segment/EMVAdditionalInformation` → [PDF p.271](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=271>)

</td>
</tr>
</tbody>
</table>

---

## Defect 17: EMV Card Sequence Number must match tag 5F34, or be three spaces

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Test cases / test data included</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Description</th>
<th align="left" valign="top">Example test data</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**23 of 99 BRs; 2,399 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 2,399 · `needs_client_input` 2,399 · `requires_review` 2,284 · `blocked_verification` 8<br>• `accel_debit` - 136 TC / 142 TD: TC-007095..TC-007097, TC-007099..TC-007103, TC-007105..TC-007106, TC-007113..TC-007117, TC-007119..TC-007133, TC-007136, TC-007138..TC-007139, TC-007146..TC-007151, TC-007153..TC-007157, TC-007159..TC-007160, TC-007167..TC-007169, TC-007171..TC-007183, TC-007186, TC-007188, TC-007385..TC-007404, TC-007406..TC-007426, TC-007500..TC-007506, TC-007508..TC-007515, TC-007545..TC-007549, TC-007551..TC-007556, TC-007578..TC-007579, TC-007582, TC-007584..TC-007585 ([BR sheet](<accel_debit/Defect_Report.md>))<br>• `alliance_data_systems_proprietary` - 87 TC / 89 TD: TC-024601..TC-024602, TC-024604..TC-024606, TC-024608..TC-024609, TC-024613..TC-024616, TC-024618..TC-024627, TC-024631, TC-024633..TC-024635, TC-024637..TC-024639, TC-024641..TC-024642, TC-024646..TC-024648, TC-024650..TC-024659, TC-024663, TC-024665, TC-024839..TC-024851, TC-024853..TC-024865, TC-024936..TC-024941, TC-024943..TC-024948, TC-025003, TC-025005, TC-025007..TC-025008 ([BR sheet](<alliance_data_systems_proprietary/Defect_Report.md>))<br>• `car_care_proprietary` - 81 TC / 83 TD: TC-012806, TC-012808..TC-012810, TC-012812..TC-012813, TC-012817..TC-012820, TC-012822..TC-012831, TC-012835, TC-012837..TC-012838, TC-012840..TC-012842, TC-012844..TC-012845, TC-012849..TC-012851, TC-012853..TC-012862, TC-012866, TC-012868, TC-013036..TC-013047, TC-013049..TC-013060, TC-013125..TC-013129, TC-013131..TC-013135, TC-013180, TC-013182, TC-013184..TC-013185 ([BR sheet](<car_care_proprietary/Defect_Report.md>))<br>• `citi_proprietary` - 87 TC / 89 TD: TC-010298..TC-010299, TC-010301..TC-010303, TC-010305..TC-010306, TC-010310..TC-010313, TC-010315..TC-010324, TC-010328, TC-010330..TC-010332, TC-010334..TC-010336, TC-010338..TC-010339, TC-010343..TC-010345, TC-010347..TC-010356, TC-010360, TC-010362, TC-010536..TC-010548, TC-010550..TC-010562, TC-010633..TC-010638, TC-010640..TC-010645, TC-010700, TC-010702, TC-010704..TC-010705 ([BR sheet](<citi_proprietary/Defect_Report.md>))<br>• `comdata_corporation_proprietary` - 87 TC / 89 TD: TC-023755..TC-023756, TC-023758..TC-023760, TC-023762..TC-023763, TC-023767..TC-023770, TC-023772..TC-023781, TC-023785, TC-023787..TC-023789, TC-023791..TC-023793, TC-023795..TC-023796, TC-023800..TC-023802, TC-023804..TC-023813, TC-023817, TC-023819, TC-023993..TC-024005, TC-024007..TC-024019, TC-024090..TC-024095, TC-024097..TC-024102, TC-024157, TC-024159, TC-024161..TC-024162 ([BR sheet](<comdata_corporation_proprietary/Defect_Report.md>))<br>• `discover_network_credit` - 153 TC / 159 TD: **TC-002695**, TC-002697..TC-002700, TC-002702..TC-002703, TC-002709..TC-002715, TC-002717..TC-002729, TC-002731..TC-002733, TC-002737, TC-002739..TC-002742, TC-002744..TC-002745, TC-002751..TC-002756, TC-002758..TC-002770, TC-002772..TC-002774, TC-003053..TC-003090, TC-003215..TC-003226, TC-003257..TC-003264, TC-003283, TC-003286, TC-003288..TC-003289, TC-003292, TC-003294, TC-003313..TC-003334, TC-003362..TC-003365, TC-003367..TC-003368, TC-003370..TC-003371 ([BR sheet](<discover_network_credit/Defect_Report.md>))<br>• `eca_telecheck_debit_proprietary` - 87 TC / 89 TD: TC-011510..TC-011511, TC-011513..TC-011515, TC-011517..TC-011518, TC-011522..TC-011525, TC-011527..TC-011536, TC-011540, TC-011542..TC-011544, TC-011546..TC-011548, TC-011550..TC-011551, TC-011555..TC-011557, TC-011559..TC-011568, TC-011572, TC-011574, TC-011748..TC-011760, TC-011762..TC-011774, TC-011845..TC-011850, TC-011852..TC-011857, TC-011912, TC-011914, TC-011916..TC-011917 ([BR sheet](<eca_telecheck_debit_proprietary/Defect_Report.md>))<br>• `hsbc_direct_proprietary` - 87 TC / 89 TD: TC-011918..TC-011919, TC-011921..TC-011923, TC-011925..TC-011926, TC-011930..TC-011933, TC-011935..TC-011944, TC-011948, TC-011950..TC-011952, TC-011954..TC-011956, TC-011958..TC-011959, TC-011963..TC-011965, TC-011967..TC-011976, TC-011980, TC-011982, TC-012156..TC-012168, TC-012170..TC-012182, TC-012253..TC-012258, TC-012260..TC-012265, TC-012320, TC-012322, TC-012324..TC-012325 ([BR sheet](<hsbc_direct_proprietary/Defect_Report.md>))<br>• `hsbc_paypoint_proprietary` - 87 TC / 89 TD: TC-017686..TC-017687, TC-017689..TC-017691, TC-017693..TC-017694, TC-017698..TC-017701, TC-017703..TC-017712, TC-017716, TC-017718..TC-017720, TC-017722..TC-017724, TC-017726..TC-017727, TC-017731..TC-017733, TC-017735..TC-017744, TC-017748, TC-017750, TC-017924..TC-017936, TC-017938..TC-017950, TC-018021..TC-018026, TC-018028..TC-018033, TC-018088, TC-018090, TC-018092..TC-018093 ([BR sheet](<hsbc_paypoint_proprietary/Defect_Report.md>))<br>• `mastercard_fleet` - 134 TC / 138 TD: TC-002121, TC-002123..TC-002126, TC-002128..TC-002131, TC-002138..TC-002145, TC-002149..TC-002160, TC-002163..TC-002165, TC-002169, TC-002171..TC-002174, TC-002176..TC-002179, TC-002185..TC-002191, TC-002195..TC-002206, TC-002209..TC-002211, TC-002476..TC-002487, TC-002489..TC-002504, TC-002562..TC-002573, TC-002600..TC-002601, TC-002606, TC-002608..TC-002609, TC-002614, TC-002649..TC-002662, TC-002678..TC-002684, TC-002689, TC-002691..TC-002693 ([BR sheet](<mastercard_fleet/Defect_Report.md>))<br>• `moneris_canada_credit` - 135 TC / 141 TD: TC-005607, TC-005609..TC-005612, TC-005614..TC-005615, TC-005621..TC-005624, TC-005626..TC-005636, TC-005639, TC-005641..TC-005642, TC-005644..TC-005647, TC-005649..TC-005650, TC-005656..TC-005658, TC-005660..TC-005670, TC-005673, TC-005675, TC-005856..TC-005873, TC-005875..TC-005892, TC-005991..TC-005995, TC-005997..TC-006001, TC-006028..TC-006030, TC-006032..TC-006034, TC-006051, TC-006054, TC-006056..TC-006057, TC-006060, TC-006062, TC-006081..TC-006102, TC-006130..TC-006134, TC-006136, TC-006138..TC-006139 ([BR sheet](<moneris_canada_credit/Defect_Report.md>))<br>• `nyce_debit` - 135 TC / 141 TD: TC-009218..TC-009220, TC-009222..TC-009226, TC-009228..TC-009229, TC-009236..TC-009240, TC-009242..TC-009256, TC-009259, TC-009261..TC-009263, TC-009273..TC-009278, TC-009280..TC-009284, TC-009286..TC-009287, TC-009294..TC-009296, TC-009298..TC-009310, TC-009313, TC-009315..TC-009316, TC-009478..TC-009497, TC-009499..TC-009518, TC-009592..TC-009598, TC-009600..TC-009606, TC-009636..TC-009640, TC-009642..TC-009646, TC-009668, TC-009671, TC-009674, TC-009676..TC-009677 ([BR sheet](<nyce_debit/Defect_Report.md>))<br>• `optum_proprietary` - 87 TC / 89 TD: TC-026322..TC-026323, TC-026325..TC-026327, TC-026329..TC-026330, TC-026334..TC-026337, TC-026339..TC-026348, TC-026352, TC-026354..TC-026356, TC-026358..TC-026360, TC-026362..TC-026363, TC-026367..TC-026369, TC-026371..TC-026380, TC-026384, TC-026386, TC-026560..TC-026572, TC-026574..TC-026586, TC-026657..TC-026662, TC-026664..TC-026669, TC-026724, TC-026726, TC-026728..TC-026729 ([BR sheet](<optum_proprietary/Defect_Report.md>))<br>• `pulse_debit` - 135 TC / 141 TD: TC-003981..TC-003983, TC-003985..TC-003989, TC-003991..TC-003992, TC-003999..TC-004003, TC-004005..TC-004019, TC-004022, TC-004024..TC-004026, TC-004037..TC-004042, TC-004044..TC-004048, TC-004050..TC-004051, TC-004058..TC-004060, TC-004062..TC-004074, TC-004077, TC-004079..TC-004080, TC-004242..TC-004261, TC-004263..TC-004282, TC-004356..TC-004362, TC-004364..TC-004370, TC-004400..TC-004404, TC-004406..TC-004410, TC-004432, TC-004435, TC-004438, TC-004440..TC-004441 ([BR sheet](<pulse_debit/Defect_Report.md>))<br>• `shazam_debit` - 132 TC / 138 TD: TC-018307..TC-018309, TC-018311..TC-018315, TC-018317..TC-018318, TC-018325..TC-018329, TC-018331..TC-018345, TC-018348, TC-018350..TC-018356, TC-018358..TC-018362, TC-018364..TC-018365, TC-018372..TC-018374, TC-018376..TC-018388, TC-018391, TC-018393, TC-018551..TC-018570, TC-018572..TC-018591, TC-018665..TC-018671, TC-018673..TC-018679, TC-018709..TC-018713, TC-018715..TC-018719, TC-018741, TC-018744, TC-018747, TC-018749..TC-018750 ([BR sheet](<shazam_debit/Defect_Report.md>))<br>• `sinclair_proprietary` - 81 TC / 83 TD: TC-022066, TC-022068..TC-022070, TC-022072..TC-022073, TC-022077..TC-022080, TC-022082..TC-022091, TC-022095, TC-022097..TC-022098, TC-022100..TC-022102, TC-022104..TC-022105, TC-022109..TC-022111, TC-022113..TC-022122, TC-022126, TC-022128, TC-022296..TC-022307, TC-022309..TC-022320, TC-022385..TC-022389, TC-022391..TC-022395, TC-022440, TC-022442, TC-022444..TC-022445 ([BR sheet](<sinclair_proprietary/Defect_Report.md>))<br>• `star_debit` - 137 TC / 143 TD: TC-004637..TC-004639, TC-004641..TC-004645, TC-004647..TC-004648, TC-004655..TC-004659, TC-004661..TC-004675, TC-004678, TC-004680..TC-004687, TC-004689..TC-004693, TC-004695..TC-004696, TC-004703..TC-004705, TC-004707..TC-004719, TC-004722, TC-004724..TC-004725, TC-004927..TC-004946, TC-004948..TC-004968, TC-005042..TC-005048, TC-005050..TC-005057, TC-005087..TC-005091, TC-005093..TC-005098, TC-005120..TC-005121, TC-005124, TC-005126..TC-005127 ([BR sheet](<star_debit/Defect_Report.md>))<br>• `sun_oil_proprietary` - 87 TC / 89 TD: TC-010954..TC-010955, TC-010957..TC-010959, TC-010961..TC-010962, TC-010966..TC-010969, TC-010971..TC-010980, TC-010984, TC-010986..TC-010988, TC-010990..TC-010992, TC-010994..TC-010995, TC-010999..TC-011001, TC-011003..TC-011012, TC-011016, TC-011018, TC-011192..TC-011204, TC-011206..TC-011218, TC-011289..TC-011294, TC-011296..TC-011301, TC-011356, TC-011358, TC-011360..TC-011361 ([BR sheet](<sun_oil_proprietary/Defect_Report.md>))<br>• `texaco_proprietary` - 87 TC / 89 TD: TC-007772..TC-007773, TC-007775..TC-007777, TC-007779..TC-007780, TC-007784..TC-007787, TC-007789..TC-007798, TC-007802, TC-007804..TC-007806, TC-007808..TC-007810, TC-007812..TC-007813, TC-007817..TC-007819, TC-007821..TC-007830, TC-007834, TC-007836, TC-008010..TC-008022, TC-008024..TC-008036, TC-008107..TC-008112, TC-008114..TC-008119, TC-008174, TC-008176, TC-008178..TC-008179 ([BR sheet](<texaco_proprietary/Defect_Report.md>))<br>• `unocal_corporation_proprietary` - 87 TC / 89 TD: TC-025391..TC-025392, TC-025394..TC-025396, TC-025398..TC-025399, TC-025403..TC-025406, TC-025408..TC-025417, TC-025421, TC-025423..TC-025425, TC-025427..TC-025429, TC-025431..TC-025432, TC-025436..TC-025438, TC-025440..TC-025449, TC-025453, TC-025455, TC-025629..TC-025641, TC-025643..TC-025655, TC-025726..TC-025731, TC-025733..TC-025738, TC-025793, TC-025795, TC-025797..TC-025798 ([BR sheet](<unocal_corporation_proprietary/Defect_Report.md>))<br>• `valero_proprietary` - 87 TC / 89 TD: TC-003573..TC-003574, TC-003576..TC-003578, TC-003580..TC-003581, TC-003585..TC-003588, TC-003590..TC-003599, TC-003603, TC-003605..TC-003607, TC-003609..TC-003611, TC-003613..TC-003614, TC-003618..TC-003620, TC-003622..TC-003631, TC-003635, TC-003637, TC-003811..TC-003823, TC-003825..TC-003837, TC-003908..TC-003913, TC-003915..TC-003920, TC-003975, TC-003977, TC-003979..TC-003980 ([BR sheet](<valero_proprietary/Defect_Report.md>))<br>• `voyager_fleet` - 96 TC / 100 TD: TC-025009, TC-025012..TC-025020, TC-025023, TC-025025..TC-025033, TC-025094, TC-025096..TC-025099, TC-025101..TC-025102, TC-025107..TC-025112, TC-025116..TC-025127, TC-025129, TC-025131, TC-025133..TC-025135, TC-025137..TC-025139, TC-025141..TC-025144, TC-025146..TC-025147, TC-025152..TC-025155, TC-025159..TC-025168, TC-025170, TC-025172, TC-025174, TC-025342..TC-025346, TC-025348..TC-025353, TC-025380..TC-025385, TC-025387, TC-025389..TC-025390 ([BR sheet](<voyager_fleet/Defect_Report.md>))<br>• `wright_express_fleet` - 87 TC / 89 TD: TC-021081, TC-021083..TC-021086, TC-021088..TC-021089, TC-021095..TC-021100, TC-021104..TC-021110, TC-021114, TC-021116..TC-021118, TC-021121..TC-021123, TC-021125..TC-021128, TC-021130..TC-021131, TC-021136..TC-021139, TC-021143..TC-021147, TC-021151, TC-021153, TC-021308..TC-021318, TC-021320, TC-021322..TC-021333, TC-021387..TC-021391, TC-021393..TC-021398, TC-021425..TC-021429, TC-021431, TC-021433..TC-021434 ([BR sheet](<wright_express_fleet/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 130 EMV data)<br>`D-EMV-010` · Medium

</td>
<td align="left" valign="top">

**If EMV Chip Data contains tag 5F34, EMV Card Sequence Number equals its value as three digits; if tag 5F34 is absent, EMV Card Sequence Number is three spaces.**<br><br>**Why this is a defect:** 2026-5 says the field carries the card sequence number supplied by the EMV chip card, is required when the card includes it in the EMV data, and is sent as three spaces when tag 5F34 is not provided.<br><br>**Effect:** A card sequence number that disagrees with the chip data describes a different card, so the request is internally inconsistent.<br><br>**Fix:** Copy the tag 5F34 value into EMV Card Sequence Number as three digits, or send three spaces when the chip data has no tag 5F34.<br><br>**Review:** ❌ confirmed - EMV Card Sequence Number is populated although tag 5F34 is absent from the chip data; Element 188 (p.477) requires spaces when 5F34 is not provided.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.477 (13-137)**, 13.2 Element 188 EMV Card Sequence Number: "Identifies the card sequence number supplied by the EMV chip card." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=477>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.477 (13-137)**, 13.2 Element 188 EMV Card Sequence Number: "For transactions containing ICC Data, the Card Sequence Number is required when the card product includes the Card Sequence Number in the EMV data." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=477>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.477 (13-137)**, 13.2 Element 188 EMV Card Sequence Number: "Note: If EMV Tag 5F34 is not provided by the card, send three spaces" ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=477>)

</td>
<td align="left" valign="top">

**BR `discover_network_credit`**<br>**Worked example - TC-002695** (BR5_TS1_TC2) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Discover Network Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-002695.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/discover_network_credit/test_data/TD-TC-002695.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "121",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "6011227003631846",
      "CardDiscretionaryBlockData": "310820139008373",
      "EncryptedPINBlockData": "835FF272539A595B181C65496F4062DDB00C",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "026951",
      "ApprovalNumber": "DGEKNR",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "042",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "1168",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "025",  // ❌ ACTUAL "025" → ✅ EXPECTED:      [D-EMV-010]
      "EMVChipDataLength": "266",
      "EMVChipData": "01315F2A02000082020000840700000000000000950500000000009A030000009C01009F02060000000000009F03060000000000009F100800000000000000009F1A0200009F1E0800000000000000009F260800000000000000009F2701009F33030000009F34030000009F3501009F360200009F3704000000009F41030000009F530100",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "984",
      "EMVAdditionalInformation": "548DMCVPYNDGX65UQISX7K786XIPNC1ZH8OW4AVNQEIJ4EDN96RTVQRF6A41G3NVC3QT971AOZZEMSLYIAA9C4X5JBXF3K2UKH9327ZDDPIPA99L69IHVHD7IMTCBYA96EYQ5X9TRT37YV8OXRW6EPN8QSEXM89XA9WFJX9ROA699LHJGZ35J8D0MG2O0L2S20NZ1TN0TCMNQF17K0Z3F9A87NEA9LTOWBOZSQ8FMVE6ELAF2CCSPV4XRDYHS14LUH7BGHRAFWCICMYC9OS7OAEEBA6BEUSCTQOGPEI18HCZZ1MF6V4APPJKY44EXGP9JCMX5OPXE6R10C99J3MZDM5BCUWS0NF7QPD925BEOQAEMXICJNUYHC5BALQODQ28F1QWW19S3UX8R0G4SQ568R502KWKS7NB3TW8X2P2ZJ8JMV8CNDUC9L15EEWZVN0H9QI67UC298QLB7NSYH28IGYA7LZ08R5DSIPZ8E2RSNJI41BC8E1B8AFV4MYE1ZQPC983DUKRVBTXIESSBJODHGVG99NIBGC7R7K7SF3S6K0KULXHEM9DBF7XHTVF6PMNA4PNCTQP90E9KGT9BFSNPKTWLS0OF24B89A9Z79J9PHVAIPB498BATSLQJGHZBVYSNIWB9Y9NGDONPN49NP5KYQLI3OODV9HTWWN4L23CDOH1MDE81D15AQ630KQGYAQYUUMEOICI2L7FD0UOGCL07B94ZYVPIQA4ICD6DU9BZVDWWE0P3MBMPL6B8RZWDCGQB9C4DK7JONJM1BWL3G0YS9F3MOAOMT8UFVYOCWJNW2TYV3ZD4MEJ45RBVQRAHFQJ9TZSOUWZDK6J053V46YIKJIO9DH8JCFO81P5991HK70EQD9UE0S0OP9KJNU9QXBOZOB6T96XAJ9MDLPI44K6NQG24NY9T76PYSMMRWSR26LHXL38HJ8ERHBD48MZ9WAC31JF5HEKEWLEYL91AHM1V8E"
    }
  }
}
```

**What is wrong:** Step 1 **EMV Request Data Segment → EMVCardSequenceNumber**<br>• **Actual** = `025` ❌<br>• **Expected** =     ✅<br>• **Corrected value** = `   `<br>• **Note**: tag 5F34 not in EMV Chip Data<br><br>**Check by hand:** [TD-TC-002695.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/discover_network_credit/test_data/TD-TC-002695.json>) → `/EMV Financial Transaction Request/EMV Request Data Segment/EMVCardSequenceNumber` → [PDF p.477](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=477>)

</td>
</tr>
</tbody>
</table>

---

## Defect 18: Follow-up POS entry mode does not persist from the original transaction

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Test cases / test data included</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Description</th>
<th align="left" valign="top">Example test data</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**22 of 99 BRs; 242 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 242 · `needs_client_input` 89 · `requires_review` 242<br>• `a_toda_hora_banco_popular_debit` - 10 TC / 11 TD: TC-012351, TC-012353, TC-012360, TC-012455..TC-012459, TC-012464, TC-012466 ([BR sheet](<a_toda_hora_banco_popular_debit/Defect_Report.md>))<br>• `a_toda_hora_global_debit` - 10 TC / 11 TD: TC-019325, TC-019327, TC-019334, TC-019429..TC-019433, TC-019438, TC-019440 ([BR sheet](<a_toda_hora_global_debit/Defect_Report.md>))<br>• `accel_debit` - 10 TC / 11 TD: TC-007211, TC-007213, TC-007220, TC-007433..TC-007437, TC-007442, TC-007444 ([BR sheet](<accel_debit/Defect_Report.md>))<br>• `american_express_credit` - 14 TC / 15 TD: TC-000108, TC-000110, TC-000115, TC-000388..TC-000392, TC-000397, TC-000399, TC-000631..TC-000634 ([BR sheet](<american_express_credit/Defect_Report.md>))<br>• `bank_of_america_direct_debit` - 10 TC / 11 TD: TC-014435, TC-014437, TC-014444, TC-014539..TC-014543, TC-014548, TC-014550 ([BR sheet](<bank_of_america_direct_debit/Defect_Report.md>))<br>• `bank_of_america_paypoint_debit` - 10 TC / 11 TD: TC-013845, TC-013847, TC-013854, TC-013949..TC-013953, TC-013958, TC-013960 ([BR sheet](<bank_of_america_paypoint_debit/Defect_Report.md>))<br>• `connectpay_debit` - 10 TC / 11 TD: TC-014730, TC-014732, TC-014739, TC-014834..TC-014838, TC-014843, TC-014845 ([BR sheet](<connectpay_debit/Defect_Report.md>))<br>• `credit_union_24_fid_debit` - 10 TC / 11 TD: TC-020545, TC-020547, TC-020554, TC-020649..TC-020653, TC-020658, TC-020660 ([BR sheet](<credit_union_24_fid_debit/Defect_Report.md>))<br>• `discover_network_credit` - 14 TC / 15 TD: TC-002804, TC-002806, TC-002811, TC-003094..TC-003098, TC-003103, TC-003105, TC-003337..TC-003340 ([BR sheet](<discover_network_credit/Defect_Report.md>))<br>• `interlink_debit` - 10 TC / 11 TD: TC-015813, TC-015815, TC-015822, TC-015998..TC-016002, TC-016007, TC-016009 ([BR sheet](<interlink_debit/Defect_Report.md>))<br>• `jeanie_direct_debit` - 10 TC / 11 TD: TC-026052, TC-026054, TC-026061, TC-026156..TC-026160, TC-026165, TC-026167 ([BR sheet](<jeanie_direct_debit/Defect_Report.md>))<br>• `maestro_direct_debit` - 10 TC / 11 TD: TC-013298, TC-013300, TC-013307, TC-013483..TC-013487, TC-013492, TC-013494 ([BR sheet](<maestro_direct_debit/Defect_Report.md>))<br>• `mastercard_credit` - 14 TC / 15 TD: TC-001526, TC-001528, TC-001533, TC-001842..TC-001846, TC-001851, TC-001853, TC-002085..TC-002088 ([BR sheet](<mastercard_credit/Defect_Report.md>))<br>• `moneris_canada_credit` - 14 TC / 15 TD: TC-005697, TC-005699, TC-005704, TC-005897..TC-005901, TC-005906, TC-005908, TC-006105..TC-006108 ([BR sheet](<moneris_canada_credit/Defect_Report.md>))<br>• `nyce_debit` - 10 TC / 11 TD: TC-009339, TC-009341, TC-009348, TC-009525..TC-009529, TC-009534, TC-009536 ([BR sheet](<nyce_debit/Defect_Report.md>))<br>• `optis_omaha_cycle_debit` - 10 TC / 11 TD: TC-024188, TC-024190, TC-024197, TC-024292..TC-024296, TC-024301, TC-024303 ([BR sheet](<optis_omaha_cycle_debit/Defect_Report.md>))<br>• `pulse_debit` - 10 TC / 11 TD: TC-004103, TC-004105, TC-004112, TC-004289..TC-004293, TC-004298, TC-004300 ([BR sheet](<pulse_debit/Defect_Report.md>))<br>• `shazam_debit` - 10 TC / 11 TD: TC-018416, TC-018418, TC-018425, TC-018598..TC-018602, TC-018607, TC-018609 ([BR sheet](<shazam_debit/Defect_Report.md>))<br>• `star_debit` - 10 TC / 11 TD: TC-004748, TC-004750, TC-004757, TC-004975..TC-004979, TC-004984, TC-004986 ([BR sheet](<star_debit/Defect_Report.md>))<br>• `visa_credit` - 16 TC / 17 TD: TC-000787, TC-000789, TC-000794, **TC-001117**..TC-001121, TC-001124, TC-001127, TC-001129, TC-001378..TC-001381, TC-001384 ([BR sheet](<visa_credit/Defect_Report.md>))<br>• `wells_fargo_direct_debit` - 10 TC / 11 TD: TC-015025, TC-015027, TC-015034, TC-015129..TC-015133, TC-015138, TC-015140 ([BR sheet](<wells_fargo_direct_debit/Defect_Report.md>))<br>• `wells_fargo_paypoint_debit` - 10 TC / 11 TD: TC-014140, TC-014142, TC-014149, TC-014244..TC-014248, TC-014253, TC-014255 ([BR sheet](<wells_fargo_paypoint_debit/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-008` · Medium

</td>
<td align="left" valign="top">

**The PAN entry mode (Variable Information table 005, positions 1-2) of a follow-up must equal that of its original; voids, reversals and completions of an original sent with 90 must use 02.**<br><br>**Why this is a defect:** ATL105 2026-5 Appendix J says POS entry mode values must persist throughout the lifecycle, and that voids and completions, which pass only account number and expiration date, use 02 when the original used 90.<br><br>**Effect:** The follow-up claims a card-read method that does not match the original or the data actually sent.<br><br>**Fix:** Copy the original's PAN entry mode into the follow-up's table 005, using 02 instead of 90 for voids, reversals and completions.<br><br>**Review:** ❌ confirmed - Completions/voids of a PAN-entry-mode-90 original repeat 90 instead of 02 (Appendix J footnote, p.638).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Note: The POS Entry Mode values listed below must persist throughout the lifecycle of the transactions, except as noted below the Valid PAN Entry Mode Codes table." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=638>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "These transactions will use the same PAN Entry Mode code as their corresponding original Purchase or Authorization transaction, with one exception: They will use a PAN Entry Mode code 02 when referencing an original Purchase or Authorization transaction in which a PAN Entry Mode code 90 was used." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=638>)

</td>
<td align="left" valign="top">

**BR `visa_credit`**<br>**Worked example - TC-001117** (BR2_TS13_TC5) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 Visa Credit MERCHANT 01 POS Magnetic Stripe Authorization Only, then Purchase/Capture → approved*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request; step 2 completion (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-001117.step1.auth-only.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/visa_credit/test_data/TD-TC-001117.step1.auth-only.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "121",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "020"
      },
      "AccountNumber": "4511301879721906",
      "CardDiscretionaryBlockData": "280510117770549",
      "EncryptedPINBlockData": "D61166036A010B8B0657BB2A6240A7E586C2",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "011171",
      "ApprovalNumber": "N02PCO",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "901"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

<br>**Step 2 - completion - Financial Transaction Request** ([TD-TC-001117.step2.completion.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/visa_credit/test_data/TD-TC-001117.step2.completion.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "121",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "4511301879721906",
      "CardDiscretionaryBlockData": "280510117770549",
      "EncryptedPINBlockData": "7D325E62FFBAB2B3747A183774E4AD2E1AB8",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "011171",
      "ApprovalNumber": "EA8JU6",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "901"  // ❌ ACTUAL "901" → ✅ EXPECTED: 021  [D-LIF-008]
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

**What is wrong:** Step 2 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `901` ❌<br>• **Expected** = PAN entry mode 02 in positions 1-2 ✅<br>• **Corrected value** = `021`<br>• **Note**: preauthorized completion at step 2 (0 (POS Purchase/Capture)); original step 1 used 90<br><br>**Check by hand:** [TD-TC-001117.step2.completion.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/visa_credit/test_data/TD-TC-001117.step2.completion.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/0/VariableInformation` → [PDF p.638](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=638>)

</td>
</tr>
</tbody>
</table>

---

## Defect 19: Fuel product amounts do not add up to the Fuel Purchase Amount

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Test cases / test data included</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Description</th>
<th align="left" valign="top">Example test data</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**21 of 99 BRs; 3,426 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 3,426 · `needs_client_input` 3,327 · `requires_review` 3,426 · `blocked_verification` 563<br>• `acormida_bp_paypoint_fleet` - 157 TC / 202 TD: TC-010085..TC-010086, TC-010088..TC-010091, TC-010093..TC-010094, TC-010100..TC-010104, TC-010107..TC-010113, TC-010117, TC-010119..TC-010127, TC-010129..TC-010132, TC-010134..TC-010135, TC-010140..TC-010143, TC-010146..TC-010150, TC-010153..TC-010154, TC-010156..TC-010158, TC-010160..TC-010163, TC-010165..TC-010166, TC-010172..TC-010175, TC-010178..TC-010183, TC-010186..TC-010187, TC-010189..TC-010191, TC-010193..TC-010196, TC-010198..TC-010199, TC-010204..TC-010207, TC-010210..TC-010215, TC-010218..TC-010219, TC-010221..TC-010230, TC-010232, TC-010234..TC-010253, TC-010255..TC-010272, TC-010274..TC-010292 ([BR sheet](<acormida_bp_paypoint_fleet/Defect_Report.md>))<br>• `acs_wic_ebt` - 183 TC / 283 TD: TC-023200, TC-023202..TC-023204, TC-023206..TC-023207, TC-023211..TC-023227, TC-023230, TC-023232..TC-023236, TC-023238..TC-023240, TC-023242..TC-023243, TC-023247..TC-023260, TC-023262..TC-023263, TC-023265..TC-023266, TC-023268..TC-023270, TC-023272..TC-023273, TC-023277..TC-023291, TC-023293..TC-023294, TC-023296..TC-023297, TC-023299..TC-023301, TC-023303..TC-023304, TC-023308..TC-023321, TC-023323..TC-023324, TC-023326..TC-023339, TC-023341..TC-023386, TC-023388..TC-023404, TC-023406..TC-023414 ([BR sheet](<acs_wic_ebt/Defect_Report.md>))<br>• `american_express_credit` - 70 TC / 119 TD: TC-000577..TC-000578, TC-000580..TC-000584, TC-000586..TC-000589, TC-000592, TC-000594..TC-000595, TC-000598, TC-000600..TC-000601, TC-000604, TC-000606..TC-000657 ([BR sheet](<american_express_credit/Defect_Report.md>))<br>• `buypass_fleet` - 145 TC / 190 TD: TC-006140, TC-006142..TC-006145, TC-006147..TC-006148, TC-006154..TC-006158, TC-006161..TC-006167, TC-006171, TC-006173..TC-006180, TC-006182..TC-006185, TC-006187..TC-006188, TC-006193..TC-006196, TC-006199..TC-006203, TC-006206..TC-006207, TC-006209..TC-006210, TC-006212..TC-006215, TC-006217..TC-006218, TC-006224..TC-006227, TC-006230..TC-006235, TC-006238..TC-006239, TC-006241..TC-006242, TC-006244..TC-006247, TC-006249..TC-006250, TC-006255..TC-006258, TC-006261..TC-006266, TC-006269..TC-006270, TC-006272..TC-006280, TC-006282, TC-006284..TC-006301, TC-006303..TC-006318, TC-006320..TC-006335 ([BR sheet](<buypass_fleet/Defect_Report.md>))<br>• `cardlock_bp_paypoint_fleet` - 157 TC / 202 TD: TC-009872..TC-009873, TC-009875..TC-009878, TC-009880..TC-009881, TC-009887..TC-009891, TC-009894..TC-009900, TC-009904, TC-009906..TC-009914, TC-009916..TC-009919, TC-009921..TC-009922, TC-009927..TC-009930, TC-009933..TC-009937, TC-009940..TC-009941, TC-009943..TC-009945, TC-009947..TC-009950, TC-009952..TC-009953, TC-009959..TC-009962, TC-009965..TC-009970, TC-009973..TC-009974, TC-009976..TC-009978, TC-009980..TC-009983, TC-009985..TC-009986, TC-009991..TC-009994, TC-009997..TC-010002, TC-010005..TC-010006, TC-010008..TC-010017, TC-010019, TC-010021..TC-010040, TC-010042..TC-010059, TC-010061..TC-010079 ([BR sheet](<cardlock_bp_paypoint_fleet/Defect_Report.md>))<br>• `discover_network_credit` - 66 TC / 115 TD: TC-003283, TC-003286, TC-003288..TC-003289, TC-003292, TC-003294..TC-003295, TC-003298, TC-003300..TC-003301, TC-003304, TC-003306..TC-003307, TC-003310, TC-003312..TC-003363 ([BR sheet](<discover_network_credit/Defect_Report.md>))<br>• `fleet_one_fleet` - 172 TC / 257 TD: TC-025799, TC-025801..TC-025804, TC-025806..TC-025807, TC-025813..TC-025817, TC-025820..TC-025832, TC-025836, TC-025838..TC-025844, TC-025846..TC-025849, TC-025851..TC-025852, TC-025857..TC-025860, TC-025863..TC-025873, TC-025876..TC-025877, TC-025879..TC-025880, TC-025882..TC-025885, TC-025887..TC-025888, TC-025894..TC-025897, TC-025900..TC-025911, TC-025914..TC-025915, TC-025917..TC-025918, TC-025920..TC-025923, TC-025925..TC-025926, TC-025931..TC-025934, TC-025937..TC-025948, TC-025951..TC-025952, TC-025954..TC-025963, TC-025965, TC-025967..TC-025986, TC-025988..TC-026004, TC-026006..TC-026021 ([BR sheet](<fleet_one_fleet/Defect_Report.md>))<br>• `fleetcor2_fleet` - 157 TC / 202 TD: TC-006341..TC-006342, TC-006344..TC-006347, TC-006349..TC-006350, TC-006356..TC-006360, TC-006363..TC-006369, TC-006373, TC-006375..TC-006383, TC-006385..TC-006388, TC-006390..TC-006391, TC-006396..TC-006399, TC-006402..TC-006406, TC-006409..TC-006410, TC-006412..TC-006414, TC-006416..TC-006419, TC-006421..TC-006422, TC-006428..TC-006431, TC-006434..TC-006439, TC-006442..TC-006443, TC-006445..TC-006447, TC-006449..TC-006452, TC-006454..TC-006455, TC-006460..TC-006463, TC-006466..TC-006471, TC-006474..TC-006475, TC-006477..TC-006486, TC-006488, TC-006490..TC-006509, TC-006511..TC-006528, TC-006530..TC-006548 ([BR sheet](<fleetcor2_fleet/Defect_Report.md>))<br>• `fleetcor_fleet` - 184 TC / 269 TD: TC-008180..TC-008181, TC-008183..TC-008186, TC-008188..TC-008189, TC-008195..TC-008199, TC-008202..TC-008214, TC-008218, TC-008220..TC-008227, TC-008229..TC-008232, TC-008234..TC-008235, TC-008240..TC-008243, TC-008246..TC-008256, TC-008259..TC-008260, TC-008262..TC-008264, TC-008266..TC-008269, TC-008271..TC-008272, TC-008278..TC-008281, TC-008284..TC-008295, TC-008298..TC-008299, TC-008301..TC-008303, TC-008305..TC-008308, TC-008310..TC-008311, TC-008316..TC-008319, TC-008322..TC-008333, TC-008336..TC-008337, TC-008339..TC-008349, TC-008351, TC-008353..TC-008374, TC-008376..TC-008394, TC-008396..TC-008414 ([BR sheet](<fleetcor_fleet/Defect_Report.md>))<br>• `gascard_fleet` - 145 TC / 190 TD: TC-021435, TC-021437..TC-021440, TC-021442..TC-021443, TC-021449..TC-021453, TC-021456..TC-021462, TC-021466, TC-021468..TC-021475, TC-021477..TC-021480, TC-021482..TC-021483, TC-021488..TC-021491, TC-021494..TC-021498, TC-021501..TC-021502, TC-021504..TC-021505, TC-021507..TC-021510, TC-021512..TC-021513, TC-021519..TC-021522, TC-021525..TC-021530, TC-021533..TC-021534, TC-021536..TC-021537, TC-021539..TC-021542, TC-021544..TC-021545, TC-021550..TC-021553, TC-021556..TC-021561, TC-021564..TC-021565, TC-021567..TC-021575, TC-021577, TC-021579..TC-021596, TC-021598..TC-021613, TC-021615..TC-021630 ([BR sheet](<gascard_fleet/Defect_Report.md>))<br>• `kentucky_ebt` - 183 TC / 283 TD: TC-021851, TC-021853..TC-021855, TC-021857..TC-021858, TC-021862..TC-021878, TC-021881, TC-021883..TC-021887, TC-021889..TC-021891, TC-021893..TC-021894, TC-021898..TC-021911, TC-021913..TC-021914, TC-021916..TC-021917, TC-021919..TC-021921, TC-021923..TC-021924, TC-021928..TC-021942, TC-021944..TC-021945, TC-021947..TC-021948, TC-021950..TC-021952, TC-021954..TC-021955, TC-021959..TC-021972, TC-021974..TC-021975, TC-021977..TC-021990, TC-021992..TC-022037, TC-022039..TC-022055, TC-022057..TC-022065 ([BR sheet](<kentucky_ebt/Defect_Report.md>))<br>• `mastercard_credit` - 70 TC / 119 TD: TC-002031..TC-002032, TC-002034..TC-002038, TC-002040..TC-002043, TC-002046, TC-002048..TC-002049, TC-002052, TC-002054..TC-002055, TC-002058, TC-002060..TC-002111 ([BR sheet](<mastercard_credit/Defect_Report.md>))<br>• `mastercard_fleet` - 398 TC / 569 TD: **TC-002121**, TC-002123..TC-002126, TC-002128..TC-002131, TC-002138..TC-002145, TC-002149..TC-002160, TC-002163..TC-002165, TC-002169, TC-002171..TC-002174, TC-002176..TC-002179, TC-002185..TC-002191, TC-002195..TC-002206, TC-002209..TC-002211, TC-002215, TC-002217..TC-002220, TC-002222..TC-002225, TC-002232..TC-002239, TC-002242..TC-002255, TC-002258..TC-002260, TC-002264, TC-002280, TC-002289..TC-002294, TC-002296..TC-002299, TC-002301..TC-002304, TC-002310..TC-002316, TC-002319..TC-002330, TC-002333..TC-002335, TC-002339, TC-002341..TC-002344, TC-002346..TC-002349, TC-002356..TC-002362, TC-002365..TC-002376, TC-002379..TC-002381, TC-002385, TC-002387..TC-002390, TC-002392..TC-002395, TC-002401..TC-002407, TC-002410..TC-002421, TC-002424..TC-002426, TC-002430, TC-002432..TC-002435, TC-002437..TC-002440, TC-002446..TC-002452, TC-002455..TC-002467, TC-002470..TC-002472, TC-002476..TC-002487, TC-002489..TC-002513, TC-002515..TC-002536, TC-002538..TC-002601, TC-002606, TC-002608..TC-002609, TC-002614, TC-002616..TC-002617, TC-002622, TC-002624, TC-002633..TC-002634, TC-002639, TC-002641..TC-002642, TC-002647, TC-002649..TC-002679, TC-002685 ([BR sheet](<mastercard_fleet/Defect_Report.md>))<br>• `moneris_canada_credit` - 66 TC / 115 TD: TC-006051, TC-006054, TC-006056..TC-006057, TC-006060, TC-006062..TC-006063, TC-006066, TC-006068..TC-006069, TC-006072, TC-006074..TC-006075, TC-006078, TC-006080..TC-006131 ([BR sheet](<moneris_canada_credit/Defect_Report.md>))<br>• `nevada_ebt` - 183 TC / 283 TD: TC-021636, TC-021638..TC-021640, TC-021642..TC-021643, TC-021647..TC-021663, TC-021666, TC-021668..TC-021672, TC-021674..TC-021676, TC-021678..TC-021679, TC-021683..TC-021696, TC-021698..TC-021699, TC-021701..TC-021702, TC-021704..TC-021706, TC-021708..TC-021709, TC-021713..TC-021727, TC-021729..TC-021730, TC-021732..TC-021733, TC-021735..TC-021737, TC-021739..TC-021740, TC-021744..TC-021757, TC-021759..TC-021760, TC-021762..TC-021775, TC-021777..TC-021822, TC-021824..TC-021840, TC-021842..TC-021850 ([BR sheet](<nevada_ebt/Defect_Report.md>))<br>• `valero_fleet` - 145 TC / 190 TD: TC-003372, TC-003374..TC-003377, TC-003379..TC-003380, TC-003386..TC-003390, TC-003393..TC-003399, TC-003403, TC-003405..TC-003412, TC-003414..TC-003417, TC-003419..TC-003420, TC-003425..TC-003428, TC-003431..TC-003435, TC-003438..TC-003439, TC-003441..TC-003442, TC-003444..TC-003447, TC-003449..TC-003450, TC-003456..TC-003459, TC-003462..TC-003467, TC-003470..TC-003471, TC-003473..TC-003474, TC-003476..TC-003479, TC-003481..TC-003482, TC-003487..TC-003490, TC-003493..TC-003498, TC-003501..TC-003502, TC-003504..TC-003512, TC-003514, TC-003516..TC-003533, TC-003535..TC-003550, TC-003552..TC-003567 ([BR sheet](<valero_fleet/Defect_Report.md>))<br>• `visa_credit` - 75 TC / 134 TD: TC-001317..TC-001318, TC-001321..TC-001325, TC-001328..TC-001331, TC-001335, TC-001337..TC-001338, TC-001342, TC-001344..TC-001345, TC-001349, TC-001351..TC-001407 ([BR sheet](<visa_credit/Defect_Report.md>))<br>• `voyager_fleet` - 278 TC / 430 TD: TC-025009, TC-025012..TC-025020, TC-025023, TC-025025..TC-025033, TC-025036, TC-025039..TC-025046, TC-025048, TC-025050..TC-025057, TC-025059..TC-025060, TC-025063..TC-025072, TC-025074..TC-025083, TC-025085..TC-025094, TC-025096..TC-025099, TC-025101..TC-025102, TC-025107..TC-025112, TC-025116..TC-025127, TC-025129, TC-025131, TC-025133..TC-025139, TC-025141..TC-025144, TC-025146..TC-025147, TC-025152..TC-025155, TC-025159..TC-025168, TC-025170, TC-025172, TC-025174..TC-025175, TC-025177..TC-025180, TC-025182..TC-025183, TC-025188..TC-025191, TC-025194..TC-025201, TC-025203, TC-025205, TC-025207..TC-025208, TC-025210..TC-025213, TC-025215..TC-025216, TC-025221..TC-025224, TC-025227..TC-025234, TC-025236..TC-025238, TC-025240..TC-025241, TC-025243..TC-025246, TC-025248..TC-025249, TC-025254..TC-025257, TC-025260..TC-025268, TC-025270..TC-025272, TC-025274..TC-025275, TC-025277..TC-025280, TC-025282..TC-025283, TC-025288..TC-025291, TC-025294..TC-025301, TC-025303..TC-025305, TC-025307..TC-025308, TC-025310..TC-025313, TC-025315..TC-025316, TC-025321..TC-025324, TC-025327..TC-025335, TC-025337..TC-025339, TC-025341..TC-025346, TC-025348..TC-025353, TC-025355..TC-025358, TC-025360..TC-025379, TC-025388 ([BR sheet](<voyager_fleet/Defect_Report.md>))<br>• `wex_iso_fleet` - 157 TC / 202 TD: TC-018094..TC-018095, TC-018097..TC-018100, TC-018102..TC-018103, TC-018109..TC-018113, TC-018116..TC-018122, TC-018126, TC-018128..TC-018136, TC-018138..TC-018141, TC-018143..TC-018144, TC-018149..TC-018152, TC-018155..TC-018159, TC-018162..TC-018163, TC-018165..TC-018167, TC-018169..TC-018172, TC-018174..TC-018175, TC-018181..TC-018184, TC-018187..TC-018192, TC-018195..TC-018196, TC-018198..TC-018200, TC-018202..TC-018205, TC-018207..TC-018208, TC-018213..TC-018216, TC-018219..TC-018224, TC-018227..TC-018228, TC-018230..TC-018239, TC-018241, TC-018243..TC-018262, TC-018264..TC-018281, TC-018283..TC-018301 ([BR sheet](<wex_iso_fleet/Defect_Report.md>))<br>• `wex_otr_fleet_fleet` - 184 TC / 269 TD: TC-022774..TC-022775, TC-022777..TC-022780, TC-022782..TC-022783, TC-022789..TC-022793, TC-022796..TC-022808, TC-022812, TC-022814..TC-022821, TC-022823..TC-022826, TC-022828..TC-022829, TC-022834..TC-022837, TC-022840..TC-022850, TC-022853..TC-022854, TC-022856..TC-022858, TC-022860..TC-022863, TC-022865..TC-022866, TC-022872..TC-022875, TC-022878..TC-022889, TC-022892..TC-022893, TC-022895..TC-022897, TC-022899..TC-022902, TC-022904..TC-022905, TC-022910..TC-022913, TC-022916..TC-022927, TC-022930..TC-022931, TC-022933..TC-022943, TC-022945, TC-022947..TC-022968, TC-022970..TC-022988, TC-022990..TC-023008 ([BR sheet](<wex_otr_fleet_fleet/Defect_Report.md>))<br>• `wright_express_fleet` - 251 TC / 333 TD: TC-021081, TC-021083..TC-021086, TC-021088..TC-021089, TC-021095..TC-021100, TC-021104..TC-021110, TC-021114, TC-021116..TC-021123, TC-021125..TC-021128, TC-021130..TC-021131, TC-021136..TC-021139, TC-021143..TC-021147, TC-021151, TC-021153..TC-021154, TC-021156..TC-021159, TC-021161..TC-021162, TC-021168..TC-021171, TC-021174..TC-021178, TC-021182, TC-021184..TC-021185, TC-021187..TC-021190, TC-021192..TC-021193, TC-021198..TC-021201, TC-021204..TC-021208, TC-021211..TC-021212, TC-021214..TC-021215, TC-021217..TC-021220, TC-021222..TC-021223, TC-021229..TC-021232, TC-021235..TC-021240, TC-021243..TC-021244, TC-021246..TC-021247, TC-021249..TC-021252, TC-021254..TC-021255, TC-021260..TC-021263, TC-021266..TC-021270, TC-021273..TC-021274, TC-021276..TC-021277, TC-021279..TC-021282, TC-021284..TC-021285, TC-021290..TC-021293, TC-021296..TC-021301, TC-021304..TC-021305, TC-021307..TC-021318, TC-021320, TC-021322..TC-021333, TC-021335..TC-021342, TC-021344, TC-021346..TC-021363, TC-021365..TC-021391, TC-021393..TC-021398, TC-021400..TC-021403, TC-021405..TC-021424, TC-021432 ([BR sheet](<wright_express_fleet/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 102 Product Code data)<br>`D-PRD-009` · Medium

</td>
<td align="left" valign="top">

**Without discount, coupon or other negative product codes, the Product Amounts of the fuel product codes add up to the Fuel Purchase Amount in the Standard Message Data Segment.**<br><br>**Why this is a defect:** ATL105 2026-5 defines Fuel Purchase Amount as the total dollar amount of all fuel sold in the transaction and derives it from the sum of fuel products in Product Amount; Appendix F identifies the fuel codes.<br><br>**Effect:** The two segments disagree about how much fuel was sold, so fuel and nonfuel processing cannot be verified and the product data does not describe the transaction.<br><br>**Fix:** Make the product lines mirror the Standard Message amounts (fuel codes for the fuel amount, other codes for the other amounts) or correct the Fuel Purchase Amount.<br><br>**Review:** ❌ confirmed - The fuel product line carries the whole sale while Segment 100 Fuel Purchase Amount is a token value (Element 41, p.385).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.385 (13-45)**, 13.2 Element 41 Fuel Purchase Amount: "Identifies the total dollar amount of all fuel sold for this transaction." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=385>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.385 (13-45)**, 13.2 Element 41 Fuel Purchase Amount: "For a transaction involving only a fuel purchase and discounts and/or coupons, this amount is the net amount derived by subtracting the discount and/or coupon amount from the sum of fuel products in Product Amount (No. 76)." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=385>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.523 (F-1)**, Appendix F. Valid Payment Systems Product Codes: "Motor fuel codes (Code Nos. 001-099) Automotive product/service codes (Code Nos. 100-149) Aviation fuel codes (Code Nos. 150-174) Aviation product/service codes (Code Nos. 175-224) Marine fuel codes (Code Nos. 225-249) Marine product/service codes (Code Nos. 250-299) Other fuel codes (Code Nos. 300-399)" ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=523>)

</td>
<td align="left" valign="top">

**BR `mastercard_fleet`**<br>**Worked example - TC-002121** (BR4_TS1_TC4) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 MasterCard Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-002121.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/mastercard_fleet/test_data/TD-TC-002121.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "05",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "126",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "080"
      },
      "AccountNumber": "5560857699243717",
      "CardDiscretionaryBlockData": "28072019173324053312",
      "EncryptedPINBlockData": "81B74E4799C1F9A4ED11DF8FB3B4B7652B78",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "021211",
      "ApprovalNumber": "1D9OTE",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "035",
      "Odometer": "0128345",
      "VehicleNumber": "0042",
      "JobNumber": "",
      "DriverIdentificationNumber": "",
      "FleetEmployeeNumber": "",
      "License": "",
      "JobID": "",
      "Department": "",
      "CustomerData": "",
      "UserID": "",
      "VehicleID": "",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"  // ❌ ACTUAL "1503" → ✅ EXPECTED: 1  [D-PRD-009]
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "042",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "1168",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "025",
      "EMVChipDataLength": "266",
      "EMVChipData": "01315F2A02000082020000840700000000000000950500000000009A030000009C01009F02060000000000009F03060000000000009F100800000000000000009F1A0200009F1E0800000000000000009F260800000000000000009F2701009F33030000009F34030000009F3501009F360200009F3704000000009F41030000009F530100",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "984",
      "EMVAdditionalInformation": "S6KXPIA1QC1V6AWD9F8L1X3ZNK400VEXUZ3AJ4V9IRRZ9AB45QQAB6DSF7BGOJI8725TKIPBYLWJS1QSR3EYMCJGHW4DAO1Q7WENNS406EO2HORIGGYIK67J9UV0LSZFG6I7T2GL3ZPCNQ8ZL1UE07YAHIGS17UP6ZXOME33CQZAI4G052ZEFNKM85JOU3LKJTJQJ5ZJ8X75ZIHG1KYDGQHBWNC32H12F74UCON1NT3LZBA6JFKDWHSP1QZHA278LZ45VRL2OKREN0101OAY7HW5WAE5RFFNBYUDLMH64VMD5VEAQVXCLHU4J2FAWNZJIBLIGM8VIDM58VMBV510HF6DZN0I45Z9D9AL81QTUFLGVMMSW570HWOABHSN2J4MY4VXX5HXSTDQRV0MA2OUOLG99OVJLXBZ8OXBAAAX896NOU166B2X7DX2O2PQLYIYZOB9K9XEN2V878ZAR9WL5NWTW3Q6M787SDUBEKKCCRGQ5CWI8UKLUMOYTEBM8I4X6AOCAV2C6BBZ94L7VR65P85ERKT3BUPJQ7B8JHOTFL2C4P156RGX9VTN5ATJXCLB7SP2GJ0TSBFDCWYZUK9KRTDRNWU0NTQLISOKLT4WWM8JVV2ANNMLW6ZIUHEQLRKQRY17X39D6SSP2FLQNVLKVD9AS6MMF1NLUZEPDMKY42PFY9J01BEOHVBI8WE9JT1B5CLQM431Q2U6XT5NDDC7CJEZQ70AFDJ9RLS7BBONIHLMF55YOEGQ29XCU5TCFZQTFJ7OABTBTTS77GYGCPL670NQ2MYW8ECD7SKJT7E8SBCFU4EXG6JO4W4IGW64BJLTMQFEJYNNLFEKU5YFFC1YWA1MJQTBF13W07KI43J9P3Z8VAH0H7JVS02CKW2209ZFJUGUK5YHN08MNSIAGH9V1GEN4OWUUUKC1JW4UAKRYPX5F2Q3D7PITURNDZSXT8FZTO9MWAG70XXUG5A2KLKQ2PMZ"
    }
  }
}
```

**What is wrong:** Step 1 **Product Code Data Segment → ProductAmount**<br>• **Actual** = `1503` ❌<br>• **Expected** = 1 ✅<br>• **Note**: fuel product codes 001 total 1503; Segment 100 Fuel Purchase Amount 1; Segment 100 total 1503<br><br>**Check by hand:** [TD-TC-002121.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/mastercard_fleet/test_data/TD-TC-002121.json>) → `/EMV Financial Transaction Request/Product Code Data Segment/ProductAmount` → [PDF p.385](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=385>)

</td>
</tr>
</tbody>
</table>

---

## Defect 20: Full card discretionary data sent on a credit follow-up transaction

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Test cases / test data included</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Description</th>
<th align="left" valign="top">Example test data</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**5 of 99 BRs; 725 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 725 · `needs_client_input` 497 · `requires_review` 725<br>• `american_express_credit` - 143 TC / 178 TD: TC-000026..TC-000029, TC-000031..TC-000034, TC-000066..TC-000069, TC-000071..TC-000074, TC-000108..TC-000111, TC-000113..TC-000116, TC-000155..TC-000158, TC-000160..TC-000163, TC-000311..TC-000314, TC-000316..TC-000319, TC-000349..TC-000355, TC-000357..TC-000361, TC-000364, TC-000368..TC-000374, TC-000376..TC-000380, TC-000383, TC-000387..TC-000393, TC-000395..TC-000397, TC-000399, TC-000403..TC-000409, TC-000411..TC-000413, TC-000415, TC-000467..TC-000473, TC-000475..TC-000477, TC-000479, TC-000580, TC-000586, TC-000592, TC-000598, TC-000604, TC-000608..TC-000613, TC-000615..TC-000617, TC-000619..TC-000624, TC-000626..TC-000628, TC-000630..TC-000635, TC-000637, TC-000639..TC-000644, TC-000646, TC-000648..TC-000653, TC-000655 ([BR sheet](<american_express_credit/Defect_Report.md>))<br>• `discover_network_credit` - 143 TC / 178 TD: TC-002720..TC-002723, TC-002725..TC-002728, TC-002761..TC-002764, TC-002766..TC-002769, TC-002804..TC-002807, TC-002809..TC-002812, TC-002855..TC-002858, TC-002860..TC-002863, TC-003016..TC-003019, TC-003021..TC-003024, TC-003055..TC-003061, TC-003063..TC-003067, TC-003070, TC-003074..TC-003080, TC-003082..TC-003086, TC-003089, TC-003093..TC-003099, TC-003101..TC-003103, TC-003105, TC-003109..TC-003115, TC-003117..TC-003119, TC-003121, TC-003173..TC-003179, TC-003181..TC-003183, TC-003185, TC-003286, TC-003292, TC-003298, TC-003304, TC-003310, TC-003314..TC-003319, TC-003321..TC-003323, TC-003325..TC-003330, TC-003332..TC-003334, TC-003336..TC-003341, TC-003343, TC-003345..TC-003350, TC-003352, TC-003354..TC-003359, TC-003361 ([BR sheet](<discover_network_credit/Defect_Report.md>))<br>• `mastercard_credit` - 143 TC / 178 TD: TC-001440..TC-001443, TC-001445..TC-001448, TC-001482..TC-001485, TC-001487..TC-001490, TC-001526..TC-001529, TC-001531..TC-001534, TC-001593..TC-001596, TC-001598..TC-001601, TC-001763..TC-001766, TC-001768..TC-001771, TC-001803..TC-001809, TC-001811..TC-001815, TC-001818, TC-001822..TC-001828, TC-001830..TC-001834, TC-001837, TC-001841..TC-001847, TC-001849..TC-001851, TC-001853, TC-001857..TC-001863, TC-001865..TC-001867, TC-001869, TC-001921..TC-001927, TC-001929..TC-001931, TC-001933, TC-002034, TC-002040, TC-002046, TC-002052, TC-002058, TC-002062..TC-002067, TC-002069..TC-002071, TC-002073..TC-002078, TC-002080..TC-002082, TC-002084..TC-002089, TC-002091, TC-002093..TC-002098, TC-002100, TC-002102..TC-002107, TC-002109 ([BR sheet](<mastercard_credit/Defect_Report.md>))<br>• `moneris_canada_credit` - 143 TC / 178 TD: TC-005627..TC-005630, TC-005632..TC-005635, TC-005661..TC-005664, TC-005666..TC-005669, TC-005697..TC-005700, TC-005702..TC-005705, TC-005731..TC-005734, TC-005736..TC-005739, TC-005831..TC-005834, TC-005836..TC-005839, TC-005858..TC-005864, TC-005866..TC-005870, TC-005873, TC-005877..TC-005883, TC-005885..TC-005889, TC-005892, TC-005896..TC-005902, TC-005904..TC-005906, TC-005908, TC-005912..TC-005918, TC-005920..TC-005922, TC-005924, TC-005960..TC-005966, TC-005968..TC-005970, TC-005972, TC-006054, TC-006060, TC-006066, TC-006072, TC-006078, TC-006082..TC-006087, TC-006089..TC-006091, TC-006093..TC-006098, TC-006100..TC-006102, TC-006104..TC-006109, TC-006111, TC-006113..TC-006118, TC-006120, TC-006122..TC-006127, TC-006129 ([BR sheet](<moneris_canada_credit/Defect_Report.md>))<br>• `visa_credit` - 153 TC / 188 TD: **TC-000693**..TC-000696, TC-000698..TC-000701, TC-000739..TC-000742, TC-000744..TC-000747, TC-000787..TC-000790, TC-000792..TC-000795, TC-000846..TC-000849, TC-000851..TC-000854, TC-001031..TC-001034, TC-001036..TC-001039, TC-001074..TC-001080, TC-001082..TC-001087, TC-001090, TC-001095..TC-001101, TC-001103..TC-001108, TC-001111, TC-001116..TC-001122, TC-001124..TC-001127, TC-001129, TC-001134..TC-001140, TC-001142..TC-001145, TC-001147, TC-001206..TC-001212, TC-001214..TC-001217, TC-001219, TC-001321, TC-001328, TC-001335, TC-001342, TC-001349, TC-001353..TC-001358, TC-001360..TC-001363, TC-001365..TC-001370, TC-001372..TC-001375, TC-001377..TC-001382, TC-001384..TC-001385, TC-001387..TC-001392, TC-001394..TC-001395, TC-001397..TC-001402, TC-001404..TC-001405 ([BR sheet](<visa_credit/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-008` · Medium

</td>
<td align="left" valign="top">

**Credit completions, purchase reversals, time-out reversals and cancellations must carry only the 4-digit expiration date in Card Discretionary Block Data, with no other discretionary data.**<br><br>**Why this is a defect:** 2026-5 credit track support requirements say these follow-up transactions contain only the account number and the 4-digit expiration date, and that follow-ups use truncated Track 2.<br><br>**Effect:** The follow-up resends full card-read data that must not be stored or replayed, so the request does not represent a compliant follow-up.<br><br>**Fix:** Send only the 4-digit expiration date in Card Discretionary Block Data on credit completions, purchase reversals, time-out reversals and cancellations.<br><br>**Review:** ❌ confirmed - Credit completions, purchase reversals, time-out reversals and cancellations carry full discretionary data instead of only the expiration date (pp.94-95).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.94 (10-15..10-16)**, 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format - YYMM). No other Card Discretionary Data field follows the 4-digit Expiration Date." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=94>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.95 (10-16)**, 10.1.8.2 Track Support Requirements: "This scenario applies only to the following credit transactions: ◊ Credit Completions ◊ Credit POS Purchase Reversals ◊ Credit Time Out Reversals ◊ Credit POS Cancellations ◊ Credit Cancellations" ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=95>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.81 (10-2)**, 10.1.1.2 Track Support: "All follow-up transactions should use truncated Track 2 or truncated Track 2 facsimile." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=81>)

</td>
<td align="left" valign="top">

**BR `visa_credit`**<br>**Worked example - TC-000693** (BR2_TS1_TC29) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture, then Purchase Reversal → approved*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request; step 2 reversal (Transaction Type 8, entry mode 05) → Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-000693.step1.purchase.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/visa_credit/test_data/TD-TC-000693.step1.purchase.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "121",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "4352118259433460",
      "CardDiscretionaryBlockData": "281220174420719",
      "EncryptedPINBlockData": "A8C5A319031358845CA4FD93F06EBA3F544E",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "006931",
      "ApprovalNumber": "N4NJG1",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "042",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "294",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000031010950580000080009A032601019C01099F02060000000015039F03060000000000019F0607A00000000310109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608FB209722D4D54E639F2701809F3303E0F0C89F34035E03029F3501229F3602D69C9F370423C9F6369F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

<br>**Step 2 - reversal - Financial Transaction Request** ([TD-TC-000693.step2.reversal.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/visa_credit/test_data/TD-TC-000693.step2.reversal.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "121",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "8",
        "CardType": "020"
      },
      "AccountNumber": "4352118259433460",
      "CardDiscretionaryBlockData": "281220174420719",  // ❌ ACTUAL "281220174420719" → ✅ EXPECTED: 4-digit expiration date only (no other discretionary data)  [D-FLD-008]
      "EncryptedPINBlockData": "19748BE840B1A478E01B3D84DE8D59C392DA",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "006931",
      "ApprovalNumber": "DI6VAF",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

**What is wrong:** Step 2 **Standard Message Data Segment → CardDiscretionaryBlockData**<br>• **Actual** = `281220174420719` ❌<br>• **Expected** = 4-digit expiration date only (no other discretionary data) ✅<br><br>**Check by hand:** [TD-TC-000693.step2.reversal.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/visa_credit/test_data/TD-TC-000693.step2.reversal.json>) → `/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData` → [PDF p.94](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=94>)

</td>
</tr>
</tbody>
</table>

---

## Defect 21: Follow-up expiration date is not in YYMM storage format

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Test cases / test data included</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Description</th>
<th align="left" valign="top">Example test data</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**5 of 99 BRs; 360 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 360 · `needs_client_input` 104 · `requires_review` 360<br>• `american_express_credit` - 77 TC / 94 TD: TC-000194..TC-000197, TC-000199..TC-000202, TC-000233..TC-000236, TC-000238..TC-000241, TC-000271..TC-000274, TC-000276..TC-000279, TC-000329..TC-000331, TC-000333, TC-000339..TC-000341, TC-000343, TC-000419..TC-000425, TC-000427..TC-000429, TC-000431, TC-000435..TC-000441, TC-000443..TC-000445, TC-000447, TC-000451..TC-000457, TC-000459..TC-000461, TC-000463, TC-000483..TC-000487, TC-000489, TC-000500..TC-000504, TC-000506 ([BR sheet](<american_express_credit/Defect_Report.md>))<br>• `discover_network_credit` - 77 TC / 94 TD: TC-002895..TC-002898, TC-002900..TC-002903, TC-002935..TC-002938, TC-002940..TC-002943, TC-002974..TC-002977, TC-002979..TC-002982, TC-003035..TC-003037, TC-003039, TC-003045..TC-003047, TC-003049, TC-003125..TC-003131, TC-003133..TC-003135, TC-003137, TC-003141..TC-003147, TC-003149..TC-003151, TC-003153, TC-003157..TC-003163, TC-003165..TC-003167, TC-003169, TC-003189..TC-003193, TC-003195, TC-003206..TC-003210, TC-003212 ([BR sheet](<discover_network_credit/Defect_Report.md>))<br>• `mastercard_credit` - 78 TC / 95 TD: TC-001634..TC-001637, TC-001639..TC-001642, TC-001675..TC-001678, TC-001680..TC-001683, TC-001693, TC-001722..TC-001725, TC-001727..TC-001730, TC-001783..TC-001785, TC-001787, TC-001793..TC-001795, TC-001797, TC-001873..TC-001879, TC-001881..TC-001883, TC-001885, TC-001889..TC-001895, TC-001897..TC-001899, TC-001901, TC-001905..TC-001911, TC-001913..TC-001915, TC-001917, TC-001937..TC-001941, TC-001943, TC-001954..TC-001958, TC-001960 ([BR sheet](<mastercard_credit/Defect_Report.md>))<br>• `moneris_canada_credit` - 48 TC / 59 TD: TC-005764..TC-005767, TC-005769..TC-005772, TC-005797..TC-005800, TC-005802..TC-005805, TC-005848..TC-005850, TC-005852, TC-005928..TC-005934, TC-005936..TC-005938, TC-005940, TC-005944..TC-005950, TC-005952..TC-005954, TC-005956, TC-005976..TC-005980, TC-005982 ([BR sheet](<moneris_canada_credit/Defect_Report.md>))<br>• `visa_credit` - 80 TC / 97 TD: **TC-000891**..TC-000894, TC-000896..TC-000899, TC-000936..TC-000939, TC-000941..TC-000944, TC-000985..TC-000988, TC-000990..TC-000993, TC-001053..TC-001055, TC-001057, TC-001063..TC-001065, TC-001067, TC-001152..TC-001158, TC-001160..TC-001163, TC-001165, TC-001170..TC-001176, TC-001178..TC-001181, TC-001183, TC-001188..TC-001194, TC-001196..TC-001199, TC-001201, TC-001223..TC-001227, TC-001229, TC-001240..TC-001244, TC-001246 ([BR sheet](<visa_credit/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-007` · Medium

</td>
<td align="left" valign="top">

**On credit completions, purchase reversals and voids, time-out reversals and cancellations the 4-digit expiration date in Card Discretionary Block Data must be in YYMM order (year, then month 01-12).**<br><br>**Why this is a defect:** ATL105 2026-5 specifies the follow-up card data as the Account Number followed by the 4-digit Expiration Date in storage format YYMM; a manually keyed original uses MMYY.<br><br>**Effect:** The follow-up carries an expiration date whose month part is not a valid month.<br><br>**Fix:** Send the expiration date as YYMM on the follow-up; for a keyed original entered as MMYY, swap the two digit pairs.<br><br>**Review:** ❌ confirmed - The follow-on expiration date is in MMYY order instead of the YYMM storage format (p.94).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.94 (10-15..10-16)**, 10.1.8.2 Track Support Requirements: "The host message should only contain the Account Number, followed by an account delimiter (=), followed by the 4 digit Expiration Date (Storage format – YYMM). No other Card Discretionary Data field follows the 4-digit Expiration Date." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=94>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.372 (13-32)**, 13.2 Element 12 Card Discretionary Block Data: "For a card whose number has been manually entered, the expiration date is in MMYY format, and the other required data depends upon the application." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=372>)

</td>
<td align="left" valign="top">

**BR `visa_credit`**<br>**Worked example - TC-000891** (BR2_TS5_TC19) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 Visa Credit MERCHANT 01 POS Manual / Keyed Purchase/Capture, then Purchase Reversal → approved*<br>**Test case design:** PURCHASE / MANUAL; step 1 purchase (Transaction Type 0, entry mode 01) → Financial Transaction Request; step 2 reversal (Transaction Type 8, entry mode 01) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-000891.step1.purchase.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/visa_credit/test_data/TD-TC-000891.step1.purchase.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "110",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "4879094260241289",
      "CardDiscretionaryBlockData": "1028",
      "EncryptedPINBlockData": "977E19F5FEB1E19903EA99C656210E32109F",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "008911",
      "ApprovalNumber": "E5NNNK",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "011"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

<br>**Step 2 - reversal - Financial Transaction Request** ([TD-TC-000891.step2.reversal.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/visa_credit/test_data/TD-TC-000891.step2.reversal.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "110",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "8",
        "CardType": "020"
      },
      "AccountNumber": "4879094260241289",
      "CardDiscretionaryBlockData": "1028",  // ❌ ACTUAL "1028" → ✅ EXPECTED: 2810  [D-LIF-007]
      "EncryptedPINBlockData": "21DADD2F2F68D2FB67F1AE3EB0510C252909",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "008911",
      "ApprovalNumber": "U4D35U",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "011"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

**What is wrong:** Step 2 **Standard Message Data Segment → CardDiscretionaryBlockData**<br>• **Actual** = `1028` ❌<br>• **Expected** = expiration date in YYMM storage format (positions 3-4 = month 01-12) ✅<br>• **Corrected value** = `2810`<br>• **Note**: reversal/void at step 2 (8 (Purchase reversal)); positions 3-4 = 28 is not a month<br><br>**Check by hand:** [TD-TC-000891.step2.reversal.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/visa_credit/test_data/TD-TC-000891.step2.reversal.json>) → `/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData` → [PDF p.94](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=94>)

</td>
</tr>
</tbody>
</table>

---

## Defect 22: Recurring or installment credential-on-file request has indicators that contradict its initiator

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Test cases / test data included</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Description</th>
<th align="left" valign="top">Example test data</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**4 of 99 BRs; 8 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 8 · `requires_review` 8<br>• `american_express_credit` - 2 TC / 2 TD: **TC-000268**..TC-000269 ([BR sheet](<american_express_credit/Defect_Report.md>))<br>• `discover_network_credit` - 2 TC / 2 TD: TC-002971..TC-002972 ([BR sheet](<discover_network_credit/Defect_Report.md>))<br>• `mastercard_credit` - 2 TC / 2 TD: TC-001719..TC-001720 ([BR sheet](<mastercard_credit/Defect_Report.md>))<br>• `visa_credit` - 2 TC / 2 TD: TC-000982..TC-000983 ([BR sheet](<visa_credit/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-012` · Medium

</td>
<td align="left" valign="top">

**When Table 013 is R or I and Table 049 sub-table 02 names the initiator, Table 032 sub-table 08 must be I for a cardholder-initiated (C) and C for a merchant-initiated (M) transaction, and card verification data (Table 004) must not be sent.**<br><br>**Why this is a defect:** 2026-5 Appendix Z describes recurring and installment stored-credential transactions: cardholder-initiated ones carry sub-table 08 value I (Initial), merchant-initiated ones value C (Subsequent Credential on File), and CVV2 data must not be sent.<br><br>**Effect:** Contradictory indicators misdescribe the stored-credential series to the network, so the transaction can be declined or classified as the wrong type.<br><br>**Fix:** For a cardholder-initiated first payment use 08001I and the original entry mode; for a merchant-initiated subsequent payment use 08001C, Table 049 sub-table 02 = M and entry mode 10; remove Table 004.<br><br>**Review:** ❌ confirmed - Installment/recurring cardholder-initiated COF request sends sub-table 08 = C where p.715 requires I (Initial).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.715 (Z-3)**, Appendix Z Stored Credential: "When initiating a recurring transaction using a stored credential CIT (Cardholder-Initiated Transaction)" ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=715>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.715 (Z-3)**, Appendix Z Stored Credential: "Data Element 111, Table ID 32 – POS Additional Data Information, Sub table ID 08 should have Value ‘I’ (Initial)" ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=715>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.713 (Z-1)**, Appendix Z Stored Credential: "For all card types, Data Element 111, Table ID 32 – POS Additional Data Information, Sub table ID 08 should have value ‘C’ for Subsequent Credential on File" ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=713>)

</td>
<td align="left" valign="top">

**BR `american_express_credit`**<br>**Worked example - TC-000268** (BR1_TS7_TC13) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 American Express Credit MERCHANT 01 POS Credential on File Purchase/Capture with special payment = I → approved (to confirm)*<br>**Test case design:** PURCHASE / CREDENTIAL_ON_FILE; step 1 purchase (Transaction Type 0, entry mode 10) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-000268.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/american_express_credit/test_data/TD-TC-000268.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "109",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "349980735339346",
      "CardDiscretionaryBlockData": "0928",
      "EncryptedPINBlockData": "348B442F8EBF78E1CFD0DC499C9D86FC3F0F",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "002681",
      "ApprovalNumber": "OLYKQW",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "071",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "101"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100100004"
        },
        {
          "VariableInformationIndicator": "032",
          "VariableInformationLength": "006",
          "VariableInformation": "08001C"  // ❌ ACTUAL "08001C" → ✅ EXPECTED: 08001I  [D-VI-012]
        },
        {
          "VariableInformationIndicator": "049",
          "VariableInformationLength": "004",
          "VariableInformation": "021C"
        },
        {
          "VariableInformationIndicator": "013",
          "VariableInformationLength": "001",
          "VariableInformation": "I"
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `08001C` ❌<br>• **Expected** = sub-table 08 = I ✅<br>• **Corrected value** = `08001I`<br>• **Note**: Table 013=I, Table 049 sub-table 02=C<br><br>**Check by hand:** [TD-TC-000268.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/american_express_credit/test_data/TD-TC-000268.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformation` → [PDF p.715](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=715>)

</td>
</tr>
</tbody>
</table>

---

## Defect 23: Subsequent credential-on-file request lacks the Transaction Initiation Indicator (Table 049 sub-table 02)

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Test cases / test data included</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Description</th>
<th align="left" valign="top">Example test data</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**2 of 99 BRs; 3 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 3 · `requires_review` 3<br>• `mastercard_credit` - 1 TC / 1 TD: TC-001734 ([BR sheet](<mastercard_credit/Defect_Report.md>))<br>• `visa_credit` - 2 TC / 2 TD: **TC-000997**..TC-000998 ([BR sheet](<visa_credit/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-009` · Medium

</td>
<td align="left" valign="top">

**When a request is a subsequent credential-on-file transaction (Table 032 sub-table 08 = C, or PAN Entry Mode 10 in Table 005), Table 049 must contain sub-table 02 with M (merchant-initiated) or C (cardholder-initiated).**<br><br>**Why this is a defect:** 2026-5 states that the Transaction Initiation Indicator (Table 049 sub-table 02) is required for all subsequent Credential on File transactions; value C in Table 032 sub-table 08 identifies a subsequent credential-on-file transaction.<br><br>**Effect:** Without the initiator the network cannot classify the stored-credential transaction as merchant- or cardholder-initiated, so it may be declined or handled under the wrong rules.<br><br>**Fix:** Add sub-table 02 (021M or 021C) to the Table 049 data, keeping other sub-tables, choose the value from the test's intent, and recompute both lengths.<br><br>**Review:** ❌ confirmed - A subsequent credential-on-file request lacks Table 049 sub-table 02, required for all subsequent COF transactions (p.589).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.589 (I-40)**, Appendix I Variable Information Data Layouts - Table 049 sub-table 02: "This field indicates the entity initiating the transaction." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=589>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.589 (I-40)**, Appendix I Variable Information Data Layouts - Table 049 sub-table 02: "Note: This field is required for all subsequent Credential on File transactions." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=589>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.575 (I-26)**, Appendix I Variable Information Data Layouts - Table 032 sub-table 08: "It is merchant’s responsibility to send the indicator as Initial (“I”) or Subsequent Credential on File (“C”) from the terminal for all COF transactions (Authorization, Completion, Cancellation, Reversal etc.)." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=575>)

</td>
<td align="left" valign="top">

**BR `visa_credit`**<br>**Worked example - TC-000997** (BR2_TS7_TC34) · Positive · response_check<br>**Name:** *BUYPASS ATL105 Visa Credit MERCHANT 01 POS Credential on File Purchase/Capture sending Merchant Supplementary Data (Agreement ID returned) → approved*<br>**Test case design:** PURCHASE / CREDENTIAL_ON_FILE; step 1 purchase (Transaction Type 0, entry mode 10) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-000997.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/visa_credit/test_data/TD-TC-000997.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "110",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "4576995627119941",
      "CardDiscretionaryBlockData": "0432",
      "EncryptedPINBlockData": "39B23272899D4F8C7994F6CF60CCD795C7B0",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "009971",
      "ApprovalNumber": "6NC1UZ",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "064",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "101"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100100004"
        },
        {
          "VariableInformationIndicator": "032",
          "VariableInformationLength": "006",
          "VariableInformation": "08001C"
        },
        {
          "VariableInformationIndicator": "049",
          "VariableInformationLength": "004",
          "VariableInformation": "111Y"  // ❌ ACTUAL "111Y" → ✅ EXPECTED: Table 049 data containing sub-table 02 (M or C)  [D-VI-009]
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `111Y` ❌<br>• **Expected** = Table 049 data containing sub-table 02 (M or C) ✅<br><br>**Check by hand:** [TD-TC-000997.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/visa_credit/test_data/TD-TC-000997.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/4/VariableInformation` → [PDF p.589](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=589>)

</td>
</tr>
</tbody>
</table>

---

## Defect 24: MasterCard credential-on-file request lacks or mis-sets the MIT/CIT category (Table 056 sub-table 09)

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Test cases / test data included</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Description</th>
<th align="left" valign="top">Example test data</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**Unique - mastercard_credit; 1 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 1 · `requires_review` 1<br>• `mastercard_credit` - 1 TC / 1 TD: **TC-001720** ([BR sheet](<mastercard_credit/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-011` · Medium

</td>
<td align="left" valign="top">

**A MasterCard credential-on-file request (Table 032 sub-table 08 present or PAN Entry Mode 10) must carry Table 056 sub-table 09 matching the initiator in Table 049 sub-table 02 (C or M) and the payment type: recurring 102/103, installment 104, subsequent unscheduled 101.**<br><br>**Why this is a defect:** 2026-5 Appendix Z states that for MasterCard the merchant needs to send MIT/CIT category and subcategory data with the value applicable to the transaction (CIT or MIT; unscheduled, standing order or subscription, installment), coded C101-C104 and M101-M104 in Table 056 sub-table 09.<br><br>**Effect:** A missing or contradictory category misclassifies the stored-credential transaction to MasterCard, which can cause declines or wrong liability, and the test no longer exercises the intended scenario.<br><br>**Fix:** Add or correct Table 056 sub-table 09 (0904 + value) so it matches Table 049 sub-table 02 and Table 013: C101/M101 unscheduled, C102/C103 or M102/M103 recurring, C104/M104 installment; recompute both lengths.<br><br>**Review:** ❌ confirmed - MasterCard recurring CIT credential-on-file request sends a MIT/CIT category that does not match its recurring indicator (pp.713-716).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.713 (Z-1)**, Appendix Z Stored Credential: "For MasterCard card type, Merchant needs to send MIT/CIT category and subcategory data with valid value as applicable to Merchant Initiated transaction (MIT) or Cardholder initiated transaction (CIT) for initial transaction while storing credential on file." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=713>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.715 (Z-3)**, Appendix Z Stored Credential: "For MasterCard card type, Merchant needs to send MIT/CIT category and subcategory data with valid value as applicable to CIT Standing order (Variable amount and fixed frequency) and Subscription (fixed amount and fixed frequency) transactions." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=715>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.716 (Z-4)**, Appendix Z Stored Credential: "For MasterCard card type, Merchant needs to send MIT/CIT category and subcategory data with valid value as applicable to CIT unscheduled credential on file transaction." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=716>)

</td>
<td align="left" valign="top">

**BR `mastercard_credit`**<br>**Worked example - TC-001720** (BR3_TS7_TC21) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture with special payment = R → approved (to confirm)*<br>**Test case design:** PURCHASE / CREDENTIAL_ON_FILE; step 1 purchase (Transaction Type 0, entry mode 10) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-001720.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/mastercard_credit/test_data/TD-TC-001720.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "110",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "5103898308539198",
      "CardDiscretionaryBlockData": "0732",
      "EncryptedPINBlockData": "0A8412F4C8807BB600661050F9DDDBDAC910",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "017201",
      "ApprovalNumber": "1BXOUO",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "085",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "101"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100100004"
        },
        {
          "VariableInformationIndicator": "032",
          "VariableInformationLength": "006",
          "VariableInformation": "08001C"
        },
        {
          "VariableInformationIndicator": "049",
          "VariableInformationLength": "004",
          "VariableInformation": "021C"
        },
        {
          "VariableInformationIndicator": "056",
          "VariableInformationLength": "008",
          "VariableInformation": "0904C101"  // ❌ ACTUAL "C101" → ✅ EXPECTED: C102 or C103  [D-VI-011]
        },
        {
          "VariableInformationIndicator": "013",
          "VariableInformationLength": "001",
          "VariableInformation": "R"
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `C101` ❌<br>• **Expected** = C102 or C103 ✅<br>• **Note**: initiator(049/02)='C' special payment(013)='R' COF indicator(032/08)='C'<br><br>**Check by hand:** [TD-TC-001720.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/mastercard_credit/test_data/TD-TC-001720.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/5/VariableInformation` → [PDF p.713](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=713>)

</td>
</tr>
</tbody>
</table>

---

## Defect 25: Step message label does not match the transaction actually sent

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Test cases / test data included</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Description</th>
<th align="left" valign="top">Example test data</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**74 of 99 BRs; 621 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 621 · `needs_client_input` 423 · `requires_review` 621 · `blocked_verification` 24<br>• `a_toda_hora_banco_popular_debit` - 6 TC / 0 TD: TC-012507..TC-012508, TC-012514..TC-012515, TC-012521..TC-012522 ([BR sheet](<a_toda_hora_banco_popular_debit/Defect_Report.md>))<br>• `a_toda_hora_banco_popular_ebt` - 8 TC / 0 TD: TC-012765..TC-012766, TC-012771..TC-012772, TC-012777..TC-012778, TC-012783..TC-012784 ([BR sheet](<a_toda_hora_banco_popular_ebt/Defect_Report.md>))<br>• `a_toda_hora_global_debit` - 6 TC / 0 TD: TC-019481..TC-019482, TC-019488..TC-019489, TC-019495..TC-019496 ([BR sheet](<a_toda_hora_global_debit/Defect_Report.md>))<br>• `a_toda_hora_global_ebt` - 8 TC / 0 TD: TC-019739..TC-019740, TC-019745..TC-019746, TC-019751..TC-019752, TC-019757..TC-019758 ([BR sheet](<a_toda_hora_global_ebt/Defect_Report.md>))<br>• `accel_debit` - 12 TC / 0 TD: TC-007503..TC-007504, TC-007512..TC-007513, TC-007520..TC-007521, TC-007527..TC-007528, TC-007534..TC-007535, TC-007541..TC-007542 ([BR sheet](<accel_debit/Defect_Report.md>))<br>• `acormida_bp_paypoint_fleet` - 1 TC / 0 TD: TC-010274 ([BR sheet](<acormida_bp_paypoint_fleet/Defect_Report.md>))<br>• `acs_direct_ebt` - 8 TC / 0 TD: TC-022590..TC-022591, TC-022596..TC-022597, TC-022602..TC-022603, TC-022608..TC-022609 ([BR sheet](<acs_direct_ebt/Defect_Report.md>))<br>• `acs_wic_ebt` - 8 TC / 0 TD: TC-023384..TC-023385, TC-023389..TC-023390, TC-023394..TC-023395, TC-023399..TC-023400 ([BR sheet](<acs_wic_ebt/Defect_Report.md>))<br>• `alliance_data_systems_proprietary` - 17 TC / 0 TD: TC-024924..TC-024925, TC-024927, TC-024938..TC-024939, TC-024945..TC-024946, TC-024952..TC-024953, TC-024958..TC-024959, TC-024964..TC-024965, TC-024970..TC-024971, TC-024976..TC-024977 ([BR sheet](<alliance_data_systems_proprietary/Defect_Report.md>))<br>• `american_express_credit` - 22 TC / 0 TD: TC-000484, TC-000487, TC-000489, TC-000501, TC-000504, TC-000506, **TC-000510**..TC-000511, TC-000516..TC-000517, TC-000522..TC-000523, TC-000527..TC-000528, TC-000532..TC-000533, TC-000537..TC-000538, TC-000542..TC-000543, TC-000547..TC-000548 ([BR sheet](<american_express_credit/Defect_Report.md>))<br>• `bank_of_america_deluxe_ebt` - 8 TC / 0 TD: TC-016928..TC-016929, TC-016934..TC-016935, TC-016940..TC-016941, TC-016946..TC-016947 ([BR sheet](<bank_of_america_deluxe_ebt/Defect_Report.md>))<br>• `bank_of_america_direct_debit` - 6 TC / 0 TD: TC-014591..TC-014592, TC-014598..TC-014599, TC-014605..TC-014606 ([BR sheet](<bank_of_america_direct_debit/Defect_Report.md>))<br>• `bank_of_america_paypoint_debit` - 6 TC / 0 TD: TC-014001..TC-014002, TC-014008..TC-014009, TC-014015..TC-014016 ([BR sheet](<bank_of_america_paypoint_debit/Defect_Report.md>))<br>• `buypass_fleet` - 1 TC / 0 TD: TC-006320 ([BR sheet](<buypass_fleet/Defect_Report.md>))<br>• `car_care_proprietary` - 17 TC / 0 TD: TC-013113..TC-013114, TC-013116, TC-013126..TC-013127, TC-013132..TC-013133, TC-013138..TC-013139, TC-013143..TC-013144, TC-013148..TC-013149, TC-013153..TC-013154, TC-013158..TC-013159 ([BR sheet](<car_care_proprietary/Defect_Report.md>))<br>• `cardlock_bp_paypoint_fleet` - 1 TC / 0 TD: TC-010061 ([BR sheet](<cardlock_bp_paypoint_fleet/Defect_Report.md>))<br>• `citi_proprietary` - 17 TC / 0 TD: TC-010621..TC-010622, TC-010624, TC-010635..TC-010636, TC-010642..TC-010643, TC-010649..TC-010650, TC-010655..TC-010656, TC-010661..TC-010662, TC-010667..TC-010668, TC-010673..TC-010674 ([BR sheet](<citi_proprietary/Defect_Report.md>))<br>• `comdata_corporation_proprietary` - 17 TC / 0 TD: TC-024078..TC-024079, TC-024081, TC-024092..TC-024093, TC-024099..TC-024100, TC-024106..TC-024107, TC-024112..TC-024113, TC-024118..TC-024119, TC-024124..TC-024125, TC-024130..TC-024131 ([BR sheet](<comdata_corporation_proprietary/Defect_Report.md>))<br>• `connectpay_debit` - 6 TC / 0 TD: TC-014886..TC-014887, TC-014893..TC-014894, TC-014900..TC-014901 ([BR sheet](<connectpay_debit/Defect_Report.md>))<br>• `credit_union_24_fid_debit` - 6 TC / 0 TD: TC-020701..TC-020702, TC-020708..TC-020709, TC-020715..TC-020716 ([BR sheet](<credit_union_24_fid_debit/Defect_Report.md>))<br>• `deluxe_ebt` - 8 TC / 0 TD: TC-019074..TC-019075, TC-019080..TC-019081, TC-019086..TC-019087, TC-019092..TC-019093 ([BR sheet](<deluxe_ebt/Defect_Report.md>))<br>• `discover_network_credit` - 22 TC / 0 TD: TC-003190, TC-003193, TC-003195, TC-003207, TC-003210, TC-003212, TC-003216..TC-003217, TC-003222..TC-003223, TC-003228..TC-003229, TC-003233..TC-003234, TC-003238..TC-003239, TC-003243..TC-003244, TC-003248..TC-003249, TC-003253..TC-003254 ([BR sheet](<discover_network_credit/Defect_Report.md>))<br>• `eca_telecheck_debit_proprietary` - 17 TC / 0 TD: TC-011833..TC-011834, TC-011836, TC-011847..TC-011848, TC-011854..TC-011855, TC-011861..TC-011862, TC-011867..TC-011868, TC-011873..TC-011874, TC-011879..TC-011880, TC-011885..TC-011886 ([BR sheet](<eca_telecheck_debit_proprietary/Defect_Report.md>))<br>• `eds_ebt` - 8 TC / 0 TD: TC-023159..TC-023160, TC-023165..TC-023166, TC-023171..TC-023172, TC-023177..TC-023178 ([BR sheet](<eds_ebt/Defect_Report.md>))<br>• `esi_loyalty_canada_stored_value` - 1 TC / 0 TD: TC-008866 ([BR sheet](<esi_loyalty_canada_stored_value/Defect_Report.md>))<br>• `everywhere_gift_card_stored_value` - 1 TC / 0 TD: TC-009132 ([BR sheet](<everywhere_gift_card_stored_value/Defect_Report.md>))<br>• `first_data_standard_gift_card_stored_value` - 1 TC / 0 TD: TC-017600 ([BR sheet](<first_data_standard_gift_card_stored_value/Defect_Report.md>))<br>• `fleet_one_fleet` - 1 TC / 0 TD: TC-026006 ([BR sheet](<fleet_one_fleet/Defect_Report.md>))<br>• `fleetcor2_fleet` - 1 TC / 0 TD: TC-006530 ([BR sheet](<fleetcor2_fleet/Defect_Report.md>))<br>• `fleetcor_fleet` - 1 TC / 0 TD: TC-008396 ([BR sheet](<fleetcor_fleet/Defect_Report.md>))<br>• `gascard_fleet` - 1 TC / 0 TD: TC-021615 ([BR sheet](<gascard_fleet/Defect_Report.md>))<br>• `hrs_stored_value` - 1 TC / 0 TD: TC-016513 ([BR sheet](<hrs_stored_value/Defect_Report.md>))<br>• `hsbc_direct_proprietary` - 17 TC / 0 TD: TC-012241..TC-012242, TC-012244, TC-012255..TC-012256, TC-012262..TC-012263, TC-012269..TC-012270, TC-012275..TC-012276, TC-012281..TC-012282, TC-012287..TC-012288, TC-012293..TC-012294 ([BR sheet](<hsbc_direct_proprietary/Defect_Report.md>))<br>• `hsbc_paypoint_proprietary` - 17 TC / 0 TD: TC-018009..TC-018010, TC-018012, TC-018023..TC-018024, TC-018030..TC-018031, TC-018037..TC-018038, TC-018043..TC-018044, TC-018049..TC-018050, TC-018055..TC-018056, TC-018061..TC-018062 ([BR sheet](<hsbc_paypoint_proprietary/Defect_Report.md>))<br>• `incomm_stored_value` - 1 TC / 0 TD: TC-006733 ([BR sheet](<incomm_stored_value/Defect_Report.md>))<br>• `interlink_debit` - 12 TC / 0 TD: TC-016071..TC-016072, TC-016079..TC-016080, TC-016087..TC-016088, TC-016094..TC-016095, TC-016101..TC-016102, TC-016108..TC-016109 ([BR sheet](<interlink_debit/Defect_Report.md>))<br>• `jeanie_direct_debit` - 6 TC / 0 TD: TC-026208..TC-026209, TC-026215..TC-026216, TC-026222..TC-026223 ([BR sheet](<jeanie_direct_debit/Defect_Report.md>))<br>• `kentucky_ebt` - 8 TC / 0 TD: TC-022035..TC-022036, TC-022040..TC-022041, TC-022045..TC-022046, TC-022050..TC-022051 ([BR sheet](<kentucky_ebt/Defect_Report.md>))<br>• `lockheed_martin_ins_ebt` - 8 TC / 0 TD: TC-020479..TC-020480, TC-020485..TC-020486, TC-020491..TC-020492, TC-020497..TC-020498 ([BR sheet](<lockheed_martin_ins_ebt/Defect_Report.md>))<br>• `maestro_direct_debit` - 12 TC / 0 TD: TC-013553..TC-013554, TC-013561..TC-013562, TC-013569..TC-013570, TC-013576..TC-013577, TC-013583..TC-013584, TC-013590..TC-013591 ([BR sheet](<maestro_direct_debit/Defect_Report.md>))<br>• `mastercard_credit` - 22 TC / 0 TD: TC-001938, TC-001941, TC-001943, TC-001955, TC-001958, TC-001960, TC-001964..TC-001965, TC-001970..TC-001971, TC-001976..TC-001977, TC-001981..TC-001982, TC-001986..TC-001987, TC-001991..TC-001992, TC-001996..TC-001997, TC-002001..TC-002002 ([BR sheet](<mastercard_credit/Defect_Report.md>))<br>• `mastercard_fleet` - 1 TC / 0 TD: TC-002589 ([BR sheet](<mastercard_fleet/Defect_Report.md>))<br>• `moneris_canada_credit` - 17 TC / 0 TD: TC-005977, TC-005980, TC-005982, TC-005992..TC-005993, TC-005998..TC-005999, TC-006004..TC-006005, TC-006009..TC-006010, TC-006014..TC-006015, TC-006019..TC-006020, TC-006024..TC-006025 ([BR sheet](<moneris_canada_credit/Defect_Report.md>))<br>• `netspend_stored_value` - 1 TC / 0 TD: TC-008600 ([BR sheet](<netspend_stored_value/Defect_Report.md>))<br>• `nevada_ebt` - 8 TC / 0 TD: TC-021820..TC-021821, TC-021825..TC-021826, TC-021830..TC-021831, TC-021835..TC-021836 ([BR sheet](<nevada_ebt/Defect_Report.md>))<br>• `northeast_coalition_of_states_ebt` - 8 TC / 0 TD: TC-019924..TC-019925, TC-019930..TC-019931, TC-019936..TC-019937, TC-019942..TC-019943 ([BR sheet](<northeast_coalition_of_states_ebt/Defect_Report.md>))<br>• `nyce_debit` - 12 TC / 0 TD: TC-009595..TC-009596, TC-009603..TC-009604, TC-009611..TC-009612, TC-009618..TC-009619, TC-009625..TC-009626, TC-009632..TC-009633 ([BR sheet](<nyce_debit/Defect_Report.md>))<br>• `optis_omaha_cycle_debit` - 6 TC / 0 TD: TC-024344..TC-024345, TC-024351..TC-024352, TC-024358..TC-024359 ([BR sheet](<optis_omaha_cycle_debit/Defect_Report.md>))<br>• `optum_proprietary` - 17 TC / 0 TD: TC-026645..TC-026646, TC-026648, TC-026659..TC-026660, TC-026666..TC-026667, TC-026673..TC-026674, TC-026679..TC-026680, TC-026685..TC-026686, TC-026691..TC-026692, TC-026697..TC-026698 ([BR sheet](<optum_proprietary/Defect_Report.md>))<br>• `paypoint_stored_value` - 1 TC / 0 TD: TC-015475 ([BR sheet](<paypoint_stored_value/Defect_Report.md>))<br>• `pulse_debit` - 12 TC / 0 TD: TC-004359..TC-004360, TC-004367..TC-004368, TC-004375..TC-004376, TC-004382..TC-004383, TC-004389..TC-004390, TC-004396..TC-004397 ([BR sheet](<pulse_debit/Defect_Report.md>))<br>• `safeway_stored_value` - 1 TC / 0 TD: TC-007009 ([BR sheet](<safeway_stored_value/Defect_Report.md>))<br>• `shazam_debit` - 12 TC / 0 TD: TC-018668..TC-018669, TC-018676..TC-018677, TC-018684..TC-018685, TC-018691..TC-018692, TC-018698..TC-018699, TC-018705..TC-018706 ([BR sheet](<shazam_debit/Defect_Report.md>))<br>• `sinclair_proprietary` - 17 TC / 0 TD: TC-022373..TC-022374, TC-022376, TC-022386..TC-022387, TC-022392..TC-022393, TC-022398..TC-022399, TC-022403..TC-022404, TC-022408..TC-022409, TC-022413..TC-022414, TC-022418..TC-022419 ([BR sheet](<sinclair_proprietary/Defect_Report.md>))<br>• `southern_alliance_of_states_ebt` - 8 TC / 0 TD: TC-020294..TC-020295, TC-020300..TC-020301, TC-020306..TC-020307, TC-020312..TC-020313 ([BR sheet](<southern_alliance_of_states_ebt/Defect_Report.md>))<br>• `star_debit` - 12 TC / 0 TD: TC-005045..TC-005046, TC-005054..TC-005055, TC-005062..TC-005063, TC-005069..TC-005070, TC-005076..TC-005077, TC-005083..TC-005084 ([BR sheet](<star_debit/Defect_Report.md>))<br>• `stored_value_systems_stored_value` - 1 TC / 0 TD: TC-020995 ([BR sheet](<stored_value_systems_stored_value/Defect_Report.md>))<br>• `sun_oil_proprietary` - 17 TC / 0 TD: TC-011277..TC-011278, TC-011280, TC-011291..TC-011292, TC-011298..TC-011299, TC-011305..TC-011306, TC-011311..TC-011312, TC-011317..TC-011318, TC-011323..TC-011324, TC-011329..TC-011330 ([BR sheet](<sun_oil_proprietary/Defect_Report.md>))<br>• `texaco_proprietary` - 17 TC / 0 TD: TC-008095..TC-008096, TC-008098, TC-008109..TC-008110, TC-008116..TC-008117, TC-008123..TC-008124, TC-008129..TC-008130, TC-008135..TC-008136, TC-008141..TC-008142, TC-008147..TC-008148 ([BR sheet](<texaco_proprietary/Defect_Report.md>))<br>• `the_home_depot_gift_card_stored_value` - 1 TC / 0 TD: TC-017334 ([BR sheet](<the_home_depot_gift_card_stored_value/Defect_Report.md>))<br>• `transactive_ebt_illinois_ebt` - 8 TC / 0 TD: TC-019259..TC-019260, TC-019265..TC-019266, TC-019271..TC-019272, TC-019277..TC-019278 ([BR sheet](<transactive_ebt_illinois_ebt/Defect_Report.md>))<br>• `transactive_ebt_texas_ebt` - 8 TC / 0 TD: TC-017113..TC-017114, TC-017119..TC-017120, TC-017125..TC-017126, TC-017131..TC-017132 ([BR sheet](<transactive_ebt_texas_ebt/Defect_Report.md>))<br>• `unocal_corporation_proprietary` - 17 TC / 0 TD: TC-025714..TC-025715, TC-025717, TC-025728..TC-025729, TC-025735..TC-025736, TC-025742..TC-025743, TC-025748..TC-025749, TC-025754..TC-025755, TC-025760..TC-025761, TC-025766..TC-025767 ([BR sheet](<unocal_corporation_proprietary/Defect_Report.md>))<br>• `valero_fleet` - 1 TC / 0 TD: TC-003552 ([BR sheet](<valero_fleet/Defect_Report.md>))<br>• `valero_proprietary` - 17 TC / 0 TD: TC-003896..TC-003897, TC-003899, TC-003910..TC-003911, TC-003917..TC-003918, TC-003924..TC-003925, TC-003930..TC-003931, TC-003936..TC-003937, TC-003942..TC-003943, TC-003948..TC-003949 ([BR sheet](<valero_proprietary/Defect_Report.md>))<br>• `visa_credit` - 22 TC / 0 TD: TC-001224, TC-001227, TC-001229, TC-001241, TC-001244, TC-001246, TC-001250..TC-001251, TC-001256..TC-001257, TC-001262..TC-001263, TC-001267..TC-001268, TC-001272..TC-001273, TC-001277..TC-001278, TC-001282..TC-001283, TC-001287..TC-001288 ([BR sheet](<visa_credit/Defect_Report.md>))<br>• `voyager_fleet` - 1 TC / 0 TD: TC-025348 ([BR sheet](<voyager_fleet/Defect_Report.md>))<br>• `walmart_mdex_ebt` - 8 TC / 0 TD: TC-016743..TC-016744, TC-016749..TC-016750, TC-016755..TC-016756, TC-016761..TC-016762 ([BR sheet](<walmart_mdex_ebt/Defect_Report.md>))<br>• `wells_fargo_direct_debit` - 6 TC / 0 TD: TC-015181..TC-015182, TC-015188..TC-015189, TC-015195..TC-015196 ([BR sheet](<wells_fargo_direct_debit/Defect_Report.md>))<br>• `wells_fargo_paypoint_debit` - 6 TC / 0 TD: TC-014296..TC-014297, TC-014303..TC-014304, TC-014310..TC-014311 ([BR sheet](<wells_fargo_paypoint_debit/Defect_Report.md>))<br>• `western_states_ebt_association_ebt` - 8 TC / 0 TD: TC-020109..TC-020110, TC-020115..TC-020116, TC-020121..TC-020122, TC-020127..TC-020128 ([BR sheet](<western_states_ebt_association_ebt/Defect_Report.md>))<br>• `wex_iso_fleet` - 1 TC / 0 TD: TC-018283 ([BR sheet](<wex_iso_fleet/Defect_Report.md>))<br>• `wex_otr_fleet_fleet` - 1 TC / 0 TD: TC-022990 ([BR sheet](<wex_otr_fleet_fleet/Defect_Report.md>))<br>• `wright_express_fleet` - 1 TC / 0 TD: TC-021393 ([BR sheet](<wright_express_fleet/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test design defect**<br>(Test case design)<br>`D-DSN-002` · Low

</td>
<td align="left" valign="top">

**A step's declared message (request name or Appendix G transaction type name) must match the message and Transaction Type code sent for that step.**<br><br>**Why this is a defect:** 2026-5 Appendix G gives each Transaction Type code one name; a step labelled with another code's name misdescribes the request.<br><br>**Effect:** Readers and reports describe the step as a different transaction from the one sent.<br><br>**Fix:** Rename the step's message to the request name or the Appendix G name of the Transaction Type code actually sent.<br><br>**Review:** ❌ confirmed - The step label names a different transaction than the Transaction Type actually sent (Appendix G, pp.545-546).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.545 (G-1)**, Appendix G Valid Transaction Type Codes: "The Transaction Type code (one character) identifies the type of transaction being processed." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=545>)

</td>
<td align="left" valign="top">

**BR `american_express_credit`**<br>**Worked example - TC-000510** (BR1_TS21_TC3) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Merchandise Return, then Void of a Merchandise Return → approved*<br>**Test case design:** RETURN / EMV_CONTACT; step 1 return (Transaction Type 7, entry mode 05) → EMV Financial Transaction Request; step 2 void_return (Transaction Type U, entry mode 05) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/1):**

```jsonc
{
  "step": 2,
  "category": "VOID_RETURN",
  "category_label": "Void of a Merchandise Return",
  "role": "void_return",
  "message": "Purchase Reversal",  // ❌ ACTUAL "Purchase Reversal" → ✅ EXPECTED: Void of a Merchandise Return  [D-DSN-002]
  "code": "U",
  "prompt_code": null,
  "entry_code": "05",
  "of": 1,
  "links": "gen:RETURN>VOID_RETURN",
  "amount": null,
  "follow_on": true,
  "independent": false,
  "required_segments": [
    "100"
  ],
  "link_defs": [
    {
      "type": "carry_request_field",
      "element_name": "Sequence Number",
      "source_rule_id": "BR-84-9",
      "source_page": 84,
      "rule": "The Sequence Number must be the Sequence Number contained in the original transaction.",
      "source_rule_ids": [
        "BR-84-9",
        "BR-89-8",
        "BR-98-4",
        "BR-102-13"
      ],
      "from_step": 1
    },
    {
      "type": "carry_request_field",
      "element_name": "Terminal Identifier",
      "source_rule_id": "BR-40-5",
      "source_page": 40,
      "rule": "Plan v7 W2: a follow-on of the same transaction is sent by the same device as its original (stated for TOR p.40 'A TOR must be sent from the same device as the original financial transaction request'; applied to every follow-on for matching).",
      "source_rule_ids": [
        "BR-40-5",
        "BR-45-1"
      ],
      "from_step": 1
    },
    {
      "type": "amount_relation",
      "element_name": "Nonfuel Amount",
      "source_rule_id": "BR-84-6",
      "source_page": 84,
      "rule": "Plan v7 W2: p.84 'The amount in a Reversal (Void) request must be the amount approved in the original transaction response' (full approval: equal to the original requested amount).",
      "relation": "equal",
      "source_rule_ids": [
        "BR-84-6",
        "BR-89-7",
        "BR-98-2",
        "BR-102-7"
      ],
      "from_step": 1
    }
  ],
  "settings": {},
  "execution": [],
  "harness": null,
  "harness_directive": null,
  "generated_tables": {},
  "response_tables": [],
  "outcome_profile": null,
  "unmatched_reference": null,
  "requires_prior_outcome": "any",
  "prior_outcome_basis": null,
  "subtype": null,
  "context": null,
  "element_parts": null,
  "expect": {
    "tier": "ASSERT",
    "page": 403,
    "response_code": "0",
    "note": "the operation's applicable approved Response Code"
  }
}
```

<br>**Step 1 - return - EMV Financial Transaction Request** ([TD-TC-000510.step1.return.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/american_express_credit/test_data/TD-TC-000510.step1.return.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "120",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "7",
        "CardType": "020"
      },
      "AccountNumber": "346065973434612",
      "CardDiscretionaryBlockData": "301120129721085",
      "EncryptedPINBlockData": "DA8B6E5801421F64B347AE31D8E88F0320BF",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "005101",
      "ApprovalNumber": "EKAM7W",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "042",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0202",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "290",
      "EMVChipData": "01435F2A0208405F340101820258008406A00000002501950580000080009A032601269C01099F02060000000015039F03060000000000019F0606A000000025019F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26081F46D68F08CFA9449F2701809F3303E0F0C89F34035E03029F3501229F36025E2F9F37043C41CC5A9F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

<br>**Step 2 - void_return - Financial Transaction Request** ([TD-TC-000510.step2.void-return.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/american_express_credit/test_data/TD-TC-000510.step2.void-return.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "120",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "U",
        "CardType": "020"
      },
      "AccountNumber": "346065973434612",
      "CardDiscretionaryBlockData": "301120129721085",
      "EncryptedPINBlockData": "95C57A365CD757B6CF41BE91693E03BB02DF",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "005101",
      "ApprovalNumber": "BB2T4D",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

**What is wrong:** `/tx_legs/1/message`<br>• **Actual** = `Purchase Reversal` ❌<br>• **Expected** = Void of a Merchandise Return ✅<br>• **Corrected value** = `Void of a Merchandise Return`<br>• **Note**: label names Appendix G code(s) 8 but the request sends U<br><br>**Check by hand:** [test_cases.jsonl](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/american_express_credit/test_cases/test_cases.jsonl>) → `/tx_legs/1/message` → [PDF p.545](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=545>)

</td>
</tr>
</tbody>
</table>

---

## Defect 26: ATL105 quote not found on the cited 2026-5 page

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Test cases / test data included</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Description</th>
<th align="left" valign="top">Example test data</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

26

</td>
<td align="left" valign="top">

**Unique - voyager_fleet; 278 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 278 · `needs_client_input` 278 · `requires_review` 278<br>• `voyager_fleet` - 278 TC / 0 TD: **TC-025009**, TC-025012..TC-025020, TC-025023, TC-025025..TC-025033, TC-025036, TC-025039..TC-025046, TC-025048, TC-025050..TC-025057, TC-025059..TC-025060, TC-025063..TC-025072, TC-025074..TC-025083, TC-025085..TC-025094, TC-025096..TC-025099, TC-025101..TC-025102, TC-025107..TC-025112, TC-025116..TC-025127, TC-025129, TC-025131, TC-025133..TC-025139, TC-025141..TC-025144, TC-025146..TC-025147, TC-025152..TC-025155, TC-025159..TC-025168, TC-025170, TC-025172, TC-025174..TC-025175, TC-025177..TC-025180, TC-025182..TC-025183, TC-025188..TC-025191, TC-025194..TC-025201, TC-025203, TC-025205, TC-025207..TC-025208, TC-025210..TC-025213, TC-025215..TC-025216, TC-025221..TC-025224, TC-025227..TC-025234, TC-025236..TC-025238, TC-025240..TC-025241, TC-025243..TC-025246, TC-025248..TC-025249, TC-025254..TC-025257, TC-025260..TC-025268, TC-025270..TC-025272, TC-025274..TC-025275, TC-025277..TC-025280, TC-025282..TC-025283, TC-025288..TC-025291, TC-025294..TC-025301, TC-025303..TC-025305, TC-025307..TC-025308, TC-025310..TC-025313, TC-025315..TC-025316, TC-025321..TC-025324, TC-025327..TC-025335, TC-025337..TC-025339, TC-025341..TC-025346, TC-025348..TC-025353, TC-025355..TC-025358, TC-025360..TC-025379, TC-025388 ([BR sheet](<voyager_fleet/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test design defect**<br>(Specification citation)<br>`D-CIT-001` · Low

</td>
<td align="left" valign="top">

**A quote a test case attributes to ATL105 must appear verbatim on the cited 2026-5 page.**<br><br>**Why this is a defect:** Traceability requires every quoted requirement to be the exact 2026-5 text at the cited page.<br><br>**Effect:** Reviewers cannot confirm the requirement behind the test; a wrong page or reworded text may hide a changed requirement.<br><br>**Fix:** Replace the quote with the exact 2026-5 text or correct the cited page.<br><br>**Review:** ❌ confirmed - The test case's ATL105 citation is not found word for word on the cited 2026-5 page.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.341 (13-1)**, 13. Data Element Descriptions: "This chapter describes each data element in the messages described in chapter 11" ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=341>)

</td>
<td align="left" valign="top">

**BR `voyager_fleet`**<br>**Worked example - TC-025009** (BR94_TS1_TC2) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Voyager Fleet MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Test case record (test_cases.jsonl → /spec_basis/1):**

```jsonc
{
  "source_id": null,
  "page": 513,
  "quote": "94 Voyager Fleet",  // ❌ ACTUAL "94 Voyager Fleet" → ✅ EXPECTED: verbatim 2026-5 text on p.513  [D-CIT-001]
  "pair": "program-network"
}
```

<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-025009.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/voyager_fleet/test_data/TD-TC-025009.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "05",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "060"
      },
      "AccountNumber": "801689319221133780421296",
      "CardDiscretionaryBlockData": "082266676442999608547718961340489870511124626928309",
      "EncryptedPINBlockData": "ED255128A015D677A5A6BC1E29342F1CC2CB",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "250091",
      "ApprovalNumber": "RB51C5",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "4407918630",
      "JobNumber": "5085317237",
      "DriverIdentificationNumber": "0076647387",
      "FleetEmployeeNumber": "0630813595",
      "License": "3820823143",
      "JobID": "074207575785",
      "Department": "276313572971",
      "CustomerData": "290611596410",
      "UserID": "103444230976",
      "VehicleID": "14196971",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "042",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "1168",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "025",
      "EMVChipDataLength": "266",
      "EMVChipData": "01315F2A02000082020000840700000000000000950500000000009A030000009C01009F02060000000000009F03060000000000009F100800000000000000009F1A0200009F1E0800000000000000009F260800000000000000009F2701009F33030000009F34030000009F3501009F360200009F3704000000009F41030000009F530100",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "984",
      "EMVAdditionalInformation": "0II97ABC6M2TSS53096IWAQKB3Y4578I8VLN20YOB4GC780QFASCJEW27WSHPZT8PDLU4RCXE6D4END4UQW3XIJ4AXRXAPN47RG0OJMIFK1J6JTLM0IXT8PNW8MWNEPO5C3V59T2UX8BMJQL1AH3GBO5Y4IOW5P17JH626PF1SZS9DF8MBRTIADPLMTMK7BJEH4QDBL397QQV9MWN6EXK4OWJCR6JKHSNLGQXZFPLOYH7SAGMF3H6SXROX7TMQLRPU4H25HPGPLNAN1YDHQJISGFRKC7YWTRGLT0MD1Y0AR3KQGYTX9NWEWS4X16SFI7UN2XI9ZRI93A6F8DS30WD7L4D86QHCCKXVKUFBUIB4YZA9RTHY4SIN94GYTW70IFKDL8C13N3Q96NYT73CHTLK4H6DFFID9HJJI4AD2P06Z5K269KDOWIZZAOMUBJRZSZYEKADV9P4SG31GTCBXN3P3BTJOMJKVERLU11DZCDXITIUTLEMI730M8J3IQ7LPBKBAYD0TIWO68UHCGWC0RNRRCQ642J0CQLNFVVV8PU42KAABAOL3SI80PC33W06EBIUZ4MNTNPMLY66K3SIEMOX4NU61P13J00K2X1OGRSJ6LZOKQNZ61TJ5DAOUEKHFFAV9HGWMEDG0IMR2400S9NDZGV0SJXI2JBPJ2TH9RPHDFWQ0CJTG2BDPTYIEDC3LMD0PKV147XGEBVUSI293KSMNQUYOMQ1ZTO5GSC0FY78X1BKESWXDHUDH6PTFD4VBQQRWDIQ2N79WSPALXFTWEC210753OWPLHTLCIUMWHZSKKAI4BLQWEGTU070ANMJRHTRCKQ3UX1KSQYYIK1SSDOD5AS90EE26BEOO0VPHINUBK9XF1H96WM7NHQKKFROM6QWJZ9XDDRRI5BQ8DJK5CPOYRZ41Y7Y7N1Y4UX7KPG9RH6VPZDZ5DNQP37X5DY9AY94FEE1JDFNMQADMI0SMGW8H1"
    }
  }
}
```

**What is wrong:** `/spec_basis/1/quote`<br>• **Actual** = `94 Voyager Fleet` ❌<br>• **Expected** = verbatim 2026-5 text on p.513 ✅<br>• **Note**: not found in 2026-5<br><br>**Check by hand:** [test_cases.jsonl](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/voyager_fleet/test_cases/test_cases.jsonl>) → `/spec_basis/1/quote` → [PDF p.341](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=341>)

</td>
</tr>
</tbody>
</table>

---

## Defect 27: Track 2 data is longer than 37 characters

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Test cases / test data included</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Description</th>
<th align="left" valign="top">Example test data</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

27

</td>
<td align="left" valign="top">

**76 of 99 BRs; 7,361 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 7,361 · `needs_client_input` 4,700 · `requires_review` 7,275 · `blocked_verification` 276<br>• `a_toda_hora_banco_popular_debit` - 122 TC / 186 TD: TC-012326..TC-012328, TC-012330..TC-012334, TC-012336..TC-012337, TC-012344..TC-012362, TC-012365, TC-012367..TC-012373, TC-012375..TC-012379, TC-012381..TC-012382, TC-012389..TC-012404, TC-012406..TC-012407, TC-012409, TC-012450..TC-012466, TC-012468..TC-012485, TC-012504..TC-012509, TC-012511..TC-012517, TC-012525..TC-012528, TC-012530..TC-012534, TC-012542..TC-012543 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/a_toda_hora_banco_popular_debit/Defect_Report.md>))<br>• `a_toda_hora_banco_popular_ebt` - 75 TC / 105 TD: TC-012621..TC-012622, TC-012624..TC-012626, TC-012628..TC-012629, TC-012633..TC-012637, TC-012639..TC-012651, TC-012654, TC-012656..TC-012663, TC-012665..TC-012667, TC-012669..TC-012670, TC-012674..TC-012677, TC-012679..TC-012689, TC-012691..TC-012692, TC-012694, TC-012763..TC-012767, TC-012769..TC-012774, TC-012787..TC-012789, TC-012791..TC-012794 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/a_toda_hora_banco_popular_ebt/Defect_Report.md>))<br>• `a_toda_hora_global_debit` - 122 TC / 186 TD: TC-019300..TC-019302, TC-019304..TC-019308, TC-019310..TC-019311, TC-019318..TC-019336, TC-019339, TC-019341..TC-019347, TC-019349..TC-019353, TC-019355..TC-019356, TC-019363..TC-019378, TC-019380..TC-019381, TC-019383, TC-019424..TC-019440, TC-019442..TC-019459, TC-019478..TC-019483, TC-019485..TC-019491, TC-019499..TC-019502, TC-019504..TC-019508, TC-019516..TC-019517 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/a_toda_hora_global_debit/Defect_Report.md>))<br>• `a_toda_hora_global_ebt` - 75 TC / 105 TD: TC-019595..TC-019596, TC-019598..TC-019600, TC-019602..TC-019603, TC-019607..TC-019611, TC-019613..TC-019625, TC-019628, TC-019630..TC-019637, TC-019639..TC-019641, TC-019643..TC-019644, TC-019648..TC-019651, TC-019653..TC-019663, TC-019665..TC-019666, TC-019668, TC-019737..TC-019741, TC-019743..TC-019748, TC-019761..TC-019763, TC-019765..TC-019768 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/a_toda_hora_global_ebt/Defect_Report.md>))<br>• `accel_debit` - 173 TC / 269 TD: TC-007189..TC-007191, TC-007193..TC-007197, TC-007199..TC-007200, TC-007207..TC-007222, TC-007225, TC-007227..TC-007230, TC-007232..TC-007236, TC-007238..TC-007239, TC-007246..TC-007261, TC-007263..TC-007264, TC-007266..TC-007269, TC-007271..TC-007275, TC-007277..TC-007278, TC-007285..TC-007300, TC-007302..TC-007303, TC-007305, TC-007428..TC-007444, TC-007446..TC-007481, TC-007517..TC-007522, TC-007524..TC-007537, TC-007558..TC-007561, TC-007563..TC-007572 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/accel_debit/Defect_Report.md>))<br>• `acormida_bp_paypoint_fleet` - 85 TC / 112 TD: TC-010085..TC-010086, TC-010088..TC-010091, TC-010093..TC-010094, TC-010100..TC-010104, TC-010107..TC-010113, TC-010117, TC-010119..TC-010127, TC-010129..TC-010132, TC-010134..TC-010135, TC-010140..TC-010143, TC-010146..TC-010150, TC-010153..TC-010154, TC-010156, TC-010222..TC-010230, TC-010232, TC-010234..TC-010244, TC-010268..TC-010272, TC-010274..TC-010280, TC-010293..TC-010294, TC-010296..TC-010297 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/acormida_bp_paypoint_fleet/Defect_Report.md>))<br>• `acs_direct_ebt` - 75 TC / 105 TD: TC-022446..TC-022447, TC-022449..TC-022451, TC-022453..TC-022454, TC-022458..TC-022462, TC-022464..TC-022476, TC-022479, TC-022481..TC-022488, TC-022490..TC-022492, TC-022494..TC-022495, TC-022499..TC-022502, TC-022504..TC-022514, TC-022516..TC-022517, TC-022519, TC-022588..TC-022592, TC-022594..TC-022599, TC-022612..TC-022614, TC-022616..TC-022619 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/acs_direct_ebt/Defect_Report.md>))<br>• `acs_wic_ebt` - 92 TC / 148 TD: TC-023200, TC-023202..TC-023204, TC-023206..TC-023207, TC-023211..TC-023227, TC-023230, TC-023232..TC-023236, TC-023238..TC-023240, TC-023242..TC-023243, TC-023247..TC-023260, TC-023262..TC-023263, TC-023265, TC-023327..TC-023339, TC-023341..TC-023354, TC-023383..TC-023386, TC-023388..TC-023392, TC-023403..TC-023404, TC-023406..TC-023408 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/acs_wic_ebt/Defect_Report.md>))<br>• `alliance_data_systems_proprietary` - 92 TC / 136 TD: TC-024666..TC-024667, TC-024669..TC-024671, TC-024673..TC-024674, TC-024678..TC-024693, TC-024697, TC-024699..TC-024703, TC-024705..TC-024707, TC-024709..TC-024710, TC-024714..TC-024726, TC-024729..TC-024730, TC-024732, TC-024867..TC-024876, TC-024878..TC-024888, TC-024932..TC-024933, TC-024950..TC-024954, TC-024956..TC-024961, TC-024980..TC-024983, TC-024986..TC-024989 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/alliance_data_systems_proprietary/Defect_Report.md>))<br>• `bank_of_america_deluxe_ebt` - 75 TC / 105 TD: TC-016784..TC-016785, TC-016787..TC-016789, TC-016791..TC-016792, TC-016796..TC-016800, TC-016802..TC-016814, TC-016817, TC-016819..TC-016826, TC-016828..TC-016830, TC-016832..TC-016833, TC-016837..TC-016840, TC-016842..TC-016852, TC-016854..TC-016855, TC-016857, TC-016926..TC-016930, TC-016932..TC-016937, TC-016950..TC-016952, TC-016954..TC-016957 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/bank_of_america_deluxe_ebt/Defect_Report.md>))<br>• `bank_of_america_direct_debit` - 122 TC / 186 TD: TC-014410..TC-014412, TC-014414..TC-014418, TC-014420..TC-014421, TC-014428..TC-014446, TC-014449, TC-014451..TC-014457, TC-014459..TC-014463, TC-014465..TC-014466, TC-014473..TC-014488, TC-014490..TC-014491, TC-014493, TC-014534..TC-014550, TC-014552..TC-014569, TC-014588..TC-014593, TC-014595..TC-014601, TC-014609..TC-014612, TC-014614..TC-014618, TC-014626..TC-014627 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/bank_of_america_direct_debit/Defect_Report.md>))<br>• `bank_of_america_paypoint_debit` - 122 TC / 186 TD: TC-013820..TC-013822, TC-013824..TC-013828, TC-013830..TC-013831, TC-013838..TC-013856, TC-013859, TC-013861..TC-013867, TC-013869..TC-013873, TC-013875..TC-013876, TC-013883..TC-013898, TC-013900..TC-013901, TC-013903, TC-013944..TC-013960, TC-013962..TC-013979, TC-013998..TC-014003, TC-014005..TC-014011, TC-014019..TC-014022, TC-014024..TC-014028, TC-014036..TC-014037 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/bank_of_america_paypoint_debit/Defect_Report.md>))<br>• `buycheck_check` - 55 TC / 67 TD: TC-022631, TC-022633..TC-022635, TC-022637..TC-022638, TC-022643..TC-022651, TC-022655, TC-022657..TC-022666, TC-022668..TC-022670, TC-022672..TC-022673, TC-022678..TC-022683, TC-022686..TC-022687, TC-022689, TC-022740..TC-022746, TC-022748..TC-022755 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/buycheck_check/Defect_Report.md>))<br>• `buypass_fleet` - 79 TC / 106 TD: TC-006140, TC-006142..TC-006145, TC-006147..TC-006148, TC-006154..TC-006158, TC-006161..TC-006167, TC-006171, TC-006173..TC-006180, TC-006182..TC-006185, TC-006187..TC-006188, TC-006193..TC-006196, TC-006199..TC-006203, TC-006206..TC-006207, TC-006209, TC-006273..TC-006280, TC-006282, TC-006284..TC-006293, TC-006315..TC-006318, TC-006320..TC-006325, TC-006336..TC-006337, TC-006339..TC-006340 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/buypass_fleet/Defect_Report.md>))<br>• `car_care_proprietary` - 84 TC / 128 TD: TC-012869, TC-012871..TC-012873, TC-012875..TC-012876, TC-012880..TC-012895, TC-012899, TC-012901..TC-012904, TC-012906..TC-012908, TC-012910..TC-012911, TC-012915..TC-012927, TC-012930..TC-012931, TC-012933, TC-013062..TC-013070, TC-013072..TC-013081, TC-013121..TC-013122, TC-013137..TC-013140, TC-013142..TC-013146, TC-013162..TC-013164, TC-013167..TC-013169 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/car_care_proprietary/Defect_Report.md>))<br>• `cardlock_bp_paypoint_fleet` - 85 TC / 112 TD: TC-009872..TC-009873, TC-009875..TC-009878, TC-009880..TC-009881, TC-009887..TC-009891, TC-009894..TC-009900, TC-009904, TC-009906..TC-009914, TC-009916..TC-009919, TC-009921..TC-009922, TC-009927..TC-009930, TC-009933..TC-009937, TC-009940..TC-009941, TC-009943, TC-010009..TC-010017, TC-010019, TC-010021..TC-010031, TC-010055..TC-010059, TC-010061..TC-010067, TC-010080..TC-010081, TC-010083..TC-010084 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/cardlock_bp_paypoint_fleet/Defect_Report.md>))<br>• `certegy_check` - 9 TC / 11 TD: TC-005335, TC-005342..TC-005344, TC-005367, TC-005427..TC-005428, TC-005435..TC-005436 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/certegy_check/Defect_Report.md>))<br>• `citi_proprietary` - 92 TC / 136 TD: TC-010363..TC-010364, TC-010366..TC-010368, TC-010370..TC-010371, TC-010375..TC-010390, TC-010394, TC-010396..TC-010400, TC-010402..TC-010404, TC-010406..TC-010407, TC-010411..TC-010423, TC-010426..TC-010427, TC-010429, TC-010564..TC-010573, TC-010575..TC-010585, TC-010629..TC-010630, TC-010647..TC-010651, TC-010653..TC-010658, TC-010677..TC-010680, TC-010683..TC-010686 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/citi_proprietary/Defect_Report.md>))<br>• `comdata_corporation_proprietary` - 92 TC / 136 TD: TC-023820..TC-023821, TC-023823..TC-023825, TC-023827..TC-023828, TC-023832..TC-023847, TC-023851, TC-023853..TC-023857, TC-023859..TC-023861, TC-023863..TC-023864, TC-023868..TC-023880, TC-023883..TC-023884, TC-023886, TC-024021..TC-024030, TC-024032..TC-024042, TC-024086..TC-024087, TC-024104..TC-024108, TC-024110..TC-024115, TC-024134..TC-024137, TC-024140..TC-024143 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/comdata_corporation_proprietary/Defect_Report.md>))<br>• `comdata_fleet_fleet` - 1 TC / 1 TD: TC-010952 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/comdata_fleet_fleet/Defect_Report.md>))<br>• `connectpay_debit` - 122 TC / 186 TD: TC-014705..TC-014707, TC-014709..TC-014713, TC-014715..TC-014716, TC-014723..TC-014741, TC-014744, TC-014746..TC-014752, TC-014754..TC-014758, TC-014760..TC-014761, TC-014768..TC-014783, TC-014785..TC-014786, TC-014788, TC-014829..TC-014845, TC-014847..TC-014864, TC-014883..TC-014888, TC-014890..TC-014896, TC-014904..TC-014907, TC-014909..TC-014913, TC-014921..TC-014922 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/connectpay_debit/Defect_Report.md>))<br>• `credit_union_24_fid_debit` - 122 TC / 186 TD: TC-020520..TC-020522, TC-020524..TC-020528, TC-020530..TC-020531, TC-020538..TC-020556, TC-020559, TC-020561..TC-020567, TC-020569..TC-020573, TC-020575..TC-020576, TC-020583..TC-020598, TC-020600..TC-020601, TC-020603, TC-020644..TC-020660, TC-020662..TC-020679, TC-020698..TC-020703, TC-020705..TC-020711, TC-020719..TC-020722, TC-020724..TC-020728, TC-020736..TC-020737 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/credit_union_24_fid_debit/Defect_Report.md>))<br>• `deluxe_ebt` - 75 TC / 105 TD: TC-018930..TC-018931, TC-018933..TC-018935, TC-018937..TC-018938, TC-018942..TC-018946, TC-018948..TC-018960, TC-018963, TC-018965..TC-018972, TC-018974..TC-018976, TC-018978..TC-018979, TC-018983..TC-018986, TC-018988..TC-018998, TC-019000..TC-019001, TC-019003, TC-019072..TC-019076, TC-019078..TC-019083, TC-019096..TC-019098, TC-019100..TC-019103 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/deluxe_ebt/Defect_Report.md>))<br>• `eca_telecheck_debit_proprietary` - 92 TC / 136 TD: TC-011575..TC-011576, TC-011578..TC-011580, TC-011582..TC-011583, TC-011587..TC-011602, TC-011606, TC-011608..TC-011612, TC-011614..TC-011616, TC-011618..TC-011619, TC-011623..TC-011635, TC-011638..TC-011639, TC-011641, TC-011776..TC-011785, TC-011787..TC-011797, TC-011841..TC-011842, TC-011859..TC-011863, TC-011865..TC-011870, TC-011889..TC-011892, TC-011895..TC-011898 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/eca_telecheck_debit_proprietary/Defect_Report.md>))<br>• `eca_telecheck_service_check` - 56 TC / 68 TD: TC-005455, TC-005457..TC-005459, TC-005461..TC-005462, TC-005467..TC-005470, TC-005473..TC-005477, TC-005481, TC-005483..TC-005492, TC-005494..TC-005496, TC-005498..TC-005499, TC-005504..TC-005506, TC-005509..TC-005511, TC-005514..TC-005515, TC-005517, TC-005571..TC-005577, TC-005579..TC-005586, TC-005604 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/eca_telecheck_service_check/Defect_Report.md>))<br>• `eds_ebt` - 75 TC / 105 TD: TC-023015..TC-023016, TC-023018..TC-023020, TC-023022..TC-023023, TC-023027..TC-023031, TC-023033..TC-023045, TC-023048, TC-023050..TC-023057, TC-023059..TC-023061, TC-023063..TC-023064, TC-023068..TC-023071, TC-023073..TC-023083, TC-023085..TC-023086, TC-023088, TC-023157..TC-023161, TC-023163..TC-023168, TC-023181..TC-023183, TC-023185..TC-023188 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/eds_ebt/Defect_Report.md>))<br>• `esi_loyalty_canada_stored_value` - 112 TC / 161 TD: TC-008686..TC-008695, TC-008697..TC-008706, TC-008708, TC-008731, TC-008733..TC-008735, TC-008737..TC-008738, TC-008742..TC-008758, TC-008760, TC-008762, TC-008764..TC-008768, TC-008770..TC-008772, TC-008774..TC-008775, TC-008779..TC-008792, TC-008794..TC-008796, TC-008798, TC-008863..TC-008864, TC-008866..TC-008869, TC-008876..TC-008877, TC-008879..TC-008881, TC-008888..TC-008889, TC-008891..TC-008893, TC-008900..TC-008901, TC-008903..TC-008905, TC-008912..TC-008913, TC-008915..TC-008917, TC-008924..TC-008925, TC-008927..TC-008929, TC-008936..TC-008937, TC-008939..TC-008941, TC-008950..TC-008951 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/esi_loyalty_canada_stored_value/Defect_Report.md>))<br>• `everywhere_gift_card_stored_value` - 112 TC / 161 TD: TC-008952..TC-008961, TC-008963..TC-008972, TC-008974, TC-008997, TC-008999..TC-009001, TC-009003..TC-009004, TC-009008..TC-009024, TC-009026, TC-009028, TC-009030..TC-009034, TC-009036..TC-009038, TC-009040..TC-009041, TC-009045..TC-009058, TC-009060..TC-009062, TC-009064, TC-009129..TC-009130, TC-009132..TC-009135, TC-009142..TC-009143, TC-009145..TC-009147, TC-009154..TC-009155, TC-009157..TC-009159, TC-009166..TC-009167, TC-009169..TC-009171, TC-009178..TC-009179, TC-009181..TC-009183, TC-009190..TC-009191, TC-009193..TC-009195, TC-009202..TC-009203, TC-009205..TC-009207, TC-009216..TC-009217 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/everywhere_gift_card_stored_value/Defect_Report.md>))<br>• `first_data_standard_gift_card_stored_value` - 112 TC / 161 TD: TC-017420..TC-017429, TC-017431..TC-017440, TC-017442, TC-017465, TC-017467..TC-017469, TC-017471..TC-017472, TC-017476..TC-017492, TC-017494, TC-017496, TC-017498..TC-017502, TC-017504..TC-017506, TC-017508..TC-017509, TC-017513..TC-017526, TC-017528..TC-017530, TC-017532, TC-017597..TC-017598, TC-017600..TC-017603, TC-017610..TC-017611, TC-017613..TC-017615, TC-017622..TC-017623, TC-017625..TC-017627, TC-017634..TC-017635, TC-017637..TC-017639, TC-017646..TC-017647, TC-017649..TC-017651, TC-017658..TC-017659, TC-017661..TC-017663, TC-017670..TC-017671, TC-017673..TC-017675, TC-017684..TC-017685 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/first_data_standard_gift_card_stored_value/Defect_Report.md>))<br>• `fleet_one_fleet` - 92 TC / 141 TD: TC-025799, TC-025801..TC-025804, TC-025806..TC-025807, TC-025813..TC-025817, TC-025820..TC-025832, TC-025836, TC-025838..TC-025844, TC-025846..TC-025849, TC-025851..TC-025852, TC-025857..TC-025860, TC-025863..TC-025873, TC-025876..TC-025877, TC-025879, TC-025955..TC-025963, TC-025965, TC-025967..TC-025977, TC-026001..TC-026004, TC-026006..TC-026011, TC-026022..TC-026023, TC-026025..TC-026026 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/fleet_one_fleet/Defect_Report.md>))<br>• `fleetcor2_fleet` - 85 TC / 112 TD: TC-006341..TC-006342, TC-006344..TC-006347, TC-006349..TC-006350, TC-006356..TC-006360, TC-006363..TC-006369, TC-006373, TC-006375..TC-006383, TC-006385..TC-006388, TC-006390..TC-006391, TC-006396..TC-006399, TC-006402..TC-006406, TC-006409..TC-006410, TC-006412, TC-006478..TC-006486, TC-006488, TC-006490..TC-006500, TC-006524..TC-006528, TC-006530..TC-006536, TC-006549..TC-006550, TC-006552..TC-006553 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/fleetcor2_fleet/Defect_Report.md>))<br>• `fleetcor_fleet` - 98 TC / 147 TD: TC-008180..TC-008181, TC-008183..TC-008186, TC-008188..TC-008189, TC-008195..TC-008199, TC-008202..TC-008214, TC-008218, TC-008220..TC-008227, TC-008229..TC-008232, TC-008234..TC-008235, TC-008240..TC-008243, TC-008246..TC-008256, TC-008259..TC-008260, TC-008262, TC-008340..TC-008349, TC-008351, TC-008353..TC-008364, TC-008390..TC-008394, TC-008396..TC-008402, TC-008415..TC-008416, TC-008418..TC-008419 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/fleetcor_fleet/Defect_Report.md>))<br>• `gascard_fleet` - 79 TC / 106 TD: TC-021435, TC-021437..TC-021440, TC-021442..TC-021443, TC-021449..TC-021453, TC-021456..TC-021462, TC-021466, TC-021468..TC-021475, TC-021477..TC-021480, TC-021482..TC-021483, TC-021488..TC-021491, TC-021494..TC-021498, TC-021501..TC-021502, TC-021504, TC-021568..TC-021575, TC-021577, TC-021579..TC-021588, TC-021610..TC-021613, TC-021615..TC-021620, TC-021631..TC-021632, TC-021634..TC-021635 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/gascard_fleet/Defect_Report.md>))<br>• `hrs_stored_value` - 112 TC / 161 TD: TC-016333..TC-016342, TC-016344..TC-016353, TC-016355, TC-016378, TC-016380..TC-016382, TC-016384..TC-016385, TC-016389..TC-016405, TC-016407, TC-016409, TC-016411..TC-016415, TC-016417..TC-016419, TC-016421..TC-016422, TC-016426..TC-016439, TC-016441..TC-016443, TC-016445, TC-016510..TC-016511, TC-016513..TC-016516, TC-016523..TC-016524, TC-016526..TC-016528, TC-016535..TC-016536, TC-016538..TC-016540, TC-016547..TC-016548, TC-016550..TC-016552, TC-016559..TC-016560, TC-016562..TC-016564, TC-016571..TC-016572, TC-016574..TC-016576, TC-016583..TC-016584, TC-016586..TC-016588, TC-016597..TC-016598 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/hrs_stored_value/Defect_Report.md>))<br>• `hsbc_direct_proprietary` - 92 TC / 136 TD: TC-011983..TC-011984, TC-011986..TC-011988, TC-011990..TC-011991, TC-011995..TC-012010, TC-012014, TC-012016..TC-012020, TC-012022..TC-012024, TC-012026..TC-012027, TC-012031..TC-012043, TC-012046..TC-012047, TC-012049, TC-012184..TC-012193, TC-012195..TC-012205, TC-012249..TC-012250, TC-012267..TC-012271, TC-012273..TC-012278, TC-012297..TC-012300, TC-012303..TC-012306 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/hsbc_direct_proprietary/Defect_Report.md>))<br>• `hsbc_paypoint_proprietary` - 92 TC / 136 TD: TC-017751..TC-017752, TC-017754..TC-017756, TC-017758..TC-017759, TC-017763..TC-017778, TC-017782, TC-017784..TC-017788, TC-017790..TC-017792, TC-017794..TC-017795, TC-017799..TC-017811, TC-017814..TC-017815, TC-017817, TC-017952..TC-017961, TC-017963..TC-017973, TC-018017..TC-018018, TC-018035..TC-018039, TC-018041..TC-018046, TC-018065..TC-018068, TC-018071..TC-018074 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/hsbc_paypoint_proprietary/Defect_Report.md>))<br>• `incomm_stored_value` - 116 TC / 165 TD: TC-006554..TC-006563, TC-006565..TC-006574, TC-006576, TC-006599, TC-006601..TC-006603, TC-006605..TC-006606, TC-006610..TC-006626, TC-006628, TC-006630, TC-006632..TC-006635, TC-006637..TC-006639, TC-006641..TC-006642, TC-006646..TC-006659, TC-006661..TC-006663, TC-006665, TC-006730..TC-006731, TC-006733..TC-006736, TC-006743..TC-006744, TC-006746..TC-006748, TC-006755..TC-006760, TC-006767..TC-006768, TC-006770..TC-006772, TC-006779..TC-006780, TC-006782..TC-006784, TC-006791..TC-006792, TC-006794..TC-006796, TC-006803..TC-006804, TC-006806..TC-006808, TC-006815..TC-006816, TC-006818..TC-006820, TC-006828 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/incomm_stored_value/Defect_Report.md>))<br>• `interlink_debit` - 177 TC / 273 TD: **TC-015830**, TC-015791..TC-015793, TC-015795..TC-015799, TC-015801..TC-015802, TC-015809..TC-015824, TC-015827, TC-015829..TC-015832, TC-015834..TC-015838, TC-015840..TC-015841, TC-015848..TC-015863, TC-015865..TC-015866, TC-015868..TC-015871, TC-015873..TC-015877, TC-015879..TC-015880, TC-015887..TC-015902, TC-015904..TC-015905, TC-015907, TC-015992..TC-016009, TC-016011..TC-016048, TC-016084..TC-016089, TC-016091..TC-016104, TC-016124..TC-016127, TC-016129..TC-016138, TC-016145 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/interlink_debit/Defect_Report.md>))<br>• `jeanie_direct_debit` - 122 TC / 186 TD: TC-026027..TC-026029, TC-026031..TC-026035, TC-026037..TC-026038, TC-026045..TC-026063, TC-026066, TC-026068..TC-026074, TC-026076..TC-026080, TC-026082..TC-026083, TC-026090..TC-026105, TC-026107..TC-026108, TC-026110, TC-026151..TC-026167, TC-026169..TC-026186, TC-026205..TC-026210, TC-026212..TC-026218, TC-026226..TC-026229, TC-026231..TC-026235, TC-026243..TC-026244 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/jeanie_direct_debit/Defect_Report.md>))<br>• `kentucky_ebt` - 92 TC / 148 TD: TC-021851, TC-021853..TC-021855, TC-021857..TC-021858, TC-021862..TC-021878, TC-021881, TC-021883..TC-021887, TC-021889..TC-021891, TC-021893..TC-021894, TC-021898..TC-021911, TC-021913..TC-021914, TC-021916, TC-021978..TC-021990, TC-021992..TC-022005, TC-022034..TC-022037, TC-022039..TC-022043, TC-022054..TC-022055, TC-022057..TC-022059 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/kentucky_ebt/Defect_Report.md>))<br>• `lml_check_service_check` - 55 TC / 67 TD: TC-024458, TC-024460..TC-024462, TC-024464..TC-024465, TC-024470..TC-024478, TC-024482, TC-024484..TC-024493, TC-024495..TC-024497, TC-024499..TC-024500, TC-024505..TC-024510, TC-024513..TC-024514, TC-024516, TC-024567..TC-024573, TC-024575..TC-024582 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/lml_check_service_check/Defect_Report.md>))<br>• `lockheed_martin_ins_ebt` - 75 TC / 105 TD: TC-020335..TC-020336, TC-020338..TC-020340, TC-020342..TC-020343, TC-020347..TC-020351, TC-020353..TC-020365, TC-020368, TC-020370..TC-020377, TC-020379..TC-020381, TC-020383..TC-020384, TC-020388..TC-020391, TC-020393..TC-020403, TC-020405..TC-020406, TC-020408, TC-020477..TC-020481, TC-020483..TC-020488, TC-020501..TC-020503, TC-020505..TC-020508 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/lockheed_martin_ins_ebt/Defect_Report.md>))<br>• `maestro_direct_debit` - 177 TC / 273 TD: TC-013275..TC-013277, TC-013279..TC-013283, TC-013285..TC-013286, TC-013293..TC-013309, TC-013312, TC-013314..TC-013317, TC-013319..TC-013323, TC-013325..TC-013326, TC-013333..TC-013349, TC-013351..TC-013352, TC-013354..TC-013357, TC-013359..TC-013363, TC-013365..TC-013366, TC-013373..TC-013389, TC-013391..TC-013392, TC-013394, TC-013478..TC-013494, TC-013496..TC-013531, TC-013566..TC-013571, TC-013573..TC-013586, TC-013606..TC-013609, TC-013611..TC-013620, TC-013627 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/maestro_direct_debit/Defect_Report.md>))<br>• `mastercard_fleet` - 2 TC / 2 TD: TC-002249, TC-002324 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/mastercard_fleet/Defect_Report.md>))<br>• `moneris_canada_credit` - 119 TC / 197 TD: TC-005676, TC-005678..TC-005681, TC-005683..TC-005684, TC-005690..TC-005706, TC-005709, TC-005711..TC-005713, TC-005715..TC-005718, TC-005720..TC-005721, TC-005727..TC-005740, TC-005743, TC-005745, TC-005894..TC-005908, TC-005910..TC-005924, TC-005987..TC-005988, TC-006003..TC-006006, TC-006008..TC-006011, TC-006036..TC-006037, TC-006039..TC-006040, TC-006063, TC-006066, TC-006068..TC-006069, TC-006072, TC-006074, TC-006103..TC-006120, TC-006135 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/moneris_canada_credit/Defect_Report.md>))<br>• `netspend_stored_value` - 112 TC / 161 TD: TC-008420..TC-008429, TC-008431..TC-008440, TC-008442, TC-008465, TC-008467..TC-008469, TC-008471..TC-008472, TC-008476..TC-008492, TC-008494, TC-008496, TC-008498..TC-008502, TC-008504..TC-008506, TC-008508..TC-008509, TC-008513..TC-008526, TC-008528..TC-008530, TC-008532, TC-008597..TC-008598, TC-008600..TC-008603, TC-008610..TC-008611, TC-008613..TC-008615, TC-008622..TC-008623, TC-008625..TC-008627, TC-008634..TC-008635, TC-008637..TC-008639, TC-008646..TC-008647, TC-008649..TC-008651, TC-008658..TC-008659, TC-008661..TC-008663, TC-008670..TC-008671, TC-008673..TC-008675, TC-008684..TC-008685 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/netspend_stored_value/Defect_Report.md>))<br>• `nevada_ebt` - 92 TC / 148 TD: TC-021636, TC-021638..TC-021640, TC-021642..TC-021643, TC-021647..TC-021663, TC-021666, TC-021668..TC-021672, TC-021674..TC-021676, TC-021678..TC-021679, TC-021683..TC-021696, TC-021698..TC-021699, TC-021701, TC-021763..TC-021775, TC-021777..TC-021790, TC-021819..TC-021822, TC-021824..TC-021828, TC-021839..TC-021840, TC-021842..TC-021844 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/nevada_ebt/Defect_Report.md>))<br>• `northeast_coalition_of_states_ebt` - 75 TC / 105 TD: TC-019780..TC-019781, TC-019783..TC-019785, TC-019787..TC-019788, TC-019792..TC-019796, TC-019798..TC-019810, TC-019813, TC-019815..TC-019822, TC-019824..TC-019826, TC-019828..TC-019829, TC-019833..TC-019836, TC-019838..TC-019848, TC-019850..TC-019851, TC-019853, TC-019922..TC-019926, TC-019928..TC-019933, TC-019946..TC-019948, TC-019950..TC-019953 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/northeast_coalition_of_states_ebt/Defect_Report.md>))<br>• `nyce_debit` - 177 TC / 273 TD: TC-009317..TC-009319, TC-009321..TC-009325, TC-009327..TC-009328, TC-009335..TC-009350, TC-009353, TC-009355..TC-009359, TC-009361..TC-009365, TC-009367..TC-009368, TC-009375..TC-009390, TC-009392..TC-009393, TC-009395..TC-009399, TC-009401..TC-009405, TC-009407..TC-009408, TC-009415..TC-009430, TC-009432..TC-009433, TC-009435..TC-009436, TC-009520..TC-009536, TC-009538..TC-009573, TC-009608..TC-009613, TC-009615..TC-009628, TC-009648..TC-009651, TC-009653..TC-009662, TC-009669 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/nyce_debit/Defect_Report.md>))<br>• `optis_omaha_cycle_debit` - 122 TC / 186 TD: TC-024163..TC-024165, TC-024167..TC-024171, TC-024173..TC-024174, TC-024181..TC-024199, TC-024202, TC-024204..TC-024210, TC-024212..TC-024216, TC-024218..TC-024219, TC-024226..TC-024241, TC-024243..TC-024244, TC-024246, TC-024287..TC-024303, TC-024305..TC-024322, TC-024341..TC-024346, TC-024348..TC-024354, TC-024362..TC-024365, TC-024367..TC-024371, TC-024379..TC-024380 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/optis_omaha_cycle_debit/Defect_Report.md>))<br>• `optum_proprietary` - 92 TC / 136 TD: TC-026387..TC-026388, TC-026390..TC-026392, TC-026394..TC-026395, TC-026399..TC-026414, TC-026418, TC-026420..TC-026424, TC-026426..TC-026428, TC-026430..TC-026431, TC-026435..TC-026447, TC-026450..TC-026451, TC-026453, TC-026588..TC-026597, TC-026599..TC-026609, TC-026653..TC-026654, TC-026671..TC-026675, TC-026677..TC-026682, TC-026701..TC-026704, TC-026707..TC-026710 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/optum_proprietary/Defect_Report.md>))<br>• `paypoint_check` - 55 TC / 67 TD: TC-015561, TC-015563..TC-015565, TC-015567..TC-015568, TC-015573..TC-015581, TC-015585, TC-015587..TC-015596, TC-015598..TC-015600, TC-015602..TC-015603, TC-015608..TC-015613, TC-015616..TC-015617, TC-015619, TC-015670..TC-015676, TC-015678..TC-015685 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/paypoint_check/Defect_Report.md>))<br>• `paypoint_stored_value` - 112 TC / 161 TD: TC-015295..TC-015304, TC-015306..TC-015315, TC-015317, TC-015340, TC-015342..TC-015344, TC-015346..TC-015347, TC-015351..TC-015367, TC-015369, TC-015371, TC-015373..TC-015377, TC-015379..TC-015381, TC-015383..TC-015384, TC-015388..TC-015401, TC-015403..TC-015405, TC-015407, TC-015472..TC-015473, TC-015475..TC-015478, TC-015485..TC-015486, TC-015488..TC-015490, TC-015497..TC-015498, TC-015500..TC-015502, TC-015509..TC-015510, TC-015512..TC-015514, TC-015521..TC-015522, TC-015524..TC-015526, TC-015533..TC-015534, TC-015536..TC-015538, TC-015545..TC-015546, TC-015548..TC-015550, TC-015559..TC-015560 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/paypoint_stored_value/Defect_Report.md>))<br>• `pulse_debit` - 177 TC / 273 TD: TC-004081..TC-004083, TC-004085..TC-004089, TC-004091..TC-004092, TC-004099..TC-004114, TC-004117, TC-004119..TC-004123, TC-004125..TC-004129, TC-004131..TC-004132, TC-004139..TC-004154, TC-004156..TC-004157, TC-004159..TC-004163, TC-004165..TC-004169, TC-004171..TC-004172, TC-004179..TC-004194, TC-004196..TC-004197, TC-004199..TC-004200, TC-004284..TC-004300, TC-004302..TC-004337, TC-004372..TC-004377, TC-004379..TC-004392, TC-004412..TC-004415, TC-004417..TC-004426, TC-004433 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/pulse_debit/Defect_Report.md>))<br>• `safeway_stored_value` - 112 TC / 161 TD: TC-006829..TC-006838, TC-006840..TC-006849, TC-006851, TC-006874, TC-006876..TC-006878, TC-006880..TC-006881, TC-006885..TC-006901, TC-006903, TC-006905, TC-006907..TC-006911, TC-006913..TC-006915, TC-006917..TC-006918, TC-006922..TC-006935, TC-006937..TC-006939, TC-006941, TC-007006..TC-007007, TC-007009..TC-007012, TC-007019..TC-007020, TC-007022..TC-007024, TC-007031..TC-007032, TC-007034..TC-007036, TC-007043..TC-007044, TC-007046..TC-007048, TC-007055..TC-007056, TC-007058..TC-007060, TC-007067..TC-007068, TC-007070..TC-007072, TC-007079..TC-007080, TC-007082..TC-007084, TC-007093..TC-007094 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/safeway_stored_value/Defect_Report.md>))<br>• `shazam_debit` - 174 TC / 270 TD: TC-018394..TC-018396, TC-018398..TC-018402, TC-018404..TC-018405, TC-018412..TC-018427, TC-018430, TC-018432..TC-018435, TC-018437..TC-018441, TC-018443..TC-018444, TC-018451..TC-018466, TC-018468..TC-018469, TC-018471..TC-018474, TC-018476..TC-018480, TC-018482..TC-018483, TC-018490..TC-018505, TC-018507..TC-018508, TC-018510, TC-018593..TC-018609, TC-018611..TC-018646, TC-018681..TC-018686, TC-018688..TC-018701, TC-018721..TC-018724, TC-018726..TC-018735, TC-018742 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/shazam_debit/Defect_Report.md>))<br>• `sinclair_proprietary` - 84 TC / 128 TD: TC-022129, TC-022131..TC-022133, TC-022135..TC-022136, TC-022140..TC-022155, TC-022159, TC-022161..TC-022164, TC-022166..TC-022168, TC-022170..TC-022171, TC-022175..TC-022187, TC-022190..TC-022191, TC-022193, TC-022322..TC-022330, TC-022332..TC-022341, TC-022381..TC-022382, TC-022397..TC-022400, TC-022402..TC-022406, TC-022422..TC-022424, TC-022427..TC-022429 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/sinclair_proprietary/Defect_Report.md>))<br>• `southern_alliance_of_states_ebt` - 75 TC / 105 TD: TC-020150..TC-020151, TC-020153..TC-020155, TC-020157..TC-020158, TC-020162..TC-020166, TC-020168..TC-020180, TC-020183, TC-020185..TC-020192, TC-020194..TC-020196, TC-020198..TC-020199, TC-020203..TC-020206, TC-020208..TC-020218, TC-020220..TC-020221, TC-020223, TC-020292..TC-020296, TC-020298..TC-020303, TC-020316..TC-020318, TC-020320..TC-020323 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/southern_alliance_of_states_ebt/Defect_Report.md>))<br>• `star_debit` - 176 TC / 272 TD: TC-004726..TC-004728, TC-004730..TC-004734, TC-004736..TC-004737, TC-004744..TC-004759, TC-004762, TC-004764..TC-004768, TC-004770..TC-004774, TC-004776..TC-004777, TC-004784..TC-004799, TC-004801..TC-004802, TC-004804..TC-004808, TC-004810..TC-004814, TC-004816..TC-004817, TC-004824..TC-004839, TC-004841..TC-004842, TC-004844..TC-004845, TC-004970..TC-004986, TC-004988..TC-005023, TC-005059..TC-005064, TC-005066..TC-005079, TC-005100..TC-005103, TC-005105..TC-005114 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/star_debit/Defect_Report.md>))<br>• `stored_value_systems_stored_value` - 112 TC / 161 TD: TC-020815..TC-020824, TC-020826..TC-020835, TC-020837, TC-020860, TC-020862..TC-020864, TC-020866..TC-020867, TC-020871..TC-020887, TC-020889, TC-020891, TC-020893..TC-020897, TC-020899..TC-020901, TC-020903..TC-020904, TC-020908..TC-020921, TC-020923..TC-020925, TC-020927, TC-020992..TC-020993, TC-020995..TC-020998, TC-021005..TC-021006, TC-021008..TC-021010, TC-021017..TC-021018, TC-021020..TC-021022, TC-021029..TC-021030, TC-021032..TC-021034, TC-021041..TC-021042, TC-021044..TC-021046, TC-021053..TC-021054, TC-021056..TC-021058, TC-021065..TC-021066, TC-021068..TC-021070, TC-021079..TC-021080 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/stored_value_systems_stored_value/Defect_Report.md>))<br>• `sun_oil_proprietary` - 92 TC / 136 TD: TC-011019..TC-011020, TC-011022..TC-011024, TC-011026..TC-011027, TC-011031..TC-011046, TC-011050, TC-011052..TC-011056, TC-011058..TC-011060, TC-011062..TC-011063, TC-011067..TC-011079, TC-011082..TC-011083, TC-011085, TC-011220..TC-011229, TC-011231..TC-011241, TC-011285..TC-011286, TC-011303..TC-011307, TC-011309..TC-011314, TC-011333..TC-011336, TC-011339..TC-011342 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/sun_oil_proprietary/Defect_Report.md>))<br>• `texaco_proprietary` - 92 TC / 136 TD: TC-007837..TC-007838, TC-007840..TC-007842, TC-007844..TC-007845, TC-007849..TC-007864, TC-007868, TC-007870..TC-007874, TC-007876..TC-007878, TC-007880..TC-007881, TC-007885..TC-007897, TC-007900..TC-007901, TC-007903, TC-008038..TC-008047, TC-008049..TC-008059, TC-008103..TC-008104, TC-008121..TC-008125, TC-008127..TC-008132, TC-008151..TC-008154, TC-008157..TC-008160 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/texaco_proprietary/Defect_Report.md>))<br>• `the_home_depot_gift_card_stored_value` - 112 TC / 161 TD: TC-017154..TC-017163, TC-017165..TC-017174, TC-017176, TC-017199, TC-017201..TC-017203, TC-017205..TC-017206, TC-017210..TC-017226, TC-017228, TC-017230, TC-017232..TC-017236, TC-017238..TC-017240, TC-017242..TC-017243, TC-017247..TC-017260, TC-017262..TC-017264, TC-017266, TC-017331..TC-017332, TC-017334..TC-017337, TC-017344..TC-017345, TC-017347..TC-017349, TC-017356..TC-017357, TC-017359..TC-017361, TC-017368..TC-017369, TC-017371..TC-017373, TC-017380..TC-017381, TC-017383..TC-017385, TC-017392..TC-017393, TC-017395..TC-017397, TC-017404..TC-017405, TC-017407..TC-017409, TC-017418..TC-017419 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/the_home_depot_gift_card_stored_value/Defect_Report.md>))<br>• `transactive_ebt_illinois_ebt` - 75 TC / 105 TD: TC-019115..TC-019116, TC-019118..TC-019120, TC-019122..TC-019123, TC-019127..TC-019131, TC-019133..TC-019145, TC-019148, TC-019150..TC-019157, TC-019159..TC-019161, TC-019163..TC-019164, TC-019168..TC-019171, TC-019173..TC-019183, TC-019185..TC-019186, TC-019188, TC-019257..TC-019261, TC-019263..TC-019268, TC-019281..TC-019283, TC-019285..TC-019288 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/transactive_ebt_illinois_ebt/Defect_Report.md>))<br>• `transactive_ebt_texas_ebt` - 75 TC / 105 TD: TC-016969..TC-016970, TC-016972..TC-016974, TC-016976..TC-016977, TC-016981..TC-016985, TC-016987..TC-016999, TC-017002, TC-017004..TC-017011, TC-017013..TC-017015, TC-017017..TC-017018, TC-017022..TC-017025, TC-017027..TC-017037, TC-017039..TC-017040, TC-017042, TC-017111..TC-017115, TC-017117..TC-017122, TC-017135..TC-017137, TC-017139..TC-017142 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/transactive_ebt_texas_ebt/Defect_Report.md>))<br>• `unocal_corporation_proprietary` - 92 TC / 136 TD: TC-025456..TC-025457, TC-025459..TC-025461, TC-025463..TC-025464, TC-025468..TC-025483, TC-025487, TC-025489..TC-025493, TC-025495..TC-025497, TC-025499..TC-025500, TC-025504..TC-025516, TC-025519..TC-025520, TC-025522, TC-025657..TC-025666, TC-025668..TC-025678, TC-025722..TC-025723, TC-025740..TC-025744, TC-025746..TC-025751, TC-025770..TC-025773, TC-025776..TC-025779 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/unocal_corporation_proprietary/Defect_Report.md>))<br>• `valero_fleet` - 79 TC / 106 TD: TC-003372, TC-003374..TC-003377, TC-003379..TC-003380, TC-003386..TC-003390, TC-003393..TC-003399, TC-003403, TC-003405..TC-003412, TC-003414..TC-003417, TC-003419..TC-003420, TC-003425..TC-003428, TC-003431..TC-003435, TC-003438..TC-003439, TC-003441, TC-003505..TC-003512, TC-003514, TC-003516..TC-003525, TC-003547..TC-003550, TC-003552..TC-003557, TC-003568..TC-003569, TC-003571..TC-003572 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/valero_fleet/Defect_Report.md>))<br>• `valero_proprietary` - 92 TC / 136 TD: TC-003638..TC-003639, TC-003641..TC-003643, TC-003645..TC-003646, TC-003650..TC-003665, TC-003669, TC-003671..TC-003675, TC-003677..TC-003679, TC-003681..TC-003682, TC-003686..TC-003698, TC-003701..TC-003702, TC-003704, TC-003839..TC-003848, TC-003850..TC-003860, TC-003904..TC-003905, TC-003922..TC-003926, TC-003928..TC-003933, TC-003952..TC-003955, TC-003958..TC-003961 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/valero_proprietary/Defect_Report.md>))<br>• `voyager_fleet` - 73 TC / 117 TD: TC-025036, TC-025039..TC-025046, TC-025048, TC-025050..TC-025057, TC-025059, TC-025175, TC-025177..TC-025180, TC-025182..TC-025183, TC-025188..TC-025191, TC-025194..TC-025201, TC-025203, TC-025205, TC-025207..TC-025208, TC-025210..TC-025213, TC-025215..TC-025216, TC-025221..TC-025224, TC-025227..TC-025234, TC-025236..TC-025238, TC-025240, TC-025355..TC-025358, TC-025360..TC-025364 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/voyager_fleet/Defect_Report.md>))<br>• `walmart_mdex_ebt` - 75 TC / 105 TD: TC-016599..TC-016600, TC-016602..TC-016604, TC-016606..TC-016607, TC-016611..TC-016615, TC-016617..TC-016629, TC-016632, TC-016634..TC-016641, TC-016643..TC-016645, TC-016647..TC-016648, TC-016652..TC-016655, TC-016657..TC-016667, TC-016669..TC-016670, TC-016672, TC-016741..TC-016745, TC-016747..TC-016752, TC-016765..TC-016767, TC-016769..TC-016772 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/walmart_mdex_ebt/Defect_Report.md>))<br>• `wells_fargo_direct_debit` - 122 TC / 186 TD: TC-015000..TC-015002, TC-015004..TC-015008, TC-015010..TC-015011, TC-015018..TC-015036, TC-015039, TC-015041..TC-015047, TC-015049..TC-015053, TC-015055..TC-015056, TC-015063..TC-015078, TC-015080..TC-015081, TC-015083, TC-015124..TC-015140, TC-015142..TC-015159, TC-015178..TC-015183, TC-015185..TC-015191, TC-015199..TC-015202, TC-015204..TC-015208, TC-015216..TC-015217 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/wells_fargo_direct_debit/Defect_Report.md>))<br>• `wells_fargo_paypoint_debit` - 122 TC / 186 TD: TC-014115..TC-014117, TC-014119..TC-014123, TC-014125..TC-014126, TC-014133..TC-014151, TC-014154, TC-014156..TC-014162, TC-014164..TC-014168, TC-014170..TC-014171, TC-014178..TC-014193, TC-014195..TC-014196, TC-014198, TC-014239..TC-014255, TC-014257..TC-014274, TC-014293..TC-014298, TC-014300..TC-014306, TC-014314..TC-014317, TC-014319..TC-014323, TC-014331..TC-014332 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/wells_fargo_paypoint_debit/Defect_Report.md>))<br>• `western_states_ebt_association_ebt` - 75 TC / 105 TD: TC-019965..TC-019966, TC-019968..TC-019970, TC-019972..TC-019973, TC-019977..TC-019981, TC-019983..TC-019995, TC-019998, TC-020000..TC-020007, TC-020009..TC-020011, TC-020013..TC-020014, TC-020018..TC-020021, TC-020023..TC-020033, TC-020035..TC-020036, TC-020038, TC-020107..TC-020111, TC-020113..TC-020118, TC-020131..TC-020133, TC-020135..TC-020138 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/western_states_ebt_association_ebt/Defect_Report.md>))<br>• `wex_iso_fleet` - 85 TC / 112 TD: TC-018094..TC-018095, TC-018097..TC-018100, TC-018102..TC-018103, TC-018109..TC-018113, TC-018116..TC-018122, TC-018126, TC-018128..TC-018136, TC-018138..TC-018141, TC-018143..TC-018144, TC-018149..TC-018152, TC-018155..TC-018159, TC-018162..TC-018163, TC-018165, TC-018231..TC-018239, TC-018241, TC-018243..TC-018253, TC-018277..TC-018281, TC-018283..TC-018289, TC-018302..TC-018303, TC-018305..TC-018306 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/wex_iso_fleet/Defect_Report.md>))<br>• `wex_otr_fleet_fleet` - 98 TC / 147 TD: TC-022774..TC-022775, TC-022777..TC-022780, TC-022782..TC-022783, TC-022789..TC-022793, TC-022796..TC-022808, TC-022812, TC-022814..TC-022821, TC-022823..TC-022826, TC-022828..TC-022829, TC-022834..TC-022837, TC-022840..TC-022850, TC-022853..TC-022854, TC-022856, TC-022934..TC-022943, TC-022945, TC-022947..TC-022958, TC-022984..TC-022988, TC-022990..TC-022996, TC-023009..TC-023010, TC-023012, TC-023014 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/wex_otr_fleet_fleet/Defect_Report.md>))<br>• `wright_express_fleet` - 65 TC / 91 TD: TC-021154, TC-021156..TC-021159, TC-021161..TC-021162, TC-021168..TC-021171, TC-021174..TC-021178, TC-021182, TC-021184..TC-021185, TC-021187..TC-021190, TC-021192..TC-021193, TC-021198..TC-021201, TC-021204..TC-021208, TC-021211..TC-021212, TC-021214, TC-021335..TC-021342, TC-021344, TC-021346..TC-021355, TC-021400..TC-021403, TC-021405..TC-021409 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/wright_express_fleet/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-013` · High

</td>
<td align="left" valign="top">

**For a Track 2 read, Account Number plus Card Discretionary Block Data is at most 37 characters.**<br><br>**Why this is a defect:** 2026-5 limits the combined Account Number and Card Discretionary Block Data to 37 characters for Track 2 data.<br><br>**Effect:** The track data cannot come from a real card; the host rejects or truncates it, so card-present swipe tests use impossible data.<br><br>**Fix:** Use a realistic Track 2: account number + = + YYMM + service code + discretionary data, 37 characters at most.<br><br>**Review:** ❌ confirmed - Account Number (24) plus Card Discretionary Block Data (51) exceed the 37-character Track 2 limit (p.371) on magnetic-stripe track reads (PAN Entry Mode 90/91/80/02, p.638).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.371 (13-31)**, 13.2 Element 12 Card Discretionary Block Data: "Account Number and Card Discretionary Block Data combined do not exceed 76 characters for Track 1 or 37 characters for Track 2." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=371>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Magnetic stripe read with full track data1 sent to the host" ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=638>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Full contactless magnetic stripe read with track data1 sent to the host" ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=638>)

</td>
<td align="left" valign="top">

**BR `interlink_debit`**<br>**Worked example - TC-015830** (BR54_TS4_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Interlink Debit MERCHANT 01 POS Contactless Magnetic Stripe Purchase/Capture → approved (to confirm) (support to confirm)*<br>**Test case design:** PURCHASE / CONTACTLESS_MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 91) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-015830.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/interlink_debit/test_data/TD-TC-015830.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "011"
      },
      "AccountNumber": "194732088626854017259979",
      "CardDiscretionaryBlockData": "122488032829728697912105183684594430403654252637658",  // ❌ ACTUAL "122488032829728697912105183684594430403654252637658" → ✅ EXPECTED: Account Number + Card Discretionary Block Data of at most 37 characters (Track 2)  [D-FLD-013]
      "EncryptedPINBlockData": "D7E12B65B90D8D79498CED5545EC85B31F7D",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "158301",
      "ApprovalNumber": "AIR7WM",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "911"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Standard Message Data Segment → CardDiscretionaryBlockData**<br>• **Actual** = `122488032829728697912105183684594430403654252637658` ❌<br>• **Expected** = Account Number + Card Discretionary Block Data of at most 37 characters (Track 2) ✅<br>• **Note**: PAN Entry Mode 91: Account Number 24 + Card Discretionary Block Data 51 = 75 characters<br><br>**Check by hand:** [TD-TC-015830.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/interlink_debit/test_data/TD-TC-015830.json>) → `/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData` → [PDF p.371](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=371>)

</td>
</tr>
</tbody>
</table>

---

## Defect 28: NFC Payment Tokenization Data Segment is sent without its Segment Type 123

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Test cases / test data included</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Description</th>
<th align="left" valign="top">Example test data</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

28

</td>
<td align="left" valign="top">

**71 of 99 BRs; 71 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 71 · `needs_client_input` 71 · `requires_review` 71<br>• `a_toda_hora_banco_popular_debit` - 1 TC / 1 TD: **TC-012431** ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/a_toda_hora_banco_popular_debit/Defect_Report.md>))<br>• `a_toda_hora_banco_popular_ebt` - 1 TC / 1 TD: TC-012746 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/a_toda_hora_banco_popular_ebt/Defect_Report.md>))<br>• `a_toda_hora_global_debit` - 1 TC / 1 TD: TC-019405 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/a_toda_hora_global_debit/Defect_Report.md>))<br>• `a_toda_hora_global_ebt` - 1 TC / 1 TD: TC-019720 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/a_toda_hora_global_ebt/Defect_Report.md>))<br>• `accel_debit` - 1 TC / 1 TD: TC-007366 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/accel_debit/Defect_Report.md>))<br>• `acormida_bp_paypoint_fleet` - 1 TC / 1 TD: TC-010210 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/acormida_bp_paypoint_fleet/Defect_Report.md>))<br>• `acs_direct_ebt` - 1 TC / 1 TD: TC-022571 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/acs_direct_ebt/Defect_Report.md>))<br>• `alliance_data_systems_proprietary` - 1 TC / 1 TD: TC-024811 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/alliance_data_systems_proprietary/Defect_Report.md>))<br>• `bank_of_america_deluxe_ebt` - 1 TC / 1 TD: TC-016909 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/bank_of_america_deluxe_ebt/Defect_Report.md>))<br>• `bank_of_america_direct_debit` - 1 TC / 1 TD: TC-014515 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/bank_of_america_direct_debit/Defect_Report.md>))<br>• `bank_of_america_paypoint_debit` - 1 TC / 1 TD: TC-013925 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/bank_of_america_paypoint_debit/Defect_Report.md>))<br>• `buycheck_check` - 1 TC / 1 TD: TC-022731 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/buycheck_check/Defect_Report.md>))<br>• `buypass_fleet` - 1 TC / 1 TD: TC-006261 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/buypass_fleet/Defect_Report.md>))<br>• `car_care_proprietary` - 1 TC / 1 TD: TC-013009 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/car_care_proprietary/Defect_Report.md>))<br>• `cardlock_bp_paypoint_fleet` - 1 TC / 1 TD: TC-009997 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/cardlock_bp_paypoint_fleet/Defect_Report.md>))<br>• `certegy_check` - 1 TC / 1 TD: TC-005412 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/certegy_check/Defect_Report.md>))<br>• `citi_proprietary` - 1 TC / 1 TD: TC-010508 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/citi_proprietary/Defect_Report.md>))<br>• `comdata_corporation_proprietary` - 1 TC / 1 TD: TC-023965 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/comdata_corporation_proprietary/Defect_Report.md>))<br>• `connectpay_debit` - 1 TC / 1 TD: TC-014810 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/connectpay_debit/Defect_Report.md>))<br>• `credit_union_24_fid_debit` - 1 TC / 1 TD: TC-020625 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/credit_union_24_fid_debit/Defect_Report.md>))<br>• `deluxe_ebt` - 1 TC / 1 TD: TC-019055 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/deluxe_ebt/Defect_Report.md>))<br>• `eca_telecheck_debit_proprietary` - 1 TC / 1 TD: TC-011720 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/eca_telecheck_debit_proprietary/Defect_Report.md>))<br>• `eds_ebt` - 1 TC / 1 TD: TC-023140 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/eds_ebt/Defect_Report.md>))<br>• `esi_loyalty_canada_stored_value` - 1 TC / 1 TD: TC-008845 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/esi_loyalty_canada_stored_value/Defect_Report.md>))<br>• `everywhere_gift_card_stored_value` - 1 TC / 1 TD: TC-009111 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/everywhere_gift_card_stored_value/Defect_Report.md>))<br>• `first_data_standard_gift_card_stored_value` - 1 TC / 1 TD: TC-017579 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/first_data_standard_gift_card_stored_value/Defect_Report.md>))<br>• `fleet_one_fleet` - 1 TC / 1 TD: TC-025937 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/fleet_one_fleet/Defect_Report.md>))<br>• `fleetcor2_fleet` - 1 TC / 1 TD: TC-006466 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/fleetcor2_fleet/Defect_Report.md>))<br>• `fleetcor_fleet` - 1 TC / 1 TD: TC-008322 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/fleetcor_fleet/Defect_Report.md>))<br>• `gascard_fleet` - 1 TC / 1 TD: TC-021556 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/gascard_fleet/Defect_Report.md>))<br>• `hrs_stored_value` - 1 TC / 1 TD: TC-016492 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/hrs_stored_value/Defect_Report.md>))<br>• `hsbc_direct_proprietary` - 1 TC / 1 TD: TC-012128 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/hsbc_direct_proprietary/Defect_Report.md>))<br>• `hsbc_paypoint_proprietary` - 1 TC / 1 TD: TC-017896 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/hsbc_paypoint_proprietary/Defect_Report.md>))<br>• `incomm_stored_value` - 1 TC / 1 TD: TC-006712 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/incomm_stored_value/Defect_Report.md>))<br>• `interlink_debit` - 1 TC / 1 TD: TC-015929 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/interlink_debit/Defect_Report.md>))<br>• `jeanie_direct_debit` - 1 TC / 1 TD: TC-026132 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/jeanie_direct_debit/Defect_Report.md>))<br>• `lml_check_service_check` - 1 TC / 1 TD: TC-024558 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/lml_check_service_check/Defect_Report.md>))<br>• `lockheed_martin_ins_ebt` - 1 TC / 1 TD: TC-020460 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/lockheed_martin_ins_ebt/Defect_Report.md>))<br>• `maestro_direct_debit` - 1 TC / 1 TD: TC-013417 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/maestro_direct_debit/Defect_Report.md>))<br>• `mastercard_fleet` - 1 TC / 1 TD: TC-002455 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/mastercard_fleet/Defect_Report.md>))<br>• `moneris_canada_credit` - 1 TC / 1 TD: TC-005829 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/moneris_canada_credit/Defect_Report.md>))<br>• `netspend_stored_value` - 1 TC / 1 TD: TC-008579 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/netspend_stored_value/Defect_Report.md>))<br>• `northeast_coalition_of_states_ebt` - 1 TC / 1 TD: TC-019905 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/northeast_coalition_of_states_ebt/Defect_Report.md>))<br>• `nyce_debit` - 1 TC / 1 TD: TC-009458 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/nyce_debit/Defect_Report.md>))<br>• `optis_omaha_cycle_debit` - 1 TC / 1 TD: TC-024268 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/optis_omaha_cycle_debit/Defect_Report.md>))<br>• `optum_proprietary` - 1 TC / 1 TD: TC-026532 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/optum_proprietary/Defect_Report.md>))<br>• `paypoint_check` - 1 TC / 1 TD: TC-015661 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/paypoint_check/Defect_Report.md>))<br>• `paypoint_stored_value` - 1 TC / 1 TD: TC-015454 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/paypoint_stored_value/Defect_Report.md>))<br>• `pulse_debit` - 1 TC / 1 TD: TC-004222 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/pulse_debit/Defect_Report.md>))<br>• `safeway_stored_value` - 1 TC / 1 TD: TC-006988 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/safeway_stored_value/Defect_Report.md>))<br>• `shazam_debit` - 1 TC / 1 TD: TC-018532 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/shazam_debit/Defect_Report.md>))<br>• `sinclair_proprietary` - 1 TC / 1 TD: TC-022269 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/sinclair_proprietary/Defect_Report.md>))<br>• `southern_alliance_of_states_ebt` - 1 TC / 1 TD: TC-020275 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/southern_alliance_of_states_ebt/Defect_Report.md>))<br>• `star_debit` - 1 TC / 1 TD: TC-004907 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/star_debit/Defect_Report.md>))<br>• `stored_value_systems_stored_value` - 1 TC / 1 TD: TC-020974 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/stored_value_systems_stored_value/Defect_Report.md>))<br>• `sun_oil_proprietary` - 1 TC / 1 TD: TC-011164 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/sun_oil_proprietary/Defect_Report.md>))<br>• `texaco_proprietary` - 1 TC / 1 TD: TC-007982 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/texaco_proprietary/Defect_Report.md>))<br>• `the_home_depot_gift_card_stored_value` - 1 TC / 1 TD: TC-017313 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/the_home_depot_gift_card_stored_value/Defect_Report.md>))<br>• `transactive_ebt_illinois_ebt` - 1 TC / 1 TD: TC-019240 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/transactive_ebt_illinois_ebt/Defect_Report.md>))<br>• `transactive_ebt_texas_ebt` - 1 TC / 1 TD: TC-017094 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/transactive_ebt_texas_ebt/Defect_Report.md>))<br>• `unocal_corporation_proprietary` - 1 TC / 1 TD: TC-025601 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/unocal_corporation_proprietary/Defect_Report.md>))<br>• `valero_fleet` - 1 TC / 1 TD: TC-003493 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/valero_fleet/Defect_Report.md>))<br>• `valero_proprietary` - 1 TC / 1 TD: TC-003783 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/valero_proprietary/Defect_Report.md>))<br>• `voyager_fleet` - 1 TC / 1 TD: TC-025327 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/voyager_fleet/Defect_Report.md>))<br>• `walmart_mdex_ebt` - 1 TC / 1 TD: TC-016724 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/walmart_mdex_ebt/Defect_Report.md>))<br>• `wells_fargo_direct_debit` - 1 TC / 1 TD: TC-015105 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/wells_fargo_direct_debit/Defect_Report.md>))<br>• `wells_fargo_paypoint_debit` - 1 TC / 1 TD: TC-014220 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/wells_fargo_paypoint_debit/Defect_Report.md>))<br>• `western_states_ebt_association_ebt` - 1 TC / 1 TD: TC-020090 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/western_states_ebt_association_ebt/Defect_Report.md>))<br>• `wex_iso_fleet` - 1 TC / 1 TD: TC-018219 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/wex_iso_fleet/Defect_Report.md>))<br>• `wex_otr_fleet_fleet` - 1 TC / 1 TD: TC-022916 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/wex_otr_fleet_fleet/Defect_Report.md>))<br>• `wright_express_fleet` - 1 TC / 1 TD: TC-021296 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/wright_express_fleet/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-008` · High

</td>
<td align="left" valign="top">

**Field 1 of Data Segment No. 123 is the required Segment Type with the fixed value 123.**<br><br>**Why this is a defect:** 2026-5 defines Segment Type as required (R) with the fixed value 123 for the NFC Payment Tokenization Data Segment; an empty Segment Type does not identify the segment.<br><br>**Effect:** The host cannot recognise the segment, so the tokenization data is ignored or the request is rejected as malformed.<br><br>**Fix:** Set Segment Type to 123 and recompute the Segment Length.<br><br>**Review:** ❌ confirmed - The NFC Payment Tokenization Data Segment is sent with an empty Segment Type; p.267 defines Segment Type as required with the fixed value 123.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "This section describes Data Segment No. 123, NFC Payment Tokenization Data Segment" ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "Identifies the type of data segment being formatted." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "Fixed value:  123" ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=267>)

</td>
<td align="left" valign="top">

**BR `a_toda_hora_banco_popular_debit`**<br>**Worked example - TC-012431** (BR36_TS3_TC14) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)*<br>**Test case design:** PURCHASE / CONTACTLESS_MOBILE; step 1 purchase (Transaction Type 0, entry mode 82) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-012431.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/a_toda_hora_banco_popular_debit/test_data/TD-TC-012431.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "011"
      },
      "AccountNumber": "482050257363853992020391",
      "CardDiscretionaryBlockData": "811948911762565525219611829166836858969309193785827",
      "EncryptedPINBlockData": "283C473FEC0F0ADFFD8906BF7B99409B8A6F",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "124311",
      "ApprovalNumber": "ZH2BJB",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "821"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    },
    "NFC Payment Tokenization Data Segment": {
      "SegmentType": "",  // ❌ ACTUAL "" → ✅ EXPECTED: 123  [D-MSG-008]
      "SegmentLength": "020",
      "CAVVRevisedFormat": "",
      "TokenRequestorID": "",
      "TokenPANSuffix": "2458",
      "CryptogramTokenData": "",
      "SafeKeyData": "",
      "SafeKeyResponse": "",
      "TAVVCryptogram": "",
      "TAVVResultCode": ""
    }
  }
}
```

**What is wrong:** Step 1 **NFC Payment Tokenization Data Segment → SegmentType**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = 123 ✅<br>• **Corrected value** = `123`<br>• **Note**: NFC Payment Tokenization Data Segment (Data Segment No. 123)<br><br>**Check by hand:** [TD-TC-012431.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/a_toda_hora_banco_popular_debit/test_data/TD-TC-012431.json>) → `/Financial Transaction Request/NFC Payment Tokenization Data Segment/SegmentType` → [PDF p.267](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=267>)

</td>
</tr>
</tbody>
</table>

---

## Defect 29: Transaction type not supported for debit card processing

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Test cases / test data included</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Description</th>
<th align="left" valign="top">Example test data</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

29

</td>
<td align="left" valign="top">

**17 of 99 BRs; 51 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 51 · `needs_client_input` 15 · `requires_review` 51<br>• `a_toda_hora_banco_popular_debit` - 3 TC / 0 TD: **TC-012368**..TC-012370 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/a_toda_hora_banco_popular_debit/Defect_Report.md>))<br>• `a_toda_hora_global_debit` - 3 TC / 0 TD: TC-019342..TC-019344 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/a_toda_hora_global_debit/Defect_Report.md>))<br>• `accel_debit` - 3 TC / 0 TD: TC-007146..TC-007148 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/accel_debit/Defect_Report.md>))<br>• `bank_of_america_direct_debit` - 3 TC / 0 TD: TC-014452..TC-014454 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/bank_of_america_direct_debit/Defect_Report.md>))<br>• `bank_of_america_paypoint_debit` - 3 TC / 0 TD: TC-013862..TC-013864 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/bank_of_america_paypoint_debit/Defect_Report.md>))<br>• `connectpay_debit` - 3 TC / 0 TD: TC-014747..TC-014749 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/connectpay_debit/Defect_Report.md>))<br>• `credit_union_24_fid_debit` - 3 TC / 0 TD: TC-020562..TC-020564 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/credit_union_24_fid_debit/Defect_Report.md>))<br>• `interlink_debit` - 3 TC / 0 TD: TC-015748..TC-015750 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/interlink_debit/Defect_Report.md>))<br>• `jeanie_direct_debit` - 3 TC / 0 TD: TC-026069..TC-026071 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/jeanie_direct_debit/Defect_Report.md>))<br>• `maestro_direct_debit` - 3 TC / 0 TD: TC-013231..TC-013233 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/maestro_direct_debit/Defect_Report.md>))<br>• `nyce_debit` - 3 TC / 0 TD: TC-009273..TC-009275 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/nyce_debit/Defect_Report.md>))<br>• `optis_omaha_cycle_debit` - 3 TC / 0 TD: TC-024205..TC-024207 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/optis_omaha_cycle_debit/Defect_Report.md>))<br>• `pulse_debit` - 3 TC / 0 TD: TC-004037..TC-004039 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/pulse_debit/Defect_Report.md>))<br>• `shazam_debit` - 3 TC / 0 TD: TC-018351..TC-018353 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/shazam_debit/Defect_Report.md>))<br>• `star_debit` - 3 TC / 0 TD: TC-004682..TC-004684 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/star_debit/Defect_Report.md>))<br>• `wells_fargo_direct_debit` - 3 TC / 0 TD: TC-015042..TC-015044 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/wells_fargo_direct_debit/Defect_Report.md>))<br>• `wells_fargo_paypoint_debit` - 3 TC / 0 TD: TC-014157..TC-014159 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/wells_fargo_paypoint_debit/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test design defect**<br>(Card program support)<br>`D-PRG-007` · High

</td>
<td align="left" valign="top">

**Test cases for debit card processing use only the transaction types 2026-5 lists as supported for it.**<br><br>**Why this is a defect:** 2026-5 lists the transaction types supported for debit card processing; the declared legs use a type outside that list.<br><br>**Effect:** The test case can never run as designed on the BUYPASS platform; its expected outcome cannot be verified.<br><br>**Fix:** Remove the test case or redesign it with a supported transaction type (or as a negative test that expects the decline).<br><br>**Review:** ❌ confirmed - Debit test cases use Mail/Phone Purchase (6), Mail/Phone Authorization Only (B) and Account Verification (A), which 10.2.2 (p.97) does not list for debit.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.97 (10-18)**, 10.2.2 Supported Transaction Types: "The following point-of-sale transactions are supported for debit card processing:" ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=97>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.97 (10-18)**, 10.2.2 Supported Transaction Types: "The following customer-activated transactions are supported for debit card processing:" ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=97>)

</td>
<td align="left" valign="top">

**BR `a_toda_hora_banco_popular_debit`**<br>**Worked example - TC-012368** (BR36_TS1_TC32) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 moto_purchase (Transaction Type 6, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/0):**

```jsonc
{
  "step": 1,
  "category": "MOTO_PURCHASE",
  "category_label": "Mail/Phone Purchase",
  "role": "moto_purchase",
  "message": "Financial Transaction Request",
  "code": "6",  // ❌ ACTUAL "6" → ✅ EXPECTED: a transaction type supported for debit card processing  [D-PRG-007]
  "prompt_code": null,
  "entry_code": "90",
  "of": null,
  "links": null,
  "amount": null,
  "follow_on": false,
  "independent": false,
  "required_segments": [
    "100"
  ],
  "link_defs": [],
  "settings": {},
  "execution": [],
  "harness": null,
  "harness_directive": null,
  "generated_tables": {},
  "response_tables": [],
  "outcome_profile": null,
  "unmatched_reference": null,
  "requires_prior_outcome": null,
  "prior_outcome_basis": null,
  "subtype": null,
  "context": null,
  "element_parts": null,
  "expect": {
    "tier": "FLAG",
    "page": 39,
    "sme_blocked": true,
    "note": "outcome to confirm: the spec's support list omits this transaction - SME-blocked, no approval expected"
  }
}
```

<br>**Step 1 - moto_purchase - Financial Transaction Request** ([TD-TC-012368.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/a_toda_hora_banco_popular_debit/test_data/TD-TC-012368.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "6",
        "CardType": "011"
      },
      "AccountNumber": "714017174851350456048444",
      "CardDiscretionaryBlockData": "653918447828227604111476470032632522419054923835537",
      "EncryptedPINBlockData": "5334CBE56F2399F8B3169A16F075D22A7FCA",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "123681",
      "ApprovalNumber": "9QVHIL",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "901"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

**What is wrong:** `/tx_legs/0/code`<br>• **Actual** = `6` ❌<br>• **Expected** = a transaction type supported for debit card processing ✅<br>• **Note**: step 1 (moto_purchase): Mail/Phone Purchase<br><br>**Check by hand:** [test_cases.jsonl](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/a_toda_hora_banco_popular_debit/test_cases/test_cases.jsonl>) → `/tx_legs/0/code` → [PDF p.97](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=97>)

</td>
</tr>
</tbody>
</table>

---

## Defect 30: Time-out reversal of a debit completion

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Test cases / test data included</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Description</th>
<th align="left" valign="top">Example test data</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

30

</td>
<td align="left" valign="top">

**17 of 99 BRs; 72 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 72 · `needs_client_input` 27 · `requires_review` 72<br>• `a_toda_hora_banco_popular_debit` - 3 TC / 0 TD: TC-012457, TC-012475, TC-012493 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/a_toda_hora_banco_popular_debit/Defect_Report.md>))<br>• `a_toda_hora_global_debit` - 3 TC / 0 TD: TC-019431, TC-019449, TC-019467 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/a_toda_hora_global_debit/Defect_Report.md>))<br>• `accel_debit` - 6 TC / 0 TD: **TC-007392**, TC-007414, TC-007435, TC-007453, TC-007471, TC-007489 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/accel_debit/Defect_Report.md>))<br>• `bank_of_america_direct_debit` - 3 TC / 0 TD: TC-014541, TC-014559, TC-014577 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/bank_of_america_direct_debit/Defect_Report.md>))<br>• `bank_of_america_paypoint_debit` - 3 TC / 0 TD: TC-013951, TC-013969, TC-013987 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/bank_of_america_paypoint_debit/Defect_Report.md>))<br>• `connectpay_debit` - 3 TC / 0 TD: TC-014836, TC-014854, TC-014872 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/connectpay_debit/Defect_Report.md>))<br>• `credit_union_24_fid_debit` - 3 TC / 0 TD: TC-020651, TC-020669, TC-020687 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/credit_union_24_fid_debit/Defect_Report.md>))<br>• `interlink_debit` - 6 TC / 0 TD: TC-015956, TC-015978, TC-016000, TC-016019, TC-016038, TC-016057 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/interlink_debit/Defect_Report.md>))<br>• `jeanie_direct_debit` - 3 TC / 0 TD: TC-026158, TC-026176, TC-026194 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/jeanie_direct_debit/Defect_Report.md>))<br>• `maestro_direct_debit` - 6 TC / 0 TD: TC-013443, TC-013464, TC-013485, TC-013503, TC-013521, TC-013539 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/maestro_direct_debit/Defect_Report.md>))<br>• `nyce_debit` - 6 TC / 0 TD: TC-009485, TC-009506, TC-009527, TC-009545, TC-009563, TC-009581 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/nyce_debit/Defect_Report.md>))<br>• `optis_omaha_cycle_debit` - 3 TC / 0 TD: TC-024294, TC-024312, TC-024330 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/optis_omaha_cycle_debit/Defect_Report.md>))<br>• `pulse_debit` - 6 TC / 0 TD: TC-004249, TC-004270, TC-004291, TC-004309, TC-004327, TC-004345 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/pulse_debit/Defect_Report.md>))<br>• `shazam_debit` - 6 TC / 0 TD: TC-018558, TC-018579, TC-018600, TC-018618, TC-018636, TC-018654 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/shazam_debit/Defect_Report.md>))<br>• `star_debit` - 6 TC / 0 TD: TC-004934, TC-004956, TC-004977, TC-004995, TC-005013, TC-005031 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/star_debit/Defect_Report.md>))<br>• `wells_fargo_direct_debit` - 3 TC / 0 TD: TC-015131, TC-015149, TC-015167 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/wells_fargo_direct_debit/Defect_Report.md>))<br>• `wells_fargo_paypoint_debit` - 3 TC / 0 TD: TC-014246, TC-014264, TC-014282 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/wells_fargo_paypoint_debit/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test design defect**<br>(Card program support)<br>`D-PRG-008` · High

</td>
<td align="left" valign="top">

**Debit test cases do not send a Time-out Reversal for a debit Completion.**<br><br>**Why this is a defect:** 2026-5 notes that a Time-out Reversal for a debit Completion transaction is not supported.<br><br>**Effect:** The flow tests a transaction the platform does not support; its outcome cannot be verified.<br><br>**Fix:** Remove the time-out reversal leg after the completion (or redesign as a negative test).<br><br>**Review:** ❌ confirmed - Debit flows send a Time-out Reversal of a Completion, which p.97 states is not supported.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.97 (10-18)**, 10.2.2 Supported Transaction Types: "Note: Time-out Reversal for debit Completion transaction is not supported." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=97>)

</td>
<td align="left" valign="top">

**BR `accel_debit`**<br>**Worked example - TC-007392** (BR19_TS8_TC9) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture, then Time-out Reversal (3-step lifecycle the spec links step by step) → approved (to confirm)*<br>**Test case design:** AUTH_ONLY / EMV_CONTACT; step 1 auth_only (Transaction Type 3, entry mode 05) → EMV Financial Transaction Request; step 2 completion (Transaction Type 0, entry mode 05) → Financial Transaction Request; step 3 timeout_reversal (Transaction Type Z, entry mode 05) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/2):**

```jsonc
{
  "step": 3,
  "category": "TIMEOUT_REVERSAL",
  "category_label": "Time-out Reversal",
  "role": "timeout_reversal",
  "message": "Time-out Reversal",
  "code": "Z",  // ❌ ACTUAL "Z" → ✅ EXPECTED: no Time-out Reversal of a debit Completion  [D-PRG-008]
  "prompt_code": null,
  "entry_code": "05",
  "of": 2,
  "links": "gen:PURCHASE>TIMEOUT_REVERSAL",
  "amount": null,
  "follow_on": true,
  "independent": false,
  "required_segments": [
    "100"
  ],
  "link_defs": [
    {
      "type": "carry_request_field",
      "element_name": "Sequence Number",
      "source_rule_id": "BR-40-9",
      "source_page": 40,
      "rule": "The Sequence Number of a TOR must be the same as the Sequence Number of the financial transaction being reversed.",
      "source_rule_ids": [
        "BR-40-9",
        "BR-45-4"
      ],
      "from_step": 2
    },
    {
      "type": "carry_request_field",
      "element_name": "Terminal Identifier",
      "source_rule_id": "BR-40-5",
      "source_page": 40,
      "rule": "A TOR must be sent from the same device as the original financial transaction request that resulted in the TOR.",
      "source_rule_ids": [
        "BR-40-5",
        "BR-45-1"
      ],
      "from_step": 2
    },
    {
      "type": "amount_relation",
      "element_name": "Nonfuel Amount",
      "source_rule_id": "BR-84-8",
      "source_page": 84,
      "rule": "Plan v7 W2: p.84 'The amount in a TOR request must be the amount requested in the original transaction'.",
      "relation": "equal",
      "source_rule_ids": [
        "BR-84-8"
      ],
      "from_step": 2
    }
  ],
  "settings": {},
  "execution": [],
  "harness": null,
  "harness_directive": null,
  "generated_tables": {},
  "response_tables": [],
  "outcome_profile": null,
  "unmatched_reference": null,
  "requires_prior_outcome": "no_response",
  "prior_outcome_basis": {
    "rule_id": "BR-43-3",
    "why": "a fault rule of its section that is not verified triggers it (SME)",
    "undecided": true
  },
  "subtype": null,
  "context": null,
  "element_parts": null,
  "expect": {
    "tier": "FLAG",
    "page": 403,
    "response_code": "0",
    "note": "the operation's applicable approved Response Code"
  }
}
```

<br>**Step 1 - auth_only - EMV Financial Transaction Request** ([TD-TC-007392.step1.auth-only.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/accel_debit/test_data/TD-TC-007392.step1.auth-only.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "011"
      },
      "AccountNumber": "235361641836144852498177",
      "CardDiscretionaryBlockData": "399374805916364211864597120300009591543445105018927",
      "EncryptedPINBlockData": "0C56520D8A612764B5165CC9963387E17FC6",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "073921",
      "ApprovalNumber": "K63SH9",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "042",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "1168",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "025",
      "EMVChipDataLength": "266",
      "EMVChipData": "01315F2A02000082020000840700000000000000950500000000009A030000009C01009F02060000000000009F03060000000000009F100800000000000000009F1A0200009F1E0800000000000000009F260800000000000000009F2701009F33030000009F34030000009F3501009F360200009F3704000000009F41030000009F530100",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "984",
      "EMVAdditionalInformation": "UQQ61LQ0WOAJ79EZ81I7I829UXGU7V5XA9FASUHACK8R0MKWDFLVSAETOF873F0AZJFRGVZE2PJ9OSHQRAKDYXEJAL2DI70AX3ZUUWGP5G90PO5IDI3KMJ29Y3YWCA0VKCXFP45BRDEEIIRE62K2QDEBKHDY0ZQR6YTVFNEP9APWN1PSBZGXQUMG4FTZE3JS8NV5DBS47FH1G2QHQCVHOL3HD8A02BCTQ7AAJL2FK3E99CRX16BR2I3W0BFDB557VSFKYSR41F7RL1IB8BTED7DAMDKBOZL78L11HSUDI5QQGZTNIS0U2U4W8K7N730TNK31SV4MXQPI0XEZ1RAFHCDEYA7Q4O2XARC31WMTABOQIG3F6KUZZBMJ3910IKC5GKDZX603023W622YLI7TDUAB7EXAWF5MMZTUFYLTKNCRWYUXN6WT3VNTTPSALICASXP60O677G39H1FV1DQWZ27LAPITWWMOLN021X4TJIXW53HUX0IAVHXI6FOOV10XPJKOMRRQCUHLG73IM2AL5FTY2XUMPFZJ07NDDVR12N0NOA3KI8E3BB3QYM791WJRA40ZAGZCE2LXVWGVBCFQBW9OA5SDCX5J6IHDH5D1F4OCFWEHRBHYJF1SA8QIUXBW95D1RSQ2FDL12Z9IEJWT99RMGI9S0FS918AN2X0U2BFIXPKMSMYS14ZYAJBH50MJSZEOHSY6RE2FRS1DG3WMEIEHGOTM5VP5XY4F43YYDEKUMEMY588U1VI79HXWUJKLH81Y4CEE67TUTA93MYGPW9EGBCS0H4S8BUGEHIG7BOY95IKG2TZFMMWZ929TD2911UPPL6EHPNUX05H5L8CL9ZBYFEDJVUF3SL6IAE8159NLMHYRNIV7VLA0KFTRPCJQGRMH7GI4W38LWRFZFBXGCQ9SGCCIQ54KGRV14KR612XCY49C37CHCQAT90J296PGAGBLDED582Q14JPQBZE08QLN"
    }
  }
}
```

<br>**Step 2 - completion - Financial Transaction Request** ([TD-TC-007392.step2.completion.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/accel_debit/test_data/TD-TC-007392.step2.completion.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "011"
      },
      "AccountNumber": "235361641836144852498177",
      "CardDiscretionaryBlockData": "399374805916364211864597120300009591543445105018927",
      "EncryptedPINBlockData": "BBA7B622C642616C4D2C3666D68DC7623B9B",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "073921",
      "ApprovalNumber": "ZOO94S",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

<br>**Step 3 - timeout_reversal - Financial Transaction Request** ([TD-TC-007392.step3.timeout-reversal.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/accel_debit/test_data/TD-TC-007392.step3.timeout-reversal.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "Z",
        "CardType": "011"
      },
      "AccountNumber": "235361641836144852498177",
      "CardDiscretionaryBlockData": "399374805916364211864597120300009591543445105018927",
      "EncryptedPINBlockData": "FE2E17C1AF59593B5E19562279FBD5C9E9FC",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "073921",
      "ApprovalNumber": "D3ESJ3",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

**What is wrong:** `/tx_legs/2/code`<br>• **Actual** = `Z` ❌<br>• **Expected** = no Time-out Reversal of a debit Completion ✅<br>• **Note**: step 3 time-out reverses the completion at step 2<br><br>**Check by hand:** [test_cases.jsonl](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/accel_debit/test_cases/test_cases.jsonl>) → `/tx_legs/2/code` → [PDF p.97](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=97>)

</td>
</tr>
</tbody>
</table>

---

## Defect 31: Transaction type not supported for PINless POS Debit card processing

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Test cases / test data included</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Description</th>
<th align="left" valign="top">Example test data</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

31

</td>
<td align="left" valign="top">

**17 of 99 BRs; 102 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 102 · `needs_client_input` 102 · `requires_review` 102<br>• `a_toda_hora_banco_popular_pinless_debit` - 6 TC / 0 TD: **TC-012576**..TC-012581 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/a_toda_hora_banco_popular_pinless_debit/Defect_Report.md>))<br>• `a_toda_hora_global_pinless_debit` - 6 TC / 0 TD: TC-019550..TC-019555 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/a_toda_hora_global_pinless_debit/Defect_Report.md>))<br>• `accel_pinless_debit` - 6 TC / 0 TD: TC-007685..TC-007690 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/accel_pinless_debit/Defect_Report.md>))<br>• `bank_of_america_direct_pinless_debit` - 6 TC / 0 TD: TC-014660..TC-014665 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/bank_of_america_direct_pinless_debit/Defect_Report.md>))<br>• `bank_of_america_paypoint_pinless_debit` - 6 TC / 0 TD: TC-014070..TC-014075 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/bank_of_america_paypoint_pinless_debit/Defect_Report.md>))<br>• `connectpay_pinless_debit` - 6 TC / 0 TD: TC-014955..TC-014960 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/connectpay_pinless_debit/Defect_Report.md>))<br>• `credit_union_24_fid_pinless_debit` - 6 TC / 0 TD: TC-020770..TC-020775 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/credit_union_24_fid_pinless_debit/Defect_Report.md>))<br>• `interlink_pinless_debit` - 6 TC / 0 TD: TC-016246..TC-016251 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/interlink_pinless_debit/Defect_Report.md>))<br>• `jeanie_direct_pinless_debit` - 6 TC / 0 TD: TC-026277..TC-026282 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/jeanie_direct_pinless_debit/Defect_Report.md>))<br>• `maestro_direct_pinless_debit` - 6 TC / 0 TD: TC-013731..TC-013736 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/maestro_direct_pinless_debit/Defect_Report.md>))<br>• `nyce_pinless_debit` - 6 TC / 0 TD: TC-009783..TC-009788 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/nyce_pinless_debit/Defect_Report.md>))<br>• `optis_omaha_cycle_pinless_debit` - 6 TC / 0 TD: TC-024413..TC-024418 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/optis_omaha_cycle_pinless_debit/Defect_Report.md>))<br>• `pulse_pinless_debit` - 6 TC / 0 TD: TC-004548..TC-004553 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/pulse_pinless_debit/Defect_Report.md>))<br>• `shazam_pinless_debit` - 6 TC / 0 TD: TC-018843..TC-018848 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/shazam_pinless_debit/Defect_Report.md>))<br>• `star_pinless_debit` - 6 TC / 0 TD: TC-005223..TC-005228 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/star_pinless_debit/Defect_Report.md>))<br>• `wells_fargo_direct_pinless_debit` - 6 TC / 0 TD: TC-015250..TC-015255 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/wells_fargo_direct_pinless_debit/Defect_Report.md>))<br>• `wells_fargo_paypoint_pinless_debit` - 6 TC / 0 TD: TC-014365..TC-014370 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/wells_fargo_paypoint_pinless_debit/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test design defect**<br>(Card program support)<br>`D-PRG-010` · High

</td>
<td align="left" valign="top">

**Test cases for PINless POS Debit card processing use only the transaction types 2026-5 lists as supported for it.**<br><br>**Why this is a defect:** 2026-5 lists the transaction types supported for PINless POS Debit card processing; the declared legs use a type outside that list.<br><br>**Effect:** The test case can never run as designed on the BUYPASS platform; its expected outcome cannot be verified.<br><br>**Fix:** Remove the test case or redesign it with a supported transaction type (or as a negative test that expects the decline).<br><br>**Review:** ❌ confirmed - PINless test cases use Authorization Only, Purchase Reversal, Balance Inquiry, Cancellation, Mail/Phone and Account Verification; 10.3.2 (p.106) supports only Purchase, Merchandise Return and Time-out Reversal.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.106 (10-27)**, 10.3.2 Supported Transaction Types: "The following point-of-sale transactions are supported for PINless POS Debit card processing:" ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=106>)

</td>
<td align="left" valign="top">

**BR `a_toda_hora_banco_popular_pinless_debit`**<br>**Worked example - TC-012576** (BR37_TS1_TC34) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS Magnetic Stripe Authorization Only (support to confirm) → outcome awaits SME*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/0):**

```jsonc
{
  "step": 1,
  "category": "AUTH_ONLY",
  "category_label": "Authorization Only",
  "role": "auth_only",
  "message": "Financial Transaction Request",
  "code": "3",  // ❌ ACTUAL "3" → ✅ EXPECTED: a transaction type supported for PINless POS Debit card processing  [D-PRG-010]
  "prompt_code": null,
  "entry_code": "90",
  "of": null,
  "links": null,
  "amount": null,
  "follow_on": false,
  "independent": false,
  "required_segments": [
    "100"
  ],
  "link_defs": [],
  "settings": {},
  "execution": [],
  "harness": null,
  "harness_directive": null,
  "generated_tables": {},
  "response_tables": [],
  "outcome_profile": null,
  "unmatched_reference": null,
  "requires_prior_outcome": null,
  "prior_outcome_basis": null,
  "subtype": null,
  "context": null,
  "element_parts": null,
  "expect": {
    "tier": "FLAG",
    "page": 47,
    "sme_blocked": true,
    "note": "outcome to confirm: the spec's support list omits this transaction - SME-blocked, no approval expected"
  }
}
```

**What is wrong:** `/tx_legs/0/code`<br>• **Actual** = `3` ❌<br>• **Expected** = a transaction type supported for PINless POS Debit card processing ✅<br>• **Note**: step 1 (auth_only): POS Authorization Only<br><br>**Check by hand:** [test_cases.jsonl](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/a_toda_hora_banco_popular_pinless_debit/test_cases/test_cases.jsonl>) → `/tx_legs/0/code` → [PDF p.106](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=106>)

</td>
</tr>
</tbody>
</table>

---

## Defect 32: PINless POS Debit test case requests cash back

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Test cases / test data included</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Description</th>
<th align="left" valign="top">Example test data</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

32

</td>
<td align="left" valign="top">

**17 of 99 BRs; 1,824 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 1,824 · `needs_client_input` 1,824 · `requires_review` 1,824<br>• `a_toda_hora_banco_popular_pinless_debit` - 67 TC / 0 TD: TC-012544..TC-012559, TC-012561..TC-012570, TC-012572..TC-012605, TC-012607..TC-012611, TC-012614..TC-012615 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/a_toda_hora_banco_popular_pinless_debit/Defect_Report.md>))<br>• `a_toda_hora_global_pinless_debit` - 67 TC / 0 TD: TC-019518..TC-019533, TC-019535..TC-019544, TC-019546..TC-019579, TC-019581..TC-019585, TC-019588..TC-019589 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/a_toda_hora_global_pinless_debit/Defect_Report.md>))<br>• `accel_pinless_debit` - 165 TC / 0 TD: TC-007587..TC-007600, TC-007602..TC-007612, TC-007614..TC-007641, TC-007643..TC-007661, TC-007663..TC-007672, TC-007674..TC-007714, TC-007716..TC-007742, TC-007744..TC-007749, TC-007751..TC-007753, TC-007755..TC-007756, TC-007759..TC-007760, TC-007762..TC-007763 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/accel_pinless_debit/Defect_Report.md>))<br>• `bank_of_america_direct_pinless_debit` - 67 TC / 0 TD: TC-014628..TC-014643, TC-014645..TC-014654, TC-014656..TC-014689, TC-014691..TC-014695, TC-014698..TC-014699 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/bank_of_america_direct_pinless_debit/Defect_Report.md>))<br>• `bank_of_america_paypoint_pinless_debit` - 67 TC / 0 TD: TC-014038..TC-014053, TC-014055..TC-014064, TC-014066..TC-014099, TC-014101..TC-014105, TC-014108..TC-014109 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/bank_of_america_paypoint_pinless_debit/Defect_Report.md>))<br>• `connectpay_pinless_debit` - 67 TC / 0 TD: TC-014923..TC-014938, TC-014940..TC-014949, TC-014951..TC-014984, TC-014986..TC-014990, TC-014993..TC-014994 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/connectpay_pinless_debit/Defect_Report.md>))<br>• `credit_union_24_fid_pinless_debit` - 67 TC / 0 TD: TC-020738..TC-020753, TC-020755..TC-020764, TC-020766..TC-020799, TC-020801..TC-020805, TC-020808..TC-020809 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/credit_union_24_fid_pinless_debit/Defect_Report.md>))<br>• `interlink_pinless_debit` - 158 TC / 0 TD: TC-016155..TC-016168, TC-016170..TC-016180, TC-016182..TC-016209, TC-016211..TC-016229, TC-016231..TC-016240, TC-016242..TC-016275, TC-016277..TC-016303, TC-016305..TC-016310, TC-016312..TC-016314, TC-016316..TC-016317, TC-016320..TC-016321, TC-016323..TC-016324 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/interlink_pinless_debit/Defect_Report.md>))<br>• `jeanie_direct_pinless_debit` - 67 TC / 0 TD: TC-026245..TC-026260, TC-026262..TC-026271, TC-026273..TC-026306, TC-026308..TC-026312, TC-026315..TC-026316 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/jeanie_direct_pinless_debit/Defect_Report.md>))<br>• `maestro_direct_pinless_debit` - 163 TC / 0 TD: TC-013637..TC-013651, TC-013653..TC-013663, TC-013665..TC-013693, TC-013695..TC-013714, TC-013716..TC-013725, TC-013727..TC-013761, TC-013763..TC-013790, TC-013792..TC-013797, TC-013799..TC-013801, TC-013803..TC-013804, TC-013807..TC-013808, TC-013810..TC-013811 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/maestro_direct_pinless_debit/Defect_Report.md>))<br>• `nyce_pinless_debit` - 173 TC / 0 TD: TC-009679..TC-009692, TC-009694..TC-009704, TC-009706..TC-009734, TC-009736..TC-009755, TC-009757..TC-009766, TC-009768..TC-009812, TC-009814..TC-009841, TC-009843..TC-009849, TC-009851..TC-009853, TC-009855..TC-009856, TC-009859..TC-009860, TC-009862..TC-009863 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/nyce_pinless_debit/Defect_Report.md>))<br>• `optis_omaha_cycle_pinless_debit` - 67 TC / 0 TD: TC-024381..TC-024396, TC-024398..TC-024407, TC-024409..TC-024442, TC-024444..TC-024448, TC-024451..TC-024452 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/optis_omaha_cycle_pinless_debit/Defect_Report.md>))<br>• `pulse_pinless_debit` - 174 TC / 0 TD: **TC-004443**..TC-004456, TC-004458..TC-004468, TC-004470..TC-004498, TC-004500..TC-004519, TC-004521..TC-004530, TC-004532..TC-004577, TC-004579..TC-004606, TC-004608..TC-004614, TC-004616..TC-004618, TC-004620..TC-004621, TC-004624..TC-004625, TC-004627..TC-004628 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/pulse_pinless_debit/Defect_Report.md>))<br>• `shazam_pinless_debit` - 158 TC / 0 TD: TC-018752..TC-018765, TC-018767..TC-018777, TC-018779..TC-018806, TC-018808..TC-018826, TC-018828..TC-018837, TC-018839..TC-018872, TC-018874..TC-018900, TC-018902..TC-018907, TC-018909..TC-018911, TC-018913..TC-018914, TC-018917..TC-018918, TC-018920..TC-018921 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/shazam_pinless_debit/Defect_Report.md>))<br>• `star_pinless_debit` - 163 TC / 0 TD: TC-005129..TC-005142, TC-005144..TC-005154, TC-005156..TC-005184, TC-005186..TC-005205, TC-005207..TC-005216, TC-005218..TC-005252, TC-005254..TC-005281, TC-005283..TC-005289, TC-005291..TC-005293, TC-005295..TC-005296, TC-005299..TC-005300, TC-005302..TC-005303 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/star_pinless_debit/Defect_Report.md>))<br>• `wells_fargo_direct_pinless_debit` - 67 TC / 0 TD: TC-015218..TC-015233, TC-015235..TC-015244, TC-015246..TC-015279, TC-015281..TC-015285, TC-015288..TC-015289 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/wells_fargo_direct_pinless_debit/Defect_Report.md>))<br>• `wells_fargo_paypoint_pinless_debit` - 67 TC / 0 TD: TC-014333..TC-014348, TC-014350..TC-014359, TC-014361..TC-014394, TC-014396..TC-014400, TC-014403..TC-014404 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/wells_fargo_paypoint_pinless_debit/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test design defect**<br>(Card program support)<br>`D-PRG-011` · High

</td>
<td align="left" valign="top">

**PINless POS Debit test cases send no Cash Amount.**<br><br>**Why this is a defect:** 2026-5 excludes transactions with cashback from PINless POS Debit.<br><br>**Effect:** Every such request is a transaction the PINless program excludes, so the test cannot pass as designed.<br><br>**Fix:** Leave Cash Amount empty in PINless POS Debit test cases (or design a negative test expecting the exclusion).<br><br>**Review:** ❌ confirmed - Every PINless test case requests a Cash Amount, but transactions with cashback are excluded from PINless POS Debit (p.106).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.106 (10-27)**, 10.3.2 Supported Transaction Types: "The following exclusions are applicable for PINless POS Debit transactions:" ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=106>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.106 (10-27)**, 10.3.2 Supported Transaction Types: "Transactions with cashback" ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=106>)

</td>
<td align="left" valign="top">

**BR `pulse_pinless_debit`**<br>**Worked example - TC-004443** (BR9_TS1_TC4) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Test case record (test_cases.jsonl → /request/Standard Message Data Segment):**

```jsonc
{
  "Segment Type": {
    "value": "100",
    "method": "fixed_value",
    "source_page": 223,
    "flags": [],
    "element_no": "85",
    "data_ref": {
      "segment": "100",
      "element": "Segment Type",
      "variant": "valid"
    }
  },
  "Segment Length": {
    "value": null,
    "method": "derived_at_wire_encoding",
    "source_page": 223,
    "flags": [
      "SEGMENT_ROW_LENGTH: 'Segment Length' is limited to 3 by its own segment row (element maximum 4)",
      "DERIVED_AT_WIRE_ENCODING: 'Segment Length''s own spec text defines its value as computed from other rendered content (e.g. segment/element lengths), never synthesized"
    ],
    "element_no": "84",
    "data_ref": {
      "segment": "100",
      "element": "Segment Length",
      "variant": "valid"
    }
  },
  "Information Byte": {
    "value": "0",
    "method": "test_data_config_value",
    "source_page": 223,
    "flags": [
      "QE_EXAMPLE_SUPERSEDED_BY_USER_VALUE: 'Information Byte' has QE example value(s); the client-entered value is used instead",
      "QE_SAMPLE_VALUE_UNGATED: Is the QE-sample value '0' of 'Information Byte' valid for PINLESS_DEBIT/PULSE? No promoted capability gate (element.Information Byte) decides it - sent as before; SME to confirm",
      "QE_SAMPLE_VALUE_UNCONFIRMED: step 1: Information Byte='0' - Is QE-sample value '0' of 'Information Byte' valid for {'program': 'PINLESS_DEBIT', 'network': 'PULSE'}? No promoted capability gate (element.Information Byte) confirms it."
    ],
    "library_provisional": true,
    "library_source": "qe_sample_observed",
    "library_source_samples": [
      "platform/Bypass/specs/ATL105/test_data/atl105_test_data.json 'Information Byte' (qe_sample; sample-run (Copilot, dev approval); 2026-10-08T15:10:01.733022+00:00)"
    ],
    "sme_question": "Is the QE-sample value '0' of 'Information Byte' valid for PINLESS_DEBIT/PULSE? No promoted capability gate (element.Information Byte) decides it",
    "element_no": "44",
    "data_ref": {
      "segment": "100",
      "element": "Information Byte",
      "variant": "valid"
    }
  },
  "Terminal Identifier": {
    "value": "JX41894821001",
    "method": "realistic_terminal_id",
    "source_page": 223,
    "flags": [
      "TERMINAL_ID_PER_MERCHANT: one Terminal Identifier per merchant terminal (element 102, p.417); State Code = numeric ANSI code (Appendix D, p.514)"
    ],
    "element_no": "102",
    "data_ref": {
      "segment": "100",
      "element": "Terminal Identifier",
      "variant": "valid"
    },
    "value_basis": {
      "source": "realistic_terminal_id",
      "status": "generated",
      "evidence": [
        "TERMINAL_ID_PER_MERCHANT: one Terminal Identifier per merchant terminal (element 102, p.417); State Code = numeric ANSI code (Appendix D, p.514)"
      ]
    }
  },
  "Prompt Code": {
    "value": null,
    "method": "awaiting_client_value",
    "source_page": 223,
    "flags": [
      "AWAITING_SME_VALUE: card_type - ATL105 states no Appendix E Card Type for PINless POS Debit: is it the debit card type of the network (011/012) or 020 with Table 021 (Settlement Data Acceptance Flag)? (QE Q6)"
    ],
    "element_no": "78",
    "data_ref": {
      "segment": "100",
      "element": "Prompt Code",
      "variant": "missing"
    },
    "scenario_named": true,
    "value_basis": {
      "source": "awaiting_client_value",
      "status": "awaiting_client",
      "evidence": [
        "AWAITING_SME_VALUE: card_type - ATL105 states no Appendix E Card Type for PINless POS Debit: is it the debit card type of the network (011/012) or 020 with Table 021 (Settlement Data Acceptance Flag)? (QE Q6)"
      ]
    },
    "awaiting_reason": "AWAITING_SME_VALUE: card_type - ATL105 states no Appendix E Card Type for PINless POS Debit: is it the debit card type of the network (011/012) or 020 with Table 021 (Settlement Data Acceptance Flag)? (QE Q6)",
    "provisional_value": "8020",
    "provisional_basis": "format-only stand-in from the element's own layout; awaiting client/device value, not evidence"
  },
  "Account Number": {
    "value": null,
    "method": "awaiting_client_value",
    "source_page": 224,
    "flags": [
      "AWAITING_CLIENT_VALUE: client card profile for network PULSE, program PINLESS_DEBIT"
    ],
    "element_no": "2",
    "data_ref": {
      "segment": "100",
      "element": "Account Number",
      "variant": "missing"
    },
    "value_basis": {
      "source": "awaiting_client_value",
      "status": "awaiting_client",
      "evidence": [
        "AWAITING_CLIENT_VALUE: client card profile for network PULSE, program PINLESS_DEBIT"
      ]
    },
    "awaiting_reason": "client card profile for network PULSE, program PINLESS_DEBIT",
    "provisional_value": "904166006639783463142890",
    "provisional_basis": "format-only stand-in; client card profile required"
  },
  "Card Discretionary Block Data": {
    "value": null,
    "method": "awaiting_client_value",
    "source_page": 224,
    "flags": [
      "AWAITING_CLIENT_VALUE: Card Discretionary Block Data = data read from the card (p.371) of the client's test card"
    ],
    "element_no": "12",
    "data_ref": {
      "segment": "100",
      "element": "Card Discretionary Block Data",
      "variant": "missing"
    },
    "value_basis": {
      "source": "awaiting_client_value",
      "status": "awaiting_client",
      "evidence": [
        "AWAITING_CLIENT_VALUE: Card Discretionary Block Data = data read from the card (p.371) of the client's test card"
      ]
    },
    "awaiting_reason": "data read from the card (p.371) of the client's test card, together with its Account Number",
    "provisional_value": "350352622772780088316644392236873586617178384952956",
    "provisional_basis": "format-only stand-in; client card profile required"
  },
  "Encrypted PIN Block Data": {
    "value": null,
    "method": "awaiting_client_value",
    "source_page": 224,
    "flags": [
      "AWAITING_CLIENT_VALUE: Encrypted PIN Block Data is produced by the client's PIN device / test keys; a synthesized literal ('16') is never sent"
    ],
    "element_no": "33",
    "data_ref": {
      "segment": "100",
      "element": "Encrypted PIN Block Data",
      "variant": "missing"
    },
    "value_basis": {
      "source": "awaiting_client_value",
      "status": "awaiting_client",
      "evidence": [
        "AWAITING_CLIENT_VALUE: Encrypted PIN Block Data is produced by the client's PIN device / test keys; a synthesized literal ('16') is never sent"
      ]
    },
    "awaiting_reason": "value from the client's PIN encryption device / test key profile",
    "provisional_value": "1101DD67555834B66BE7FE62D2D033B1B33F",
    "provisional_basis": "format-only stand-in using content codec hex (the element's own description); awaiting client/device value, not evidence"
  },
  "Pump/Lane Number": {
    "value": "1",
    "method": "qe_example_value",
    "source_page": 224,
    "flags": [
      "SEGMENT_SCENARIO_FIELD_INCLUDED: this field's segment is sent by a segment-level scenario (segment_directives) — its inclusion is asserted by that scenario, not by the generic inclusion profile"
    ],
    "element_no": "79",
    "data_ref": {
      "segment": "100",
      "element": "Pump/Lane Number",
      "variant": "valid"
    }
  },
  "Fuel Purchase Amount": {
    "value": "1",
    "method": "qe_example_value",
    "source_page": 224,
    "flags": [
      "SEGMENT_SCENARIO_FIELD_INCLUDED: this field's segment is sent by a segment-level scenario (segment_directives) — its inclusion is asserted by that scenario, not by the generic inclusion profile"
    ],
    "element_no": "41",
    "data_ref": {
      "segment": "100",
      "element": "Fuel Purchase Amount",
      "variant": "valid"
    }
  },
  "Nonfuel Amount": {
    "value": "1500",
    "method": "scenario_parameter_literal",
    "source_page": 224,
    "flags": [],
    "element_no": "58",
    "data_ref": {
      "segment": "100",
      "element": "Nonfuel Amount",
      "variant": "valid"
    },
    "scenario_named": true
  },
  "Tax Amount": {
    "value": "1",
    "method": "qe_example_value",
    "source_page": 224,
    "flags": [
      "SEGMENT_SCENARIO_FIELD_INCLUDED: this field's segment is sent by a segment-level scenario (segment_directives) — its inclusion is asserted by that scenario, not by the generic inclusion profile"
    ],
    "element_no": "99",
    "data_ref": {
      "segment": "100",
      "element": "Tax Amount",
      "variant": "valid"
    }
  },
  "Cash Amount": {
    "value": "1",  // ❌ ACTUAL "1" → ✅ EXPECTED: (empty) - no cash back  [D-PRG-011]
    "method": "qe_example_value",
    "source_page": 224,
    "flags": [
      "SEGMENT_SCENARIO_FIELD_INCLUDED: this field's segment is sent by a segment-level scenario (segment_directives) — its inclusion is asserted by that scenario, not by the generic inclusion profile"
    ],
    "element_no": "17",
    "data_ref": {
      "segment": "100",
      "element": "Cash Amount",
      "variant": "valid"
    }
  },
  "Sequence Number": {
    "value": "044431",
    "method": "qe_example_value",
    "source_page": 224,
    "flags": [
      "SEQUENCE_ALLOCATED: unique per terminal across the run set; follow-ons carry the original's number (element 86, p.409, BR-409-3)"
    ],
    "element_no": "86",
    "data_ref": {
      "segment": "100",
      "element": "Sequence Number",
      "variant": "valid"
    },
    "value_basis": {
      "source": "sequence_allocator",
      "status": "generated",
      "basis": "SEQUENCE_ALLOCATED: unique per terminal across the run set; follow-ons carry the original's number (element 86, p.409, BR-409-3)",
      "context": {
        "test_case": "TC-004443"
      }
    }
  },
  "Approval Number": {
    "value": "ROVM6M",
    "method": "format_synthesis",
    "source_page": 224,
    "flags": [
      "UNTRUSTED_VALID_VALUES: attribute's valid_values_parsed skipped (heuristically/unstructured-parsed from narrative text)",
      "SEGMENT_SCENARIO_FIELD_INCLUDED: this field's segment is sent by a segment-level scenario (segment_directives) — its inclusion is asserted by that scenario, not by the generic inclusion profile"
    ],
    "element_no": "5",
    "data_ref": {
      "segment": "100",
      "element": "Approval Number",
      "variant": "valid"
    }
  },
  "Local Date and Local Time": {
    "value": "0615251430",
    "method": "qe_example_value",
    "source_page": 225,
    "flags": [
      "SEGMENT_SCENARIO_FIELD_INCLUDED: this field's segment is sent by a segment-level scenario (segment_directives) — its inclusion is asserted by that scenario, not by the generic inclusion profile"
    ],
    "element_no": "49",
    "data_ref": {
      "segment": "100",
      "element": "Local Date and Local Time",
      "variant": "valid"
    }
  },
  "Partial Approval Indicator": {
    "value": "1",
    "method": "test_data_config_value",
    "source_page": 225,
    "flags": [
      "QE_EXAMPLE_SUPERSEDED_BY_USER_VALUE: 'Partial Approval Indicator' has QE example value(s); the client-entered value is used instead",
      "QE_SAMPLE_VALUE_UNGATED: Is the QE-sample value '1' of 'Partial Approval Indicator' valid for PINLESS_DEBIT/PULSE? No promoted capability gate (element.Partial Approval Indicator) decides it - sent as before; SME to confirm",
      "QE_SAMPLE_VALUE_UNCONFIRMED: step 1: Partial Approval Indicator='1' - Is QE-sample value '1' of 'Partial Approval Indicator' valid for {'program': 'PINLESS_DEBIT', 'network': 'PULSE'}? No promoted capability gate (element.Partial Approval Indicator) confirms it."
    ],
    "library_provisional": true,
    "library_source": "qe_sample_observed",
    "library_source_samples": [
      "platform/Bypass/specs/ATL105/test_data/atl105_test_data.json 'Partial Approval Indicator' (qe_sample; sample-run (Copilot, dev approval); 2026-10-08T15:10:01.733022+00:00)"
    ],
    "sme_question": "Is the QE-sample value '1' of 'Partial Approval Indicator' valid for PINLESS_DEBIT/PULSE? No promoted capability gate (element.Partial Approval Indicator) decides it",
    "element_no": "121",
    "data_ref": {
      "segment": "100",
      "element": "Partial Approval Indicator",
      "variant": "valid"
    }
  }
}
```

**What is wrong:** `/request/Standard Message Data Segment/Cash Amount/value`<br>• **Actual** = `1` ❌<br>• **Expected** = (empty) - no cash back ✅<br>• **Note**: PINless POS Debit: Cash Amount requested at request<br><br>**Check by hand:** [test_cases.jsonl](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/pulse_pinless_debit/test_cases/test_cases.jsonl>) → `/request/Standard Message Data Segment/Cash Amount/value` → [PDF p.106](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=106>)

</td>
</tr>
</tbody>
</table>

---

## Defect 33: Loyalty Card Data Segment is sent without its Segment Type 108

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Test cases / test data included</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Description</th>
<th align="left" valign="top">Example test data</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

33

</td>
<td align="left" valign="top">

**16 of 99 BRs; 16 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 16 · `needs_client_input` 16<br>• `alliance_data_systems_proprietary` - 1 TC / 1 TD: **TC-025008** ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/alliance_data_systems_proprietary/Defect_Report.md>))<br>• `car_care_proprietary` - 1 TC / 1 TD: TC-013185 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/car_care_proprietary/Defect_Report.md>))<br>• `citi_proprietary` - 1 TC / 1 TD: TC-010705 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/citi_proprietary/Defect_Report.md>))<br>• `comdata_corporation_proprietary` - 1 TC / 1 TD: TC-024162 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/comdata_corporation_proprietary/Defect_Report.md>))<br>• `eca_telecheck_debit_proprietary` - 1 TC / 1 TD: TC-011917 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/eca_telecheck_debit_proprietary/Defect_Report.md>))<br>• `hsbc_direct_proprietary` - 1 TC / 1 TD: TC-012325 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/hsbc_direct_proprietary/Defect_Report.md>))<br>• `hsbc_paypoint_proprietary` - 1 TC / 1 TD: TC-018093 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/hsbc_paypoint_proprietary/Defect_Report.md>))<br>• `mastercard_fleet` - 1 TC / 1 TD: TC-002693 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/mastercard_fleet/Defect_Report.md>))<br>• `optum_proprietary` - 1 TC / 1 TD: TC-026729 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/optum_proprietary/Defect_Report.md>))<br>• `sinclair_proprietary` - 1 TC / 1 TD: TC-022445 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/sinclair_proprietary/Defect_Report.md>))<br>• `sun_oil_proprietary` - 1 TC / 1 TD: TC-011361 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/sun_oil_proprietary/Defect_Report.md>))<br>• `texaco_proprietary` - 1 TC / 1 TD: TC-008179 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/texaco_proprietary/Defect_Report.md>))<br>• `unocal_corporation_proprietary` - 1 TC / 1 TD: TC-025798 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/unocal_corporation_proprietary/Defect_Report.md>))<br>• `valero_proprietary` - 1 TC / 1 TD: TC-003980 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/valero_proprietary/Defect_Report.md>))<br>• `voyager_fleet` - 1 TC / 1 TD: TC-025390 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/voyager_fleet/Defect_Report.md>))<br>• `wright_express_fleet` - 1 TC / 1 TD: TC-021434 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/wright_express_fleet/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test data defect**<br>(Message structure / Segment Length)<br>`D-MSG-009` · High

</td>
<td align="left" valign="top">

**Field 1 of Data Segment No. 108 is the required Segment Type with the fixed value 108.**<br><br>**Why this is a defect:** 2026-5 defines Segment Type as required (R) with the fixed value 108 for the Loyalty Card Data Segment; an empty value does not identify the segment.<br><br>**Effect:** The loyalty data cannot be located, and a negative test that targets another loyalty field fails for this unintended reason instead.<br><br>**Fix:** Set Segment Type to 108; keep only the declared negative target wrong.<br><br>**Review:** ❌ confirmed - The Loyalty Card Data Segment is sent with an empty Segment Type; p.238 defines the fixed value 108 (the declared target of these negative tests is Payment Tender Type).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.238 (12-21)**, 12.7 Loyalty Card Data Segment: "This section describes Data Segment No. 108, Loyalty Card Data Segment." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=238>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.238 (12-21)**, 12.7 Loyalty Card Data Segment: "Fixed value:  108" ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=238>)

</td>
<td align="left" valign="top">

**BR `alliance_data_systems_proprietary`**<br>**Worked example - TC-025008** (BR93_TS83_TC1) · Negative · N-C4 · negative class empty_value<br>**Name:** *BUYPASS ATL105 Alliance Data Systems Proprietary SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture Required field Payment Tender Type sent empty → declined*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 None (Transaction Type None, entry mode None) → EMV Financial Transaction Request<br>**Step 1 -  - EMV Financial Transaction Request** ([TD-TC-025008.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/alliance_data_systems_proprietary/test_data/TD-TC-025008.json>)) 🎯 negative target: Loyalty Card Data Segment/PaymentTenderType

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "05",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "127",
      "InformationByte": "0",
      "TerminalIdentifier": "KC47645707001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "052"
      },
      "AccountNumber": "755890254265683357663519",
      "CardDiscretionaryBlockData": "239377917527946719543689733338139942768371160414726",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "250081",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "400",
      "UnitofMeasure": "U",
      "Quantity": "01",
      "UnitPrice": "21500",
      "ProductAmount": "1500"
    },
    "Loyalty Card Data Segment": {
      "SegmentType": "",  // ❌ ACTUAL "" → ✅ EXPECTED: 108  [D-MSG-009]
      "SegmentLength": "059",
      "LoyaltyProgramID": "",
      "LoyaltyAccountNumber": "",
      "PointstoRedeem": "",
      "CouponID": "",
      "CouponAmount": "",
      "UpdateCode": "",
      "StreetAddress": "",
      "PhoneNumberLoyalty": "",
      "ExpirationDate": "",
      "PaymentTenderType": "",
      "LoyaltyTrack2Data": "80186635591132442313474111538738379179",
      "LoyaltyInformationVersion": "",
      "UnitofWork": ""
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "042",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "1168",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "025",
      "EMVChipDataLength": "266",
      "EMVChipData": "01315F2A02000082020000840700000000000000950500000000009A030000009C01009F02060000000000009F03060000000000009F100800000000000000009F1A0200009F1E0800000000000000009F260800000000000000009F2701009F33030000009F34030000009F3501009F360200009F3704000000009F41030000009F530100",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "984",
      "EMVAdditionalInformation": "XTIDDBYVZZNKA8EVXWNQ9IDPCXZSSHJUCR5ARUFORHR0BNSVP9F0JFEE4C8GNJ8VHZ87VJUVNZB0B3L3FZMPQS5RV1S7ZPJ40S6P15VPLX2O1IF3V10GDIQU9987OVV2HCO3IN6TI2UG9I4FIGNGGU2NLEEEXHZ1YXN3428G2NDYSWK21247SEJ9AQOBKV3BJOYN72O3KJ18GEAVK5OHRTPN938OSCZACXTDHIY5MNJZKX11S0YJ0DSXE9XRXY3965XP0YNUXW3O4C62ZOCDI7I2GNDLQ32F2MAASBHU1EU6073NMDY0A8IXRQU49OL750OXQ7EC33LK3POA5TVCYBFI6SLCCIPJF54MXUXL6IOMG5X77QPH9O0VCV3NVL8QX36H6NRU6UF14DSF3W2776A5NW9PA9ZXCLE5JE8G6JVN41KZKL2GP5OCBNNYY0HTTGNFKV3DU8T15TY18JXB999D7XPUA0E8F4BJIETNNI152QOMXOD5FUU1LGO1ROWAYWEHURC6TLQ5T9E9LQL0RYYCSJF64A7KQC4SD0BZOAG12D9EMPZ9IWXIKUTSJ8064Z35RMUYTDF307SQ2N1688R8QTJ3GLN6XSQHLHZZDP3EP6VSHVOZIIJDLVQ2G35TPAYEZOBR1TJVUF7T9T3HZFLEOTERJPSL0QP4F9EVRZ3XOO5D2MGH4NM1STX640BKTCY88Y6S5INCJOM4SRWE8XWY49W702NF9RW5G118TJTZB85T0IIHT0ED08IBA2ME6RPNYU9FTA1UJOJZI0DFX3IYMOEQ2GWHKX8DM5UX5LLV74CTHZYV5JB1YCOWFX8R877XDNALZIBO96G444EZA20VJKHO1XD4I7DNGRDHHHTKL8BF4G3X632X8T217PBJWZ8D650D04CNFSSICUQ01W6M3OKPNF9MOLN6A3WF09G84LOT63V84TENX4EHTS5PCE8E2ANIGMRLIO9PTMCDFEQJ"
    }
  }
}
```

**What is wrong:** Step 1 **Loyalty Card Data Segment → SegmentType**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = 108 ✅<br>• **Corrected value** = `108`<br>• **Note**: Loyalty Card Data Segment (Data Segment No. 108)<br><br>**Check by hand:** [TD-TC-025008.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/alliance_data_systems_proprietary/test_data/TD-TC-025008.json>) → `/EMV Financial Transaction Request/Loyalty Card Data Segment/SegmentType` → [PDF p.238](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=238>)

</td>
</tr>
</tbody>
</table>

---

## Defect 34: Transaction type not supported for EBT processing

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Test cases / test data included</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Description</th>
<th align="left" valign="top">Example test data</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

34

</td>
<td align="left" valign="top">

**16 of 99 BRs; 206 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 206 · `needs_client_input` 141 · `requires_review` 206 · `blocked_verification` 141<br>• `a_toda_hora_banco_popular_ebt` - 5 TC / 0 TD: TC-012657..TC-012661 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/a_toda_hora_banco_popular_ebt/Defect_Report.md>))<br>• `a_toda_hora_global_ebt` - 5 TC / 0 TD: TC-019631..TC-019635 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/a_toda_hora_global_ebt/Defect_Report.md>))<br>• `acs_direct_ebt` - 5 TC / 0 TD: TC-022482..TC-022486 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/acs_direct_ebt/Defect_Report.md>))<br>• `acs_wic_ebt` - 47 TC / 0 TD: TC-023233..TC-023235, **TC-023327**..TC-023334, TC-023336..TC-023338, TC-023341..TC-023348, TC-023350..TC-023352, TC-023355..TC-023362, TC-023364..TC-023366, TC-023369..TC-023376, TC-023378..TC-023380 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/acs_wic_ebt/Defect_Report.md>))<br>• `bank_of_america_deluxe_ebt` - 5 TC / 0 TD: TC-016820..TC-016824 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/bank_of_america_deluxe_ebt/Defect_Report.md>))<br>• `deluxe_ebt` - 5 TC / 0 TD: TC-018966..TC-018970 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/deluxe_ebt/Defect_Report.md>))<br>• `eds_ebt` - 5 TC / 0 TD: TC-023051..TC-023055 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/eds_ebt/Defect_Report.md>))<br>• `kentucky_ebt` - 47 TC / 0 TD: TC-021884..TC-021886, TC-021978..TC-021985, TC-021987..TC-021989, TC-021992..TC-021999, TC-022001..TC-022003, TC-022006..TC-022013, TC-022015..TC-022017, TC-022020..TC-022027, TC-022029..TC-022031 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/kentucky_ebt/Defect_Report.md>))<br>• `lockheed_martin_ins_ebt` - 5 TC / 0 TD: TC-020371..TC-020375 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/lockheed_martin_ins_ebt/Defect_Report.md>))<br>• `nevada_ebt` - 47 TC / 0 TD: TC-021669..TC-021671, TC-021763..TC-021770, TC-021772..TC-021774, TC-021777..TC-021784, TC-021786..TC-021788, TC-021791..TC-021798, TC-021800..TC-021802, TC-021805..TC-021812, TC-021814..TC-021816 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/nevada_ebt/Defect_Report.md>))<br>• `northeast_coalition_of_states_ebt` - 5 TC / 0 TD: TC-019816..TC-019820 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/northeast_coalition_of_states_ebt/Defect_Report.md>))<br>• `southern_alliance_of_states_ebt` - 5 TC / 0 TD: TC-020186..TC-020190 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/southern_alliance_of_states_ebt/Defect_Report.md>))<br>• `transactive_ebt_illinois_ebt` - 5 TC / 0 TD: TC-019151..TC-019155 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/transactive_ebt_illinois_ebt/Defect_Report.md>))<br>• `transactive_ebt_texas_ebt` - 5 TC / 0 TD: TC-017005..TC-017009 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/transactive_ebt_texas_ebt/Defect_Report.md>))<br>• `walmart_mdex_ebt` - 5 TC / 0 TD: TC-016635..TC-016639 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/walmart_mdex_ebt/Defect_Report.md>))<br>• `western_states_ebt_association_ebt` - 5 TC / 0 TD: TC-020001..TC-020005 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/western_states_ebt_association_ebt/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test design defect**<br>(Card program support)<br>`D-PRG-009` · High

</td>
<td align="left" valign="top">

**Test cases for EBT processing use only the transaction types 2026-5 lists as supported for it.**<br><br>**Why this is a defect:** 2026-5 lists the transaction types supported for EBT processing; the declared legs use a type outside that list.<br><br>**Effect:** The test case can never run as designed on the BUYPASS platform; its expected outcome cannot be verified.<br><br>**Fix:** Remove the test case or redesign it with a supported transaction type (or as a negative test that expects the decline).<br><br>**Review:** ❌ confirmed - EBT test cases use Authorization Only (3), Mail/Phone (6/B), Account Verification (A) and Cancellation (S), which 10.5.3 (p.114) does not list for EBT.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.114 (10-35)**, 10.5.3 Supported Transaction Types: "The following transaction types are supported for EBT processing:" ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=114>)

</td>
<td align="left" valign="top">

**BR `acs_wic_ebt`**<br>**Worked example - TC-023327** (BR87_TS5_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS Magnetic Stripe Authorization Only → approved*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/0):**

```jsonc
{
  "step": 1,
  "category": "AUTH_ONLY",
  "category_label": "Authorization Only",
  "role": "auth_only",
  "message": "Financial Transaction Request",
  "code": "3",  // ❌ ACTUAL "3" → ✅ EXPECTED: a transaction type supported for EBT processing  [D-PRG-009]
  "prompt_code": null,
  "entry_code": "90",
  "of": null,
  "links": null,
  "amount": null,
  "follow_on": false,
  "independent": false,
  "required_segments": [
    "100"
  ],
  "link_defs": [],
  "settings": {},
  "execution": [],
  "harness": null,
  "harness_directive": null,
  "generated_tables": {},
  "response_tables": [],
  "outcome_profile": null,
  "unmatched_reference": null,
  "requires_prior_outcome": null,
  "prior_outcome_basis": null,
  "subtype": null,
  "context": null,
  "element_parts": null,
  "expect": {
    "tier": "ASSERT",
    "page": 403,
    "response_code": "2",
    "note": "Approved-Authorization only"
  }
}
```

<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-023327.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/acs_wic_ebt/test_data/TD-TC-023327.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "001"
      },
      "AccountNumber": "716863640816532267668131",
      "CardDiscretionaryBlockData": "613281969809824985326146150505240490531452925325175",
      "EncryptedPINBlockData": "AE2853A85333D5CB26FAA655BA67F23D94B9",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "233271",
      "ApprovalNumber": "EYBN1S",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Fleet Data Segment": {
      "SegmentType": "101",
      "SegmentLength": "131",
      "Odometer": "1",
      "VehicleNumber": "2235189215",
      "JobNumber": "7517609942",
      "DriverIdentificationNumber": "9973370805",
      "FleetEmployeeNumber": "6589744222",
      "License": "2355951857",
      "JobID": "931533446722",
      "Department": "349162330721",
      "CustomerData": "106287598509",
      "UserID": "518808784498",
      "VehicleID": "77684093",
      "FleetTag1": "",
      "FleetTag2": "",
      "FleetTag3": "",
      "FleetTag4": "",
      "FleetTag5": ""
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "001",
      "UnitofMeasure": "G",
      "Quantity": "01",
      "UnitPrice": "21503",
      "ProductAmount": "1503"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "901"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

**What is wrong:** `/tx_legs/0/code`<br>• **Actual** = `3` ❌<br>• **Expected** = a transaction type supported for EBT processing ✅<br>• **Note**: step 1 (auth_only): POS Authorization Only<br><br>**Check by hand:** [test_cases.jsonl](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/acs_wic_ebt/test_cases/test_cases.jsonl>) → `/tx_legs/0/code` → [PDF p.114](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=114>)

</td>
</tr>
</tbody>
</table>

---

## Defect 35: Loyalty Program ID missing from the Loyalty Card Data Segment

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Test cases / test data included</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Description</th>
<th align="left" valign="top">Example test data</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

35

</td>
<td align="left" valign="top">

**16 of 99 BRs; 16 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 16 · `needs_client_input` 16<br>• `alliance_data_systems_proprietary` - 1 TC / 1 TD: **TC-025008** ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/alliance_data_systems_proprietary/Defect_Report.md>))<br>• `car_care_proprietary` - 1 TC / 1 TD: TC-013185 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/car_care_proprietary/Defect_Report.md>))<br>• `citi_proprietary` - 1 TC / 1 TD: TC-010705 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/citi_proprietary/Defect_Report.md>))<br>• `comdata_corporation_proprietary` - 1 TC / 1 TD: TC-024162 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/comdata_corporation_proprietary/Defect_Report.md>))<br>• `eca_telecheck_debit_proprietary` - 1 TC / 1 TD: TC-011917 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/eca_telecheck_debit_proprietary/Defect_Report.md>))<br>• `hsbc_direct_proprietary` - 1 TC / 1 TD: TC-012325 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/hsbc_direct_proprietary/Defect_Report.md>))<br>• `hsbc_paypoint_proprietary` - 1 TC / 1 TD: TC-018093 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/hsbc_paypoint_proprietary/Defect_Report.md>))<br>• `mastercard_fleet` - 1 TC / 1 TD: TC-002693 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/mastercard_fleet/Defect_Report.md>))<br>• `optum_proprietary` - 1 TC / 1 TD: TC-026729 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/optum_proprietary/Defect_Report.md>))<br>• `sinclair_proprietary` - 1 TC / 1 TD: TC-022445 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/sinclair_proprietary/Defect_Report.md>))<br>• `sun_oil_proprietary` - 1 TC / 1 TD: TC-011361 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/sun_oil_proprietary/Defect_Report.md>))<br>• `texaco_proprietary` - 1 TC / 1 TD: TC-008179 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/texaco_proprietary/Defect_Report.md>))<br>• `unocal_corporation_proprietary` - 1 TC / 1 TD: TC-025798 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/unocal_corporation_proprietary/Defect_Report.md>))<br>• `valero_proprietary` - 1 TC / 1 TD: TC-003980 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/valero_proprietary/Defect_Report.md>))<br>• `voyager_fleet` - 1 TC / 1 TD: TC-025390 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/voyager_fleet/Defect_Report.md>))<br>• `wright_express_fleet` - 1 TC / 1 TD: TC-021434 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/wright_express_fleet/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-007` · High

</td>
<td align="left" valign="top">

**Every Loyalty Card Data Segment carries the loyalty card's program ID (up to 6 digits).**<br><br>**Why this is a defect:** 2026-5 marks Loyalty Program ID as required on all loyalty card transactions.<br><br>**Effect:** The host cannot identify the loyalty program; a negative test targeting another field fails for this unintended reason.<br><br>**Fix:** Send the loyalty program ID; keep only the declared negative target wrong.<br><br>**Review:** ❌ confirmed - Loyalty Program ID is empty although Element 138 is required on all loyalty card transactions (p.446); the declared target of these negative tests is Payment Tender Type.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.446 (13-106)**, 13.2 Element 138 Loyalty Program ID: "Identifies the loyalty card’s program ID." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=446>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.446 (13-106)**, 13.2 Element 138 Loyalty Program ID: "Required on all loyalty card transactions." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=446>)

</td>
<td align="left" valign="top">

**BR `alliance_data_systems_proprietary`**<br>**Worked example - TC-025008** (BR93_TS83_TC1) · Negative · N-C4 · negative class empty_value<br>**Name:** *BUYPASS ATL105 Alliance Data Systems Proprietary SAMPLE Petroleum POS EMV Contact Chip Purchase/Capture Required field Payment Tender Type sent empty → declined*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 None (Transaction Type None, entry mode None) → EMV Financial Transaction Request<br>**Step 1 -  - EMV Financial Transaction Request** ([TD-TC-025008.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/alliance_data_systems_proprietary/test_data/TD-TC-025008.json>)) 🎯 negative target: Loyalty Card Data Segment/PaymentTenderType

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "05",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "127",
      "InformationByte": "0",
      "TerminalIdentifier": "KC47645707001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "052"
      },
      "AccountNumber": "755890254265683357663519",
      "CardDiscretionaryBlockData": "239377917527946719543689733338139942768371160414726",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "250081",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "400",
      "UnitofMeasure": "U",
      "Quantity": "01",
      "UnitPrice": "21500",
      "ProductAmount": "1500"
    },
    "Loyalty Card Data Segment": {
      "SegmentType": "",
      "SegmentLength": "059",
      "LoyaltyProgramID": "",  // ❌ ACTUAL "" → ✅ EXPECTED: the loyalty card's program ID (up to 6 digits; required)  [D-PRS-007]
      "LoyaltyAccountNumber": "",
      "PointstoRedeem": "",
      "CouponID": "",
      "CouponAmount": "",
      "UpdateCode": "",
      "StreetAddress": "",
      "PhoneNumberLoyalty": "",
      "ExpirationDate": "",
      "PaymentTenderType": "",
      "LoyaltyTrack2Data": "80186635591132442313474111538738379179",
      "LoyaltyInformationVersion": "",
      "UnitofWork": ""
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "042",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "1168",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "025",
      "EMVChipDataLength": "266",
      "EMVChipData": "01315F2A02000082020000840700000000000000950500000000009A030000009C01009F02060000000000009F03060000000000009F100800000000000000009F1A0200009F1E0800000000000000009F260800000000000000009F2701009F33030000009F34030000009F3501009F360200009F3704000000009F41030000009F530100",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "984",
      "EMVAdditionalInformation": "XTIDDBYVZZNKA8EVXWNQ9IDPCXZSSHJUCR5ARUFORHR0BNSVP9F0JFEE4C8GNJ8VHZ87VJUVNZB0B3L3FZMPQS5RV1S7ZPJ40S6P15VPLX2O1IF3V10GDIQU9987OVV2HCO3IN6TI2UG9I4FIGNGGU2NLEEEXHZ1YXN3428G2NDYSWK21247SEJ9AQOBKV3BJOYN72O3KJ18GEAVK5OHRTPN938OSCZACXTDHIY5MNJZKX11S0YJ0DSXE9XRXY3965XP0YNUXW3O4C62ZOCDI7I2GNDLQ32F2MAASBHU1EU6073NMDY0A8IXRQU49OL750OXQ7EC33LK3POA5TVCYBFI6SLCCIPJF54MXUXL6IOMG5X77QPH9O0VCV3NVL8QX36H6NRU6UF14DSF3W2776A5NW9PA9ZXCLE5JE8G6JVN41KZKL2GP5OCBNNYY0HTTGNFKV3DU8T15TY18JXB999D7XPUA0E8F4BJIETNNI152QOMXOD5FUU1LGO1ROWAYWEHURC6TLQ5T9E9LQL0RYYCSJF64A7KQC4SD0BZOAG12D9EMPZ9IWXIKUTSJ8064Z35RMUYTDF307SQ2N1688R8QTJ3GLN6XSQHLHZZDP3EP6VSHVOZIIJDLVQ2G35TPAYEZOBR1TJVUF7T9T3HZFLEOTERJPSL0QP4F9EVRZ3XOO5D2MGH4NM1STX640BKTCY88Y6S5INCJOM4SRWE8XWY49W702NF9RW5G118TJTZB85T0IIHT0ED08IBA2ME6RPNYU9FTA1UJOJZI0DFX3IYMOEQ2GWHKX8DM5UX5LLV74CTHZYV5JB1YCOWFX8R877XDNALZIBO96G444EZA20VJKHO1XD4I7DNGRDHHHTKL8BF4G3X632X8T217PBJWZ8D650D04CNFSSICUQ01W6M3OKPNF9MOLN6A3WF09G84LOT63V84TENX4EHTS5PCE8E2ANIGMRLIO9PTMCDFEQJ"
    }
  }
}
```

**What is wrong:** Step 1 **Loyalty Card Data Segment → LoyaltyProgramID**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = the loyalty card's program ID (up to 6 digits; required) ✅<br>• **Note**: Loyalty Card Data Segment field 3<br><br>**Check by hand:** [TD-TC-025008.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/alliance_data_systems_proprietary/test_data/TD-TC-025008.json>) → `/EMV Financial Transaction Request/Loyalty Card Data Segment/LoyaltyProgramID` → [PDF p.446](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=446>)

</td>
</tr>
</tbody>
</table>

---

## Defect 36: WIC Discount Amount does not follow Account Type 97 / Amount Type 52 / currency / amount

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Test cases / test data included</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Description</th>
<th align="left" valign="top">Example test data</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

36

</td>
<td align="left" valign="top">

**13 of 99 BRs; 52 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 52 · `needs_client_input` 52 · `requires_review` 52<br>• `a_toda_hora_banco_popular_ebt` - 4 TC / 4 TD: **TC-012637**, TC-012677, TC-012710, TC-012744 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/a_toda_hora_banco_popular_ebt/Defect_Report.md>))<br>• `a_toda_hora_global_ebt` - 4 TC / 4 TD: TC-019611, TC-019651, TC-019684, TC-019718 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/a_toda_hora_global_ebt/Defect_Report.md>))<br>• `acs_direct_ebt` - 4 TC / 4 TD: TC-022462, TC-022502, TC-022535, TC-022569 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/acs_direct_ebt/Defect_Report.md>))<br>• `bank_of_america_deluxe_ebt` - 4 TC / 4 TD: TC-016800, TC-016840, TC-016873, TC-016907 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/bank_of_america_deluxe_ebt/Defect_Report.md>))<br>• `deluxe_ebt` - 4 TC / 4 TD: TC-018946, TC-018986, TC-019019, TC-019053 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/deluxe_ebt/Defect_Report.md>))<br>• `eds_ebt` - 4 TC / 4 TD: TC-023031, TC-023071, TC-023104, TC-023138 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/eds_ebt/Defect_Report.md>))<br>• `lockheed_martin_ins_ebt` - 4 TC / 4 TD: TC-020351, TC-020391, TC-020424, TC-020458 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/lockheed_martin_ins_ebt/Defect_Report.md>))<br>• `northeast_coalition_of_states_ebt` - 4 TC / 4 TD: TC-019796, TC-019836, TC-019869, TC-019903 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/northeast_coalition_of_states_ebt/Defect_Report.md>))<br>• `southern_alliance_of_states_ebt` - 4 TC / 4 TD: TC-020166, TC-020206, TC-020239, TC-020273 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/southern_alliance_of_states_ebt/Defect_Report.md>))<br>• `transactive_ebt_illinois_ebt` - 4 TC / 4 TD: TC-019131, TC-019171, TC-019204, TC-019238 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/transactive_ebt_illinois_ebt/Defect_Report.md>))<br>• `transactive_ebt_texas_ebt` - 4 TC / 4 TD: TC-016985, TC-017025, TC-017058, TC-017092 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/transactive_ebt_texas_ebt/Defect_Report.md>))<br>• `walmart_mdex_ebt` - 4 TC / 4 TD: TC-016615, TC-016655, TC-016688, TC-016722 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/walmart_mdex_ebt/Defect_Report.md>))<br>• `western_states_ebt_association_ebt` - 4 TC / 4 TD: TC-019981, TC-020021, TC-020054, TC-020088 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/western_states_ebt_association_ebt/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-011` · High

</td>
<td align="left" valign="top">

**Each eWIC discount entry is 20 characters: Account Type 97, Amount Type 52, Currency Code, then the amount (0, C or D plus 12 digits).**<br><br>**Why this is a defect:** 2026-5 defines this positional format for WIC Discount Amount with the fixed values 97 and 52.<br><br>**Effect:** The host cannot read the discount, so the eWIC discount/cents-off processing is not tested.<br><br>**Fix:** Build the field as 97 + 52 + currency (e.g. 840) + C/D/0 + 12-digit amount.<br><br>**Review:** ❌ confirmed - WIC Discount Amount is zero-filled instead of Account Type 97 + Amount Type 52 + currency + amount (p.452).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.452 (13-112)**, 13.2 Element 153 WIC Discount Amount: "eWIC merchant discount/cents-off information is transmitted in this field, using the following format:" ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=452>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.452 (13-112)**, 13.2 Element 153 WIC Discount Amount: "Account Type | 97" ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=452>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.452 (13-112)**, 13.2 Element 153 WIC Discount Amount: "Amount Type | 52" ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=452>)

</td>
<td align="left" valign="top">

**BR `a_toda_hora_banco_popular_ebt`**<br>**Worked example - TC-012637** (BR38_TS1_TC12) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-012637.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/a_toda_hora_banco_popular_ebt/test_data/TD-TC-012637.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "073"
      },
      "AccountNumber": "186154522033537522242326",
      "CardDiscretionaryBlockData": "536241898763482796917149754622487663003543672525068",
      "EncryptedPINBlockData": "34A50E478F85252AF1AB5524FB09FE5B8F91",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "126371",
      "ApprovalNumber": "NG9MI1",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "EBT Data Segment": {
      "SegmentType": "103",
      "SegmentLength": "3066",
      "ClerkID": "1",
      "VoucherID": "7897581274",
      "WICDiscountAmount": "0000000000000000000000000000000052648945",  // ❌ ACTUAL "0000000000000000000000000000000052648945" → ✅ EXPECTED: 97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry)  [D-FLD-011]
      "WICProductData": "JUOI3R8EAEP2M0XCLQIYMRPD53I4W2I3QKGI9Z9YCGK0NSSGZBX9MTYZA9155GACOFBLBQP5MXH3JP6E6U06SI6XPH8QT72V7ZMF6291AVLS2IYXQI6TZZICE0CKGUUOOQHHIINQEPWMSE3W5AFPWV6D2VM09OLZ4X6FO2FBWHIF2XY4JL3RBJ8NX6XA6ADFV58B9ZA098WH9FQ5O2VBV4AX8JR820LASLOMPU20AHCYDXHJL3WX6XAGS36V7T5G8V2I3DA2OIX45ES65L1QU5ZUB05IJ7JBW8OGF5LA6CW11PXCP8PS0Y2FDSCMAO91V212GVVETH6AJVTQOS0MI328GNP3ZSFIJMSJQ23H5J5L2QKY5Z59Q9DMJCS8OKEBQFVG9EWKJT3YLNFQSXQ3BK6MPE6OS2PRKGH5W76QWNB6HKVRA3RM65L6CNX12ESXWR58CEA2S37TY7O42FE4MKTHW78F4Q5AR4URQVMW9MQ5QT0SO001APUM59MP3C8JBGB292BENMSZRL1VU3A92B0W3V7VL9FUB9RPKCJ6A06F1E78ZVC734018EJDYT0YF689W3G5W49MYAP2D0M6A6KQMZ5RB0HEC635VSBITLJ25C5AJF2YBJA9ZE6ES1MF26MCM9B0M0P2DDEG0I67RLYYYWLSP19HBVCNWMJXP7LNUNCOE0XFR18703V0I572O2CZU8QZ8G1QM31L4FSCNV23RYMID0VNLSG68HMX80XU08ODVFRYGE29YM3FR242V4M0CCKU0ZBUTHI80U8W3IAEH0EYJ6OMNLC30W4R8HYGSO73Y2ZSQM2VI81L64UW6QGG0Y4S6989ULPELWT4DYKOTRSWZTJUJ5T1IABWSU00OG131YRZBNDA0ZLJVZT1BBAXD1366FTXKPYCQ0LJ93BNRP8KJ8XWUWNA9R6P1Q9V23O5NSJDXTT8JWR2YTCOD2S7KPK0CMSN5YRX95OJBXS0UME38WGI6S3S4VXP8WSBG89ANKNHSUM24GOBVQN9AY2IUQRWH7SAHX7GSGU0LD3VD8WW6IGSXVODUUHCN0VOUE09AX4ZKCJM3WVMTETB8QB8LZA9CKSP4JAY0KBAXKLWRM1SHH9Z4J45NJTCVCP3FORKBY2GPWLOALQ2BW40QBMUQNQ0W0AZLMSDVD5LI6KT8SXVM94W6VJZZ9YCJHLKDXCDU0GAMAPGMWWOPALXPIVW6MT7FRK2ZEI1DFXC4Y4JDPB65K1ICIBMZZ2DLXG626UJ4INXBS85S12N7EW9UUP32Y71MW6F61XXKSXK1AVHM4ZWESNDSAGRX6DO779LX69PFX80ACBEKWQG6ND2RCYEEQG1O39RXBIE7DA3KR2K4LH36ITRD7BA9NGH7GBEDC4D1CNGUXEOLM4UR16FSRKAEF26GFY9NNULMNVY2FBO9B7MTDQHCOQ68SLA5KYQC1N9ZIHQ1RXET03CJMPZZMMZSY9VJ2I5G2MTMHLMBJZCS0QI5MFFP9YL5M0NWWSXXTHBV9M09VG63SQVUD9PSHYT5279K6GIX67JLJLJJAIXAQK1XM68TOYHQXW3K8L6SCZX4ZI8Y9L0K547X6140GIWKNK7EM1FTH289D9AUGBNH2KWCALBXGELGPJNT7KBHPQ0N6NJHA2T5084H7HZLVZL11PZS0SOKEJCCB9O00BKYK293SGDAQM0DMRQ5IRMRROCRA30WA5D3AMIZY96JKIHXJGHRNK1X0YUFH1TESYDI6MYOZE68SP9HU0GE9XWZA1AXJBBH011OZIOWS1G6XKSYY596AH52REN49JWRFZQAM2V0EICECC6JTOBGU3N0DS1RSG30Q7T51OKJVR65GE9IMNV6DG2EMMT139R6QLMM0RD91FBTPWRRU50O6DU4QRXQYMBCJC2RM4CCMA5OJ9JSQLU8BH5BJOL13HL5DFA7H2WKF50A05I8A01O66PLP1ZDO96S00Q7EIV360ZQD9X3CWWTESZST1J03G8E98MHXDYHTW1KL6IEGI4SULI3S71HR1GQVDFUS2ZF0H2OJ0367XBCKQGO2B73H13CKOBNE7UFXI7G4B9PPHIIB5VPJYXEGTD83Y1O2JVWIM39OQ7BWQFPLZ8DU6YYYM5LQTTCTQOCGF6TPCK6NNSV67PY7BCXLWAZMROT7SCD24UJHY2PKMMERK794QK2ZV8JRDPT2M4HZUBTMAGA0J5KNCY351HJ63WWB1Y1L30WIJ0FNJNWDYHIKQ5E0XNUNCX22A29HD2TJNEQYNLDDYREYTIJKPURC88JHA98W59YIJANLPQ96HUABLWIK2A03ACMD0U2ZLV4PEYB4TBOLBOYMEYFP2NQ9ZFL4S02YDNFNQ8ZB047K0V3Y62HZQ3GBGUAXTSYZSTTSN8WYCYV9DXZXE7IG4JWKBSCQJL6SHJ5H2GSSNZRV6MO6AT31CQ18DAZT8UO2ULT6LK0TQFCPJ7ZPPSR2LNAKSPZ4V3KBTFPF2Q9CVQI0NRRANMXNUMMC8BHDQBWJDIO6LSMF0AW0SLW6O14AMEFD2FXWX6ML2P8JVLI0FP3VU39H1PDAMXN7H6OZCYN8RE16KSFNH92M5LB5D5HAX5EJ4P4K5KQB7MCBQQQ7TJ1QDNA2E03S4SCCD8FULKRVWTVUEPBH3AZAMW1JO18V727N0GFECQQ0C05U05PTKCBBWLCL7KZTY45WD0R0QDFMNKGEFSL6PD7CI5ZBNAIGMV7RP3SS4HCZQCQ6UC4YHWLAKEUXGVB6RYP8AWN7BWBO2U5U58L1CH2L48LHLMK95JBSBFYWE25D3JE12Z42B8NIO3FHAGCX1OY3PKZNYC0744DPFOM56FUEANC0LJ1BDUNF6JBR7M1H07B6TH4DAM8ZMKYG8M6US77YWTUCLDOD8W0E5SAYKBO3Z2Q2XBSBYSYDQFQDNHVTUD9I1U8NJ1VLQEACNUO9Z2NQDB8MEVCJRWO55NE316MS6HG5HWOWY2MHBPLW7DX",
      "EBTProgramData": ""
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "901"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **EBT Data Segment → WICDiscountAmount**<br>• **Actual** = `0000000000000000000000000000000052648945` ❌<br>• **Expected** = 97 + 52 + currency code + 0/C/D + 12-digit amount (20 characters per entry) ✅<br>• **Note**: positions 1-2 '00' (97), 3-4 '00' (52), 5-7 '000' (currency)<br><br>**Check by hand:** [TD-TC-012637.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/a_toda_hora_banco_popular_ebt/test_data/TD-TC-012637.json>) → `/Financial Transaction Request/EBT Data Segment/WICDiscountAmount` → [PDF p.452](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=452>)

</td>
</tr>
</tbody>
</table>

---

## Defect 37: WIC Product Data is not a Total Length followed by WIC subelements

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Test cases / test data included</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Description</th>
<th align="left" valign="top">Example test data</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

37

</td>
<td align="left" valign="top">

**13 of 99 BRs; 52 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 52 · `needs_client_input` 52 · `requires_review` 52<br>• `a_toda_hora_banco_popular_ebt` - 4 TC / 4 TD: **TC-012637**, TC-012677, TC-012710, TC-012744 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/a_toda_hora_banco_popular_ebt/Defect_Report.md>))<br>• `a_toda_hora_global_ebt` - 4 TC / 4 TD: TC-019611, TC-019651, TC-019684, TC-019718 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/a_toda_hora_global_ebt/Defect_Report.md>))<br>• `acs_direct_ebt` - 4 TC / 4 TD: TC-022462, TC-022502, TC-022535, TC-022569 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/acs_direct_ebt/Defect_Report.md>))<br>• `bank_of_america_deluxe_ebt` - 4 TC / 4 TD: TC-016800, TC-016840, TC-016873, TC-016907 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/bank_of_america_deluxe_ebt/Defect_Report.md>))<br>• `deluxe_ebt` - 4 TC / 4 TD: TC-018946, TC-018986, TC-019019, TC-019053 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/deluxe_ebt/Defect_Report.md>))<br>• `eds_ebt` - 4 TC / 4 TD: TC-023031, TC-023071, TC-023104, TC-023138 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/eds_ebt/Defect_Report.md>))<br>• `lockheed_martin_ins_ebt` - 4 TC / 4 TD: TC-020351, TC-020391, TC-020424, TC-020458 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/lockheed_martin_ins_ebt/Defect_Report.md>))<br>• `northeast_coalition_of_states_ebt` - 4 TC / 4 TD: TC-019796, TC-019836, TC-019869, TC-019903 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/northeast_coalition_of_states_ebt/Defect_Report.md>))<br>• `southern_alliance_of_states_ebt` - 4 TC / 4 TD: TC-020166, TC-020206, TC-020239, TC-020273 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/southern_alliance_of_states_ebt/Defect_Report.md>))<br>• `transactive_ebt_illinois_ebt` - 4 TC / 4 TD: TC-019131, TC-019171, TC-019204, TC-019238 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/transactive_ebt_illinois_ebt/Defect_Report.md>))<br>• `transactive_ebt_texas_ebt` - 4 TC / 4 TD: TC-016985, TC-017025, TC-017058, TC-017092 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/transactive_ebt_texas_ebt/Defect_Report.md>))<br>• `walmart_mdex_ebt` - 4 TC / 4 TD: TC-016615, TC-016655, TC-016688, TC-016722 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/walmart_mdex_ebt/Defect_Report.md>))<br>• `western_states_ebt_association_ebt` - 4 TC / 4 TD: TC-019981, TC-020021, TC-020054, TC-020088 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/western_states_ebt_association_ebt/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-012` · High

</td>
<td align="left" valign="top">

**WIC Product Data begins with the 4-digit Total Length of the subelements that follow (for a request, the WIC UPC Purchase Information).**<br><br>**Why this is a defect:** 2026-5 composes WIC Product Data of a Total Length subelement (format 000n, maximum 2997) and the WIC subelements.<br><br>**Effect:** The eWIC purchase lines cannot be parsed, so the eWIC authorization is not exercised.<br><br>**Fix:** Send Total Length + WIC UPC Purchase Information records instead of filler text.<br><br>**Review:** ❌ confirmed - WIC Product Data is filler text without the 4-digit Total Length and the WIC subelements (p.453).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.453 (13-113)**, 13.2 Element 154 WIC Product Data: "Composed of two or more of the following subelements:" ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=453>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.453 (13-113..13-114)**, 13.2 Element 154 WIC Product Data: "Identifies the total count of the bytes in the subelement to follow." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=453>)

</td>
<td align="left" valign="top">

**BR `a_toda_hora_banco_popular_ebt`**<br>**Worked example - TC-012637** (BR38_TS1_TC12) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional EBT Data Segment → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-012637.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/a_toda_hora_banco_popular_ebt/test_data/TD-TC-012637.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "073"
      },
      "AccountNumber": "186154522033537522242326",
      "CardDiscretionaryBlockData": "536241898763482796917149754622487663003543672525068",
      "EncryptedPINBlockData": "34A50E478F85252AF1AB5524FB09FE5B8F91",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "126371",
      "ApprovalNumber": "NG9MI1",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "EBT Data Segment": {
      "SegmentType": "103",
      "SegmentLength": "3066",
      "ClerkID": "1",
      "VoucherID": "7897581274",
      "WICDiscountAmount": "0000000000000000000000000000000052648945",
      "WICProductData": "JUOI3R8EAEP2M0XCLQIYMRPD53I4W2I3QKGI9Z9YCGK0NSSGZBX9MTYZA9155GACOFBLBQP5MXH3JP6E6U06SI6XPH8QT72V7ZMF6291AVLS2IYXQI6TZZICE0CKGUUOOQHHIINQEPWMSE3W5AFPWV6D2VM09OLZ4X6FO2FBWHIF2XY4JL3RBJ8NX6XA6ADFV58B9ZA098WH9FQ5O2VBV4AX8JR820LASLOMPU20AHCYDXHJL3WX6XAGS36V7T5G8V2I3DA2OIX45ES65L1QU5ZUB05IJ7JBW8OGF5LA6CW11PXCP8PS0Y2FDSCMAO91V212GVVETH6AJVTQOS0MI328GNP3ZSFIJMSJQ23H5J5L2QKY5Z59Q9DMJCS8OKEBQFVG9EWKJT3YLNFQSXQ3BK6MPE6OS2PRKGH5W76QWNB6HKVRA3RM65L6CNX12ESXWR58CEA2S37TY7O42FE4MKTHW78F4Q5AR4URQVMW9MQ5QT0SO001APUM59MP3C8JBGB292BENMSZRL1VU3A92B0W3V7VL9FUB9RPKCJ6A06F1E78ZVC734018EJDYT0YF689W3G5W49MYAP2D0M6A6KQMZ5RB0HEC635VSBITLJ25C5AJF2YBJA9ZE6ES1MF26MCM9B0M0P2DDEG0I67RLYYYWLSP19HBVCNWMJXP7LNUNCOE0XFR18703V0I572O2CZU8QZ8G1QM31L4FSCNV23RYMID0VNLSG68HMX80XU08ODVFRYGE29YM3FR242V4M0CCKU0ZBUTHI80U8W3IAEH0EYJ6OMNLC30W4R8HYGSO73Y2ZSQM2VI81L64UW6QGG0Y4S6989ULPELWT4DYKOTRSWZTJUJ5T1IABWSU00OG131YRZBNDA0ZLJVZT1BBAXD1366FTXKPYCQ0LJ93BNRP8KJ8XWUWNA9R6P1Q9V23O5NSJDXTT8JWR2YTCOD2S7KPK0CMSN5YRX95OJBXS0UME38WGI6S3S4VXP8WSBG89ANKNHSUM24GOBVQN9AY2IUQRWH7SAHX7GSGU0LD3VD8WW6IGSXVODUUHCN0VOUE09AX4ZKCJM3WVMTETB8QB8LZA9CKSP4JAY0KBAXKLWRM1SHH9Z4J45NJTCVCP3FORKBY2GPWLOALQ2BW40QBMUQNQ0W0AZLMSDVD5LI6KT8SXVM94W6VJZZ9YCJHLKDXCDU0GAMAPGMWWOPALXPIVW6MT7FRK2ZEI1DFXC4Y4JDPB65K1ICIBMZZ2DLXG626UJ4INXBS85S12N7EW9UUP32Y71MW6F61XXKSXK1AVHM4ZWESNDSAGRX6DO779LX69PFX80ACBEKWQG6ND2RCYEEQG1O39RXBIE7DA3KR2K4LH36ITRD7BA9NGH7GBEDC4D1CNGUXEOLM4UR16FSRKAEF26GFY9NNULMNVY2FBO9B7MTDQHCOQ68SLA5KYQC1N9ZIHQ1RXET03CJMPZZMMZSY9VJ2I5G2MTMHLMBJZCS0QI5MFFP9YL5M0NWWSXXTHBV9M09VG63SQVUD9PSHYT5279K6GIX67JLJLJJAIXAQK1XM68TOYHQXW3K8L6SCZX4ZI8Y9L0K547X6140GIWKNK7EM1FTH289D9AUGBNH2KWCALBXGELGPJNT7KBHPQ0N6NJHA2T5084H7HZLVZL11PZS0SOKEJCCB9O00BKYK293SGDAQM0DMRQ5IRMRROCRA30WA5D3AMIZY96JKIHXJGHRNK1X0YUFH1TESYDI6MYOZE68SP9HU0GE9XWZA1AXJBBH011OZIOWS1G6XKSYY596AH52REN49JWRFZQAM2V0EICECC6JTOBGU3N0DS1RSG30Q7T51OKJVR65GE9IMNV6DG2EMMT139R6QLMM0RD91FBTPWRRU50O6DU4QRXQYMBCJC2RM4CCMA5OJ9JSQLU8BH5BJOL13HL5DFA7H2WKF50A05I8A01O66PLP1ZDO96S00Q7EIV360ZQD9X3CWWTESZST1J03G8E98MHXDYHTW1KL6IEGI4SULI3S71HR1GQVDFUS2ZF0H2OJ0367XBCKQGO2B73H13CKOBNE7UFXI7G4B9PPHIIB5VPJYXEGTD83Y1O2JVWIM39OQ7BWQFPLZ8DU6YYYM5LQTTCTQOCGF6TPCK6NNSV67PY7BCXLWAZMROT7SCD24UJHY2PKMMERK794QK2ZV8JRDPT2M4HZUBTMAGA0J5KNCY351HJ63WWB1Y1L30WIJ0FNJNWDYHIKQ5E0XNUNCX22A29HD2TJNEQYNLDDYREYTIJKPURC88JHA98W59YIJANLPQ96HUABLWIK2A03ACMD0U2ZLV4PEYB4TBOLBOYMEYFP2NQ9ZFL4S02YDNFNQ8ZB047K0V3Y62HZQ3GBGUAXTSYZSTTSN8WYCYV9DXZXE7IG4JWKBSCQJL6SHJ5H2GSSNZRV6MO6AT31CQ18DAZT8UO2ULT6LK0TQFCPJ7ZPPSR2LNAKSPZ4V3KBTFPF2Q9CVQI0NRRANMXNUMMC8BHDQBWJDIO6LSMF0AW0SLW6O14AMEFD2FXWX6ML2P8JVLI0FP3VU39H1PDAMXN7H6OZCYN8RE16KSFNH92M5LB5D5HAX5EJ4P4K5KQB7MCBQQQ7TJ1QDNA2E03S4SCCD8FULKRVWTVUEPBH3AZAMW1JO18V727N0GFECQQ0C05U05PTKCBBWLCL7KZTY45WD0R0QDFMNKGEFSL6PD7CI5ZBNAIGMV7RP3SS4HCZQCQ6UC4YHWLAKEUXGVB6RYP8AWN7BWBO2U5U58L1CH2L48LHLMK95JBSBFYWE25D3JE12Z42B8NIO3FHAGCX1OY3PKZNYC0744DPFOM56FUEANC0LJ1BDUNF6JBR7M1H07B6TH4DAM8ZMKYG8M6US77YWTUCLDOD8W0E5SAYKBO3Z2Q2XBSBYSYDQFQDNHVTUD9I1U8NJ1VLQEACNUO9Z2NQDB8MEVCJRWO55NE316MS6HG5HWOWY2MHBPLW7DX",  // ❌ ACTUAL "JUOI3R8EAEP2M0XCLQIYMRPD53I4W2I3QKGI9Z9YCGK0NSSGZBX9MTYZA9155GACOFBLBQP5MXH3JP6E6U06SI6XPH8QT72V7ZMF6291AVLS2IYXQI6TZZICE0CKGUUOOQHHIINQEPWMSE3W5AFPWV6D2VM09OLZ4X6FO2FBWHIF2XY4JL3RBJ8NX6XA6ADFV58B9ZA098WH9FQ5O2VBV4AX8JR820LASLOMPU20AHCYDXHJL3WX6XAGS36V7T5G8V2I3DA2OIX45ES65L1QU5ZUB05IJ7JBW8OGF5LA6CW11PXCP8PS0Y2FDSCMAO91V212GVVETH6AJVTQOS0MI328GNP3ZSFIJMSJQ23H5J5L2QKY5Z59Q9DMJCS8OKEBQFVG9EWKJT3YLNFQSXQ3BK6MPE6OS2PRKGH5W76QWNB6HKVRA3RM65L6CNX12ESXWR58CEA2S37TY7O42FE4MKTHW78F4Q5AR4URQVMW9MQ5QT0SO001APUM59MP3C8JBGB292BENMSZRL1VU3A92B0W3V7VL9FUB9RPKCJ6A06F1E78ZVC734018EJDYT0YF689W3G5W49MYAP2D0M6A6KQMZ5RB0HEC635VSBITLJ25C5AJF2YBJA9ZE6ES1MF26MCM9B0M0P2DDEG0I67RLYYYWLSP19HBVCNWMJXP7LNUNCOE0XFR18703V0I572O2CZU8QZ8G1QM31L4FSCNV23RYMID0VNLSG68HMX80XU08ODVFRYGE29YM3FR242V4M0CCKU0ZBUTHI80U8W3IAEH0EYJ6OMNLC30W4R8HYGSO73Y2ZSQM2VI81L64UW6QGG0Y4S6989ULPELWT4DYKOTRSWZTJUJ5T1IABWSU00OG131YRZBNDA0ZLJVZT1BBAXD1366FTXKPYCQ0LJ93BNRP8KJ8XWUWNA9R6P1Q9V23O5NSJDXTT8JWR2YTCOD2S7KPK0CMSN5YRX95OJBXS0UME38WGI6S3S4VXP8WSBG89ANKNHSUM24GOBVQN9AY2IUQRWH7SAHX7GSGU0LD3VD8WW6IGSXVODUUHCN0VOUE09AX4ZKCJM3WVMTETB8QB8LZA9CKSP4JAY0KBAXKLWRM1SHH9Z4J45NJTCVCP3FORKBY2GPWLOALQ2BW40QBMUQNQ0W0AZLMSDVD5LI6KT8SXVM94W6VJZZ9YCJHLKDXCDU0GAMAPGMWWOPALXPIVW6MT7FRK2ZEI1DFXC4Y4JDPB65K1ICIBMZZ2DLXG626UJ4INXBS85S12N7EW9UUP32Y71MW6F61XXKSXK1AVHM4ZWESNDSAGRX6DO779LX69PFX80ACBEKWQG6ND2RCYEEQG1O39RXBIE7DA3KR2K4LH36ITRD7BA9NGH7GBEDC4D1CNGUXEOLM4UR16FSRKAEF26GFY9NNULMNVY2FBO9B7MTDQHCOQ68SLA5KYQC1N9ZIHQ1RXET03CJMPZZMMZSY9VJ2I5G2MTMHLMBJZCS0QI5MFFP9YL5M0NWWSXXTHBV9M09VG63SQVUD9PSHYT5279K6GIX67JLJLJJAIXAQK1XM68TOYHQXW3K8L6SCZX4ZI8Y9L0K547X6140GIWKNK7EM1FTH289D9AUGBNH2KWCALBXGELGPJNT7KBHPQ0N6NJHA2T5084H7HZLVZL11PZS0SOKEJCCB9O00BKYK293SGDAQM0DMRQ5IRMRROCRA30WA5D3AMIZY96JKIHXJGHRNK1X0YUFH1TESYDI6MYOZE68SP9HU0GE9XWZA1AXJBBH011OZIOWS1G6XKSYY596AH52REN49JWRFZQAM2V0EICECC6JTOBGU3N0DS1RSG30Q7T51OKJVR65GE9IMNV6DG2EMMT139R6QLMM0RD91FBTPWRRU50O6DU4QRXQYMBCJC2RM4CCMA5OJ9JSQLU8BH5BJOL13HL5DFA7H2WKF50A05I8A01O66PLP1ZDO96S00Q7EIV360ZQD9X3CWWTESZST1J03G8E98MHXDYHTW1KL6IEGI4SULI3S71HR1GQVDFUS2ZF0H2OJ0367XBCKQGO2B73H13CKOBNE7UFXI7G4B9PPHIIB5VPJYXEGTD83Y1O2JVWIM39OQ7BWQFPLZ8DU6YYYM5LQTTCTQOCGF6TPCK6NNSV67PY7BCXLWAZMROT7SCD24UJHY2PKMMERK794QK2ZV8JRDPT2M4HZUBTMAGA0J5KNCY351HJ63WWB1Y1L30WIJ0FNJNWDYHIKQ5E0XNUNCX22A29HD2TJNEQYNLDDYREYTIJKPURC88JHA98W59YIJANLPQ96HUABLWIK2A03ACMD0U2ZLV4PEYB4TBOLBOYMEYFP2NQ9ZFL4S02YDNFNQ8ZB047K0V3Y62HZQ3GBGUAXTSYZSTTSN8WYCYV9DXZXE7IG4JWKBSCQJL6SHJ5H2GSSNZRV6MO6AT31CQ18DAZT8UO2ULT6LK0TQFCPJ7ZPPSR2LNAKSPZ4V3KBTFPF2Q9CVQI0NRRANMXNUMMC8BHDQBWJDIO6LSMF0AW0SLW6O14AMEFD2FXWX6ML2P8JVLI0FP3VU39H1PDAMXN7H6OZCYN8RE16KSFNH92M5LB5D5HAX5EJ4P4K5KQB7MCBQQQ7TJ1QDNA2E03S4SCCD8FULKRVWTVUEPBH3AZAMW1JO18V727N0GFECQQ0C05U05PTKCBBWLCL7KZTY45WD0R0QDFMNKGEFSL6PD7CI5ZBNAIGMV7RP3SS4HCZQCQ6UC4YHWLAKEUXGVB6RYP8AWN7BWBO2U5U58L1CH2L48LHLMK95JBSBFYWE25D3JE12Z42B8NIO3FHAGCX1OY3PKZNYC0744DPFOM56FUEANC0LJ1BDUNF6JBR7M1H07B6TH4DAM8ZMKYG8M6US77YWTUCLDOD8W0E5SAYKBO3Z2Q2XBSBYSYDQFQDNHVTUD9I1U8NJ1VLQEACNUO9Z2NQDB8MEVCJRWO55NE316MS6HG5HWOWY2MHBPLW7DX" → ✅ EXPECTED: a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements  [D-FLD-012]
      "EBTProgramData": ""
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "901"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **EBT Data Segment → WICProductData**<br>• **Actual** = `JUOI3R8EAEP2M0XCLQIYMRPD53I4W2I3QKGI9Z9YCGK0NSSGZBX9MTYZA9155GACOFBLBQP5MXH3JP6E6U06SI6XPH8QT72V7ZMF6291AVLS2IYXQI6TZZICE0CKGUUOOQHHIINQEPWMSE3W5AFPWV6D2VM09OLZ4X6FO2FBWHIF2XY4JL3RBJ8NX6XA6ADFV58B9ZA098WH9FQ5O2VBV4AX8JR820LASLOMPU20AHCYDXHJL3WX6XAGS36V7T5G8V2I3DA2OIX45ES65L1QU5ZUB05IJ7JBW8OGF5LA6CW11PXCP8PS0Y2FDSCMAO91V212GVVETH6AJVTQOS0MI328GNP3ZSFIJMSJQ23H5J5L2QKY5Z59Q9DMJCS8OKEBQFVG9EWKJT3YLNFQSXQ3BK6MPE6OS2PRKGH5W76QWNB6HKVRA3RM65L6CNX12ESXWR58CEA2S37TY7O42FE4MKTHW78F4Q5AR4URQVMW9MQ5QT0SO001APUM59MP3C8JBGB292BENMSZRL1VU3A92B0W3V7VL9FUB9RPKCJ6A06F1E78ZVC734018EJDYT0YF689W3G5W49MYAP2D0M6A6KQMZ5RB0HEC635VSBITLJ25C5AJF2YBJA9ZE6ES1MF26MCM9B0M0P2DDEG0I67RLYYYWLSP19HBVCNWMJXP7LNUNCOE0XFR18703V0I572O2CZU8QZ8G1QM31L4FSCNV23RYMID0VNLSG68HMX80XU08ODVFRYGE29YM3FR242V4M0CCKU0ZBUTHI80U8W3IAEH0EYJ6OMNLC30W4R8HYGSO73Y2ZSQM2VI81L64UW6QGG0Y4S6989ULPELWT4DYKOTRSWZTJUJ5T1IABWSU00OG131YRZBNDA0ZLJVZT1BBAXD1366FTXKPYCQ0LJ93BNRP8KJ8XWUWNA9R6P1Q9V23O5NSJDXTT8JWR2YTCOD2S7KPK0CMSN5YRX95OJBXS0UME38WGI6S3S4VXP8WSBG89ANKNHSUM24GOBVQN9AY2IUQRWH7SAHX7GSGU0LD3VD8WW6IGSXVODUUHCN0VOUE09AX4ZKCJM3WVMTETB8QB8LZA9CKSP4JAY0KBAXKLWRM1SHH9Z4J45NJTCVCP3FORKBY2GPWLOALQ2BW40QBMUQNQ0W0AZLMSDVD5LI6KT8SXVM94W6VJZZ9YCJHLKDXCDU0GAMAPGMWWOPALXPIVW6MT7FRK2ZEI1DFXC4Y4JDPB65K1ICIBMZZ2DLXG626UJ4INXBS85S12N7EW9UUP32Y71MW6F61XXKSXK1AVHM4ZWESNDSAGRX6DO779LX69PFX80ACBEKWQG6ND2RCYEEQG1O39RXBIE7DA3KR2K4LH36ITRD7BA9NGH7GBEDC4D1CNGUXEOLM4UR16FSRKAEF26GFY9NNULMNVY2FBO9B7MTDQHCOQ68SLA5KYQC1N9ZIHQ1RXET03CJMPZZMMZSY9VJ2I5G2MTMHLMBJZCS0QI5MFFP9YL5M0NWWSXXTHBV9M09VG63SQVUD9PSHYT5279K6GIX67JLJLJJAIXAQK1XM68TOYHQXW3K8L6SCZX4ZI8Y9L0K547X6140GIWKNK7EM1FTH289D9AUGBNH2KWCALBXGELGPJNT7KBHPQ0N6NJHA2T5084H7HZLVZL11PZS0SOKEJCCB9O00BKYK293SGDAQM0DMRQ5IRMRROCRA30WA5D3AMIZY96JKIHXJGHRNK1X0YUFH1TESYDI6MYOZE68SP9HU0GE9XWZA1AXJBBH011OZIOWS1G6XKSYY596AH52REN49JWRFZQAM2V0EICECC6JTOBGU3N0DS1RSG30Q7T51OKJVR65GE9IMNV6DG2EMMT139R6QLMM0RD91FBTPWRRU50O6DU4QRXQYMBCJC2RM4CCMA5OJ9JSQLU8BH5BJOL13HL5DFA7H2WKF50A05I8A01O66PLP1ZDO96S00Q7EIV360ZQD9X3CWWTESZST1J03G8E98MHXDYHTW1KL6IEGI4SULI3S71HR1GQVDFUS2ZF0H2OJ0367XBCKQGO2B73H13CKOBNE7UFXI7G4B9PPHIIB5VPJYXEGTD83Y1O2JVWIM39OQ7BWQFPLZ8DU6YYYM5LQTTCTQOCGF6TPCK6NNSV67PY7BCXLWAZMROT7SCD24UJHY2PKMMERK794QK2ZV8JRDPT2M4HZUBTMAGA0J5KNCY351HJ63WWB1Y1L30WIJ0FNJNWDYHIKQ5E0XNUNCX22A29HD2TJNEQYNLDDYREYTIJKPURC88JHA98W59YIJANLPQ96HUABLWIK2A03ACMD0U2ZLV4PEYB4TBOLBOYMEYFP2NQ9ZFL4S02YDNFNQ8ZB047K0V3Y62HZQ3GBGUAXTSYZSTTSN8WYCYV9DXZXE7IG4JWKBSCQJL6SHJ5H2GSSNZRV6MO6AT31CQ18DAZT8UO2ULT6LK0TQFCPJ7ZPPSR2LNAKSPZ4V3KBTFPF2Q9CVQI0NRRANMXNUMMC8BHDQBWJDIO6LSMF0AW0SLW6O14AMEFD2FXWX6ML2P8JVLI0FP3VU39H1PDAMXN7H6OZCYN8RE16KSFNH92M5LB5D5HAX5EJ4P4K5KQB7MCBQQQ7TJ1QDNA2E03S4SCCD8FULKRVWTVUEPBH3AZAMW1JO18V727N0GFECQQ0C05U05PTKCBBWLCL7KZTY45WD0R0QDFMNKGEFSL6PD7CI5ZBNAIGMV7RP3SS4HCZQCQ6UC4YHWLAKEUXGVB6RYP8AWN7BWBO2U5U58L1CH2L48LHLMK95JBSBFYWE25D3JE12Z42B8NIO3FHAGCX1OY3PKZNYC0744DPFOM56FUEANC0LJ1BDUNF6JBR7M1H07B6TH4DAM8ZMKYG8M6US77YWTUCLDOD8W0E5SAYKBO3Z2Q2XBSBYSYDQFQDNHVTUD9I1U8NJ1VLQEACNUO9Z2NQDB8MEVCJRWO55NE316MS6HG5HWOWY2MHBPLW7DX` ❌<br>• **Expected** = a 4-digit Total Length (000n, at most 2997) followed by the WIC subelements ✅<br>• **Note**: starts with 'JUOI'; 3001 characters in total<br><br>**Check by hand:** [TD-TC-012637.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/a_toda_hora_banco_popular_ebt/test_data/TD-TC-012637.json>) → `/Financial Transaction Request/EBT Data Segment/WICProductData` → [PDF p.453](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=453>)

</td>
</tr>
</tbody>
</table>

---

## Defect 38: Transaction type not supported for stored value card processing

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Test cases / test data included</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Description</th>
<th align="left" valign="top">Example test data</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

38

</td>
<td align="left" valign="top">

**10 of 99 BRs; 29 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 29 · `needs_client_input` 2 · `requires_review` 29<br>• `esi_loyalty_canada_stored_value` - 3 TC / 0 TD: **TC-008765**..TC-008767 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/esi_loyalty_canada_stored_value/Defect_Report.md>))<br>• `everywhere_gift_card_stored_value` - 3 TC / 0 TD: TC-009031..TC-009033 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/everywhere_gift_card_stored_value/Defect_Report.md>))<br>• `first_data_standard_gift_card_stored_value` - 3 TC / 0 TD: TC-017499..TC-017501 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/first_data_standard_gift_card_stored_value/Defect_Report.md>))<br>• `hrs_stored_value` - 3 TC / 0 TD: TC-016412..TC-016414 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/hrs_stored_value/Defect_Report.md>))<br>• `incomm_stored_value` - 2 TC / 0 TD: TC-006633..TC-006634 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/incomm_stored_value/Defect_Report.md>))<br>• `netspend_stored_value` - 3 TC / 0 TD: TC-008499..TC-008501 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/netspend_stored_value/Defect_Report.md>))<br>• `paypoint_stored_value` - 3 TC / 0 TD: TC-015374..TC-015376 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/paypoint_stored_value/Defect_Report.md>))<br>• `safeway_stored_value` - 3 TC / 0 TD: TC-006908..TC-006910 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/safeway_stored_value/Defect_Report.md>))<br>• `stored_value_systems_stored_value` - 3 TC / 0 TD: TC-020894..TC-020896 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/stored_value_systems_stored_value/Defect_Report.md>))<br>• `the_home_depot_gift_card_stored_value` - 3 TC / 0 TD: TC-017233..TC-017235 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/the_home_depot_gift_card_stored_value/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test design defect**<br>(Card program support)<br>`D-PRG-014` · High

</td>
<td align="left" valign="top">

**Test cases for stored value card processing use only the transaction types 2026-5 lists as supported for it.**<br><br>**Why this is a defect:** 2026-5 lists the transaction types supported for stored value card processing; the declared legs use a type outside that list.<br><br>**Effect:** The test case can never run as designed on the BUYPASS platform; its expected outcome cannot be verified.<br><br>**Fix:** Remove the test case or redesign it with a supported transaction type (or as a negative test that expects the decline).<br><br>**Review:** ❌ confirmed - Stored value test cases use Mail/Phone (6/B) and Account Verification (A, listed only for InComm), which 10.7.3 (p.128) does not list.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.128 (10-49)**, 10.7.3 Supported Transaction Types: "The following point-of-sale transactions are supported for SVC processing:" ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=128>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.128 (10-49)**, 10.7.3 Supported Transaction Types: "The following customer-activated transactions are supported for SVC processing:" ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=128>)

</td>
<td align="left" valign="top">

**BR `esi_loyalty_canada_stored_value`**<br>**Worked example - TC-008765** (BR24_TS5_TC27) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 moto_purchase (Transaction Type 6, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/0):**

```jsonc
{
  "step": 1,
  "category": "MOTO_PURCHASE",
  "category_label": "Mail/Phone Purchase",
  "role": "moto_purchase",
  "message": "Financial Transaction Request",
  "code": "6",  // ❌ ACTUAL "6" → ✅ EXPECTED: a transaction type supported for stored value card processing  [D-PRG-014]
  "prompt_code": null,
  "entry_code": "90",
  "of": null,
  "links": null,
  "amount": null,
  "follow_on": false,
  "independent": false,
  "required_segments": [
    "100"
  ],
  "link_defs": [],
  "settings": {},
  "execution": [],
  "harness": null,
  "harness_directive": null,
  "generated_tables": {},
  "response_tables": [],
  "outcome_profile": null,
  "unmatched_reference": null,
  "requires_prior_outcome": null,
  "prior_outcome_basis": null,
  "subtype": null,
  "context": null,
  "element_parts": null,
  "expect": {
    "tier": "FLAG",
    "page": 39,
    "sme_blocked": true,
    "note": "outcome to confirm: the spec's support list omits this transaction - SME-blocked, no approval expected"
  }
}
```

<br>**Step 1 - moto_purchase - Financial Transaction Request** ([TD-TC-008765.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/esi_loyalty_canada_stored_value/test_data/TD-TC-008765.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "6",
        "CardType": "079"
      },
      "AccountNumber": "719440646263981121372547",
      "CardDiscretionaryBlockData": "134503869407107682547768534604089923570507523860196",
      "EncryptedPINBlockData": "A834C0E150DB0DB6F5FA28D12DE0DE4F46C2",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "087651",
      "ApprovalNumber": "OOH1AZ",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "901"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

**What is wrong:** `/tx_legs/0/code`<br>• **Actual** = `6` ❌<br>• **Expected** = a transaction type supported for stored value card processing ✅<br>• **Note**: step 1 (moto_purchase): Mail/Phone Purchase<br><br>**Check by hand:** [test_cases.jsonl](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/esi_loyalty_canada_stored_value/test_cases/test_cases.jsonl>) → `/tx_legs/0/code` → [PDF p.128](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=128>)

</td>
</tr>
</tbody>
</table>

---

## Defect 39: Transaction type not supported for check processing (Purchase only)

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Test cases / test data included</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Description</th>
<th align="left" valign="top">Example test data</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

39

</td>
<td align="left" valign="top">

**5 of 99 BRs; 159 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 159 · `needs_client_input` 56 · `requires_review` 159<br>• `buycheck_check` - 32 TC / 0 TD: TC-022658..TC-022665, **TC-022740**..TC-022745, TC-022748..TC-022753, TC-022756..TC-022761, TC-022764..TC-022769 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/buycheck_check/Defect_Report.md>))<br>• `certegy_check` - 32 TC / 0 TD: TC-005339..TC-005346, TC-005421..TC-005426, TC-005429..TC-005434, TC-005437..TC-005442, TC-005445..TC-005450 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/certegy_check/Defect_Report.md>))<br>• `eca_telecheck_service_check` - 31 TC / 0 TD: TC-005484..TC-005486, TC-005488..TC-005491, TC-005571..TC-005576, TC-005579..TC-005584, TC-005587..TC-005592, TC-005595..TC-005600 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/eca_telecheck_service_check/Defect_Report.md>))<br>• `lml_check_service_check` - 32 TC / 0 TD: TC-024485..TC-024492, TC-024567..TC-024572, TC-024575..TC-024580, TC-024583..TC-024588, TC-024591..TC-024596 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/lml_check_service_check/Defect_Report.md>))<br>• `paypoint_check` - 32 TC / 0 TD: TC-015588..TC-015595, TC-015670..TC-015675, TC-015678..TC-015683, TC-015686..TC-015691, TC-015694..TC-015699 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/paypoint_check/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test design defect**<br>(Card program support)<br>`D-PRG-015` · High

</td>
<td align="left" valign="top">

**Test cases for check processing (Purchase only) use only the transaction types 2026-5 lists as supported for it.**<br><br>**Why this is a defect:** 2026-5 lists the transaction types supported for check processing (Purchase only); the declared legs use a type outside that list.<br><br>**Effect:** The test case can never run as designed on the BUYPASS platform; its expected outcome cannot be verified.<br><br>**Fix:** Remove the test case or redesign it with a supported transaction type (or as a negative test that expects the decline).<br><br>**Review:** ❌ confirmed - Check test cases use Authorization Only, Mail/Phone, Merchandise Return, Reversal (outside ECA/TeleCheck), Account Verification, Balance Inquiry, Cancellation and Time-out Reversal; 10.8.2 (p.132) supports only Purchase.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.132 (10-53)**, 10.8.2 Supported Transaction Types: "The following transaction is supported for check processing:" ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=132>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.249 (12-32)**, 12.12 ECA/ TeleCheck Data Segment: "This data element must be present in all Void transaction requests." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=249>)

</td>
<td align="left" valign="top">

**BR `buycheck_check`**<br>**Worked example - TC-022740** (BR84_TS5_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 BUYCheck Check MERCHANT 01 POS Magnetic Stripe Authorization Only → approved*<br>**Test case design:** AUTH_ONLY / MAGSTRIPE; step 1 auth_only (Transaction Type 3, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/0):**

```jsonc
{
  "step": 1,
  "category": "AUTH_ONLY",
  "category_label": "Authorization Only",
  "role": "auth_only",
  "message": "Financial Transaction Request",
  "code": "3",  // ❌ ACTUAL "3" → ✅ EXPECTED: a transaction type supported for check processing (Purchase only)  [D-PRG-015]
  "prompt_code": null,
  "entry_code": "90",
  "of": null,
  "links": null,
  "amount": null,
  "follow_on": false,
  "independent": false,
  "required_segments": [
    "100"
  ],
  "link_defs": [],
  "settings": {},
  "execution": [],
  "harness": null,
  "harness_directive": null,
  "generated_tables": {},
  "response_tables": [],
  "outcome_profile": null,
  "unmatched_reference": null,
  "requires_prior_outcome": null,
  "prior_outcome_basis": null,
  "subtype": null,
  "context": null,
  "element_parts": null,
  "expect": {
    "tier": "ASSERT",
    "page": 403,
    "response_code": "2",
    "note": "Approved-Authorization only"
  }
}
```

<br>**Step 1 - auth_only - Financial Transaction Request** ([TD-TC-022740.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/buycheck_check/test_data/TD-TC-022740.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "045"
      },
      "AccountNumber": "145427384772302690064954",
      "CardDiscretionaryBlockData": "465559342709568945590125011947520558136303256403396",
      "EncryptedPINBlockData": "E2F712136D050CCD8E22C773E11EE212E227",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "227401",
      "ApprovalNumber": "4G9TM9",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Check Data Segment": {
      "SegmentType": "110",
      "SegmentLength": "098",
      "MICRData": "T816681512A851149948918731131C575542",
      "DriversLicense": "",
      "StateCode": "",
      "DateofBirth": "",
      "CheckType": "P",
      "CheckNumber": "",
      "CustomerPhoneNumber": "2259121188",
      "CustomerLastName": "7SUBTOZMIT0U9YAYB95T29GO",
      "CheckIssueDate": "06152025",
      "AlternateMICRIND": "Y"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "901"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

**What is wrong:** `/tx_legs/0/code`<br>• **Actual** = `3` ❌<br>• **Expected** = a transaction type supported for check processing (Purchase only) ✅<br>• **Note**: step 1 (auth_only): POS Authorization Only<br><br>**Check by hand:** [test_cases.jsonl](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/buycheck_check/test_cases/test_cases.jsonl>) → `/tx_legs/0/code` → [PDF p.132](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=132>)

</td>
</tr>
</tbody>
</table>

---

## Defect 40: Check Account Number does not carry the check's MICR data

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Test cases / test data included</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Description</th>
<th align="left" valign="top">Example test data</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

40

</td>
<td align="left" valign="top">

**5 of 99 BRs; 527 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 527 · `needs_client_input` 332 · `requires_review` 522<br>• `buycheck_check` - 105 TC / 129 TD: TC-022631, TC-022633..TC-022635, TC-022637..TC-022638, TC-022643..TC-022651, TC-022655, TC-022657..TC-022666, TC-022668..TC-022670, TC-022672..TC-022673, TC-022678..TC-022683, TC-022686..TC-022687, TC-022689..TC-022690, TC-022692..TC-022694, TC-022696..TC-022697, TC-022702..TC-022708, TC-022711..TC-022712, TC-022714..TC-022715, TC-022717..TC-022719, TC-022721..TC-022722, TC-022727..TC-022733, TC-022736..TC-022737, TC-022739..TC-022746, TC-022748..TC-022773 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/buycheck_check/Defect_Report.md>))<br>• `certegy_check` - 107 TC / 131 TD: **TC-005312**, TC-005314..TC-005316, TC-005318..TC-005319, TC-005324..TC-005332, TC-005335..TC-005336, TC-005338..TC-005347, TC-005349..TC-005351, TC-005353..TC-005354, TC-005359..TC-005364, TC-005367..TC-005368, TC-005370..TC-005371, TC-005373..TC-005375, TC-005377..TC-005378, TC-005383..TC-005389, TC-005392..TC-005393, TC-005395..TC-005396, TC-005398..TC-005400, TC-005402..TC-005403, TC-005408..TC-005414, TC-005417..TC-005418, TC-005420..TC-005454 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/certegy_check/Defect_Report.md>))<br>• `eca_telecheck_service_check` - 105 TC / 129 TD: TC-005455, TC-005457..TC-005459, TC-005461..TC-005462, TC-005467..TC-005470, TC-005473..TC-005477, TC-005481, TC-005483..TC-005492, TC-005494..TC-005496, TC-005498..TC-005499, TC-005504..TC-005506, TC-005509..TC-005511, TC-005514..TC-005515, TC-005517..TC-005518, TC-005520..TC-005522, TC-005524..TC-005525, TC-005530..TC-005532, TC-005535..TC-005538, TC-005541..TC-005542, TC-005544..TC-005545, TC-005547..TC-005549, TC-005551..TC-005552, TC-005557..TC-005559, TC-005562..TC-005564, TC-005567..TC-005568, TC-005570..TC-005577, TC-005579..TC-005603, TC-005605..TC-005606 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/eca_telecheck_service_check/Defect_Report.md>))<br>• `lml_check_service_check` - 105 TC / 129 TD: TC-024458, TC-024460..TC-024462, TC-024464..TC-024465, TC-024470..TC-024478, TC-024482, TC-024484..TC-024493, TC-024495..TC-024497, TC-024499..TC-024500, TC-024505..TC-024510, TC-024513..TC-024514, TC-024516..TC-024517, TC-024519..TC-024521, TC-024523..TC-024524, TC-024529..TC-024535, TC-024538..TC-024539, TC-024541..TC-024542, TC-024544..TC-024546, TC-024548..TC-024549, TC-024554..TC-024560, TC-024563..TC-024564, TC-024566..TC-024573, TC-024575..TC-024600 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/lml_check_service_check/Defect_Report.md>))<br>• `paypoint_check` - 105 TC / 129 TD: TC-015561, TC-015563..TC-015565, TC-015567..TC-015568, TC-015573..TC-015581, TC-015585, TC-015587..TC-015596, TC-015598..TC-015600, TC-015602..TC-015603, TC-015608..TC-015613, TC-015616..TC-015617, TC-015619..TC-015620, TC-015622..TC-015624, TC-015626..TC-015627, TC-015632..TC-015638, TC-015641..TC-015642, TC-015644..TC-015645, TC-015647..TC-015649, TC-015651..TC-015652, TC-015657..TC-015663, TC-015666..TC-015667, TC-015669..TC-015676, TC-015678..TC-015703 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/paypoint_check/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-009` · High

</td>
<td align="left" valign="top">

**In a check transaction the Account Number holds the MICR data (up to 23 bytes) or, where the service requires it, the driver's license number.**<br><br>**Why this is a defect:** 2026-5 states that all MICR data up to 23 bytes is included in Account Number and that MICR Data is also included in Account Number of Segment 100.<br><br>**Effect:** The host verifies the check against a number unrelated to the MICR line, so the check authorization cannot be performed as designed.<br><br>**Fix:** Put the check's MICR data (first 23 bytes) - or the driver's license number where the service requires it - in Account Number.<br><br>**Review:** ❌ confirmed - The check Account Number is a 24-digit number unrelated to the MICR data, while p.366 and p.441 require the MICR data (or the driver's license) in Account Number.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.366 (13-26)**, 13.2 Element 2 Account Number: "All MICR data (scanned or manually entered) up to 23 bytes are included in this field." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=366>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.441 (13-101)**, 13.2 Element 122 MICR Data: "MICR Data is also included in Account Number (Element No. 2) of the Standard Message Data Segment (Segment No. 100)." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=441>)

</td>
<td align="left" valign="top">

**BR `certegy_check`**<br>**Worked example - TC-005312** (BR12_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-005312.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/certegy_check/test_data/TD-TC-005312.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "122",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "041"
      },
      "AccountNumber": "356066371990510800849493",  // ❌ ACTUAL "356066371990510800849493" → ✅ EXPECTED: the check's MICR data (first 23 bytes: T947786221A297608833019) or the driver's license number  [D-PRS-009]
      "CardDiscretionaryBlockData": "RI072760",
      "EncryptedPINBlockData": "3326C485B50F857D3681DBD127A44BBEEDF8",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "053121",
      "ApprovalNumber": "TH3CJE",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Check Data Segment": {
      "SegmentType": "110",
      "SegmentLength": "098",
      "MICRData": "T947786221A297608833019943615C353730",
      "DriversLicense": "",
      "StateCode": "",
      "DateofBirth": "",
      "CheckType": "P",
      "CheckNumber": "",
      "CustomerPhoneNumber": "0071231318",
      "CustomerLastName": "NOIUFU95W29HI0KVWQAZZI99",
      "CheckIssueDate": "06152025",
      "AlternateMICRIND": "Y"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "901"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Standard Message Data Segment → AccountNumber**<br>• **Actual** = `356066371990510800849493` ❌<br>• **Expected** = the check's MICR data (first 23 bytes: T947786221A297608833019) or the driver's license number ✅<br>• **Note**: MICR Data of Segment 110: T947786221A297608833019943615C353730<br><br>**Check by hand:** [TD-TC-005312.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/certegy_check/test_data/TD-TC-005312.json>) → `/Financial Transaction Request/Standard Message Data Segment/AccountNumber` → [PDF p.366](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=366>)

</td>
</tr>
</tbody>
</table>

---

## Defect 41: Moneris Data holds only a table ID instead of &lt;tag&gt;&lt;len&gt;&lt;data&gt;

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Test cases / test data included</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Description</th>
<th align="left" valign="top">Example test data</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

41

</td>
<td align="left" valign="top">

**Unique - moneris_canada_credit; 427 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 427 · `needs_client_input` 316 · `requires_review` 420<br>• `moneris_canada_credit` - 427 TC / 700 TD: **TC-005607**, TC-005609..TC-005612, TC-005614..TC-005615, TC-005621..TC-005624, TC-005626..TC-005636, TC-005639, TC-005641..TC-005642, TC-005644..TC-005647, TC-005649..TC-005650, TC-005656..TC-005658, TC-005660..TC-005670, TC-005673, TC-005675..TC-005676, TC-005678..TC-005681, TC-005683..TC-005684, TC-005690..TC-005706, TC-005709, TC-005711..TC-005713, TC-005715..TC-005718, TC-005720..TC-005721, TC-005727..TC-005740, TC-005743, TC-005745..TC-005746, TC-005748..TC-005751, TC-005753..TC-005754, TC-005760..TC-005773, TC-005776, TC-005778..TC-005779, TC-005781..TC-005784, TC-005786..TC-005787, TC-005793..TC-005806, TC-005809, TC-005811..TC-005812, TC-005814..TC-005817, TC-005819..TC-005820, TC-005826..TC-005840, TC-005842..TC-005843, TC-005845..TC-005853, TC-005855..TC-005873, TC-005875..TC-005892, TC-005894..TC-005908, TC-005910..TC-005924, TC-005926..TC-005940, TC-005942..TC-005956, TC-005958..TC-005982, TC-005984..TC-005995, TC-005997..TC-006001, TC-006003..TC-006006, TC-006008..TC-006011, TC-006013..TC-006016, TC-006018..TC-006021, TC-006023..TC-006030, TC-006032..TC-006034, TC-006036..TC-006037, TC-006039..TC-006040, TC-006042..TC-006043, TC-006045..TC-006046, TC-006048..TC-006051, TC-006054, TC-006056..TC-006057, TC-006060, TC-006062..TC-006063, TC-006066, TC-006068..TC-006069, TC-006072, TC-006074..TC-006075, TC-006078, TC-006080..TC-006139 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/moneris_canada_credit/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-010` · High

</td>
<td align="left" valign="top">

**Moneris Data carries complete &lt;tag&gt;&lt;len&gt;&lt;data&gt; tables, for example tag 001 with length 048 and the 48-character SPDH header.**<br><br>**Why this is a defect:** 2026-5 requires Moneris Data in &lt;tag&gt;&lt;len&gt;&lt;data&gt; format; Appendix V defines table 001 (SPDH header) with the fixed length 048.<br><br>**Effect:** The Moneris authorizer receives no header, terminal or merchant data, so the request cannot be processed.<br><br>**Fix:** Send complete Moneris tables (001 + 048 + SPDH header, 002 terminal ID, 003 merchant ID, ...).<br><br>**Review:** ❌ confirmed - Moneris Data holds only 001 - no length and no data - instead of &lt;tag&gt;&lt;len&gt;&lt;data&gt; tables (p.489; Appendix V table 001 with length 048, p.704).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.489 (13-149)**, 13.2 Element 213 Moneris Data: "This data should be in &lt;tag&gt;&lt;len&gt;&lt;data&gt; format." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=489>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.489 (13-149)**, 13.2 Element 213 Moneris Data: "Any alpha-numeric characters, formatted in &lt;tag&gt;&lt;len&gt;&lt;data&gt; format." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=489>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.704 (V-1)**, Appendix V Moneris Data Layout: "Fixed Value: 048" ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=704>)

</td>
<td align="left" valign="top">

**BR `moneris_canada_credit`**<br>**Worked example - TC-005607** (BR14_TS1_TC2) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Moneris (Canada) Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-005607.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/moneris_canada_credit/test_data/TD-TC-005607.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "678288036628730160834974",
      "CardDiscretionaryBlockData": "129722474198117913701978400202967688192790347257567",
      "EncryptedPINBlockData": "28FC5959EC15FFA7930421C7188A4FDEF9B6",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "056071",
      "ApprovalNumber": "07863K",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "042",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "1168",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "025",
      "EMVChipDataLength": "266",
      "EMVChipData": "01315F2A02000082020000840700000000000000950500000000009A030000009C01009F02060000000000009F03060000000000009F100800000000000000009F1A0200009F1E0800000000000000009F260800000000000000009F2701009F33030000009F34030000009F3501009F360200009F3704000000009F41030000009F530100",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "984",
      "EMVAdditionalInformation": "AFM1ZD21PJOMSG41RDLDK6C8GMT3URDX52CD1C5E6TFBVS9708EA98K2N81WF8WGFAFLLEHE4I9UR60FV2668JMQK4OEVGSDJCU9134MA0HA6UIAG59P6QCIP6TY1MF0M820QWO3YHBTW0LY2COKRP0ID5NBYJOAETTWK0HVK5C0SRD8R68O39YG8BXJRWT3H6RLS71DIMIODHIDFGG3N8R92EA2Y7PSKBE5D0KDHASH1IV3DHJNRASE3B3UQVKFLMFASMGVIY56VSXT655VOQ4N9E2JBGAUX9Z7MSCUY1ZXC7SM9K996A38OWBRAVE7VX4WG7X8CPJG05FPLVCGZ91A24YLXPSJKWGZ4E3D9TYZ4NWZ5Z00ZE7M04T0GYZY1M2BXGX4M4QOUVLQDA2LQB7PC6KWEVEE8OKFX8UZ6IEWRVCVSAXJKLY7GZ986OFM17Q6TZAAPBMHZKUR8OF5HEGA5IBHDFZ0ZTG5HEEVJKWXRXUABWIEPU9AWGE2J2PLB3602OPTPJNIPQ4AAA1JN39VKD7Z155IWQPC02EL4W4AKD808MO4PE39N9SZ5M8DCNAP8VFDEXH804U6M3YX9FFMEMIDEANL8P7SL5SUVKBA1TMXDLSLLL0E3QGRRW058RHQKWWYXJ241OTDAICUREPRKZ11C4CNOSIBEYEWUK34QWCAKIPDSXVQ9195KVIAV11VOBFWGQCO32DCTRGKF9M1MFMOXVJ1VWLWJKAIFKQTNUAYRQCKHQRB1D3KVC2GE15EERJUCY44XBMMAVOC4XLPVCRDDB64ILJWUIDK6JTAG2K1J98E46ALXEXDTSJJ5GGT6OD884W3BIY18DVT4945AWAWDDM0HL8W3LDRK7YSREEQULE7SW4K5GWPY3K9L8QGEPT2IC4G96QH3UPLFCGJBCKKYH5FCQTLSCQEJPW1VKD710OVFCUM3IIHZDHJQ2DDHS96UPL5PPJZAARCTZGL"
    },
    "Moneris Data Segment (Request)": {
      "SegmentType": "135",
      "SegmentLengthIndicator": "012",
      "MonerisData": "001"  // ❌ ACTUAL "001" → ✅ EXPECTED: complete <tag><len><data> tables, e.g. 001 + 048 + the 48-character SPDH header  [D-FLD-010]
    }
  }
}
```

**What is wrong:** Step 1 **Moneris Data Segment (Request) → MonerisData**<br>• **Actual** = `001` ❌<br>• **Expected** = complete &lt;tag&gt;&lt;len&gt;&lt;data&gt; tables, e.g. 001 + 048 + the 48-character SPDH header ✅<br>• **Note**: 3 character(s): no complete table<br><br>**Check by hand:** [TD-TC-005607.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/moneris_canada_credit/test_data/TD-TC-005607.json>) → `/EMV Financial Transaction Request/Moneris Data Segment (Request)/MonerisData` → [PDF p.489](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=489>)

</td>
</tr>
</tbody>
</table>

---

## Defect 42: Transaction type not supported for Signature Debit card processing

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Test cases / test data included</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Description</th>
<th align="left" valign="top">Example test data</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

42

</td>
<td align="left" valign="top">

**Unique - star_signature_debit_signature_debit; 5 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 5 · `needs_client_input` 5 · `requires_review` 5<br>• `star_signature_debit_signature_debit` - 5 TC / 0 TD: **TC-023514**..TC-023518 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/star_signature_debit_signature_debit/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test design defect**<br>(Card program support)<br>`D-PRG-012` · High

</td>
<td align="left" valign="top">

**Test cases for Signature Debit card processing use only the transaction types 2026-5 lists as supported for it.**<br><br>**Why this is a defect:** 2026-5 lists the transaction types supported for Signature Debit card processing; the declared legs use a type outside that list.<br><br>**Effect:** The test case can never run as designed on the BUYPASS platform; its expected outcome cannot be verified.<br><br>**Fix:** Remove the test case or redesign it with a supported transaction type (or as a negative test that expects the decline).<br><br>**Review:** ❌ confirmed - Signature Debit test cases use Mail/Phone, Merchandise Return, Balance Inquiry and Account Verification, which 10.4.2 and 10.4.3 (p.108) do not support.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.108 (10-29)**, 10.4.2 Supported Transaction Types: "The following point-of-sale transactions are supported for Signature Debit card processing:" ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=108>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.108 (10-29)**, 10.4.3 Restrictions for Processing STAR Single and Dual Message: "Recharge, Activate, or Inquiry transactions are not supported" ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=108>)

</td>
<td align="left" valign="top">

**BR `star_signature_debit_signature_debit`**<br>**Worked example - TC-023514** (BR88_TS3_TC34) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 moto_purchase (Transaction Type 6, entry mode 90) → Financial Transaction Request<br>**Test case record (test_cases.jsonl → /tx_legs/0):**

```jsonc
{
  "step": 1,
  "category": "MOTO_PURCHASE",
  "category_label": "Mail/Phone Purchase",
  "role": "moto_purchase",
  "message": "Financial Transaction Request",
  "code": "6",  // ❌ ACTUAL "6" → ✅ EXPECTED: a transaction type supported for Signature Debit card processing  [D-PRG-012]
  "prompt_code": null,
  "entry_code": "90",
  "of": null,
  "links": null,
  "amount": null,
  "follow_on": false,
  "independent": false,
  "required_segments": [
    "100"
  ],
  "link_defs": [],
  "settings": {},
  "execution": [],
  "harness": null,
  "harness_directive": null,
  "generated_tables": {},
  "response_tables": [],
  "outcome_profile": null,
  "unmatched_reference": null,
  "requires_prior_outcome": null,
  "prior_outcome_basis": null,
  "subtype": null,
  "context": null,
  "element_parts": null,
  "expect": {
    "tier": "FLAG",
    "page": 39,
    "sme_blocked": true,
    "note": "outcome to confirm: the spec's support list omits this transaction - SME-blocked, no approval expected"
  }
}
```

**What is wrong:** `/tx_legs/0/code`<br>• **Actual** = `6` ❌<br>• **Expected** = a transaction type supported for Signature Debit card processing ✅<br>• **Note**: step 1 (moto_purchase): Mail/Phone Purchase<br><br>**Check by hand:** [test_cases.jsonl](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/star_signature_debit_signature_debit/test_cases/test_cases.jsonl>) → `/tx_legs/0/code` → [PDF p.108](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=108>)

</td>
</tr>
</tbody>
</table>

---

## Defect 43: Signature Debit test case requests cash back

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Test cases / test data included</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Description</th>
<th align="left" valign="top">Example test data</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

43

</td>
<td align="left" valign="top">

**Unique - star_signature_debit_signature_debit; 304 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 304 · `needs_client_input` 304 · `requires_review` 304<br>• `star_signature_debit_signature_debit` - 304 TC / 0 TD: **TC-023415**..TC-023428, TC-023430..TC-023443, TC-023445..TC-023475, TC-023477..TC-023495, TC-023497..TC-023509, TC-023511..TC-023545, TC-023547..TC-023577, TC-023579..TC-023608, TC-023610..TC-023640, TC-023642..TC-023654, TC-023656..TC-023659, TC-023662..TC-023671, TC-023673..TC-023676, TC-023679..TC-023686, TC-023688..TC-023690, TC-023693..TC-023700, TC-023702..TC-023704, TC-023707..TC-023714, TC-023716..TC-023718, TC-023721..TC-023728, TC-023730..TC-023732, TC-023735..TC-023742, TC-023744..TC-023746 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/star_signature_debit_signature_debit/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test design defect**<br>(Card program support)<br>`D-PRG-013` · High

</td>
<td align="left" valign="top">

**STAR Signature Debit test cases send no Cash Amount.**<br><br>**Why this is a defect:** 2026-5 lists 'Cash back is not supported' among the restrictions for STAR Signature Debit processing.<br><br>**Effect:** Every such request is a transaction the program does not support, so the test cannot pass as designed.<br><br>**Fix:** Leave Cash Amount empty in Signature Debit test cases (or design a negative test expecting the restriction).<br><br>**Review:** ❌ confirmed - Signature Debit test cases request a Cash Amount although 'Cash back is not supported' (p.108).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.108 (10-29)**, 10.4.3 Restrictions for Processing STAR Single and Dual Message: "Cash back is not supported" ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=108>)

</td>
<td align="left" valign="top">

**BR `star_signature_debit_signature_debit`**<br>**Worked example - TC-023415** (BR88_TS1_TC3) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 STAR Signature Debit Signature Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Test case record (test_cases.jsonl → /request/Standard Message Data Segment):**

```jsonc
{
  "Segment Type": {
    "value": "100",
    "method": "fixed_value",
    "source_page": 223,
    "flags": [],
    "element_no": "85",
    "data_ref": {
      "segment": "100",
      "element": "Segment Type",
      "variant": "valid"
    }
  },
  "Segment Length": {
    "value": null,
    "method": "derived_at_wire_encoding",
    "source_page": 223,
    "flags": [
      "SEGMENT_ROW_LENGTH: 'Segment Length' is limited to 3 by its own segment row (element maximum 4)",
      "DERIVED_AT_WIRE_ENCODING: 'Segment Length''s own spec text defines its value as computed from other rendered content (e.g. segment/element lengths), never synthesized"
    ],
    "element_no": "84",
    "data_ref": {
      "segment": "100",
      "element": "Segment Length",
      "variant": "valid"
    }
  },
  "Information Byte": {
    "value": "0",
    "method": "test_data_config_value",
    "source_page": 223,
    "flags": [
      "QE_EXAMPLE_SUPERSEDED_BY_USER_VALUE: 'Information Byte' has QE example value(s); the client-entered value is used instead",
      "QE_SAMPLE_VALUE_UNGATED: Is the QE-sample value '0' of 'Information Byte' valid for SIGNATURE_DEBIT/STAR_SIGNATURE_DEBIT? No promoted capability gate (element.Information Byte) decides it - sent as before; SME to confirm",
      "QE_SAMPLE_VALUE_UNCONFIRMED: step 1: Information Byte='0' - Is QE-sample value '0' of 'Information Byte' valid for {'program': 'SIGNATURE_DEBIT', 'network': 'STAR_SIGNATURE_DEBIT'}? No promoted capability gate (element.Information Byte) confirms it."
    ],
    "library_provisional": true,
    "library_source": "qe_sample_observed",
    "library_source_samples": [
      "platform/Bypass/specs/ATL105/test_data/atl105_test_data.json 'Information Byte' (qe_sample; sample-run (Copilot, dev approval); 2026-10-08T15:10:01.733022+00:00)"
    ],
    "sme_question": "Is the QE-sample value '0' of 'Information Byte' valid for SIGNATURE_DEBIT/STAR_SIGNATURE_DEBIT? No promoted capability gate (element.Information Byte) decides it",
    "element_no": "44",
    "data_ref": {
      "segment": "100",
      "element": "Information Byte",
      "variant": "valid"
    }
  },
  "Terminal Identifier": {
    "value": "JX41894821001",
    "method": "realistic_terminal_id",
    "source_page": 223,
    "flags": [
      "TERMINAL_ID_PER_MERCHANT: one Terminal Identifier per merchant terminal (element 102, p.417); State Code = numeric ANSI code (Appendix D, p.514)"
    ],
    "element_no": "102",
    "data_ref": {
      "segment": "100",
      "element": "Terminal Identifier",
      "variant": "valid"
    },
    "value_basis": {
      "source": "realistic_terminal_id",
      "status": "generated",
      "evidence": [
        "TERMINAL_ID_PER_MERCHANT: one Terminal Identifier per merchant terminal (element 102, p.417); State Code = numeric ANSI code (Appendix D, p.514)"
      ]
    }
  },
  "Prompt Code": {
    "value": null,
    "method": "awaiting_client_value",
    "source_page": 223,
    "flags": [
      "AWAITING_SME_VALUE: card_type - Appendix E 'Used in Financial Transaction Prompt Codes' prints no card type code naming STAR Signature Debit Signature Debit: which card type does the STAR Signature Debit Signature Debit test card send in Prompt Code? (another subject's code is never used)"
    ],
    "element_no": "78",
    "data_ref": {
      "segment": "100",
      "element": "Prompt Code",
      "variant": "missing"
    },
    "scenario_named": true,
    "value_basis": {
      "source": "awaiting_client_value",
      "status": "awaiting_client",
      "evidence": [
        "AWAITING_SME_VALUE: card_type - Appendix E 'Used in Financial Transaction Prompt Codes' prints no card type code naming STAR Signature Debit Signature Debit: which card type does the STAR Signature Debit Signature Debit test card send in Prompt Code? (another subject's code is never used)"
      ]
    },
    "awaiting_reason": "AWAITING_SME_VALUE: card_type - Appendix E 'Used in Financial Transaction Prompt Codes' prints no card type code naming STAR Signature Debit Signature Debit: which card type does the STAR Signature Debit Signature Debit test card send in Prompt Code? (another subject's code is never used)",
    "provisional_value": "4082",
    "provisional_basis": "format-only stand-in from the element's own layout; awaiting client/device value, not evidence"
  },
  "Account Number": {
    "value": null,
    "method": "awaiting_client_value",
    "source_page": 224,
    "flags": [
      "AWAITING_CLIENT_VALUE: client card profile for network STAR_SIGNATURE_DEBIT, program SIGNATURE_DEBIT"
    ],
    "element_no": "2",
    "data_ref": {
      "segment": "100",
      "element": "Account Number",
      "variant": "missing"
    },
    "value_basis": {
      "source": "awaiting_client_value",
      "status": "awaiting_client",
      "evidence": [
        "AWAITING_CLIENT_VALUE: client card profile for network STAR_SIGNATURE_DEBIT, program SIGNATURE_DEBIT"
      ]
    },
    "awaiting_reason": "client card profile for network STAR_SIGNATURE_DEBIT, program SIGNATURE_DEBIT",
    "provisional_value": "976710485246996880925999",
    "provisional_basis": "format-only stand-in; client card profile required"
  },
  "Card Discretionary Block Data": {
    "value": null,
    "method": "awaiting_client_value",
    "source_page": 224,
    "flags": [
      "AWAITING_CLIENT_VALUE: Card Discretionary Block Data = data read from the card (p.371) of the client's test card"
    ],
    "element_no": "12",
    "data_ref": {
      "segment": "100",
      "element": "Card Discretionary Block Data",
      "variant": "missing"
    },
    "value_basis": {
      "source": "awaiting_client_value",
      "status": "awaiting_client",
      "evidence": [
        "AWAITING_CLIENT_VALUE: Card Discretionary Block Data = data read from the card (p.371) of the client's test card"
      ]
    },
    "awaiting_reason": "data read from the card (p.371) of the client's test card, together with its Account Number",
    "provisional_value": "553844855146511276131383818242293145904228361486281",
    "provisional_basis": "format-only stand-in; client card profile required"
  },
  "Encrypted PIN Block Data": {
    "value": null,
    "method": "awaiting_client_value",
    "source_page": 224,
    "flags": [
      "AWAITING_CLIENT_VALUE: Encrypted PIN Block Data is produced by the client's PIN device / test keys; a synthesized literal ('16') is never sent"
    ],
    "element_no": "33",
    "data_ref": {
      "segment": "100",
      "element": "Encrypted PIN Block Data",
      "variant": "missing"
    },
    "value_basis": {
      "source": "awaiting_client_value",
      "status": "awaiting_client",
      "evidence": [
        "AWAITING_CLIENT_VALUE: Encrypted PIN Block Data is produced by the client's PIN device / test keys; a synthesized literal ('16') is never sent"
      ]
    },
    "awaiting_reason": "value from the client's PIN encryption device / test key profile",
    "provisional_value": "9C10A38633A86EB8752FCC828DB0BD7A66F6",
    "provisional_basis": "format-only stand-in using content codec hex (the element's own description); awaiting client/device value, not evidence"
  },
  "Pump/Lane Number": {
    "value": "1",
    "method": "qe_example_value",
    "source_page": 224,
    "flags": [
      "SEGMENT_SCENARIO_FIELD_INCLUDED: this field's segment is sent by a segment-level scenario (segment_directives) — its inclusion is asserted by that scenario, not by the generic inclusion profile"
    ],
    "element_no": "79",
    "data_ref": {
      "segment": "100",
      "element": "Pump/Lane Number",
      "variant": "valid"
    }
  },
  "Fuel Purchase Amount": {
    "value": "1",
    "method": "qe_example_value",
    "source_page": 224,
    "flags": [
      "SEGMENT_SCENARIO_FIELD_INCLUDED: this field's segment is sent by a segment-level scenario (segment_directives) — its inclusion is asserted by that scenario, not by the generic inclusion profile"
    ],
    "element_no": "41",
    "data_ref": {
      "segment": "100",
      "element": "Fuel Purchase Amount",
      "variant": "valid"
    }
  },
  "Nonfuel Amount": {
    "value": "1500",
    "method": "scenario_parameter_literal",
    "source_page": 224,
    "flags": [],
    "element_no": "58",
    "data_ref": {
      "segment": "100",
      "element": "Nonfuel Amount",
      "variant": "valid"
    },
    "scenario_named": true
  },
  "Tax Amount": {
    "value": "1",
    "method": "qe_example_value",
    "source_page": 224,
    "flags": [
      "SEGMENT_SCENARIO_FIELD_INCLUDED: this field's segment is sent by a segment-level scenario (segment_directives) — its inclusion is asserted by that scenario, not by the generic inclusion profile"
    ],
    "element_no": "99",
    "data_ref": {
      "segment": "100",
      "element": "Tax Amount",
      "variant": "valid"
    }
  },
  "Cash Amount": {
    "value": "1",  // ❌ ACTUAL "1" → ✅ EXPECTED: (empty) - no cash back  [D-PRG-013]
    "method": "qe_example_value",
    "source_page": 224,
    "flags": [
      "SEGMENT_SCENARIO_FIELD_INCLUDED: this field's segment is sent by a segment-level scenario (segment_directives) — its inclusion is asserted by that scenario, not by the generic inclusion profile"
    ],
    "element_no": "17",
    "data_ref": {
      "segment": "100",
      "element": "Cash Amount",
      "variant": "valid"
    }
  },
  "Sequence Number": {
    "value": "234151",
    "method": "qe_example_value",
    "source_page": 224,
    "flags": [
      "SEQUENCE_ALLOCATED: unique per terminal across the run set; follow-ons carry the original's number (element 86, p.409, BR-409-3)"
    ],
    "element_no": "86",
    "data_ref": {
      "segment": "100",
      "element": "Sequence Number",
      "variant": "valid"
    },
    "value_basis": {
      "source": "sequence_allocator",
      "status": "generated",
      "basis": "SEQUENCE_ALLOCATED: unique per terminal across the run set; follow-ons carry the original's number (element 86, p.409, BR-409-3)",
      "context": {
        "test_case": "TC-023415"
      }
    }
  },
  "Approval Number": {
    "value": "6IL4EC",
    "method": "format_synthesis",
    "source_page": 224,
    "flags": [
      "UNTRUSTED_VALID_VALUES: attribute's valid_values_parsed skipped (heuristically/unstructured-parsed from narrative text)",
      "SEGMENT_SCENARIO_FIELD_INCLUDED: this field's segment is sent by a segment-level scenario (segment_directives) — its inclusion is asserted by that scenario, not by the generic inclusion profile"
    ],
    "element_no": "5",
    "data_ref": {
      "segment": "100",
      "element": "Approval Number",
      "variant": "valid"
    }
  },
  "Local Date and Local Time": {
    "value": "0615251430",
    "method": "qe_example_value",
    "source_page": 225,
    "flags": [
      "SEGMENT_SCENARIO_FIELD_INCLUDED: this field's segment is sent by a segment-level scenario (segment_directives) — its inclusion is asserted by that scenario, not by the generic inclusion profile"
    ],
    "element_no": "49",
    "data_ref": {
      "segment": "100",
      "element": "Local Date and Local Time",
      "variant": "valid"
    }
  },
  "Partial Approval Indicator": {
    "value": "1",
    "method": "test_data_config_value",
    "source_page": 225,
    "flags": [
      "QE_EXAMPLE_SUPERSEDED_BY_USER_VALUE: 'Partial Approval Indicator' has QE example value(s); the client-entered value is used instead",
      "QE_SAMPLE_VALUE_UNGATED: Is the QE-sample value '1' of 'Partial Approval Indicator' valid for SIGNATURE_DEBIT/STAR_SIGNATURE_DEBIT? No promoted capability gate (element.Partial Approval Indicator) decides it - sent as before; SME to confirm",
      "QE_SAMPLE_VALUE_UNCONFIRMED: step 1: Partial Approval Indicator='1' - Is QE-sample value '1' of 'Partial Approval Indicator' valid for {'program': 'SIGNATURE_DEBIT', 'network': 'STAR_SIGNATURE_DEBIT'}? No promoted capability gate (element.Partial Approval Indicator) confirms it."
    ],
    "library_provisional": true,
    "library_source": "qe_sample_observed",
    "library_source_samples": [
      "platform/Bypass/specs/ATL105/test_data/atl105_test_data.json 'Partial Approval Indicator' (qe_sample; sample-run (Copilot, dev approval); 2026-10-08T15:10:01.733022+00:00)"
    ],
    "sme_question": "Is the QE-sample value '1' of 'Partial Approval Indicator' valid for SIGNATURE_DEBIT/STAR_SIGNATURE_DEBIT? No promoted capability gate (element.Partial Approval Indicator) decides it",
    "element_no": "121",
    "data_ref": {
      "segment": "100",
      "element": "Partial Approval Indicator",
      "variant": "valid"
    }
  }
}
```

**What is wrong:** `/request/Standard Message Data Segment/Cash Amount/value`<br>• **Actual** = `1` ❌<br>• **Expected** = (empty) - no cash back ✅<br>• **Note**: Signature Debit: Cash Amount requested at request<br><br>**Check by hand:** [test_cases.jsonl](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/star_signature_debit_signature_debit/test_cases/test_cases.jsonl>) → `/request/Standard Message Data Segment/Cash Amount/value` → [PDF p.108](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=108>)

</td>
</tr>
</tbody>
</table>

---

## Defect 44: ECA/TeleCheck void request is sent without the original Trace ID

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Test cases / test data included</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Description</th>
<th align="left" valign="top">Example test data</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

44

</td>
<td align="left" valign="top">

**Unique - eca_telecheck_service_check; 1 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 1 · `requires_review` 1<br>• `eca_telecheck_service_check` - 1 TC / 1 TD: **TC-005487** ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/eca_telecheck_service_check/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-012` · High

</td>
<td align="left" valign="top">

**Every ECA/TeleCheck void request carries the trace ID of the original ECA/TeleCheck transaction.**<br><br>**Why this is a defect:** 2026-5 states that ECA/TeleCheck Trace ID must be present in all Void transaction requests; Transaction Type 8 is the purchase reversal/void.<br><br>**Effect:** The check service cannot find the transaction to void, so the void is declined or voids the wrong item.<br><br>**Fix:** Carry the original transaction's ECA/TeleCheck Trace ID (runtime link) into the void.<br><br>**Review:** ❌ confirmed - The ECA/TeleCheck void (Transaction Type 8) carries no Trace ID although p.249 requires it in all Void transaction requests.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.249 (12-32)**, 12.12 ECA/ TeleCheck Data Segment: "Identifies the trace ID of the original ECA/ TeleCheck® transaction." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=249>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.249 (12-32)**, 12.12 ECA/ TeleCheck Data Segment: "This data element must be present in all Void transaction requests." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=249>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.546 (G-2)**, Appendix G Valid Transaction Type Codes: "Purchase reversal/void" ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=546>)

</td>
<td align="left" valign="top">

**BR `eca_telecheck_service_check`**<br>**Worked example - TC-005487** (BR13_TS1_TC21) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS Magnetic Stripe Purchase Reversal (support to confirm) → outcome awaits SME*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 reversal (Transaction Type 8, entry mode 90) → ECA/TeleCheck Service Transaction Request<br>**Step 1 - reversal - ECA/TeleCheck Service Transaction Request** ([TD-TC-005487.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/eca_telecheck_service_check/test_data/TD-TC-005487.json>))

```jsonc
{
  "ECA/TeleCheck Service Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "8",
        "CardType": "046"
      },
      "AccountNumber": "069764306170130734702586",
      "CardDiscretionaryBlockData": "587958891697970214620556517056744719478197565889243",
      "EncryptedPINBlockData": "3C6C5AFDFC15FB23F2FB489A6C365162CBCE",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "054871",
      "ApprovalNumber": "WESMW5",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Check Data Segment": {
      "SegmentType": "110",
      "SegmentLength": "112",
      "MICRData": "0MP4WR7AXFW6A4OJMGM61INGC1GUJGEZD6OZYERXH99OWV2AK8",
      "DriversLicense": "",
      "StateCode": "",
      "DateofBirth": "",
      "CheckType": "P",
      "CheckNumber": "",
      "CustomerPhoneNumber": "6626119054",
      "CustomerLastName": "CVP8RTLGL4H68HG5M0CFW6ZW",
      "CheckIssueDate": "06152025",
      "AlternateMICRIND": "Y"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "901"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    },
    "ECA/ TeleCheck Data Segment Format ®": {
      "SegmentType": "113",
      "SegmentLength": "051",
      "ECATeleCheckClerkID": "1",
      "ECATeleCheckProductCode": "",
      "ECATeleCheckPhoneNumber": "3467671238",
      "ECATeleCheckTraceID": "",  // ❌ ACTUAL "" → ✅ EXPECTED: the ECA/TeleCheck Trace ID of the original transaction  [D-PRS-012]
      "MerchantTraceID": "UHM9C3P2RXEKAUFTQS8GQV5FE",
      "DenialRecordNumber": "",
      "ExtendedMICRData": ""
    }
  }
}
```

**What is wrong:** Step 1 **ECA/ TeleCheck Data Segment Format ® → ECATeleCheckTraceID**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = the ECA/TeleCheck Trace ID of the original transaction ✅<br>• **Note**: void request (Purchase reversal)<br><br>**Check by hand:** [TD-TC-005487.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/eca_telecheck_service_check/test_data/TD-TC-005487.json>) → `/ECA~1TeleCheck Service Transaction Request/ECA~1 TeleCheck Data Segment Format ®/ECATeleCheckTraceID` → [PDF p.249](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=249>)

</td>
</tr>
</tbody>
</table>

---

## Defect 45: Visa Trusted Agent Program data (Table 010) is not the fixed 30 characters

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Test cases / test data included</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Description</th>
<th align="left" valign="top">Example test data</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

45

</td>
<td align="left" valign="top">

**Unique - visa_credit; 8 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 8 · `needs_client_input` 8 · `requires_review` 8<br>• `visa_credit` - 8 TC / 8 TD: **TC-000670**, TC-000717, TC-000763, TC-000825, TC-000870, TC-000915, TC-000960, TC-001009 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/visa_credit/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-056` · High

</td>
<td align="left" valign="top">

**Table 010 always carries 30 characters: Visa BID, Visa TAP value, First Data TPP/VAR ID and 2 reserved spaces.**<br><br>**Why this is a defect:** 2026-5 fixes the Table 010 length at 030 and defines positions 1-30.<br><br>**Effect:** The host reads 30 characters for this table, so a 3-character table shifts every following table of Segment 111.<br><br>**Fix:** Send the 30-character Table 010 layout (zero-fill unused BID/TAP parts) with Table Length 030.<br><br>**Review:** ❌ confirmed - Table 010 carries 3 characters with Table Length 003 instead of the fixed 030 Visa TAP layout (p.557).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.557 (I-8)**, Appendix I Visa Trusted Agent Program (Table 010): "Identifies TAP code for Visa®." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=557>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.557 (I-8)**, Appendix I Visa Trusted Agent Program (Table 010): "Fixed value:  030" ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=557>)

</td>
<td align="left" valign="top">

**BR `visa_credit`**<br>**Worked example - TC-000670** (BR2_TS1_TC6) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Visa Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Visa® Trusted Agent Program (TAP) Information → approved*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-000670.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/visa_credit/test_data/TD-TC-000670.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "121",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "4573946724549152",
      "CardDiscretionaryBlockData": "270220186604409",
      "EncryptedPINBlockData": "AB9A851361B9554A294729F32D6713236A36",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "006701",
      "ApprovalNumber": "CTVA7K",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "051",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        },
        {
          "VariableInformationIndicator": "010",
          "VariableInformationLength": "003",
          "VariableInformation": "085"  // ❌ ACTUAL "085" → ✅ EXPECTED: 30 characters: Visa BID (10) + Visa TAP (12) + TPP/VAR ID (6) + 2 reserved  [D-VI-056]
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0204",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "294",
      "EMVChipData": "01455F2A0208405F340101820258008407A0000000031010950580000080009A032601169C01099F02060000000015039F03060000000000019F0607A00000000310109F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26080AFC5A8ADF256E729F2701809F3303E0F0C89F34035E03029F3501229F36025B809F37044B7099619F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `085` ❌<br>• **Expected** = 30 characters: Visa BID (10) + Visa TAP (12) + TPP/VAR ID (6) + 2 reserved ✅<br>• **Note**: 3 character(s) with Table Length 003<br><br>**Check by hand:** [TD-TC-000670.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/visa_credit/test_data/TD-TC-000670.json>) → `/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformation` → [PDF p.557](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=557>)

</td>
</tr>
</tbody>
</table>

---

## Defect 46: Universal Unique Identifier (Table 029) sent on a transaction that never received one

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Test cases / test data included</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Description</th>
<th align="left" valign="top">Example test data</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

46

</td>
<td align="left" valign="top">

**79 of 99 BRs; 389 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 389 · `needs_client_input` 174 · `requires_review` 389 · `blocked_verification` 12<br>• `a_toda_hora_banco_popular_debit` - 3 TC / 3 TD: TC-012365, TC-012407, TC-012447 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/a_toda_hora_banco_popular_debit/Defect_Report.md>))<br>• `a_toda_hora_banco_popular_ebt` - 4 TC / 4 TD: TC-012654, TC-012692, TC-012726, TC-012760 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/a_toda_hora_banco_popular_ebt/Defect_Report.md>))<br>• `a_toda_hora_global_debit` - 3 TC / 3 TD: TC-019339, TC-019381, TC-019421 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/a_toda_hora_global_debit/Defect_Report.md>))<br>• `a_toda_hora_global_ebt` - 4 TC / 4 TD: TC-019628, TC-019666, TC-019700, TC-019734 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/a_toda_hora_global_ebt/Defect_Report.md>))<br>• `accel_debit` - 7 TC / 7 TD: TC-007136, TC-007186, TC-007225, TC-007264, TC-007303, TC-007342, TC-007382 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/accel_debit/Defect_Report.md>))<br>• `acormida_bp_paypoint_fleet` - 4 TC / 4 TD: TC-010117, TC-010154, TC-010187, TC-010219 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/acormida_bp_paypoint_fleet/Defect_Report.md>))<br>• `acs_direct_ebt` - 4 TC / 4 TD: TC-022479, TC-022517, TC-022551, TC-022585 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/acs_direct_ebt/Defect_Report.md>))<br>• `acs_wic_ebt` - 4 TC / 4 TD: TC-023230, TC-023263, TC-023294, TC-023324 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/acs_wic_ebt/Defect_Report.md>))<br>• `alliance_data_systems_proprietary` - 7 TC / 7 TD: TC-024631, TC-024663, TC-024697, TC-024730, TC-024762, TC-024793, TC-024825 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/alliance_data_systems_proprietary/Defect_Report.md>))<br>• `american_express_credit` - 8 TC / 8 TD: **TC-000038**, TC-000078, TC-000120, TC-000167, TC-000206, TC-000245, TC-000283, TC-000323 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/american_express_credit/Defect_Report.md>))<br>• `bank_of_america_deluxe_ebt` - 4 TC / 4 TD: TC-016817, TC-016855, TC-016889, TC-016923 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/bank_of_america_deluxe_ebt/Defect_Report.md>))<br>• `bank_of_america_direct_debit` - 3 TC / 3 TD: TC-014449, TC-014491, TC-014531 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/bank_of_america_direct_debit/Defect_Report.md>))<br>• `bank_of_america_paypoint_debit` - 3 TC / 3 TD: TC-013859, TC-013901, TC-013941 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/bank_of_america_paypoint_debit/Defect_Report.md>))<br>• `buycheck_check` - 4 TC / 4 TD: TC-022655, TC-022687, TC-022712, TC-022737 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/buycheck_check/Defect_Report.md>))<br>• `buypass_fleet` - 4 TC / 4 TD: TC-006171, TC-006207, TC-006239, TC-006270 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/buypass_fleet/Defect_Report.md>))<br>• `car_care_proprietary` - 7 TC / 7 TD: TC-012835, TC-012866, TC-012899, TC-012931, TC-012962, TC-012992, TC-013023 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/car_care_proprietary/Defect_Report.md>))<br>• `cardlock_bp_paypoint_fleet` - 4 TC / 4 TD: TC-009904, TC-009941, TC-009974, TC-010006 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/cardlock_bp_paypoint_fleet/Defect_Report.md>))<br>• `certegy_check` - 4 TC / 4 TD: TC-005336, TC-005368, TC-005393, TC-005418 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/certegy_check/Defect_Report.md>))<br>• `citi_proprietary` - 7 TC / 7 TD: TC-010328, TC-010360, TC-010394, TC-010427, TC-010459, TC-010490, TC-010522 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/citi_proprietary/Defect_Report.md>))<br>• `comdata_corporation_proprietary` - 7 TC / 7 TD: TC-023785, TC-023817, TC-023851, TC-023884, TC-023916, TC-023947, TC-023979 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/comdata_corporation_proprietary/Defect_Report.md>))<br>• `connectpay_debit` - 3 TC / 3 TD: TC-014744, TC-014786, TC-014826 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/connectpay_debit/Defect_Report.md>))<br>• `credit_union_24_fid_debit` - 3 TC / 3 TD: TC-020559, TC-020601, TC-020641 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/credit_union_24_fid_debit/Defect_Report.md>))<br>• `deluxe_ebt` - 4 TC / 4 TD: TC-018963, TC-019001, TC-019035, TC-019069 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/deluxe_ebt/Defect_Report.md>))<br>• `discover_network_credit` - 8 TC / 8 TD: TC-002732, TC-002773, TC-002816, TC-002867, TC-002907, TC-002947, TC-002986, TC-003028 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/discover_network_credit/Defect_Report.md>))<br>• `eca_telecheck_debit_proprietary` - 7 TC / 7 TD: TC-011540, TC-011572, TC-011606, TC-011639, TC-011671, TC-011702, TC-011734 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/eca_telecheck_debit_proprietary/Defect_Report.md>))<br>• `eca_telecheck_service_check` - 4 TC / 4 TD: TC-005481, TC-005515, TC-005542, TC-005568 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/eca_telecheck_service_check/Defect_Report.md>))<br>• `eds_ebt` - 4 TC / 4 TD: TC-023048, TC-023086, TC-023120, TC-023154 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/eds_ebt/Defect_Report.md>))<br>• `esi_loyalty_canada_stored_value` - 4 TC / 4 TD: TC-008762, TC-008796, TC-008828, TC-008860 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/esi_loyalty_canada_stored_value/Defect_Report.md>))<br>• `everywhere_gift_card_stored_value` - 4 TC / 4 TD: TC-009028, TC-009062, TC-009094, TC-009126 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/everywhere_gift_card_stored_value/Defect_Report.md>))<br>• `first_data_standard_gift_card_stored_value` - 4 TC / 4 TD: TC-017496, TC-017530, TC-017562, TC-017594 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/first_data_standard_gift_card_stored_value/Defect_Report.md>))<br>• `fleet_one_fleet` - 4 TC / 4 TD: TC-025836, TC-025877, TC-025915, TC-025952 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/fleet_one_fleet/Defect_Report.md>))<br>• `fleetcor2_fleet` - 4 TC / 4 TD: TC-006373, TC-006410, TC-006443, TC-006475 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/fleetcor2_fleet/Defect_Report.md>))<br>• `fleetcor_fleet` - 4 TC / 4 TD: TC-008218, TC-008260, TC-008299, TC-008337 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/fleetcor_fleet/Defect_Report.md>))<br>• `gascard_fleet` - 4 TC / 4 TD: TC-021466, TC-021502, TC-021534, TC-021565 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/gascard_fleet/Defect_Report.md>))<br>• `hrs_stored_value` - 4 TC / 4 TD: TC-016409, TC-016443, TC-016475, TC-016507 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/hrs_stored_value/Defect_Report.md>))<br>• `hsbc_direct_proprietary` - 7 TC / 7 TD: TC-011948, TC-011980, TC-012014, TC-012047, TC-012079, TC-012110, TC-012142 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/hsbc_direct_proprietary/Defect_Report.md>))<br>• `hsbc_paypoint_proprietary` - 7 TC / 7 TD: TC-017716, TC-017748, TC-017782, TC-017815, TC-017847, TC-017878, TC-017910 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/hsbc_paypoint_proprietary/Defect_Report.md>))<br>• `incomm_stored_value` - 4 TC / 4 TD: TC-006630, TC-006663, TC-006695, TC-006727 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/incomm_stored_value/Defect_Report.md>))<br>• `interlink_debit` - 6 TC / 6 TD: TC-015745, TC-015788, TC-015827, TC-015866, TC-015905, TC-015945 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/interlink_debit/Defect_Report.md>))<br>• `jeanie_direct_debit` - 3 TC / 3 TD: TC-026066, TC-026108, TC-026148 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/jeanie_direct_debit/Defect_Report.md>))<br>• `kentucky_ebt` - 4 TC / 4 TD: TC-021881, TC-021914, TC-021945, TC-021975 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/kentucky_ebt/Defect_Report.md>))<br>• `lml_check_service_check` - 4 TC / 4 TD: TC-024482, TC-024514, TC-024539, TC-024564 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/lml_check_service_check/Defect_Report.md>))<br>• `lockheed_martin_ins_ebt` - 4 TC / 4 TD: TC-020368, TC-020406, TC-020440, TC-020474 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/lockheed_martin_ins_ebt/Defect_Report.md>))<br>• `maestro_direct_debit` - 6 TC / 6 TD: TC-013228, TC-013272, TC-013312, TC-013352, TC-013392, TC-013433 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/maestro_direct_debit/Defect_Report.md>))<br>• `mastercard_credit` - 8 TC / 8 TD: TC-001454, TC-001496, TC-001540, TC-001607, TC-001648, TC-001689, TC-001735, TC-001777 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/mastercard_credit/Defect_Report.md>))<br>• `mastercard_fleet` - 7 TC / 7 TD: TC-002165, TC-002211, TC-002260, TC-002335, TC-002381, TC-002426, TC-002472 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/mastercard_fleet/Defect_Report.md>))<br>• `moneris_canada_credit` - 7 TC / 7 TD: TC-005639, TC-005673, TC-005709, TC-005743, TC-005776, TC-005809, TC-005843 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/moneris_canada_credit/Defect_Report.md>))<br>• `netspend_stored_value` - 4 TC / 4 TD: TC-008496, TC-008530, TC-008562, TC-008594 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/netspend_stored_value/Defect_Report.md>))<br>• `nevada_ebt` - 4 TC / 4 TD: TC-021666, TC-021699, TC-021730, TC-021760 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/nevada_ebt/Defect_Report.md>))<br>• `northeast_coalition_of_states_ebt` - 4 TC / 4 TD: TC-019813, TC-019851, TC-019885, TC-019919 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/northeast_coalition_of_states_ebt/Defect_Report.md>))<br>• `nyce_debit` - 6 TC / 6 TD: TC-009259, TC-009313, TC-009353, TC-009393, TC-009433, TC-009474 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/nyce_debit/Defect_Report.md>))<br>• `optis_omaha_cycle_debit` - 3 TC / 3 TD: TC-024202, TC-024244, TC-024284 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/optis_omaha_cycle_debit/Defect_Report.md>))<br>• `optum_proprietary` - 7 TC / 7 TD: TC-026352, TC-026384, TC-026418, TC-026451, TC-026483, TC-026514, TC-026546 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/optum_proprietary/Defect_Report.md>))<br>• `paypoint_check` - 4 TC / 4 TD: TC-015585, TC-015617, TC-015642, TC-015667 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/paypoint_check/Defect_Report.md>))<br>• `paypoint_stored_value` - 4 TC / 4 TD: TC-015371, TC-015405, TC-015437, TC-015469 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/paypoint_stored_value/Defect_Report.md>))<br>• `pulse_debit` - 6 TC / 6 TD: TC-004022, TC-004077, TC-004117, TC-004157, TC-004197, TC-004238 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/pulse_debit/Defect_Report.md>))<br>• `safeway_stored_value` - 4 TC / 4 TD: TC-006905, TC-006939, TC-006971, TC-007003 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/safeway_stored_value/Defect_Report.md>))<br>• `shazam_debit` - 6 TC / 6 TD: TC-018348, TC-018391, TC-018430, TC-018469, TC-018508, TC-018548 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/shazam_debit/Defect_Report.md>))<br>• `sinclair_proprietary` - 7 TC / 7 TD: TC-022095, TC-022126, TC-022159, TC-022191, TC-022222, TC-022252, TC-022283 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/sinclair_proprietary/Defect_Report.md>))<br>• `southern_alliance_of_states_ebt` - 4 TC / 4 TD: TC-020183, TC-020221, TC-020255, TC-020289 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/southern_alliance_of_states_ebt/Defect_Report.md>))<br>• `star_debit` - 7 TC / 7 TD: TC-004678, TC-004722, TC-004762, TC-004802, TC-004842, TC-004882, TC-004923 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/star_debit/Defect_Report.md>))<br>• `stored_value_systems_stored_value` - 4 TC / 4 TD: TC-020891, TC-020925, TC-020957, TC-020989 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/stored_value_systems_stored_value/Defect_Report.md>))<br>• `sun_oil_proprietary` - 7 TC / 7 TD: TC-010984, TC-011016, TC-011050, TC-011083, TC-011115, TC-011146, TC-011178 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/sun_oil_proprietary/Defect_Report.md>))<br>• `texaco_proprietary` - 7 TC / 7 TD: TC-007802, TC-007834, TC-007868, TC-007901, TC-007933, TC-007964, TC-007996 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/texaco_proprietary/Defect_Report.md>))<br>• `the_home_depot_gift_card_stored_value` - 4 TC / 4 TD: TC-017230, TC-017264, TC-017296, TC-017328 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/the_home_depot_gift_card_stored_value/Defect_Report.md>))<br>• `transactive_ebt_illinois_ebt` - 4 TC / 4 TD: TC-019148, TC-019186, TC-019220, TC-019254 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/transactive_ebt_illinois_ebt/Defect_Report.md>))<br>• `transactive_ebt_texas_ebt` - 4 TC / 4 TD: TC-017002, TC-017040, TC-017074, TC-017108 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/transactive_ebt_texas_ebt/Defect_Report.md>))<br>• `unocal_corporation_proprietary` - 7 TC / 7 TD: TC-025421, TC-025453, TC-025487, TC-025520, TC-025552, TC-025583, TC-025615 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/unocal_corporation_proprietary/Defect_Report.md>))<br>• `valero_fleet` - 4 TC / 4 TD: TC-003403, TC-003439, TC-003471, TC-003502 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/valero_fleet/Defect_Report.md>))<br>• `valero_proprietary` - 7 TC / 7 TD: TC-003603, TC-003635, TC-003669, TC-003702, TC-003734, TC-003765, TC-003797 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/valero_proprietary/Defect_Report.md>))<br>• `visa_credit` - 8 TC / 8 TD: TC-000707, TC-000753, TC-000801, TC-000860, TC-000905, TC-000950, TC-000999, TC-001045 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/visa_credit/Defect_Report.md>))<br>• `voyager_fleet` - 7 TC / 7 TD: TC-025131, TC-025172, TC-025205, TC-025238, TC-025272, TC-025305, TC-025339 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/voyager_fleet/Defect_Report.md>))<br>• `walmart_mdex_ebt` - 4 TC / 4 TD: TC-016632, TC-016670, TC-016704, TC-016738 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/walmart_mdex_ebt/Defect_Report.md>))<br>• `wells_fargo_direct_debit` - 3 TC / 3 TD: TC-015039, TC-015081, TC-015121 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/wells_fargo_direct_debit/Defect_Report.md>))<br>• `wells_fargo_paypoint_debit` - 3 TC / 3 TD: TC-014154, TC-014196, TC-014236 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/wells_fargo_paypoint_debit/Defect_Report.md>))<br>• `western_states_ebt_association_ebt` - 4 TC / 4 TD: TC-019998, TC-020036, TC-020070, TC-020104 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/western_states_ebt_association_ebt/Defect_Report.md>))<br>• `wex_iso_fleet` - 4 TC / 4 TD: TC-018126, TC-018163, TC-018196, TC-018228 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/wex_iso_fleet/Defect_Report.md>))<br>• `wex_otr_fleet_fleet` - 4 TC / 4 TD: TC-022812, TC-022854, TC-022893, TC-022931 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/wex_otr_fleet_fleet/Defect_Report.md>))<br>• `wright_express_fleet` - 7 TC / 7 TD: TC-021114, TC-021151, TC-021182, TC-021212, TC-021244, TC-021274, TC-021305 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/wright_express_fleet/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-054` · Medium

</td>
<td align="left" valign="top">

**Table 029 carries the UUID the host returned for the original transaction; it is sent only on subsequent transactions of such an original.**<br><br>**Why this is a defect:** 2026-5 allows Table 029 if, and only if, the original received a UUID, which the host returns only when the merchant sent Table 028 = Y.<br><br>**Effect:** The request quotes a UUID the host never issued (the same value in every BR), so the host cannot match it.<br><br>**Fix:** Remove Table 029 from initial requests; on a follow-up, send it only as a runtime link to the UUID returned for an original that sent Table 028 = Y.<br><br>**Review:** ❌ confirmed - Table 029 carries one constant UUID on initial transactions although p.567 allows it only on subsequent transactions whose original received a UUID (requested with Table 028 = Y).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Universal Unique Identifier (Table 029): "This table must be sent on subsequent transactions if, and only if, the original transaction received a UUID in Segment 112, Table 027." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=567>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.567 (I-18)**, Appendix I Use Unique ID (Table 028): "The Universal Unique Identifier is returned in the response if a merchant sends the Use Unique Identifier with value ‘Y’." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=567>)

</td>
<td align="left" valign="top">

**BR `american_express_credit`**<br>**Worked example - TC-000038** (BR1_TS1_TC39) · Positive · response_check<br>**Name:** *BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Universal Unique Identifier, response table checked → approved*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-000038.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/american_express_credit/test_data/TD-TC-000038.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "120",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "341105186423989",
      "CardDiscretionaryBlockData": "300120135736707",
      "EncryptedPINBlockData": "3AC6B2FFE88991733F15F4DBBA515C0B2FFE",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "000381",
      "ApprovalNumber": "YAJCV7",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "089",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        },
        {
          "VariableInformationIndicator": "029",
          "VariableInformationLength": "041",
          "VariableInformation": "51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG"  // ❌ ACTUAL "51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG" → ✅ EXPECTED: no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y)  [D-VI-054]
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0202",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "290",
      "EMVChipData": "01435F2A0208405F340101820258008406A00000002501950580000080009A032601239C01099F02060000000015039F03060000000000019F0606A000000025019F1008010103A40000DAC09F1A0208409F1E0831323334353637389F2608A900C8B08219DDB49F2701809F3303E0F0C89F34035E03029F3501229F360278FE9F370456B72CC39F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `51TRQLSPF7KFX8TM9RTT5WJ2XSMRIT3ASMKCRB0OG` ❌<br>• **Expected** = no Table 029 - only on a subsequent transaction whose original received a UUID (requested with Table 028 = Y) ✅<br>• **Note**: step 1: no earlier step requested a UUID with Table 028<br><br>**Check by hand:** [TD-TC-000038.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/american_express_credit/test_data/TD-TC-000038.json>) → `/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformation` → [PDF p.567](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=567>)

</td>
</tr>
</tbody>
</table>

---

## Defect 47: Token PAN Suffix is sent in the request although the authorizer returns it

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Test cases / test data included</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Description</th>
<th align="left" valign="top">Example test data</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

47

</td>
<td align="left" valign="top">

**71 of 99 BRs; 71 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 71 · `needs_client_input` 71 · `requires_review` 71<br>• `a_toda_hora_banco_popular_debit` - 1 TC / 1 TD: **TC-012431** ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/a_toda_hora_banco_popular_debit/Defect_Report.md>))<br>• `a_toda_hora_banco_popular_ebt` - 1 TC / 1 TD: TC-012746 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/a_toda_hora_banco_popular_ebt/Defect_Report.md>))<br>• `a_toda_hora_global_debit` - 1 TC / 1 TD: TC-019405 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/a_toda_hora_global_debit/Defect_Report.md>))<br>• `a_toda_hora_global_ebt` - 1 TC / 1 TD: TC-019720 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/a_toda_hora_global_ebt/Defect_Report.md>))<br>• `accel_debit` - 1 TC / 1 TD: TC-007366 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/accel_debit/Defect_Report.md>))<br>• `acormida_bp_paypoint_fleet` - 1 TC / 1 TD: TC-010210 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/acormida_bp_paypoint_fleet/Defect_Report.md>))<br>• `acs_direct_ebt` - 1 TC / 1 TD: TC-022571 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/acs_direct_ebt/Defect_Report.md>))<br>• `alliance_data_systems_proprietary` - 1 TC / 1 TD: TC-024811 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/alliance_data_systems_proprietary/Defect_Report.md>))<br>• `bank_of_america_deluxe_ebt` - 1 TC / 1 TD: TC-016909 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/bank_of_america_deluxe_ebt/Defect_Report.md>))<br>• `bank_of_america_direct_debit` - 1 TC / 1 TD: TC-014515 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/bank_of_america_direct_debit/Defect_Report.md>))<br>• `bank_of_america_paypoint_debit` - 1 TC / 1 TD: TC-013925 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/bank_of_america_paypoint_debit/Defect_Report.md>))<br>• `buycheck_check` - 1 TC / 1 TD: TC-022731 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/buycheck_check/Defect_Report.md>))<br>• `buypass_fleet` - 1 TC / 1 TD: TC-006261 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/buypass_fleet/Defect_Report.md>))<br>• `car_care_proprietary` - 1 TC / 1 TD: TC-013009 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/car_care_proprietary/Defect_Report.md>))<br>• `cardlock_bp_paypoint_fleet` - 1 TC / 1 TD: TC-009997 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/cardlock_bp_paypoint_fleet/Defect_Report.md>))<br>• `certegy_check` - 1 TC / 1 TD: TC-005412 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/certegy_check/Defect_Report.md>))<br>• `citi_proprietary` - 1 TC / 1 TD: TC-010508 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/citi_proprietary/Defect_Report.md>))<br>• `comdata_corporation_proprietary` - 1 TC / 1 TD: TC-023965 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/comdata_corporation_proprietary/Defect_Report.md>))<br>• `connectpay_debit` - 1 TC / 1 TD: TC-014810 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/connectpay_debit/Defect_Report.md>))<br>• `credit_union_24_fid_debit` - 1 TC / 1 TD: TC-020625 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/credit_union_24_fid_debit/Defect_Report.md>))<br>• `deluxe_ebt` - 1 TC / 1 TD: TC-019055 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/deluxe_ebt/Defect_Report.md>))<br>• `eca_telecheck_debit_proprietary` - 1 TC / 1 TD: TC-011720 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/eca_telecheck_debit_proprietary/Defect_Report.md>))<br>• `eds_ebt` - 1 TC / 1 TD: TC-023140 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/eds_ebt/Defect_Report.md>))<br>• `esi_loyalty_canada_stored_value` - 1 TC / 1 TD: TC-008845 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/esi_loyalty_canada_stored_value/Defect_Report.md>))<br>• `everywhere_gift_card_stored_value` - 1 TC / 1 TD: TC-009111 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/everywhere_gift_card_stored_value/Defect_Report.md>))<br>• `first_data_standard_gift_card_stored_value` - 1 TC / 1 TD: TC-017579 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/first_data_standard_gift_card_stored_value/Defect_Report.md>))<br>• `fleet_one_fleet` - 1 TC / 1 TD: TC-025937 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/fleet_one_fleet/Defect_Report.md>))<br>• `fleetcor2_fleet` - 1 TC / 1 TD: TC-006466 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/fleetcor2_fleet/Defect_Report.md>))<br>• `fleetcor_fleet` - 1 TC / 1 TD: TC-008322 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/fleetcor_fleet/Defect_Report.md>))<br>• `gascard_fleet` - 1 TC / 1 TD: TC-021556 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/gascard_fleet/Defect_Report.md>))<br>• `hrs_stored_value` - 1 TC / 1 TD: TC-016492 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/hrs_stored_value/Defect_Report.md>))<br>• `hsbc_direct_proprietary` - 1 TC / 1 TD: TC-012128 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/hsbc_direct_proprietary/Defect_Report.md>))<br>• `hsbc_paypoint_proprietary` - 1 TC / 1 TD: TC-017896 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/hsbc_paypoint_proprietary/Defect_Report.md>))<br>• `incomm_stored_value` - 1 TC / 1 TD: TC-006712 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/incomm_stored_value/Defect_Report.md>))<br>• `interlink_debit` - 1 TC / 1 TD: TC-015929 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/interlink_debit/Defect_Report.md>))<br>• `jeanie_direct_debit` - 1 TC / 1 TD: TC-026132 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/jeanie_direct_debit/Defect_Report.md>))<br>• `lml_check_service_check` - 1 TC / 1 TD: TC-024558 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/lml_check_service_check/Defect_Report.md>))<br>• `lockheed_martin_ins_ebt` - 1 TC / 1 TD: TC-020460 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/lockheed_martin_ins_ebt/Defect_Report.md>))<br>• `maestro_direct_debit` - 1 TC / 1 TD: TC-013417 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/maestro_direct_debit/Defect_Report.md>))<br>• `mastercard_fleet` - 1 TC / 1 TD: TC-002455 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/mastercard_fleet/Defect_Report.md>))<br>• `moneris_canada_credit` - 1 TC / 1 TD: TC-005829 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/moneris_canada_credit/Defect_Report.md>))<br>• `netspend_stored_value` - 1 TC / 1 TD: TC-008579 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/netspend_stored_value/Defect_Report.md>))<br>• `northeast_coalition_of_states_ebt` - 1 TC / 1 TD: TC-019905 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/northeast_coalition_of_states_ebt/Defect_Report.md>))<br>• `nyce_debit` - 1 TC / 1 TD: TC-009458 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/nyce_debit/Defect_Report.md>))<br>• `optis_omaha_cycle_debit` - 1 TC / 1 TD: TC-024268 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/optis_omaha_cycle_debit/Defect_Report.md>))<br>• `optum_proprietary` - 1 TC / 1 TD: TC-026532 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/optum_proprietary/Defect_Report.md>))<br>• `paypoint_check` - 1 TC / 1 TD: TC-015661 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/paypoint_check/Defect_Report.md>))<br>• `paypoint_stored_value` - 1 TC / 1 TD: TC-015454 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/paypoint_stored_value/Defect_Report.md>))<br>• `pulse_debit` - 1 TC / 1 TD: TC-004222 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/pulse_debit/Defect_Report.md>))<br>• `safeway_stored_value` - 1 TC / 1 TD: TC-006988 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/safeway_stored_value/Defect_Report.md>))<br>• `shazam_debit` - 1 TC / 1 TD: TC-018532 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/shazam_debit/Defect_Report.md>))<br>• `sinclair_proprietary` - 1 TC / 1 TD: TC-022269 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/sinclair_proprietary/Defect_Report.md>))<br>• `southern_alliance_of_states_ebt` - 1 TC / 1 TD: TC-020275 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/southern_alliance_of_states_ebt/Defect_Report.md>))<br>• `star_debit` - 1 TC / 1 TD: TC-004907 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/star_debit/Defect_Report.md>))<br>• `stored_value_systems_stored_value` - 1 TC / 1 TD: TC-020974 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/stored_value_systems_stored_value/Defect_Report.md>))<br>• `sun_oil_proprietary` - 1 TC / 1 TD: TC-011164 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/sun_oil_proprietary/Defect_Report.md>))<br>• `texaco_proprietary` - 1 TC / 1 TD: TC-007982 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/texaco_proprietary/Defect_Report.md>))<br>• `the_home_depot_gift_card_stored_value` - 1 TC / 1 TD: TC-017313 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/the_home_depot_gift_card_stored_value/Defect_Report.md>))<br>• `transactive_ebt_illinois_ebt` - 1 TC / 1 TD: TC-019240 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/transactive_ebt_illinois_ebt/Defect_Report.md>))<br>• `transactive_ebt_texas_ebt` - 1 TC / 1 TD: TC-017094 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/transactive_ebt_texas_ebt/Defect_Report.md>))<br>• `unocal_corporation_proprietary` - 1 TC / 1 TD: TC-025601 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/unocal_corporation_proprietary/Defect_Report.md>))<br>• `valero_fleet` - 1 TC / 1 TD: TC-003493 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/valero_fleet/Defect_Report.md>))<br>• `valero_proprietary` - 1 TC / 1 TD: TC-003783 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/valero_proprietary/Defect_Report.md>))<br>• `voyager_fleet` - 1 TC / 1 TD: TC-025327 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/voyager_fleet/Defect_Report.md>))<br>• `walmart_mdex_ebt` - 1 TC / 1 TD: TC-016724 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/walmart_mdex_ebt/Defect_Report.md>))<br>• `wells_fargo_direct_debit` - 1 TC / 1 TD: TC-015105 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/wells_fargo_direct_debit/Defect_Report.md>))<br>• `wells_fargo_paypoint_debit` - 1 TC / 1 TD: TC-014220 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/wells_fargo_paypoint_debit/Defect_Report.md>))<br>• `western_states_ebt_association_ebt` - 1 TC / 1 TD: TC-020090 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/western_states_ebt_association_ebt/Defect_Report.md>))<br>• `wex_iso_fleet` - 1 TC / 1 TD: TC-018219 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/wex_iso_fleet/Defect_Report.md>))<br>• `wex_otr_fleet_fleet` - 1 TC / 1 TD: TC-022916 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/wex_otr_fleet_fleet/Defect_Report.md>))<br>• `wright_express_fleet` - 1 TC / 1 TD: TC-021296 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/wright_express_fleet/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-006` · Medium

</td>
<td align="left" valign="top">

**Token PAN Suffix is supplied by the issuer/authorizer and returned in the response; a request leaves it empty.**<br><br>**Why this is a defect:** 2026-5 states that the Token PAN suffix is returned in the response if supplied by the authorizer, and only for Visa/MasterCard and Interlink/Maestro tokenized transactions.<br><br>**Effect:** The request carries an invented PAN suffix, so the test does not reflect a real device message and the receipt check is meaningless.<br><br>**Fix:** Leave Token PAN Suffix empty in the request (keep its Field Separator).<br><br>**Review:** ❌ confirmed - Token PAN Suffix is filled in requests although p.267 and p.483 state that the authorizer returns it in the response.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.267 (12-50)**, 12.19 NFC Payment Tokenization Data Segment: "The Token PAN suffix is returned in the response, if supplied by the authorizer." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=267>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.483 (13-143)**, 13.2 Element 197 Token PAN Suffix: "This Data Element is returned only for Visa/MasterCard, and Interlink/Maestro tokenized transactions" ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=483>)

</td>
<td align="left" valign="top">

**BR `a_toda_hora_banco_popular_debit`**<br>**Worked example - TC-012431** (BR36_TS3_TC14) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 A Toda Hora Banco Popular Debit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture with NFC Payment Tokenization Data Segment sent → approved (support to confirm)*<br>**Test case design:** PURCHASE / CONTACTLESS_MOBILE; step 1 purchase (Transaction Type 0, entry mode 82) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-012431.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/a_toda_hora_banco_popular_debit/test_data/TD-TC-012431.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "011"
      },
      "AccountNumber": "482050257363853992020391",
      "CardDiscretionaryBlockData": "811948911762565525219611829166836858969309193785827",
      "EncryptedPINBlockData": "283C473FEC0F0ADFFD8906BF7B99409B8A6F",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "124311",
      "ApprovalNumber": "ZH2BJB",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "821"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    },
    "NFC Payment Tokenization Data Segment": {
      "SegmentType": "",
      "SegmentLength": "020",
      "CAVVRevisedFormat": "",
      "TokenRequestorID": "",
      "TokenPANSuffix": "2458",  // ❌ ACTUAL "2458" → ✅ EXPECTED: (empty) - the authorizer returns the Token PAN Suffix in the response  [D-PRS-006]
      "CryptogramTokenData": "",
      "SafeKeyData": "",
      "SafeKeyResponse": "",
      "TAVVCryptogram": "",
      "TAVVResultCode": ""
    }
  }
}
```

**What is wrong:** Step 1 **NFC Payment Tokenization Data Segment → TokenPANSuffix**<br>• **Actual** = `2458` ❌<br>• **Expected** = (empty) - the authorizer returns the Token PAN Suffix in the response ✅<br>• **Note**: Element 197 populated in a request<br><br>**Check by hand:** [TD-TC-012431.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/a_toda_hora_banco_popular_debit/test_data/TD-TC-012431.json>) → `/Financial Transaction Request/NFC Payment Tokenization Data Segment/TokenPANSuffix` → [PDF p.267](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=267>)

</td>
</tr>
</tbody>
</table>

---

## Defect 48: Partial Approval Indicator in Table 009 contradicts Element 121

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Test cases / test data included</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Description</th>
<th align="left" valign="top">Example test data</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

48

</td>
<td align="left" valign="top">

**35 of 99 BRs; 174 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 174 · `needs_client_input` 93 · `requires_review` 174<br>• `a_toda_hora_banco_popular_debit` - 3 TC / 3 TD: TC-012331, TC-012376, TC-012415 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/a_toda_hora_banco_popular_debit/Defect_Report.md>))<br>• `a_toda_hora_global_debit` - 3 TC / 3 TD: TC-019305, TC-019350, TC-019389 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/a_toda_hora_global_debit/Defect_Report.md>))<br>• `accel_debit` - 7 TC / 7 TD: TC-007100, TC-007154, TC-007194, TC-007233, TC-007272, TC-007311, TC-007350 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/accel_debit/Defect_Report.md>))<br>• `acormida_bp_paypoint_fleet` - 4 TC / 4 TD: TC-010089, TC-010130, TC-010161, TC-010194 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/acormida_bp_paypoint_fleet/Defect_Report.md>))<br>• `american_express_credit` - 8 TC / 8 TD: **TC-000004**, TC-000045, TC-000085, TC-000135, TC-000174, TC-000213, TC-000252, TC-000290 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/american_express_credit/Defect_Report.md>))<br>• `bank_of_america_direct_debit` - 3 TC / 3 TD: TC-014415, TC-014460, TC-014499 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/bank_of_america_direct_debit/Defect_Report.md>))<br>• `bank_of_america_paypoint_debit` - 3 TC / 3 TD: TC-013825, TC-013870, TC-013909 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/bank_of_america_paypoint_debit/Defect_Report.md>))<br>• `buypass_fleet` - 4 TC / 4 TD: TC-006143, TC-006183, TC-006213, TC-006245 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/buypass_fleet/Defect_Report.md>))<br>• `cardlock_bp_paypoint_fleet` - 4 TC / 4 TD: TC-009876, TC-009917, TC-009948, TC-009981 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/cardlock_bp_paypoint_fleet/Defect_Report.md>))<br>• `connectpay_debit` - 3 TC / 3 TD: TC-014710, TC-014755, TC-014794 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/connectpay_debit/Defect_Report.md>))<br>• `credit_union_24_fid_debit` - 3 TC / 3 TD: TC-020525, TC-020570, TC-020609 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/credit_union_24_fid_debit/Defect_Report.md>))<br>• `discover_network_credit` - 8 TC / 8 TD: TC-002698, TC-002740, TC-002781, TC-002835, TC-002875, TC-002915, TC-002955, TC-002995 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/discover_network_credit/Defect_Report.md>))<br>• `fleet_one_fleet` - 4 TC / 4 TD: TC-025802, TC-025847, TC-025883, TC-025921 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/fleet_one_fleet/Defect_Report.md>))<br>• `fleetcor2_fleet` - 4 TC / 4 TD: TC-006345, TC-006386, TC-006417, TC-006450 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/fleetcor2_fleet/Defect_Report.md>))<br>• `fleetcor_fleet` - 4 TC / 4 TD: TC-008184, TC-008230, TC-008267, TC-008306 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/fleetcor_fleet/Defect_Report.md>))<br>• `gascard_fleet` - 4 TC / 4 TD: TC-021438, TC-021478, TC-021508, TC-021540 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/gascard_fleet/Defect_Report.md>))<br>• `interlink_debit` - 6 TC / 6 TD: TC-015709, TC-015756, TC-015796, TC-015835, TC-015874, TC-015913 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/interlink_debit/Defect_Report.md>))<br>• `jeanie_direct_debit` - 3 TC / 3 TD: TC-026032, TC-026077, TC-026116 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/jeanie_direct_debit/Defect_Report.md>))<br>• `maestro_direct_debit` - 6 TC / 6 TD: TC-013191, TC-013239, TC-013280, TC-013320, TC-013360, TC-013400 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/maestro_direct_debit/Defect_Report.md>))<br>• `mastercard_credit` - 8 TC / 8 TD: TC-001418, TC-001461, TC-001503, TC-001573, TC-001614, TC-001655, TC-001697, TC-001742 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/mastercard_credit/Defect_Report.md>))<br>• `mastercard_fleet` - 7 TC / 7 TD: TC-002124, TC-002172, TC-002218, TC-002297, TC-002342, TC-002388, TC-002433 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/mastercard_fleet/Defect_Report.md>))<br>• `moneris_canada_credit` - 7 TC / 7 TD: TC-005610, TC-005645, TC-005679, TC-005716, TC-005749, TC-005782, TC-005815 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/moneris_canada_credit/Defect_Report.md>))<br>• `nyce_debit` - 6 TC / 6 TD: TC-009223, TC-009281, TC-009322, TC-009362, TC-009402, TC-009442 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/nyce_debit/Defect_Report.md>))<br>• `optis_omaha_cycle_debit` - 3 TC / 3 TD: TC-024168, TC-024213, TC-024252 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/optis_omaha_cycle_debit/Defect_Report.md>))<br>• `pulse_debit` - 6 TC / 6 TD: TC-003986, TC-004045, TC-004086, TC-004126, TC-004166, TC-004206 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/pulse_debit/Defect_Report.md>))<br>• `shazam_debit` - 6 TC / 6 TD: TC-018312, TC-018359, TC-018399, TC-018438, TC-018477, TC-018516 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/shazam_debit/Defect_Report.md>))<br>• `star_debit` - 7 TC / 7 TD: TC-004642, TC-004690, TC-004731, TC-004771, TC-004811, TC-004851, TC-004891 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/star_debit/Defect_Report.md>))<br>• `valero_fleet` - 4 TC / 4 TD: TC-003375, TC-003415, TC-003445, TC-003477 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/valero_fleet/Defect_Report.md>))<br>• `visa_credit` - 8 TC / 8 TD: TC-000669, TC-000716, TC-000762, TC-000824, TC-000869, TC-000914, TC-000959, TC-001008 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/visa_credit/Defect_Report.md>))<br>• `voyager_fleet` - 7 TC / 7 TD: TC-025097, TC-025142, TC-025178, TC-025211, TC-025244, TC-025278, TC-025311 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/voyager_fleet/Defect_Report.md>))<br>• `wells_fargo_direct_debit` - 3 TC / 3 TD: TC-015005, TC-015050, TC-015089 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/wells_fargo_direct_debit/Defect_Report.md>))<br>• `wells_fargo_paypoint_debit` - 3 TC / 3 TD: TC-014120, TC-014165, TC-014204 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/wells_fargo_paypoint_debit/Defect_Report.md>))<br>• `wex_iso_fleet` - 4 TC / 4 TD: TC-018098, TC-018139, TC-018170, TC-018203 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/wex_iso_fleet/Defect_Report.md>))<br>• `wex_otr_fleet_fleet` - 4 TC / 4 TD: TC-022778, TC-022824, TC-022861, TC-022900 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/wex_otr_fleet_fleet/Defect_Report.md>))<br>• `wright_express_fleet` - 7 TC / 7 TD: TC-021084, TC-021126, TC-021157, TC-021188, TC-021218, TC-021250, TC-021280 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/wright_express_fleet/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-057` · Medium

</td>
<td align="left" valign="top">

**When Table 009 is sent, it states the same partial approval support as Element 121 of Segment 100.**<br><br>**Why this is a defect:** 2026-5 gives Table 009 and Element 121 the same meaning (whether the merchant supports partial approvals); the request says both 0 (not supported) and 1 (supported).<br><br>**Effect:** The host receives contradictory merchant capabilities, so the partial approval outcome of the test is unpredictable.<br><br>**Fix:** Send the same value in Table 009 and Element 121, or omit Table 009.<br><br>**Review:** ❌ confirmed - Table 009 says 0 (not supported) while Element 121 says 1 (supported) in the same request; both state the merchant's partial approval support (p.557, p.440).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.557 (I-8)**, Appendix I Partial Approval Indicator (Table 009): "Indicates whether or not a merchant supports credit/debit/fleet Partial Approvals." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=557>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.440 (13-100)**, 13.2 Element 121 Partial Approval Indicator: "Indicates whether or not a merchant supports credit/debit/fleet Partial Approvals." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=440>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.440 (13-100)**, 13.2 Element 121 Partial Approval Indicator: "Required on all transactions." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=440>)

</td>
<td align="left" valign="top">

**BR `american_express_credit`**<br>**Worked example - TC-000004** (BR1_TS1_TC5) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 American Express Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Partial Approval Indicator Information → approved*<br>**Test case design:** PURCHASE / EMV_CONTACT; step 1 purchase (Transaction Type 0, entry mode 05) → EMV Financial Transaction Request<br>**Step 1 - purchase - EMV Financial Transaction Request** ([TD-TC-000004.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/american_express_credit/test_data/TD-TC-000004.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "120",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "020"
      },
      "AccountNumber": "341105186423989",
      "CardDiscretionaryBlockData": "300120135736707",
      "EncryptedPINBlockData": "3AC6B2FFE88991733F15F4DBBA515C0B2FFE",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "000041",
      "ApprovalNumber": "YAJCV7",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "049",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        },
        {
          "VariableInformationIndicator": "009",
          "VariableInformationLength": "001",
          "VariableInformation": "0"  // ❌ ACTUAL "0" → ✅ EXPECTED: 1  [D-VI-057]
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "0202",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "001",
      "EMVChipDataLength": "290",
      "EMVChipData": "01435F2A0208405F340101820258008406A00000002501950580000080009A032601039C01099F02060000000015039F03060000000000019F0606A000000025019F1008010103A40000DAC09F1A0208409F1E0831323334353637389F26089CEE9E2E712998579F2701809F3303E0F0C89F34035E03029F3501229F3602D7039F37045F40B7E69F41030128509F530152",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "006",
      "EMVAdditionalInformation": "EMVYES"
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `0` ❌<br>• **Expected** = 1 - the value of Element 121 in Segment 100 ✅<br>• **Corrected value** = `1`<br>• **Note**: Table 009 = 0, Element 121 = 1<br><br>**Check by hand:** [TD-TC-000004.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/american_express_credit/test_data/TD-TC-000004.json>) → `/EMV Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/3/VariableInformation` → [PDF p.557](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=557>)

</td>
</tr>
</tbody>
</table>

---

## Defect 49: Debit void or completion sends full card discretionary (track) data

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Test cases / test data included</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Description</th>
<th align="left" valign="top">Example test data</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

49

</td>
<td align="left" valign="top">

**17 of 99 BRs; 748 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 748 · `needs_client_input` 425 · `requires_review` 748<br>• `a_toda_hora_banco_popular_debit` - 30 TC / 33 TD: TC-012351, TC-012353, TC-012360, TC-012393, TC-012395, TC-012402, TC-012433, TC-012435, TC-012442, TC-012455..TC-012459, TC-012464, TC-012466, TC-012473..TC-012477, TC-012482, TC-012484, TC-012491..TC-012495, TC-012500, TC-012502 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/a_toda_hora_banco_popular_debit/Defect_Report.md>))<br>• `a_toda_hora_global_debit` - 30 TC / 33 TD: TC-019325, TC-019327, TC-019334, TC-019367, TC-019369, TC-019376, TC-019407, TC-019409, TC-019416, TC-019429..TC-019433, TC-019438, TC-019440, TC-019447..TC-019451, TC-019456, TC-019458, TC-019465..TC-019469, TC-019474, TC-019476 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/a_toda_hora_global_debit/Defect_Report.md>))<br>• `accel_debit` - 64 TC / 70 TD: TC-007122, TC-007124, TC-007131, TC-007172, TC-007174, TC-007181, TC-007211, TC-007213, TC-007220, TC-007250, TC-007252, TC-007259, TC-007289, TC-007291, TC-007298, TC-007368, TC-007370, TC-007377, **TC-007390**..TC-007394, TC-007397..TC-007398, TC-007401, TC-007404, TC-007412..TC-007416, TC-007419..TC-007420, TC-007423, TC-007426, TC-007433..TC-007437, TC-007442, TC-007444, TC-007451..TC-007455, TC-007460, TC-007462, TC-007469..TC-007473, TC-007478, TC-007480, TC-007487..TC-007491, TC-007496, TC-007498 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/accel_debit/Defect_Report.md>))<br>• `bank_of_america_direct_debit` - 30 TC / 33 TD: TC-014435, TC-014437, TC-014444, TC-014477, TC-014479, TC-014486, TC-014517, TC-014519, TC-014526, TC-014539..TC-014543, TC-014548, TC-014550, TC-014557..TC-014561, TC-014566, TC-014568, TC-014575..TC-014579, TC-014584, TC-014586 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/bank_of_america_direct_debit/Defect_Report.md>))<br>• `bank_of_america_paypoint_debit` - 30 TC / 33 TD: TC-013845, TC-013847, TC-013854, TC-013887, TC-013889, TC-013896, TC-013927, TC-013929, TC-013936, TC-013949..TC-013953, TC-013958, TC-013960, TC-013967..TC-013971, TC-013976, TC-013978, TC-013985..TC-013989, TC-013994, TC-013996 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/bank_of_america_paypoint_debit/Defect_Report.md>))<br>• `connectpay_debit` - 30 TC / 33 TD: TC-014730, TC-014732, TC-014739, TC-014772, TC-014774, TC-014781, TC-014812, TC-014814, TC-014821, TC-014834..TC-014838, TC-014843, TC-014845, TC-014852..TC-014856, TC-014861, TC-014863, TC-014870..TC-014874, TC-014879, TC-014881 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/connectpay_debit/Defect_Report.md>))<br>• `credit_union_24_fid_debit` - 30 TC / 33 TD: TC-020545, TC-020547, TC-020554, TC-020587, TC-020589, TC-020596, TC-020627, TC-020629, TC-020636, TC-020649..TC-020653, TC-020658, TC-020660, TC-020667..TC-020671, TC-020676, TC-020678, TC-020685..TC-020689, TC-020694, TC-020696 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/credit_union_24_fid_debit/Defect_Report.md>))<br>• `interlink_debit` - 64 TC / 70 TD: TC-015731, TC-015733, TC-015740, TC-015774, TC-015776, TC-015783, TC-015813, TC-015815, TC-015822, TC-015852, TC-015854, TC-015861, TC-015891, TC-015893, TC-015900, TC-015931, TC-015933, TC-015940, TC-015954..TC-015958, TC-015961..TC-015962, TC-015965, TC-015968, TC-015976..TC-015980, TC-015983..TC-015984, TC-015987, TC-015990, TC-015998..TC-016002, TC-016007, TC-016009, TC-016017..TC-016021, TC-016026, TC-016028, TC-016036..TC-016040, TC-016045, TC-016047, TC-016055..TC-016059, TC-016064, TC-016066 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/interlink_debit/Defect_Report.md>))<br>• `jeanie_direct_debit` - 30 TC / 33 TD: TC-026052, TC-026054, TC-026061, TC-026094, TC-026096, TC-026103, TC-026134, TC-026136, TC-026143, TC-026156..TC-026160, TC-026165, TC-026167, TC-026174..TC-026178, TC-026183, TC-026185, TC-026192..TC-026196, TC-026201, TC-026203 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/jeanie_direct_debit/Defect_Report.md>))<br>• `maestro_direct_debit` - 64 TC / 70 TD: TC-013214, TC-013216, TC-013223, TC-013258, TC-013260, TC-013267, TC-013298, TC-013300, TC-013307, TC-013338, TC-013340, TC-013347, TC-013378, TC-013380, TC-013387, TC-013419, TC-013421, TC-013428, TC-013441..TC-013445, TC-013448..TC-013449, TC-013452, TC-013455, TC-013462..TC-013466, TC-013469..TC-013470, TC-013473, TC-013476, TC-013483..TC-013487, TC-013492, TC-013494, TC-013501..TC-013505, TC-013510, TC-013512, TC-013519..TC-013523, TC-013528, TC-013530, TC-013537..TC-013541, TC-013546, TC-013548 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/maestro_direct_debit/Defect_Report.md>))<br>• `nyce_debit` - 64 TC / 70 TD: TC-009245, TC-009247, TC-009254, TC-009299, TC-009301, TC-009308, TC-009339, TC-009341, TC-009348, TC-009379, TC-009381, TC-009388, TC-009419, TC-009421, TC-009428, TC-009460, TC-009462, TC-009469, TC-009483..TC-009487, TC-009490..TC-009491, TC-009494, TC-009497, TC-009504..TC-009508, TC-009511..TC-009512, TC-009515, TC-009518, TC-009525..TC-009529, TC-009534, TC-009536, TC-009543..TC-009547, TC-009552, TC-009554, TC-009561..TC-009565, TC-009570, TC-009572, TC-009579..TC-009583, TC-009588, TC-009590 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/nyce_debit/Defect_Report.md>))<br>• `optis_omaha_cycle_debit` - 30 TC / 33 TD: TC-024188, TC-024190, TC-024197, TC-024230, TC-024232, TC-024239, TC-024270, TC-024272, TC-024279, TC-024292..TC-024296, TC-024301, TC-024303, TC-024310..TC-024314, TC-024319, TC-024321, TC-024328..TC-024332, TC-024337, TC-024339 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/optis_omaha_cycle_debit/Defect_Report.md>))<br>• `pulse_debit` - 64 TC / 70 TD: TC-004008, TC-004010, TC-004017, TC-004063, TC-004065, TC-004072, TC-004103, TC-004105, TC-004112, TC-004143, TC-004145, TC-004152, TC-004183, TC-004185, TC-004192, TC-004224, TC-004226, TC-004233, TC-004247..TC-004251, TC-004254..TC-004255, TC-004258, TC-004261, TC-004268..TC-004272, TC-004275..TC-004276, TC-004279, TC-004282, TC-004289..TC-004293, TC-004298, TC-004300, TC-004307..TC-004311, TC-004316, TC-004318, TC-004325..TC-004329, TC-004334, TC-004336, TC-004343..TC-004347, TC-004352, TC-004354 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/pulse_debit/Defect_Report.md>))<br>• `shazam_debit` - 64 TC / 70 TD: TC-018334, TC-018336, TC-018343, TC-018377, TC-018379, TC-018386, TC-018416, TC-018418, TC-018425, TC-018455, TC-018457, TC-018464, TC-018494, TC-018496, TC-018503, TC-018534, TC-018536, TC-018543, TC-018556..TC-018560, TC-018563..TC-018564, TC-018567, TC-018570, TC-018577..TC-018581, TC-018584..TC-018585, TC-018588, TC-018591, TC-018598..TC-018602, TC-018607, TC-018609, TC-018616..TC-018620, TC-018625, TC-018627, TC-018634..TC-018638, TC-018643, TC-018645, TC-018652..TC-018656, TC-018661, TC-018663 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/shazam_debit/Defect_Report.md>))<br>• `star_debit` - 64 TC / 70 TD: TC-004664, TC-004666, TC-004673, TC-004708, TC-004710, TC-004717, TC-004748, TC-004750, TC-004757, TC-004788, TC-004790, TC-004797, TC-004828, TC-004830, TC-004837, TC-004909, TC-004911, TC-004918, TC-004932..TC-004936, TC-004939..TC-004940, TC-004943, TC-004946, TC-004954..TC-004958, TC-004961..TC-004962, TC-004965, TC-004968, TC-004975..TC-004979, TC-004984, TC-004986, TC-004993..TC-004997, TC-005002, TC-005004, TC-005011..TC-005015, TC-005020, TC-005022, TC-005029..TC-005033, TC-005038, TC-005040 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/star_debit/Defect_Report.md>))<br>• `wells_fargo_direct_debit` - 30 TC / 33 TD: TC-015025, TC-015027, TC-015034, TC-015067, TC-015069, TC-015076, TC-015107, TC-015109, TC-015116, TC-015129..TC-015133, TC-015138, TC-015140, TC-015147..TC-015151, TC-015156, TC-015158, TC-015165..TC-015169, TC-015174, TC-015176 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/wells_fargo_direct_debit/Defect_Report.md>))<br>• `wells_fargo_paypoint_debit` - 30 TC / 33 TD: TC-014140, TC-014142, TC-014149, TC-014182, TC-014184, TC-014191, TC-014222, TC-014224, TC-014231, TC-014244..TC-014248, TC-014253, TC-014255, TC-014262..TC-014266, TC-014271, TC-014273, TC-014280..TC-014284, TC-014289, TC-014291 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/wells_fargo_paypoint_debit/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test data defect**<br>(Follow-on / lifecycle step)<br>`D-LIF-019` · Medium

</td>
<td align="left" valign="top">

**A debit void or completion carries only the Account Number and the 4-digit expiration date, not the full track data.**<br><br>**Why this is a defect:** 2026-5 Appendix J states that previously authorized credit and debit transactions (voids and completions) can only pass the account number and expiration date.<br><br>**Effect:** Full track data is stored and resent against debit authorizer regulatory requirements.<br><br>**Fix:** Send only the 4-digit expiration date (YYMM) in Card Discretionary Block Data on debit voids and completions.<br><br>**Review:** ❌ confirmed - Debit voids/reversals and completions send 51 characters of card discretionary data although Appendix J (p.638) allows only the account number and expiration date.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "previously authorized credit and debit transactions (Voids and Completions) can only pass the account number and expiration date to BUYPASS." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=638>)

</td>
<td align="left" valign="top">

**BR `accel_debit`**<br>**Worked example - TC-007390** (BR19_TS8_TC7) · Positive · valid_flow<br>**Name:** *BUYPASS ATL105 Accel Debit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Purchase/Capture → approved*<br>**Test case design:** AUTH_ONLY / EMV_CONTACT; step 1 auth_only (Transaction Type 3, entry mode 05) → EMV Financial Transaction Request; step 2 completion (Transaction Type 0, entry mode 05) → Financial Transaction Request<br>**Step 1 - auth_only - EMV Financial Transaction Request** ([TD-TC-007390.step1.auth-only.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/accel_debit/test_data/TD-TC-007390.step1.auth-only.json>))

```jsonc
{
  "EMV Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "3",
        "CardType": "011"
      },
      "AccountNumber": "431376177645094124514788",
      "CardDiscretionaryBlockData": "309038222058403581413824685955745466340408362894751",
      "EncryptedPINBlockData": "BA447D4CF648C9D410B5F144BDC13A46D2BB",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "073901",
      "ApprovalNumber": "S6QCW7",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "042",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "1168",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "025",
      "EMVChipDataLength": "266",
      "EMVChipData": "01315F2A02000082020000840700000000000000950500000000009A030000009C01009F02060000000000009F03060000000000009F100800000000000000009F1A0200009F1E0800000000000000009F260800000000000000009F2701009F33030000009F34030000009F3501009F360200009F3704000000009F41030000009F530100",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "984",
      "EMVAdditionalInformation": "B5FAH0EFPLWJYKL5R407C384CU34Q3S887LL1E0NSHVXCDXMXYCD26V712EBA2H96QG4BGO1BV4W3UMR8WE4MUNAKHWQTWPKJBNZM8FL2NX9AVSBZA1SHHMRZE2R601PGGGDB2L54JTTXYZNMWWHDTJ7Y8O1ROUY45ISMO1KYSKF7P56S93W2ELTGEPD16QGKAVHABL1MZWI83SGI7ZHYC3HWZQLH7TX1EI694G9GIY3SOX6Q3BVDEAD7KUYOECZ1CQYBDODV8CX5IG1CDGCHKKXDU2OHVFZ9RVYVNLUUBA3GCCMHU7EFVOV6JGCUW91IWTBWCG0SO43TS8D97G2C220P4TB1UX9LY8YHRIMQHH7M5DQ7EC5J09WJMYWSUR7FDB71Q31FG2UE83P4XQS4UOU80RYH75ES9J6NVQGATML00LTXRXHBKZE3Y5YRFYHJU1NM2GMTS1U3B9OHW5NUEBTVTVU3FBPUJIYPPHCIO7YPL6C8K9LNKR7MBA4LDTSBFEJPAC29EW1525J56TCCQPEAR7A1BZIHGRPQBU17S62932HPFJTMEFCUD8W1UY1A6IAT01SUTT07J0S7V9B62G79AW8WFOCCRH34ACO5UAO2I4EXZ491J1GK9MKCQ33DQ45WA3N5MO0CFV69TWDERMF1LYQX3OQ1AKWQLBE9MC64MVRQVRE9VBGBDNJI6JTNJCRF01FUNGWJV347EX2AOVQBVQ97MDLQ37H8DOFSDQC7653CLSVQIZWGRDFQZ9W5F2JST5RAFGJZVNRQQBB6YTQA6ZZ241P97ZJAQR9QRV974PKM10NFPELRQKJG432QL7CYGDMVN68NS06KUWCZ5ES86U4S5ZKPY3MYRGDBH2Q0E5WYUJ5U1WBBYM4SM6TS1C1L2ZD915IIXCPIGG3NICFNZXINS7F0X6YXD3ER33E070XPUB3FNGECTY87SQ0PUD07FB8HO77JXYP7LHIQ6CV"
    }
  }
}
```

<br>**Step 2 - completion - Financial Transaction Request** ([TD-TC-007390.step2.completion.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/accel_debit/test_data/TD-TC-007390.step2.completion.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "011"
      },
      "AccountNumber": "431376177645094124514788",
      "CardDiscretionaryBlockData": "309038222058403581413824685955745466340408362894751",  // ❌ ACTUAL "309038222058403581413824685955745466340408362894751" → ✅ EXPECTED: 3090  [D-LIF-019]
      "EncryptedPINBlockData": "EE196EE8EA14757E79BA51C0C838C12ABB93",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "073901",
      "ApprovalNumber": "GIPJ1V",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

**What is wrong:** Step 2 **Standard Message Data Segment → CardDiscretionaryBlockData**<br>• **Actual** = `309038222058403581413824685955745466340408362894751` ❌<br>• **Expected** = the 4-digit expiration date only (YYMM) ✅<br>• **Corrected value** = `3090`<br>• **Note**: completion at step 2: 51 characters of card discretionary data<br><br>**Check by hand:** [TD-TC-007390.step2.completion.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/accel_debit/test_data/TD-TC-007390.step2.completion.json>) → `/Financial Transaction Request/Standard Message Data Segment/CardDiscretionaryBlockData` → [PDF p.638](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=638>)

</td>
</tr>
</tbody>
</table>

---

## Defect 50: Alternate MICR Indicator says RAW TOAD format but the MICR data is in TAC format

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Test cases / test data included</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Description</th>
<th align="left" valign="top">Example test data</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

50

</td>
<td align="left" valign="top">

**5 of 99 BRs; 513 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 513 · `needs_client_input` 332 · `requires_review` 508<br>• `buycheck_check` - 102 TC / 126 TD: TC-022631, TC-022633..TC-022635, TC-022637..TC-022638, TC-022643..TC-022651, TC-022655, TC-022657..TC-022660, TC-022664..TC-022666, TC-022668..TC-022670, TC-022672..TC-022673, TC-022678..TC-022683, TC-022686..TC-022687, TC-022689..TC-022690, TC-022692..TC-022694, TC-022696..TC-022697, TC-022702..TC-022708, TC-022711..TC-022712, TC-022714..TC-022715, TC-022717..TC-022719, TC-022721..TC-022722, TC-022727..TC-022733, TC-022736..TC-022737, TC-022739..TC-022746, TC-022748..TC-022773 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/buycheck_check/Defect_Report.md>))<br>• `certegy_check` - 104 TC / 128 TD: **TC-005312**, TC-005314..TC-005316, TC-005318..TC-005319, TC-005324..TC-005332, TC-005335..TC-005336, TC-005338..TC-005341, TC-005345..TC-005347, TC-005349..TC-005351, TC-005353..TC-005354, TC-005359..TC-005364, TC-005367..TC-005368, TC-005370..TC-005371, TC-005373..TC-005375, TC-005377..TC-005378, TC-005383..TC-005389, TC-005392..TC-005393, TC-005395..TC-005396, TC-005398..TC-005400, TC-005402..TC-005403, TC-005408..TC-005414, TC-005417..TC-005418, TC-005420..TC-005454 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/certegy_check/Defect_Report.md>))<br>• `eca_telecheck_service_check` - 103 TC / 127 TD: TC-005455, TC-005457..TC-005459, TC-005461..TC-005462, TC-005467..TC-005470, TC-005473..TC-005477, TC-005481, TC-005483..TC-005486, TC-005490..TC-005492, TC-005494..TC-005496, TC-005498..TC-005499, TC-005504..TC-005506, TC-005509..TC-005511, TC-005514..TC-005515, TC-005517..TC-005518, TC-005520..TC-005522, TC-005524..TC-005525, TC-005530..TC-005532, TC-005535..TC-005538, TC-005541..TC-005542, TC-005544..TC-005545, TC-005547..TC-005549, TC-005551..TC-005552, TC-005557..TC-005559, TC-005562..TC-005564, TC-005567..TC-005568, TC-005570..TC-005577, TC-005579..TC-005606 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/eca_telecheck_service_check/Defect_Report.md>))<br>• `lml_check_service_check` - 102 TC / 126 TD: TC-024458, TC-024460..TC-024462, TC-024464..TC-024465, TC-024470..TC-024478, TC-024482, TC-024484..TC-024487, TC-024491..TC-024493, TC-024495..TC-024497, TC-024499..TC-024500, TC-024505..TC-024510, TC-024513..TC-024514, TC-024516..TC-024517, TC-024519..TC-024521, TC-024523..TC-024524, TC-024529..TC-024535, TC-024538..TC-024539, TC-024541..TC-024542, TC-024544..TC-024546, TC-024548..TC-024549, TC-024554..TC-024560, TC-024563..TC-024564, TC-024566..TC-024573, TC-024575..TC-024600 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/lml_check_service_check/Defect_Report.md>))<br>• `paypoint_check` - 102 TC / 126 TD: TC-015561, TC-015563..TC-015565, TC-015567..TC-015568, TC-015573..TC-015581, TC-015585, TC-015587..TC-015590, TC-015594..TC-015596, TC-015598..TC-015600, TC-015602..TC-015603, TC-015608..TC-015613, TC-015616..TC-015617, TC-015619..TC-015620, TC-015622..TC-015624, TC-015626..TC-015627, TC-015632..TC-015638, TC-015641..TC-015642, TC-015644..TC-015645, TC-015647..TC-015649, TC-015651..TC-015652, TC-015657..TC-015663, TC-015666..TC-015667, TC-015669..TC-015676, TC-015678..TC-015703 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/paypoint_check/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field format)<br>`D-FLD-009` · Medium

</td>
<td align="left" valign="top">

**Alternate MICR Indicator Y is sent only when the MICR data is in the alternate RAW TOAD format; TAC-format MICR data leaves it empty.**<br><br>**Why this is a defect:** 2026-5 defines the TAC format (T...A...C...) and states that Y indicates that the Alternate MICR format is being sent.<br><br>**Effect:** The host parses TAC data as RAW TOAD, so the routing, account and check numbers are read incorrectly.<br><br>**Fix:** Leave Alternate MICR Indicator empty for TAC-format MICR data, or send RAW TOAD MICR data with Y.<br><br>**Review:** ❌ confirmed - Alternate MICR Indicator Y (alternate RAW TOAD format, p.243 and p.245) is sent with TAC-format MICR data (T...A...C..., p.242).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.242 (12-25)**, 12.9 Check Data Segment: "Full MICR Line – TAC Format -  Example T999999999A999999999999999999C999999" ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=242>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.243 (12-26)**, 12.9 Check Data Segment: "Merchants who want support for the RAW MICR format should send Alternate MICR Indicator." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=243>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.245 (12-28)**, 12.9 Check Data Segment: "Value ‘Y’ - Indicates that the Alternate MICR format is being sent from the terminal." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=245>)

</td>
<td align="left" valign="top">

**BR `certegy_check`**<br>**Worked example - TC-005312** (BR12_TS1_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Certegy Check MERCHANT 01 POS Magnetic Stripe Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-005312.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/certegy_check/test_data/TD-TC-005312.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "122",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "041"
      },
      "AccountNumber": "356066371990510800849493",
      "CardDiscretionaryBlockData": "RI072760",
      "EncryptedPINBlockData": "3326C485B50F857D3681DBD127A44BBEEDF8",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "053121",
      "ApprovalNumber": "TH3CJE",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Check Data Segment": {
      "SegmentType": "110",
      "SegmentLength": "098",
      "MICRData": "T947786221A297608833019943615C353730",
      "DriversLicense": "",
      "StateCode": "",
      "DateofBirth": "",
      "CheckType": "P",
      "CheckNumber": "",
      "CustomerPhoneNumber": "0071231318",
      "CustomerLastName": "NOIUFU95W29HI0KVWQAZZI99",
      "CheckIssueDate": "06152025",
      "AlternateMICRIND": "Y"  // ❌ ACTUAL "Y" → ✅ EXPECTED: (empty) for TAC-format MICR data - Y only with RAW TOAD MICR data  [D-FLD-009]
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "901"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Check Data Segment → AlternateMICRIND**<br>• **Actual** = `Y` ❌<br>• **Expected** = (empty) for TAC-format MICR data - Y only with RAW TOAD MICR data ✅<br>• **Note**: MICR Data T947786221A297608833019943615C353730 is in TAC format (T...A...C...)<br><br>**Check by hand:** [TD-TC-005312.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/certegy_check/test_data/TD-TC-005312.json>) → `/Financial Transaction Request/Check Data Segment/AlternateMICRIND` → [PDF p.242](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=242>)

</td>
</tr>
</tbody>
</table>

---

## Defect 51: Manually keyed check is sent without its Check Number

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Test cases / test data included</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Description</th>
<th align="left" valign="top">Example test data</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

51

</td>
<td align="left" valign="top">

**5 of 99 BRs; 125 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 125 · `needs_client_input` 75 · `requires_review` 120<br>• `buycheck_check` - 25 TC / 31 TD: **TC-022690**, TC-022692..TC-022694, TC-022696..TC-022697, TC-022702..TC-022704, TC-022706..TC-022708, TC-022711..TC-022712, TC-022714, TC-022756..TC-022763, TC-022772..TC-022773 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/buycheck_check/Defect_Report.md>))<br>• `certegy_check` - 25 TC / 31 TD: TC-005371, TC-005373..TC-005375, TC-005377..TC-005378, TC-005383..TC-005385, TC-005387..TC-005389, TC-005392..TC-005393, TC-005395, TC-005437..TC-005444, TC-005453..TC-005454 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/certegy_check/Defect_Report.md>))<br>• `eca_telecheck_service_check` - 25 TC / 31 TD: TC-005518, TC-005520..TC-005522, TC-005524..TC-005525, TC-005530..TC-005532, TC-005536..TC-005538, TC-005541..TC-005542, TC-005544, TC-005587..TC-005594, TC-005603, TC-005605 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/eca_telecheck_service_check/Defect_Report.md>))<br>• `lml_check_service_check` - 25 TC / 31 TD: TC-024517, TC-024519..TC-024521, TC-024523..TC-024524, TC-024529..TC-024531, TC-024533..TC-024535, TC-024538..TC-024539, TC-024541, TC-024583..TC-024590, TC-024599..TC-024600 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/lml_check_service_check/Defect_Report.md>))<br>• `paypoint_check` - 25 TC / 31 TD: TC-015620, TC-015622..TC-015624, TC-015626..TC-015627, TC-015632..TC-015634, TC-015636..TC-015638, TC-015641..TC-015642, TC-015644, TC-015686..TC-015693, TC-015702..TC-015703 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/paypoint_check/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-010` · Medium

</td>
<td align="left" valign="top">

**When check data is keyed (PAN Entry Mode 01), Field 8 Check Number is required.**<br><br>**Why this is a defect:** 2026-5 marks Check Number as required for manually keyed check data.<br><br>**Effect:** The check cannot be identified by the check service, so the keyed check test does not exercise a valid request.<br><br>**Fix:** Send the check number (up to 8 characters) on manually keyed check requests.<br><br>**Review:** ❌ confirmed - Manually keyed checks (PAN Entry Mode 01) are sent without Check Number, which p.244 requires for manually keyed check data.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.244 (12-27)**, 12.9 Check Data Segment: "Identifies the check number.  Required for manually keyed check data." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=244>)

</td>
<td align="left" valign="top">

**BR `buycheck_check`**<br>**Worked example - TC-022690** (BR84_TS3_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 BUYCheck Check MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)*<br>**Test case design:** PURCHASE / MANUAL; step 1 purchase (Transaction Type 0, entry mode 01) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-022690.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/buycheck_check/test_data/TD-TC-022690.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "118",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "045"
      },
      "AccountNumber": "784462268094906411479001",
      "CardDiscretionaryBlockData": "0332",
      "EncryptedPINBlockData": "C80FB4B2016F0E4D3A4D39A0B2DC5F06FF09",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "226901",
      "ApprovalNumber": "0FYDZO",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Check Data Segment": {
      "SegmentType": "110",
      "SegmentLength": "098",
      "MICRData": "T686607359A974427077731079764C972583",
      "DriversLicense": "",
      "StateCode": "",
      "DateofBirth": "",
      "CheckType": "P",
      "CheckNumber": "",  // ❌ ACTUAL "" → ✅ EXPECTED: the check number (up to 8 characters; required for manually keyed check data)  [D-PRS-010]
      "CustomerPhoneNumber": "8593402797",
      "CustomerLastName": "6XI4U2JG9E7UROV3LX978B4D",
      "CheckIssueDate": "06152025",
      "AlternateMICRIND": "Y"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "011"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Check Data Segment → CheckNumber**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = the check number (up to 8 characters; required for manually keyed check data) ✅<br>• **Note**: POS Entry Mode 011 (manual/keyed)<br><br>**Check by hand:** [TD-TC-022690.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/buycheck_check/test_data/TD-TC-022690.json>) → `/Financial Transaction Request/Check Data Segment/CheckNumber` → [PDF p.244](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=244>)

</td>
</tr>
</tbody>
</table>

---

## Defect 52: Loyalty card information sent on a transaction type that cannot carry it

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Test cases / test data included</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Description</th>
<th align="left" valign="top">Example test data</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

52

</td>
<td align="left" valign="top">

**2 of 99 BRs; 8 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 8 · `needs_client_input` 1 · `requires_review` 7<br>• `first_data_loyalty_solutions_loyalty` - 7 TC / 7 TD: **TC-011396**..TC-011402 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/first_data_loyalty_solutions_loyalty/Defect_Report.md>))<br>• `mastercard_fleet` - 1 TC / 1 TD: TC-002693 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/mastercard_fleet/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test design defect**<br>(Card program support)<br>`D-PRG-016` · Medium

</td>
<td align="left" valign="top">

**The Loyalty Card Data Segment accompanies only Purchase/Capture, Purchase Reversal and Time-out Reversal requests (besides the loyalty functions themselves).**<br><br>**Why this is a defect:** 2026-5 lists Purchase/Capture, Purchase Reversal and Time-out Reversal as the point-of-sale transactions that can include loyalty card information.<br><br>**Effect:** The loyalty data travels on a transaction that cannot carry it, so the loyalty behaviour under test is undefined.<br><br>**Fix:** Remove the loyalty segment from these steps or use a supported transaction type.<br><br>**Review:** ❌ confirmed - Loyalty card data is sent on Authorization Only, Mail/Phone, Merchandise Return, Cancellation, Balance Inquiry and Account Verification; 10.9.2 (p.135) allows it only on Purchase/Capture, Purchase Reversal and Time-out Reversal.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.135 (10-56)**, 10.9.2 Supported Transaction Types: "The following point-of-sale transactions can include loyalty card information:" ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=135>)

</td>
<td align="left" valign="top">

**BR `first_data_loyalty_solutions_loyalty`**<br>**Worked example - TC-011396** (BR33_TS1_TC17) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Mail/Phone Purchase (support to confirm) → outcome awaits SME*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 moto_purchase (Transaction Type 6, entry mode 90) → Loyalty Card Transaction Request<br>**Step 1 - moto_purchase - Loyalty Card Transaction Request** ([TD-TC-011396.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/first_data_loyalty_solutions_loyalty/test_data/TD-TC-011396.json>))

```jsonc
{
  "Loyalty Card Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "6",
        "CardType": "040"
      },
      "AccountNumber": "348194138807148608357400",
      "CardDiscretionaryBlockData": "396664920544022785598353211364145039686897865777228",
      "EncryptedPINBlockData": "70CC7F385504FF3E44330DE5CF2D3EA80893",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "113961",
      "ApprovalNumber": "EWJO1L",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Loyalty Card Data Segment": {
      "SegmentType": "108",  // ❌ ACTUAL "108" → ✅ EXPECTED: no Loyalty Card Data Segment on this transaction type  [D-PRG-016]
      "SegmentLength": "120",
      "LoyaltyProgramID": "952249",
      "LoyaltyAccountNumber": "",
      "PointstoRedeem": "280778",
      "CouponID": "1953227481757723232",
      "CouponAmount": "94214483",
      "UpdateCode": "",
      "StreetAddress": "",
      "PhoneNumberLoyalty": "",
      "ExpirationDate": "",
      "PaymentTenderType": "VS",
      "LoyaltyTrack2Data": "09469647780091106633378318448962481359",
      "LoyaltyInformationVersion": "1",
      "UnitofWork": "8118602509591055728"
    }
  }
}
```

**What is wrong:** Step 1 **Loyalty Card Data Segment → SegmentType**<br>• **Actual** = `108` ❌<br>• **Expected** = no Loyalty Card Data Segment on this transaction type ✅<br>• **Note**: Transaction Type Mail/Phone Purchase<br><br>**Check by hand:** [TD-TC-011396.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/first_data_loyalty_solutions_loyalty/test_data/TD-TC-011396.json>) → `/Loyalty Card Transaction Request/Loyalty Card Data Segment/SegmentType` → [PDF p.135](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=135>)

</td>
</tr>
</tbody>
</table>

---

## Defect 53: Manually entered check lacks the driver's license data its check processor requires

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Test cases / test data included</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Description</th>
<th align="left" valign="top">Example test data</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

53

</td>
<td align="left" valign="top">

**2 of 99 BRs; 50 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 50 · `needs_client_input` 30 · `requires_review` 48<br>• `certegy_check` - 25 TC / 31 TD: **TC-005371**, TC-005373..TC-005375, TC-005377..TC-005378, TC-005383..TC-005385, TC-005387..TC-005389, TC-005392..TC-005393, TC-005395, TC-005437..TC-005444, TC-005453..TC-005454 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/certegy_check/Defect_Report.md>))<br>• `eca_telecheck_service_check` - 25 TC / 31 TD: TC-005518, TC-005520..TC-005522, TC-005524..TC-005525, TC-005530..TC-005532, TC-005536..TC-005538, TC-005541..TC-005542, TC-005544, TC-005587..TC-005594, TC-005603, TC-005605 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/eca_telecheck_service_check/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-011` · Medium

</td>
<td align="left" valign="top">

**For manual check entry, Certegy requires driver's license, alphabetical State Code and date of birth; ECA/TeleCheck requires driver's license and State Code.**<br><br>**Why this is a defect:** 2026-5 section 10.8.1.2 lists these identification fields as required by the named check processors when manual data entry is used.<br><br>**Effect:** The check processor cannot identify the check writer, so the manual check test does not send a processable request.<br><br>**Fix:** Populate Driver's License, State Code (and Date of Birth for Certegy) in the Check Data Segment for manual entries.<br><br>**Review:** ❌ confirmed - Manually entered Certegy and ECA/TeleCheck checks omit the driver's license, State Code (and date of birth for Certegy) that p.132 requires.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.132 (10-53)**, 10.8.1.2 Manual Entry Requirements: "The following check processor requires driver’s license data, the alphabetical State Code (See Appendix D, Valid State Codes), and date of birth for check processing when manual data entry is used:" ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=132>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.132 (10-53)**, 10.8.1.2 Manual Entry Requirements: "Certegy (Formerly Telecredit)" ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=132>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.132 (10-53)**, 10.8.1.2 Manual Entry Requirements: "The following check processors require driver’s license data and the alphabetical State Code (See Appendix D, Valid State Codes), for check processing when manual data entry is used:" ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=132>)

</td>
<td align="left" valign="top">

**BR `certegy_check`**<br>**Worked example - TC-005371** (BR12_TS3_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 Certegy Check MERCHANT 01 POS Manual / Keyed Purchase/Capture → approved (to confirm) (support to confirm)*<br>**Test case design:** PURCHASE / MANUAL; step 1 purchase (Transaction Type 0, entry mode 01) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-005371.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/certegy_check/test_data/TD-TC-005371.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "03",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "122",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "041"
      },
      "AccountNumber": "333273257422504132371158",
      "CardDiscretionaryBlockData": "NA100382",
      "EncryptedPINBlockData": "BC67B385818A78148A088895FB5D317D8169",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "053711",
      "ApprovalNumber": "RX4F1Z",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Check Data Segment": {
      "SegmentType": "110",
      "SegmentLength": "098",
      "MICRData": "T985840357A422226736624300337C399479",
      "DriversLicense": "",  // ❌ ACTUAL "" → ✅ EXPECTED: the driver's license number - required by Certegy for manual check entry  [D-PRS-011]
      "StateCode": "",  // ❌ ACTUAL "" → ✅ EXPECTED: the alphabetical State Code (Appendix D) - required by Certegy for manual check entry  [D-PRS-011]
      "DateofBirth": "",  // ❌ ACTUAL "" → ✅ EXPECTED: the date of birth (MMDDYYYY) - required by Certegy for manual check entry  [D-PRS-011]
      "CheckType": "P",
      "CheckNumber": "",
      "CustomerPhoneNumber": "6033468023",
      "CustomerLastName": "M40ZAL5Y7C0ECDHLM3TII0DL",
      "CheckIssueDate": "06152025",
      "AlternateMICRIND": "Y"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "026",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "011"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Check Data Segment → DriversLicense**<br>• **Actual** = `(empty)` ❌<br>• **Expected** = the driver's license number - required by Certegy for manual check entry ✅<br>• **Note**: POS Entry Mode 011 (manual entry)<br><br>**Check by hand:** [TD-TC-005371.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/certegy_check/test_data/TD-TC-005371.json>) → `/Financial Transaction Request/Check Data Segment/DriversLicense` → [PDF p.132](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=132>)

</td>
</tr>
</tbody>
</table>

---

## Defect 54: POS Entry Mode 10 (credential on file) sent on a debit transaction

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Test cases / test data included</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Description</th>
<th align="left" valign="top">Example test data</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

54

</td>
<td align="left" valign="top">

**2 of 99 BRs; 63 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 63 · `needs_client_input` 27 · `requires_review` 63<br>• `accel_debit` - 31 TC / 46 TD: TC-007306..TC-007308, TC-007310..TC-007314, TC-007316..TC-007317, TC-007324..TC-007339, TC-007342, TC-007344, TC-007406, TC-007508, TC-007551 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/accel_debit/Defect_Report.md>))<br>• `star_debit` - 32 TC / 47 TD: **TC-004846**..TC-004848, TC-004850..TC-004854, TC-004856..TC-004857, TC-004864..TC-004879, TC-004882, TC-004884..TC-004885, TC-004948, TC-005050, TC-005093 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/star_debit/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test data defect**<br>(Segment 111 Variable Information)<br>`D-VI-055` · Medium

</td>
<td align="left" valign="top">

**Entry mode 10 is used only for credit credential-on-file transactions (and debit follow-ups of a credit COF original).**<br><br>**Why this is a defect:** 2026-5 Appendix J restricts PAN Entry Mode 10 to Visa, MasterCard, Discover credit and Amex, plus debit completions/reversals of a credit COF original.<br><br>**Effect:** A PIN debit network does not accept a credential-on-file entry mode, so the debit tests use an entry mode the card program cannot have.<br><br>**Fix:** Use the PAN Entry Mode of the actual card read for debit transactions.<br><br>**Review:** ❌ confirmed - Debit transactions use PAN Entry Mode 10, which Appendix J (p.638) reserves for Visa/MasterCard/Discover credit and Amex credential on file.<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "Entry Mode 10 is applicable  to Visa Credit, MasterCard Credit, Discover Credit, and Amex transactions where merchant or cardholder is initiating a transaction based on the credentials already stored on the file." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=638>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.638 (J-1)**, Appendix J Valid Point-of-Service Entry Mode Codes: "The value is also applicable to the subsequent Debit Completions and Debit Reversals when the original transaction was initiated as a Credit COF transaction." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=638>)

</td>
<td align="left" valign="top">

**BR `star_debit`**<br>**Worked example - TC-004846** (BR10_TS6_TC1) · Positive · happy_path<br>**Name:** *BUYPASS ATL105 STAR Debit MERCHANT 01 POS Credential on File Purchase/Capture → approved (to confirm)*<br>**Test case design:** PURCHASE / CREDENTIAL_ON_FILE; step 1 purchase (Transaction Type 0, entry mode 10) → Financial Transaction Request<br>**Step 1 - purchase - Financial Transaction Request** ([TD-TC-004846.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/star_debit/test_data/TD-TC-004846.json>))

```jsonc
{
  "Financial Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "118",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "011"
      },
      "AccountNumber": "828487496003863103424753",
      "CardDiscretionaryBlockData": "1029",
      "EncryptedPINBlockData": "07E2BBDA6B2BE52CB0A3A5D5500CB1834396",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "048461",
      "ApprovalNumber": "PI8ZTA",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "064",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "101"  // ❌ ACTUAL "101" → ✅ EXPECTED: the PAN Entry Mode of the actual debit card read (10 is for Visa, MasterCard, Discover credit and Amex credential on file)  [D-VI-055]
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100100004"
        },
        {
          "VariableInformationIndicator": "032",
          "VariableInformationLength": "006",
          "VariableInformation": "08001C"
        },
        {
          "VariableInformationIndicator": "049",
          "VariableInformationLength": "004",
          "VariableInformation": "021C"
        }
      ]
    }
  }
}
```

**What is wrong:** Step 1 **Variable Information Data Segment → VariableInformation**<br>• **Actual** = `101` ❌<br>• **Expected** = the PAN Entry Mode of the actual debit card read (10 is for Visa, MasterCard, Discover credit and Amex credential on file) ✅<br>• **Note**: Table 005 POS Entry Mode on a debit transaction<br><br>**Check by hand:** [TD-TC-004846.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/star_debit/test_data/TD-TC-004846.json>) → `/Financial Transaction Request/Variable Information Data Segment/VariableInformationSection/0/VariableInformation` → [PDF p.638](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=638>)

</td>
</tr>
</tbody>
</table>

---

## Defect 55: Loyalty Expiration Date is populated although it is reserved for future use

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Test cases / test data included</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Description</th>
<th align="left" valign="top">Example test data</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

55

</td>
<td align="left" valign="top">

**Unique - first_data_loyalty_solutions_loyalty; 4 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 4 · `requires_review` 4<br>• `first_data_loyalty_solutions_loyalty` - 4 TC / 4 TD: **TC-011378**, TC-011418, TC-011449, TC-011481 ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/first_data_loyalty_solutions_loyalty/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-008` · Medium

</td>
<td align="left" valign="top">

**Field 11 (Expiration Date) of the Loyalty Card Data Segment is reserved for future use and is sent empty.**<br><br>**Why this is a defect:** 2026-5 notes that this data element is reserved for future use; when populated it would be MMYY, but the values sent are not valid MMYY dates.<br><br>**Effect:** The request carries data the host does not expect, with invalid month values.<br><br>**Fix:** Leave Expiration Date empty (keep its Field Separator).<br><br>**Review:** ❌ confirmed - The Loyalty Expiration Date, reserved for future use (p.239), is filled with values that are not valid MMYY dates (p.449).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.239 (12-22)**, 12.7 Loyalty Card Data Segment: "This data element is reserved for future use." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=239>)<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.449 (13-109)**, 13.2 Element 146 Expiration Date: "Variable length of 4 digits (MMYY)" ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=449>)

</td>
<td align="left" valign="top">

**BR `first_data_loyalty_solutions_loyalty`**<br>**Worked example - TC-011378** (BR33_TS1_TC4) · Positive · decision_table<br>**Name:** *BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS Magnetic Stripe Purchase/Capture with optional Loyalty Card Data Segment → approved*<br>**Test case design:** PURCHASE / MAGSTRIPE; step 1 purchase (Transaction Type 0, entry mode 90) → Loyalty Card Transaction Request<br>**Step 1 - purchase - Loyalty Card Transaction Request** ([TD-TC-011378.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/first_data_loyalty_solutions_loyalty/test_data/TD-TC-011378.json>))

```jsonc
{
  "Loyalty Card Transaction Request": {
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "02",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "165",
      "InformationByte": "0",
      "TerminalIdentifier": "JX41894821001",
      "PromptCode": {
        "TransactionType": "0",
        "CardType": "040"
      },
      "AccountNumber": "014101097715555735030480",
      "CardDiscretionaryBlockData": "483120556252727951796522049001257328352324823852484",
      "EncryptedPINBlockData": "7B6C21D41927B73A97D0CDA87060D37751FB",
      "PumpLaneNumber": "1",
      "FuelPurchaseAmount": "1",
      "NonfuelAmount": "1500",
      "TaxAmount": "1",
      "CashAmount": "1",
      "SequenceNumber": "113781",
      "ApprovalNumber": "EWJO1L",
      "LocalDateandLocalTime": "0615251430",
      "PartialApprovalIndicator": "1"
    },
    "Loyalty Card Data Segment": {
      "SegmentType": "108",
      "SegmentLength": "164",
      "LoyaltyProgramID": "952249",
      "LoyaltyAccountNumber": "877971220535563204792851",
      "PointstoRedeem": "280778",
      "CouponID": "1953227481757723232",
      "CouponAmount": "94214483",
      "UpdateCode": "A",
      "StreetAddress": "48146",
      "PhoneNumberLoyalty": "8932201625",
      "ExpirationDate": "8513",  // ❌ ACTUAL "8513" → ✅ EXPECTED: (empty) - reserved for future use  [D-PRS-008]
      "PaymentTenderType": "VS",
      "LoyaltyTrack2Data": "08331358886218546635567962179746169303",
      "LoyaltyInformationVersion": "1",
      "UnitofWork": "8118602509591055728"
    }
  }
}
```

**What is wrong:** Step 1 **Loyalty Card Data Segment → ExpirationDate**<br>• **Actual** = `8513` ❌<br>• **Expected** = (empty) - reserved for future use ✅<br>• **Note**: 8513 is not a valid MMYY date either<br><br>**Check by hand:** [TD-TC-011378.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/first_data_loyalty_solutions_loyalty/test_data/TD-TC-011378.json>) → `/Loyalty Card Transaction Request/Loyalty Card Data Segment/ExpirationDate` → [PDF p.239](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=239>)

</td>
</tr>
</tbody>
</table>

---

## Defect 56: Fleet card request is sent without the Fleet Data Segment

<table>
<thead>
<tr>
<th align="left" valign="top">S.No</th>
<th align="left" valign="top">Test cases / test data included</th>
<th align="left" valign="top">Defect type</th>
<th align="left" valign="top">Description</th>
<th align="left" valign="top">Example test data</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

56

</td>
<td align="left" valign="top">

**Unique - mastercard_fleet; 1 test cases (names in each BR sheet):**<br>**DEV status of these test cases:** `pending_sme` 1 · `needs_client_input` 1<br>• `mastercard_fleet` - 1 TC / 1 TD: **TC-002683** ([BR sheet](<../Full-run-11_Dec_2026-12-13_ext/mastercard_fleet/Defect_Report.md>))

</td>
<td align="left" valign="top">

**Test data defect**<br>(Field presence)<br>`D-PRS-013` · Medium

</td>
<td align="left" valign="top">

**A fleet card financial transaction request includes Data Segment No. 101.**<br><br>**Why this is a defect:** 2026-5 states that the Fleet Data Segment is included in all fleet card transaction requests.<br><br>**Effect:** The fleet prompts are missing, so the request does not represent a fleet transaction; a negative test targeting another field fails for this unintended reason.<br><br>**Fix:** Include the Fleet Data Segment; keep only the declared negative target wrong.<br><br>**Review:** ❌ confirmed - A fleet card request is sent without the Fleet Data Segment, which p.226 includes in all fleet card transaction requests (the test's declared target is the Prompt Code).<br><br>**Specification check:**<br>**Spec BUYPASS_Platform_ATL105_Message 2026-5, PDF p.226 (12-9)**, 12.2 Fleet Data Segment: "The Fleet Data Segment is included in all fleet card transaction requests." ✅ - [open PDF](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=226>)

</td>
<td align="left" valign="top">

**BR `mastercard_fleet`**<br>**Worked example - TC-002683** (BR4_TS156_TC1) · Negative · N-C2 · negative class length_exceeded<br>**Name:** *BUYPASS ATL105 MasterCard Fleet SAMPLE Petroleum POS EMV Contact Chip Merchandise Return Prompt Code one byte over its documented maximum length (4) → declined*<br>**Test case design:** RETURN / EMV_CONTACT; step 1 None (Transaction Type None, entry mode None) → EMV Financial Transaction Request<br>**Step 1 -  - EMV Financial Transaction Request** ([TD-TC-002683.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/mastercard_fleet/test_data/TD-TC-002683.json>)) 🎯 negative target: Standard Message Data Segment/PromptCode

```jsonc
{
  "EMV Financial Transaction Request": {  // ❌ MISSING  → ✅ EXPECTED: Fleet Data Segment (Data Segment No. 101)
    "MessageFormatVersionIdentifier": "ATL105",
    "NumberofSegments": "04",
    "Standard Message Data Segment": {
      "SegmentType": "100",
      "SegmentLength": "128",
      "InformationByte": "0",
      "TerminalIdentifier": "KC47645707001",
      "PromptCode": "AAAAA",
      "AccountNumber": "599256238382804644840863",
      "CardDiscretionaryBlockData": "904329273961613165774982721291182298661233260636895",
      "EncryptedPINBlockData": "",
      "PumpLaneNumber": "",
      "FuelPurchaseAmount": "",
      "NonfuelAmount": "1500",
      "TaxAmount": "",
      "CashAmount": "",
      "SequenceNumber": "026831",
      "ApprovalNumber": "",
      "LocalDateandLocalTime": "",
      "PartialApprovalIndicator": "1"
    },
    "Product Code Data Segment": {
      "SegmentType": "102",
      "SegmentLength": "029",
      "ServiceLevel": "F",
      "NumberofProducts": "01",
      "ProductCode": "400",
      "UnitofMeasure": "U",
      "Quantity": "01",
      "UnitPrice": "21500",
      "ProductAmount": "1500"
    },
    "Variable Information Data Segment": {
      "SegmentType": "111",
      "SegmentLength": "042",
      "VariableInformationSection": [
        {
          "VariableInformationIndicator": "005",
          "VariableInformationLength": "003",
          "VariableInformation": "051"
        },
        {
          "VariableInformationIndicator": "031",
          "VariableInformationLength": "002",
          "VariableInformation": "12"
        },
        {
          "VariableInformationIndicator": "030",
          "VariableInformationLength": "010",
          "VariableInformation": "0100000004"
        }
      ]
    },
    "EMV Request Data Segment": {
      "SegmentType": "130",
      "SegmentLength": "1168",
      "CAPublicKeyFileChecksum": "2012091700000100000102171",
      "EMVCardSequenceNumber": "025",
      "EMVChipDataLength": "266",
      "EMVChipData": "01315F2A02000082020000840700000000000000950500000000009A030000009C01009F02060000000000009F03060000000000009F100800000000000000009F1A0200009F1E0800000000000000009F260800000000000000009F2701009F33030000009F34030000009F3501009F360200009F3704000000009F41030000009F530100",
      "EMVAdditionalInformationIndicator": "001",
      "EMVAdditionalInformationLength": "984",
      "EMVAdditionalInformation": "SZMWY4VX0DK09GX18A7LS6DEP2JAMLG7XJABRM1VL51AJNLFG45A9PZG0WKH4KNT7PCH75601JM48S08AVE9BDUDPICIDXK2ME02WKNU52BR7KWZA4QJ65Z8KE4X7E1LN2N80P2613QK5T4MV5E1RZY7G2J6SGPLLQO617UTAOSWULI6K7HIB6MNZNC9B4B254PZYQ8Z1X6PB11UNP8XCSCNEEG90MDD4B4SR6D8H9BOL0A3SGLBK4JKHJTTJGMOKWLXRL7L120XU2G6LUYROS4PJC8XD4C43J27V1CIHSPVPD9T06THE2P7RBVIEU3FAG0232RZM6YB6T677GL4QXPN3TH8IDDE7HQHKOAK60NV1M2PG6M5X43WB6WGQWB5CFGWWK2WCIW80RZTS2PK7NVTHXEI5D8W4UYF42AMI3ZROSVMJZ8NKLD7CGBR7AJBHW116ICDSGP0QZHGI239TSUFJHLTPUBOXNEVNUIF7AARXTZOPUQDUEGDBG3VVYF46N0LHQII3WIXBYGVZ39WB43OX30JRA72SBON0T1A6MQHPGI9333L56K8EH6Y2CEYLBDE7ZQB3UXUL599HZZZ10NSAQD4SGV3ICXZZ422R8HDEP31X981375825VXSPDF4B1YM8Y88EVF88V8X0ML1UTYTNXA3CS9AMSHGYFGWZ0GB3ZFMQRJYY4V1ONOUFPEVU9FZ4QD11T7WQRPML59F907LZ61L0RPD1PI252YJBVA409WX4AFZC6WZA8I08UE88YRM6EWKO3H9GY5XNZJD9W6YOB2U5JB01B3ZXT2VL3OR3KLQN5ZJIS5PJHIV5MPJ0KI4VMRZO8AAYXJ2A7HBTC6LY5C11G15ZIW20Q3T3YUGB6QS5BYNPUM1B4Y7T8UAOM5859RZ55GQ0RO027YVTEC3D8EZCK4QISG392QNGTQRVQ9K2JO2FNMYI4UE98CIZWRXJGKUGNTEDRW05FP7N7L"
    }
  }
}
```

**What is wrong:** Step 1 **Fleet Data Segment → **<br>• **Actual** = `(absent)` ❌<br>• **Expected** = Fleet Data Segment (Data Segment No. 101) ✅<br>• **Note**: EMV Financial Transaction Request of a fleet card program<br><br>**Check by hand:** [TD-TC-002683.json](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/Full-run-11_Dec/mastercard_fleet/test_data/TD-TC-002683.json>) → `/EMV Financial Transaction Request/Fleet Data Segment` → [PDF p.226](<file:///C:/Users/FB1W4XP/OneDrive%20-%20Fiserv%20Corp/CoreAuth_Framework/core-auth-ai-validation-framework/regression-artifact-validator/specifications/ATL105/docs/specs/BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-5%201.pdf#page=226>)

</td>
</tr>
</tbody>
</table>

Generated by atl105-request-validation 0.1.0 · 2026-12-13 01:25 UTC
