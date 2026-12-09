# Mastercard Credit 20-11: Plain-Language Defect Walkthrough

**Purpose:** Explain each finding in the attached Mastercard Credit defect demo sheet in terms that Development, QA, BA, and SMEs can discuss together.

**Source run:** `Dhan_Singh_run_set_20-11`, Mastercard Credit build generated 19 November 2026.  
**Source baseline:** BUYPASS ATL105 2026-4.  
**Source report:** [MasterCard_Credit_Defect_Demo_Sheet 2.md](../../../Downloads/MasterCard_Credit_Defect_Demo_Sheet%202.md).

## Important: how to read these findings

The source sheet lists **34 finding types**. It reports 1,623 test cases, 2,010 test-data files, and run-level results of FAIL 296, BLOCKED 1,184, and DEVICE 143. Findings overlap: one test case may appear under several findings, so the counts in this document must **not** be added together.

Not every item below is a confirmed ATL105 payload defect:

- **Confirmed test/data defect:** the stated test objective or generated request/oracle is inconsistent with the cited rule.
- **Blocked/input dependent:** required client, terminal, issuer, runtime, or simulator data is absent. This is not a bad value if the case is correctly blocked; it is not executable evidence yet.
- **Confirm with BUYPASS/SME:** the specification or merchant profile does not settle the point. Do not guess a value or call it a confirmed defect until the owner decides.
- **Citation/metadata issue:** the case may still have a valid request, but its objective, expected response, status, or specification evidence is inadequate.

The examples below are representative, not the full case list. The linked source sheet has the full affected test-case lists, status, exact data-file paths, quotations, and line-level evidence for every finding.

**Plain-language rule:** A test can only prove what it actually sends and checks. If its request has a different field, invalid setup, missing value, or unclear expected result, its pass/fail cannot be trusted as proof of the named behavior.

## Findings 1–17

### 1. GST is named, but the request does not send GST

**Type / count:** Confirmed test-case/data mismatch · High · 8 cases.  
**Examples:** TC-075654 — `TD-TC-075654.json`; TC-075755 — `TD-TC-075755.json`.

- **Generated:** The test name/objective says “Tax Type 1 = GST,” but the request sends Segments 100, 111, and 130 only. It has no Product Code Segment 102 or Tax by Product Segment 143, so GST is not in the request.
- **Should be:** If this merchant/profile is approved to test GST, send the required product and tax data together (including the GST type and a client-approved tax amount), then recalculate segment count and lengths. Otherwise re-scope or remove the test.
- **Why it matters:** An approval would only show that a request *without GST* was approved. It would not test GST handling.
- **Easy explanation:** “The test says it sent GST, but GST is missing from the message.”

### 2. Variable Information Indicator 001 is named, but not sent

**Type / count:** Confirmed test-case/data mismatch · High · 8 cases.  
**Examples:** TC-075656 — `TD-TC-075656.json`; TC-075757 — `TD-TC-075757.json`.

- **Generated:** The objective claims Table 001, but Segment 111 does not contain indicator `001`.
- **Should be:** Include Table 001 and its correct data, or withdraw/re-scope the test. Recalculate both the table length and Segment 111 length after the value is finalized.
- **Why it matters:** A passing result says nothing about Table 001 if the table was never sent.
- **Easy explanation:** “The test claims to test Table 001, but the request contains no Table 001.”

### 3. Follow-on expiry is copied in the wrong format

**Type / count:** Confirmed test-data defect · High · 122 cases.  
**Examples:** TC-076166 — `TD-TC-076166.step2.reversal.json`; TC-076167 — `TD-TC-076167.step2.reversal.json`; TC-076168 — `TD-TC-076168.step2.timeout-reversal.json`.

- **Generated:** For TC-076166, the original keyed expiry is `0928` (MMYY) and the reversal repeats `0928`.
- **Should be:** The applicable follow-on uses YYMM, so `0928` becomes `2809`. Similarly, original `0430` becomes `3004`; original `0929` becomes `2909`.
- **Why it matters:** In the follow-on format, `0928` looks like month 28, which is invalid. The host can reject or fail to match the reversal for the wrong reason.
- **Easy explanation:** “The original and follow-on use different expiry formats; the generator copies the original text instead of changing its order.”

### 4. A follow-on decline case asks for a different card on step 2

**Type / count:** Confirmed transaction-data mismatch; client input also required · High · 48 cases.  
**Example:** TC-075685 — `TD-TC-075685.step2.reversal.json`.

- **Generated:** Step 2 has `<AWAITING:AccountNumber>` even though it reverses step 1. The source validator cannot establish that the account is the same as the original.
- **Should be:** Carry the original transaction’s account into the reversal and render the follow-on expiry correctly. If an issuer decline is intended, obtain an agreed simulator rule or decline setup; do not change the account only on the reversal to manufacture a decline.
- **Why it matters:** A reversal must refer to the original transaction. A different card can make it unmatched, so the result would not prove the intended issuer-decline behavior.
- **Easy explanation:** “The second step must follow up the first transaction, not switch to another card.”

### 5. “No original transaction” tests also use an invalid terminal

**Type / count:** Confirmed negative-carrier defect · High · 31 cases.  
**Example:** TC-075670 — `TD-TC-075670.json`.

- **Generated:** The “no original” time-out reversal uses a made-up Terminal Identifier; the source validator identifies its state-code portion as invalid.
- **Should be:** Use a real BUYPASS-registered terminal for the merchant. The only intentional fault should be “there is no original transaction.”
- **Why it matters:** The host could decline the unknown terminal instead of declining the missing original.
- **Easy explanation:** “The test is supposed to prove that a reversal without an original is rejected, but it also sends an invalid terminal.”

### 6. Negative tests break a second rule by accident

**Type / count:** Confirmed single-fault design defect · High · 8 cases.  
**Examples:** TC-077181 — `TD-TC-077181.json`; TC-077186 — `TD-TC-077186.json`; TC-077193 — `TD-TC-077193.json`; TC-077219 — `TD-TC-077219.json`.

- **Generated:** Several different extra faults appear:
  - TC-077181 omits Table 030 and required Credential-on-File indicators while targeting another omission.
  - TC-077186 declares S130 length `0054`; the source calculation says it should be `0201`, while the intended target is the EMV Chip Data Length.
  - TC-077193 uses Table 005 value `021` (entry mode `02`) for a magnetic-stripe scenario where the expected entry mode is `90`.
  - TC-077219 declares an empty Table 005 length while the table data is 983 characters.
- **Should be:** Make every non-target field valid for its scenario. Preserve only the one deliberate violation, and recompute all enclosing lengths.
- **Why it matters:** If a negative test has two faults, a decline cannot tell us which fault caused it.
- **Easy explanation:** “A negative test should have one broken thing. These examples have extra broken things, so the result is ambiguous.”

### 7. A chip/stripe-read request carries only a keyed expiry

**Type / count:** Confirmed credential-format defect · High · 39 cases.  
**Examples:** TC-077186 — `TD-TC-077186.json`; TC-077193 — `TD-TC-077193.json`; TC-077219 — `TD-TC-077219.json`.

- **Generated:** E12/Card Discretionary Block Data contains only four-digit values such as `0427`, `1030`, or `0530`, while the entry mode says the card was read from chip or stripe.
- **Should be:** For a read-card profile, use the test card’s Track 2 data after the `=` (expiry YYMM, service code, and discretionary data). If only a keyed expiry is available, make the entry mode keyed instead.
- **Why it matters:** The request says “card read” but supplies only the format used for a keyed card. The host may reject the credential before it reaches the named negative condition.
- **Easy explanation:** “The entry mode says the terminal read the card, but the data looks like someone typed only an expiry date.”

### 8. Totals do not reconcile to the transactions in the test

**Type / count:** Confirmed totals-data defect · High · 38 cases.  
**Examples:** TC-076596 — `TD-TC-076596.step3.totals.json`; TC-076597 — `TD-TC-076597.step3.totals.json`.

- **Generated:** Both examples send a count of `00001`, card amount `00000000`, and grand total `00000000`.
- **Should be:** Compute the totals from the actual approved steps:
  - For authorization-only followed by cancellation, the source analysis says the zero-net card bucket should not be sent; the grand total is zero.
  - For authorization-only followed by a $15.00 completion, the corresponding completion/card total and grand total should be `00001500`, not zero.
- **Why it matters:** The totals step is supposed to report the activity from that same flow. Incorrect totals make reconciliation tests meaningless.
- **Easy explanation:** “The final receipt says the transactions totalled zero even when the flow completed a $15 purchase.”

### 9. Some negative-test premises are not rules ATL105 states

**Type / count:** Confirmed test-case premise/oracle issue · High · 21 cases.  
**Examples:** TC-075650 — `TD-TC-075650.json`; TC-075751 — `TD-TC-075751.json`.

- **Generated:** The case says Payment Tender Type is sent where ATL105 forbids it and expects a decline.
- **Should be:** Point to a real ATL105 rule that prohibits the field in that context, then design the negative against that rule. The source says Payment Tender Type is a required field of Segment 108 whenever that segment is sent; it does not support this blanket “field forbidden” premise.
- **Why it matters:** A test cannot prove a rule that does not exist. The host may legitimately accept the request, making the expected decline wrong.
- **Easy explanation:** “Before asking the system to reject something, the test must show the specification actually forbids it.”

### 10. Placeholder terminal identifiers are treated as ready data

**Type / count:** Confirmed readiness/input issue · High · 1,478 cases contain the placeholder; the source also flags cases marked `ready`.  
**Example:** TC-076120 — `TD-TC-076120.json`.

- **Generated:** The terminal field contains a generated placeholder (the sample uses a placeholder-like value), not a terminal BUYPASS has assigned and configured.
- **Should be:** Obtain the merchant’s real BUYPASS terminal identifier, replace the placeholder, and recalculate Segment 100 length. Until then, cases that require the terminal must remain blocked/not ready.
- **Why it matters:** A correctly formatted but unregistered terminal can still be rejected. Such a failure would not tell us whether the transaction itself is correct.
- **Easy explanation:** “The test is trying to use a terminal that has not been set up at the host.”

### 11. A time-out reversal is sent even though step 1 is expected to receive an answer

**Type / count:** BUYPASS/SME confirmation and execution-design issue · High · 86 cases.  
**Examples:** TC-076168 — `TD-TC-076168.step2.timeout-reversal.json`; TC-075667 — `TD-TC-075667.step2.timeout-reversal.json`.

- **Generated:** Step 1 expects response code `0`, and the test harness has no fault injection/“no response” setup. The flow nevertheless sends a time-out reversal.
- **Should be:** To test a true time-out, deliberately suppress or delay the original response in the harness, expect no timely response for step 1, then send the reversal after the agreed timeout interval. If the intended behavior is different, BUYPASS/SME must confirm it.
- **Why it matters:** A time-out reversal is a response to a missing/late answer. If the test already received an approval, it is not exercising the time-out condition.
- **Easy explanation:** “The test says ‘the host did not answer,’ but the setup says the host answered successfully.”

### 12. Other field values do not match ATL105 or the declared scenario

**Type / count:** Confirmed field/profile findings · High · 3 cases.  
**Examples:** TC-076423 — `TD-TC-076423.json`; TC-077185 — `TD-TC-077185.json`.

- **Generated:** TC-076423 is a stored-credential transaction but its tables omit the required transaction-initiation indicator. TC-077185 is a magnetic-stripe scenario but uses Table 005 value `021`, whose entry mode is `02`.
- **Should be:** Add the applicable Table 049 sub-table 02 value (`C` or `M`, as approved for the flow) to the stored-credential case. For TC-077185, use entry mode `90` for the stated magnetic-stripe scenario and set the remaining capability digit according to the certified terminal.
- **Why it matters:** The request either omits required stored-credential context or describes a different card-entry method than the test title.
- **Easy explanation:** “The test data does not agree with the transaction scenario.”

### 13. Positive boundary tests do not use a valid value at the boundary

**Type / count:** Confirmed boundary-test defect · High · 2 cases.  
**Examples:** TC-077206 — `TD-TC-077206.json`; TC-077218 — `TD-TC-077218.json`.

- **Generated:** TC-077206 asks for a 36-character PIN block but contains `<AWAITING:EncryptedPINBlockData>` (the sheet measures this placeholder as 32 characters). TC-077218 claims a one-character Information Byte boundary but sends `A`, which is not an allowed code.
- **Should be:** For TC-077206, use a valid client-approved value exactly 36 characters long, or remove the positive-boundary case if no such valid value can be supplied. For TC-077218, use an allowed one-character code (`?`, `0`, or `1`); reserve `A` for an invalid-value negative.
- **Why it matters:** The first test does not reach the stated length. The second can fail because the value is invalid, not because of its length.
- **Easy explanation:** “A boundary test must use a valid value at the edge; these examples use a placeholder or an invalid value.”

### 14. Table 048 is now present, but the examples are POS rather than 3-D Secure e-commerce

**Type / count:** BUYPASS/SME scope confirmation · Medium · 8 cases.  
**Example:** TC-075618 — `TD-TC-075618.json`.

- **Generated:** Table 048 is sent with value `1` (EMV 3-D Secure 2.1) on a POS chip purchase (entry mode `05`).
- **Should be:** Confirm with BUYPASS that this is accepted and meaningful for a POS transaction. Otherwise move the test to an eligible e-commerce 3-D Secure scenario or remove/re-scope it.
- **Why it matters:** The earlier “table missing” issue may be fixed, but adding the table to an inapplicable channel does not prove 3-D Secure behavior.
- **Easy explanation:** “The table is there now, but it appears to describe online authentication while this test is an in-person chip purchase.”

### 15. AVS table is present as a placeholder, waiting for client card data

**Type / count:** Client-input blocker, not a confirmed bad value · Medium · 29 cases.  
**Examples:** TC-075699 — `TD-TC-075699.json`; TC-075657 — `TD-TC-075657.json`.

- **Generated:** Table 003 is listed, but its AVS content is awaiting the client. The cases are marked `needs_client_input`.
- **Should be:** Supply approved AVS test-card/address data, populate Table 003, and recalculate its table length and Segment 111 length. Verify the approved response oracle for the specific flow (the source identifies `4` for purchase/capture with AVS and `3` for authorization-only with AVS).
- **Why it matters:** A placeholder cannot be transmitted as real AVS data. The test is not executable until the input exists.
- **Easy explanation:** “The AVS field has been reserved, but the real test address still needs to come from the client.”

### 16. “Different terminal” tests use terminals not configured at BUYPASS

**Type / count:** BUYPASS/SME confirmation and test-data setup issue · Medium · 49 cases.  
**Examples:** TC-076167 — `TD-TC-076167.step2.reversal.json`; TC-076168 — `TD-TC-076168.step2.timeout-reversal.json`.

- **Generated:** The follow-on uses a generated terminal value that BUYPASS does not know.
- **Should be:** If the test is about a transaction from a different device, use a second real terminal registered to the same merchant. Keep all other values valid and change only the device identity. If no second terminal is configured, block the case.
- **Why it matters:** The host could reject an unknown terminal before evaluating whether a follow-on from another valid device is allowed.
- **Easy explanation:** “To test ‘wrong device,’ both devices must first be real, known devices.”

### 17. Mail/Phone Authorization Only completion code needs BUYPASS confirmation

**Type / count:** Unresolved specification/profile decision · Medium · 10 cases.  
**Example:** TC-076725 — `TD-TC-076725.step2.completion.json`.

- **Generated:** The completion sends Prompt Code `6020` (transaction type `6`, Mail/Phone Purchase).
- **Should be:** Ask BUYPASS whether a Mail/Phone Authorization Only is completed using transaction type `6` or `0`; record the approved rule and then align the data and oracle.
- **Why it matters:** The supplied ATL105 text does not settle this specific completion mapping. Guessing would risk reporting the correct flow as wrong, or vice versa.
- **Easy explanation:** “The test uses code 6, but the team needs BUYPASS to confirm that this is the right completion code.”

## Findings 18–34

### 18. Test objective says one transaction; the request sends another

**Type / count:** Confirmed test-case metadata issue · Medium · 2 cases.  
**Example:** TC-076723 — `TD-TC-076723.json`.

- **Generated:** The name and request describe Mail/Phone Authorization Only (Prompt Code transaction type `B`), but the objective says generic Authorization Only.
- **Should be:** Change the objective to “Mail/Phone Authorization Only with Segment 153 sent,” or change the case/data if generic authorization-only was truly intended.
- **Why it matters:** Coverage reports and reviewers may count this under the wrong business flow.
- **Easy explanation:** “The request does one kind of authorization, but the test objective labels it as another.”

### 19. Network-token data is synthetic and its indicator/length needs confirmation

**Type / count:** Client-data and BUYPASS/SME review; do not certify as a real token test · Medium · 65 cases.  
**Example:** TC-076658 — `TD-TC-076658.json`.

- **Generated:** Segment 153 is synthesized by the test generator; its length is `051`. The network-token input indicator is `Y` while Element 2 holds a clear card number.
- **Should be:** Obtain a real provisioned network token and merchant entitlement. Confirm with BUYPASS where the token is carried, whether the indicator should be `Y` or `N` for this request, and the correct Field Separator/length rule. Keep the case blocked until confirmed.
- **Why it matters:** A syntactically plausible made-up token does not prove that the merchant is entitled to use a real token or that the host will process it.
- **Easy explanation:** “The token looks filled in, but it was invented by the generator and has not been provisioned or verified.”

### 20. Follow-on data contains instructions instead of substituted response values

**Type / count:** Runtime-substitution evidence required · Medium · 401 cases.  
**Examples:** TC-076166 — `TD-TC-076166.step2.reversal.json`; TC-076167 — `TD-TC-076167.step2.reversal.json`.

- **Generated:** A field such as Approval Number contains text like `<ApprovalNumber from step 1 response>`.
- **Should be:** At execution, read the actual Approval Number from step 1’s response, insert it into step 2, and recalculate the affected Segment 100 length. Apply the same rule to other runtime-derived fields.
- **Why it matters:** Instruction text is not a valid transaction value. This is acceptable only if the harness reliably performs the substitution before sending; the report supplies no proof of that execution.
- **Easy explanation:** “The file tells the runner what to do, but the runner must replace the instruction with the real value before sending.”

### 21. EMV chip data is generated sample data, not a card/simulator transaction

**Type / count:** Environment/cryptographic evidence blocker · Medium · 384 cases.  
**Example:** TC-075618 — `TD-TC-075618.json`.

- **Generated:** The file contains generated sample EMV values (for example, cryptogram/ATC/unpredictable-number data) and a sample CA public-key checksum.
- **Should be:** For a real EMV-host test, use card/simulator/HSM-produced data for the approved terminal/kernel profile and verify the current CA public-key checksum. Contactless data needs an appropriate contactless kernel trace.
- **Why it matters:** A well-formed-looking tag string does not prove that its cryptogram is valid for a real card or that the host accepts it.
- **Easy explanation:** “These chip values were made up for the sample; they are not proof of a real card transaction.”

### 22. Segment 100 has values still waiting for the client

**Type / count:** Client-input blocker · Medium · 163 cases.  
**Examples:** TC-075685 — `TD-TC-075685.step2.reversal.json`; TC-077193 — `TD-TC-077193.json`.

- **Generated:** Fields in Segment 100 contain `<AWAITING:...>` placeholders, such as Account Number or Card Discretionary Block Data.
- **Should be:** Supply the approved test-card/profile value. For a follow-on, carry the correct original transaction’s values; for a read-card profile, provide the correct read-card data. Keep the case blocked until this is available.
- **Why it matters:** Placeholder text cannot establish that a real request is valid or that a flow matches its original.
- **Easy explanation:** “The request still has ‘fill this in later’ instead of a usable test value.”

### 23. Expiry format for stored credentials is not settled

**Type / count:** BUYPASS/SME confirmation required · Medium · 172 cases.  
**Examples:** TC-077181 and TC-076423 (entry mode `10`); data is in each corresponding TD file.

- **Generated:** Stored-credential cases contain four-digit expiry values such as `1131` or `0929`.
- **Should be:** Confirm the required format for entry mode `10` with BUYPASS. The source sheet does not establish that these values are wrong, so do not blanket-convert them based on the keyed/manual rule.
- **Why it matters:** Applying the wrong format conversion could introduce a new defect.
- **Easy explanation:** “We know the format for some other entry modes, but need BUYPASS to confirm the stored-credential format.”

### 24. Other behaviors need clarification before changing the test

**Type / count:** BUYPASS/SME review queue · Medium · 15 cases.  
**Examples:** TC-077181 — `TD-TC-077181.json`; TC-076597 — `TD-TC-076597.step2.completion.json`.

- **Generated:** TC-077181 claims Segment 123 is required, but the request uses a card number without token data. TC-076597’s completion has no Segment 130 EMV data.
- **Should be:** Confirm whether Segment 123 is required for the first scenario and whether EMV data is required on the completion. ATL105 does not establish the latter from the cited reversal rule.
- **Why it matters:** A negative test may be based on a rule that does not apply; a completion may be correct as-is. The evidence is insufficient to call either one a definite defect.
- **Easy explanation:** “These are questions for the rule owner, not safe places for the generator to guess.”

### 25. Expected response is missing or accepts multiple outcomes

**Type / count:** Confirmed test-oracle quality issue · Medium · 256 cases.  
**Examples:** TC-076596 has a null expected response for a step; TC-075667 accepts response codes `0` or `2`.

- **Generated:** Some steps have no expected Response Code (`null`); others accept multiple codes without explaining when each is valid.
- **Should be:** BA/SME must specify the one expected code for that transaction/profile, based on approved BUYPASS behavior. If multiple outcomes are truly valid, document the conditions and assert the corresponding branch explicitly.
- **Why it matters:** If the oracle is blank or too broad, a wrong response may still be counted as a pass.
- **Easy explanation:** “The test needs to say exactly what answer it expects, not ‘anything in this list’ without a reason.”

### 26. Totals request contains invented device-version values

**Type / count:** Client/device configuration blocker · Medium · 84 cases.  
**Example:** TC-076596 — `TD-TC-076596.step3.totals.json`.

- **Generated:** Hardware/software/firmware version fields contain generated random-looking strings.
- **Should be:** Use the actual version values of the certified terminal/device running the test.
- **Why it matters:** Totals data is supposed to identify the real device. Invented versions do not provide reliable operational evidence.
- **Easy explanation:** “The Totals request reports device versions that do not belong to the device being tested.”

### 27. Table 001 (and other Segment 111 data) is awaiting input; lengths are not final

**Type / count:** Client-input and length-recalculation blocker · Medium · 333 cases.  
**Example:** TC-075601 — `TD-TC-075601.json`.

- **Generated:** Table 001 is present as an awaited client value. The current Segment 111 length (shown as `045` in the source example) counts only the indicator, not the final table value.
- **Should be:** Insert the approved table value, calculate its exact table length, then recalculate Segment 111 length. Do not send the placeholder or treat the current length as final.
- **Why it matters:** Once the client value is added, the payload length changes; a stale length can make the request malformed.
- **Easy explanation:** “The data is still missing, so the recorded segment length is only a temporary number.”

### 28. Two cases send effectively the same request

**Type / count:** BA/SME decision whether redundant or intentionally device/response-specific · Medium · 124 cases.  
**Example:** TC-075810 compared with TC-075801; `TD-TC-075810.json` vs `TD-TC-075801.json`.

- **Generated:** Apart from Sequence Number, the requests are the same and both expect approval code `0`.
- **Should be:** Confirm what business/device behavior is meant to differ. If there is no meaningful difference, remove the duplicate; otherwise represent the difference in the request, terminal setup, or explicit response-side condition.
- **Why it matters:** Duplicate payloads do not broaden request coverage just because they have different test IDs.
- **Easy explanation:** “Two test names look different, but the host receives essentially the same transaction.”

### 29. A decline test has no decline trigger

**Type / count:** Client/issuer-input blocker and request/oracle mismatch · Medium · 21 cases.  
**Example:** TC-075855 compared with TC-075853; `TD-TC-075855.json` vs `TD-TC-075853.json`.

- **Generated:** The request is the same as its paired control apart from Sequence Number, while the paired cases expect different outcomes. The decline trigger is still listed as an open input.
- **Should be:** Supply a BUYPASS-approved decline card, issuer profile, or simulator rule that makes the request meaningfully trigger the decline. If no trigger can be supplied, do not claim the case proves decline behavior.
- **Why it matters:** The same business request cannot reliably prove both approval and decline unless there is a documented difference in issuer/configuration or execution setup.
- **Easy explanation:** “The test expects a decline, but it sends the same transaction as the approval test and has no decline setup.”

### 30. Authorization Only bucket in Totals needs BUYPASS confirmation

**Type / count:** BUYPASS/SME totals-rule confirmation · Medium · 20 cases.  
**Example:** TC-076597 — `TD-TC-076597.step3.totals.json`.

- **Generated:** The totals do not show an AO (Authorization Only) bucket after an Authorization Only is completed.
- **Should be:** Confirm whether BUYPASS expects the AO bucket to remain, clear, or otherwise be represented after completion. Do not invent a bucket amount/count.
- **Why it matters:** Totals treatment depends on the host’s lifecycle/accounting rule; the current evidence does not settle the expected representation.
- **Easy explanation:** “We need BUYPASS to tell us how an authorization appears in totals after it has been completed.”

### 31. Totals after a merchandise return have an unresolved sign convention

**Type / count:** BUYPASS/SME totals-rule confirmation · Medium · 8 cases.  
**Example:** TC-076780 — `TD-TC-076780.step2.totals.json`.

- **Generated:** After a return, the totals file sends count `00001`, amount `00000000`, and grand total `00000000`.
- **Should be:** Confirm how BUYPASS represents the net negative amount in Totals. ATL105 does not specify a sign representation in the cited field; use the approved host convention once supplied.
- **Why it matters:** We cannot safely choose a negative/positive encoding by assumption. But a zero total also does not reconcile to a nonzero return.
- **Easy explanation:** “The return changes the net amount, but the test sends zero; BUYPASS must confirm how to encode that net result.”

### 32. A host test case has no test-data file

**Type / count:** Blocked/incomplete test-data artifact · Medium · 2 cases.  
**Example:** TC-077179 has `test_data_file = null` and is marked `blocked_no_test_data`.

- **Generated:** The case says it will send an EMV Financial Transaction Request with Segment 100 omitted, but there is no TD file.
- **Should be:** Generate a request fixture that omits only Segment 100 while keeping all other required setup valid, once the needed inputs are available. Keep it excluded from execution until then.
- **Why it matters:** A case with no request data cannot be run or used as coverage.
- **Easy explanation:** “The test describes a request but the actual request file was never created.”

### 33. Fleet data appears in a Mastercard Credit request

**Type / count:** Program-applicability confirmation · Medium · 2 cases.  
**Example:** TC-077203 — `TD-TC-077203.json`.

- **Generated:** The request includes Fleet Data Segment 101 in a Mastercard Credit/Petroleum case (card type `020`).
- **Should be:** Confirm with BUYPASS whether this Mastercard Credit profile legitimately uses Segment 101. If not, remove it from this fixture or move the test to the applicable fleet program.
- **Why it matters:** The test may contain a segment meant for another card program. If so, any host rejection could be caused by the extra segment, not the character-type condition named by the case.
- **Easy explanation:** “The test is for Mastercard Credit but also includes fleet-only information; the product owner must confirm whether that combination is allowed.”

### 34. ATL105 citations are wrong, incomplete, or not actually ATL105 text

**Type / count:** Confirmed citation/traceability quality issue · Low · 831 cases.  
**Examples:** TC-076166 and TC-076167; citations are in the test-case records, not the TD request files.

- **Generated:** Examples cite the right quote on the wrong page, use planning text as if it were ATL105, quote text that does not appear verbatim, or cite a rule from an unrelated context.
- **Should be:** Verify every cited statement against ATL105 2026-4, correct the page and context, and quote the specification accurately. Keep generator notes clearly labeled as notes, not specification quotations.
- **Why it matters:** Developers and BAs cannot validate a rule if the cited authority cannot be found. A wrong citation can also make a correct test look incorrect—or support a bad test premise.
- **Easy explanation:** “The test’s reference is its evidence. If the page or quote is wrong, the team cannot tell whether the test is justified.”

## Meeting-ready summary

> “The 20-11 Mastercard Credit export is parseable, but it is not clean execution evidence. Some tests claim fields that their request does not send; some negatives have additional unrelated faults; some follow-on values, totals, or response expectations are wrong or incomplete. Other cases are correctly marked as waiting for client data, but must stay blocked. A separate set needs a BUYPASS/SME decision rather than a guessed correction. We should fix confirmed generator/data/oracle defects, obtain the approved inputs and decisions, regenerate the full affected populations, then rerun the full validation before calling the suite ready.”

## Revalidation checklist

- For every “with field/value” positive test, verify that the final outgoing request actually contains the stated field/value.
- For every negative test, verify all other fields and framing are valid and only the named rule is broken.
- For linked transactions, verify account, expiry format, approval/reference values, amount, terminal, and response state are bound to the correct earlier step.
- Calculate totals from the approved transaction history, not from static default values.
- Do not mark placeholders, awaiting data, generated sample tokens, or unverified EMV cryptograms as executable client/host evidence.
- Resolve each BUYPASS/SME item in writing before changing its expected value.
- Require a specific, justified response oracle for each step.
- Recalculate table, segment, and enclosing lengths after final client or runtime values are inserted.
- Re-run every finding across the regenerated full case population; verify zero confirmed defects remain in cases marked ready.

