# Run Set 24-11-2026: Defect Sheet (Mastercard Credit, ATL105 2026-4)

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

Test cases

</td>
<td align="left" valign="top">

`run_set_24_nov\test_cases\test_cases.jsonl` (973 TCs)

</td>
</tr>
<tr>
<td align="left" valign="top">

Test data

</td>
<td align="left" valign="top">

`run_set_24_nov\test_data` (1,522 files)

</td>
</tr>
<tr>
<td align="left" valign="top">

Specification

</td>
<td align="left" valign="top">

BUYPASS Platform ATL105 Message Format Specifications **2026-4**

</td>
</tr>
<tr>
<td align="left" valign="top">

Build

</td>
<td align="left" valign="top">

`mastercard-credit-generated-491d46d2cd`

</td>
</tr>
<tr>
<td align="left" valign="top">

Detailed report

</td>
<td align="left" valign="top">

[Run_Set_24_Nov_ATL105_TD_TC_Validation_Report.md](./Run_Set_24_Nov_ATL105_TD_TC_Validation_Report.md)

</td>
</tr>
</tbody>
</table>

**How to read the example test data:** a test-data file is the request message sent to BUYPASS. It is built from **segments** (numbered blocks such as **Segment 100** Standard Message, **Segment 111** Variable Information and **Segment 130** EMV chip data). **Segment 111** holds small **tables**. Each table has a **Table ID** (`VariableInformationIndicator`), a **Length** (`VariableInformationLength`) and the **Data** (`VariableInformation`).

**What the row groups mean:**

<table>
<thead>
<tr>
<th align="left" valign="top">Rows</th>
<th align="left" valign="top">Group</th>
<th align="left" valign="top">Who acts</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

1-5

</td>
<td align="left" valign="top">

**Test data defects**: the message itself breaks the spec

</td>
<td align="left" valign="top">

Generator team fixes the test data

</td>
</tr>
<tr>
<td align="left" valign="top">

6-10

</td>
<td align="left" valign="top">

**Test design / labelling defects**: the test case is built or labelled wrongly

</td>
<td align="left" valign="top">

Generator team fixes the test case

</td>
</tr>
<tr>
<td align="left" valign="top">

11-14

</td>
<td align="left" valign="top">

**Coverage gaps**: spec scenarios or rules that are not tested

</td>
<td align="left" valign="top">

Generator team adds TCs, or SME records an exclusion

</td>
</tr>
<tr>
<td align="left" valign="top">

15-20

</td>
<td align="left" valign="top">

**Open items**: cannot be decided from the spec alone, or waiting for client values

</td>
<td align="left" valign="top">

SME / client

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**Validator (framework) defects**: the checking tool wrongly flagged correct data

</td>
<td align="left" valign="top">

Framework owners (no test-data change)

</td>
</tr>
</tbody>
</table>

**Coverage of the main report:** every section of [Run_Set_24_Nov_ATL105_TD_TC_Validation_Report.md](./Run_Set_24_Nov_ATL105_TD_TC_Validation_Report.md) has a row here.

<table>
<thead>
<tr>
<th align="left" valign="top">Main report section</th>
<th align="left" valign="top">Sheet row(s)</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

§1 Bottom line: execution readiness

</td>
<td align="left" valign="top">

20

</td>
</tr>
<tr>
<td align="left" valign="top">

§2 Package integrity and TC ↔ TD alignment

</td>
<td align="left" valign="top">

No defect: all checks passed (all 1,522 files present, no orphans, legs = steps, sidecars present, TD = TC request apart from documented placeholders)

</td>
</tr>
<tr>
<td align="left" valign="top">

§3 D-01 to D-05

</td>
<td align="left" valign="top">

1, 2, 3, 4, 5

</td>
</tr>
<tr>
<td align="left" valign="top">

§4.1 Negatives with no violation (TC-000950, 963, 972)

</td>
<td align="left" valign="top">

6, 7

</td>
</tr>
<tr>
<td align="left" valign="top">

§4.2 TC-000971 spec conflict; "Prompt Code" labels; TC-000958 page

</td>
<td align="left" valign="top">

8, 9

</td>
</tr>
<tr>
<td align="left" valign="top">

§4.3 Negatives breaking more than one rule

</td>
<td align="left" valign="top">

10 (TC-000971 also in 8)

</td>
</tr>
<tr>
<td align="left" valign="top">

§5 G-01, G-02, G-03, G-04

</td>
<td align="left" valign="top">

11, 12, 13, 14

</td>
</tr>
<tr>
<td align="left" valign="top">

§6 R-01, R-02, R-03, R-04, R-05

</td>
<td align="left" valign="top">

15, 16, 17, 18, 19

</td>
</tr>
<tr>
<td align="left" valign="top">

§7 Validator false positives

</td>
<td align="left" valign="top">

21

</td>
</tr>
</tbody>
</table>

## Defect table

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

**21 TCs**<br>TC-000052 → TD-TC-000052.json<br>TC-000053 → TD-TC-000053.json<br>TC-000106 → TD-TC-000106.json<br>TC-000107 → TD-TC-000107.json<br>TC-000156 → TD-TC-000156.json<br>TC-000201 → TD-TC-000201.json<br>TC-000246 → TD-TC-000246.json<br>TC-000247 → TD-TC-000247.json<br>TC-000298 → TD-TC-000298.json<br>TC-000299 → TD-TC-000299.json<br>TC-000344 → TD-TC-000344.json<br>TC-000389 → TD-TC-000389.json<br>TC-000597 → TD-TC-000597.json<br>TC-000598 → TD-TC-000598.json<br>TC-000599 → TD-TC-000599.json<br>TC-000600 → TD-TC-000600.json<br>TC-000601 → TD-TC-000601.json<br>TC-000602 → TD-TC-000602.json<br>TC-000603 → TD-TC-000603.json<br>TC-000604 → TD-TC-000604.json<br>TC-000605 → TD-TC-000605.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(invalid placeholder value)

</td>
<td align="left" valign="top">

**AVS (Address Verification Service) data in Table 003 is only 1 character long.**<br><br>These TCs send the cardholder's address for AVS checking. The client has not supplied the real address yet, so the generator put in a **placeholder** (a temporary value).<br><br>The placeholder is a single letter (`N`, `X`, `G` or `V`), which does not fit the spec layout. **Appendix I-5, "AVS Information"** (p.554) says the data must be:<br>• the first **9 characters** = **ZIP Code** (5 digits + 4 spaces) or **ZIP+4** (9 digits), then<br>• **0-20 characters** of street address (max length **29**).<br><br>The producer's own `DELIVERY_CONTRACT.md` says a placeholder must follow *"the element's own layout"*. A 1-character value breaks that, so as sent the message is **not valid ATL105**.<br><br>**Fix:** use a layout-valid placeholder (e.g. `30301    123 MAIN ST`), then recalculate the **Table 003 Length** and the **Segment 111 Length**.

</td>
<td align="left" valign="top">

**Test case:** **TC-000052** (BR1_TS1_TC58)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture sending avs = true (AVS or NVS or Both Information returned) → approved"*<br>**Goal:** a chip purchase that sends AVS data; the response should return the AVS result.<br>**File:** `TD-TC-000052.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130). ✅<br><br>**Step 2: Segment 100 (Standard Message).** **Prompt Code** = `0` (Purchase) + `020` (Credit); **Account Number** = `5158644613167836` (Mastercard); **Nonfuel Amount** = `1500` ($15.00); **Partial Approval Indicator** = `1`. ✅<br><br>**Step 3: Segment 111 (Variable Information), Length `049`, with 4 tables:**<br>• Table `005` **POS Entry Mode** = `051` → chip read, PIN capable ✅<br>• Table `031` **Terminal Capability** = `12` ✅<br>• Table `030` = `0100000004` ✅<br>• Table **`003` AVS**: Length = **`001`**, Data = **`N`** ❌<br><br>**Step 4: Segment 130 (EMV chip data).** Chip data, length 147, plus `001`/`006`/`EMVYES`. ✅<br><br>**Step 5: What is wrong.** The AVS data is **`N`**, 1 character. The spec needs at least a **9-character ZIP** first, e.g. `30301    ` (5 digits + 4 spaces). The sidecar `TD-TC-000052.meta.json` marks this value as **`awaiting_client_value`**: it is a placeholder for the client's AVS test card. A placeholder is allowed, but it must still be in the right format.<br><br>**Step 6: Corrected version.** Table 003 → Length **`009`**, Data **`30301    `** (or ZIP + street). **Segment 111 Length** goes from `049` to **`057`** (8 more characters).

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**8 TCs**<br>TC-000003 → TD-TC-000003.json<br>TC-000056 → TD-TC-000056.json<br>TC-000112 → TD-TC-000112.json<br>TC-000160 → TD-TC-000160.json<br>TC-000204 → TD-TC-000204.json<br>TC-000250 → TD-TC-000250.json<br>TC-000304 → TD-TC-000304.json<br>TC-000349 → TD-TC-000349.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(invalid placeholder value)

</td>
<td align="left" valign="top">

**Currency Code in Table 006 is 1 character instead of 3 digits.**<br><br>These TCs test sending the **Currency Code** (the country currency of the transaction). The generator left it as a client placeholder and filled it with a single character (`F`, `2`, `U` or `Y`).<br><br>**Appendix I-6, "Currency Code Information"** (p.555) says:<br>• Table Data is **numeric (n)**,<br>• **fixed length 3**,<br>• **default value `840`** (United States dollar).<br><br>So the value must be exactly 3 digits. The generator's own note claims *"the layout gives no single spec value"*, but the spec gives a default of **`840`**, so this did not need to wait for the client.<br><br>**Fix:** send **`840`** with **Length `003`**, then recalculate the **Segment 111 Length**.

</td>
<td align="left" valign="top">

**Test case:** **TC-000003** (BR1_TS1_TC9)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture with Currency Code Information → approved"*<br>**Goal:** a **happy-path** (positive) chip purchase that also sends the Currency Code; it should be **approved**.<br>**File:** `TD-TC-000003.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03`. ✅<br><br>**Step 2: Segment 100 (Standard Message).** **Prompt Code** = `0` + `020` (Purchase, Credit); **Account Number** = `5158644613167836`; **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `000031`. ✅<br><br>**Step 3: Segment 111 (Variable Information), Length `049`, with 4 tables:**<br>• Table `005` **POS Entry Mode** = `051` (chip read) ✅<br>• Table `031` **Terminal Capability** = `12` ✅<br>• Table `030` = `0100000004` ✅<br>• Table **`006` Currency Code**: Length = **`001`**, Data = **`F`** ❌<br><br>**Step 4: Segment 130 (EMV chip data).** Present and complete. ✅ The chip data itself already contains currency **`0840`** (EMV tag `5F2A`), so the chip says US dollars while Table 006 says `F`.<br><br>**Step 5: What is wrong.** **`F`** is a letter, and only 1 character. The spec needs **3 digits**. A happy-path test that should be *approved* will instead be **rejected for a format error**, so the test fails for the wrong reason.<br><br>**Step 6: Corrected version.** Table 006 → Length **`003`**, Data **`840`**. **Segment 111 Length** goes from `049` to **`051`** (2 more characters). The value now also matches the chip's currency `0840`.

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**2 TCs**<br>TC-000345 → TD-TC-000345.json<br>TC-000346 → TD-TC-000346.json

</td>
<td align="left" valign="top">

**Test data defect**<br>(invalid placeholder value)

</td>
<td align="left" valign="top">

**Card Verification code (CVC2) in Table 004 is a letter instead of 3 digits.**<br><br>These TCs send the **CVC2**, the 3-digit security code printed on the back of a Mastercard. The client has not supplied the test card's real code, so the generator put in the placeholder **`R`**.<br><br>**Appendix I-5, "Card Verification Information"** (p.554) says:<br>• Table Data is **numeric (n)**, max length 4,<br>• **MasterCard: 3 bytes**.<br><br>A letter of length 1 is neither numeric nor 3 long. Under the **DELIVERY_CONTRACT**, placeholders must keep the element's layout, so this breaks it.<br><br>**Fix:** use a 3-digit placeholder (e.g. `123`) with **Length `003`**, then recalculate the **Segment 111 Length**.

</td>
<td align="left" valign="top">

**Test case:** **TC-000345** (BR1_TS7_TC46)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Credential on File Purchase/Capture with CVV Information (match), result returned → approved"*<br>**Goal:** a **Credential on File** purchase (card details stored by the merchant) that sends the CVC2. The code should **match** and the purchase should be **approved**.<br>**File:** `TD-TC-000345.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `Financial Transaction Request` (not EMV, because no chip is read for a stored card), **Number of Segments** = `02` (Segments 100, 111). ✅<br><br>**Step 2: Segment 100.** **Prompt Code** = `0` + `020` (Purchase, Credit); **Account Number** = `5161527891760486`; **Card Discretionary Block Data** = `0929` (expiry Sep 2029, MMYY); **Nonfuel Amount** = `1500`. ✅<br><br>**Step 3: Segment 111, Length `085`, with 7 tables:**<br>• `005` **POS Entry Mode** = `101` → **10** = Credential on File ✅<br>• `031` = `12`, `030` = `0100100004` ✅<br>• `032` POS Additional Data = `08001C`, `049` = `021C` (**C** = customer-initiated), `056` = `0904C101` (Mastercard stored-credential category) ✅<br>• Table **`004` Card Verification**: Length **`001`**, Data **`R`** ❌<br><br>**Step 4: What is wrong.** The CVC2 is **`R`**, a single letter. A Mastercard CVC2 is **3 digits**. The sidecar marks it `awaiting_client_value` (*"the card verification code printed on the client's test card"*), but even a placeholder must be 3 digits.<br><br>**Step 5: Effect.** A test meant to show a CVC2 **match → approved** will fail the format check before any match is tried.<br><br>**Step 6: Corrected version.** Table 004 → Length **`003`**, Data **`123`** (to be replaced with the client card's real code). **Segment 111 Length** goes from `085` to **`087`**.

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**10 TCs** (2-step Petroleum flows)<br>TC-000860 → TD-TC-000860.step1.auth-only.json, **TD-TC-000860.step2.cancellation.json**<br>TC-000861 → step1.auth-only, **step2.split-tender**<br>TC-000871 → step1.auth-only, **step2.cancellation**<br>TC-000872 → step1.auth-only, **step2.split-tender**<br>TC-000886 → step1.auth-only, **step2.cancellation**<br>TC-000887 → step1.auth-only, **step2.split-tender**<br>TC-000895 → step1.auth-only, **step2.cancellation**<br>TC-000896 → step1.auth-only, **step2.split-tender**<br>TC-000904 → step1.auth-only, **step2.cancellation**<br>TC-000905 → step1.auth-only, **step2.split-tender**<br>(defect is in the **step 2** file)

</td>
<td align="left" valign="top">

**Test data defect**<br>(wrong value format)

</td>
<td align="left" valign="top">

**Unit Price in Product Code Segment 102 is `750`, which means 7 decimal places.**<br><br>Petroleum transactions send **Segment 102 (Product Code Data)**, which describes what was bought: product, quantity, **Unit Price** and amount.<br><br>**Element 107 Unit Price** (Ch. 13, p.13-81) is unusual: **the first digit tells how many decimal places follow**, with a **maximum of 3**. For example `21500` = 2 decimals → `15.00`.<br><br>In the **step 2** leg the Unit Price is **`750`**. The first digit `7` says "7 decimal places", which is **not allowed** (max 3) and is also impossible because only 2 digits follow. The step 1 leg of the same TC correctly uses `21500`, so the generator forgot the decimal digit when it rebuilt the product line for step 2.<br><br>The **Product Amount** (`750` = $7.50) correctly equals the step 2 **Nonfuel Amount** (`750`).<br><br>**Fix:** step 2 Unit Price **`2750`** (= 7.50), and recalculate the Segment 102 Length.

</td>
<td align="left" valign="top">

**Test case:** **TC-000860** (BR1_TS173_TC7)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum CAT EMV Contact Chip Authorization Only, then Cancellation (partially approved, then Cancellation for the approved amount) → approved"*<br>**Goal:** at a fuel pump (**CAT** = customer-activated terminal), the card is pre-authorized for $15.00, the issuer **partially approves** $7.50, and the pump then sends a **Cancellation** for the approved $7.50.<br><br>**Step 1 file: `TD-TC-000860.step1.auth-only.json`** (EMV Financial Transaction Request, 4 segments)<br>• **Prompt Code** `5` + `020` (Authorization Only, Credit), **Pump** `01`, **Nonfuel Amount** `1500` ✅<br>• **Segment 102:** Product `400`, Unit `U`, Qty `01`, **Unit Price `21500`** (2 decimals → 15.00), **Product Amount `1500`** ✅<br>• Segment 111 (entry mode `051`, chip) and Segment 130 (chip data) ✅<br><br>**Step 2 file: `TD-TC-000860.step2.cancellation.json`** (Financial Transaction Request, 3 segments)<br>• **Prompt Code** `S` + `020` (Cancellation), **Approval Number** `G18C9U` (from step 1), **Nonfuel Amount** `750` ($7.50) ✅<br>• **Segment 102:** Product `400`, Unit `U`, Qty `01`, **Unit Price `750`** ❌, Product Amount `750` ✅<br><br>**What is wrong.** Unit Price **`750`** → first digit **7** = 7 decimal places. **Element 107** allows at most **3**, so the value is invalid. It should follow the step 1 style: **`2750`** → 2 decimals → **7.50**.<br><br>**Corrected version.** Step 2 Segment 102 → **Unit Price `2750`**; **Segment 102 Length** goes from `026` to **`027`**.

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**5 TCs** (2-step flows, manual / fallback-to-manual)<br>TC-000523 → TD-TC-000523.step1.auth-only.json, **step2.completion.json**<br>TC-000542 → step1.auth-only, **step2.completion**<br>TC-000562 → step1.auth-only, **step2.completion**<br>TC-000595 → step1.moto-auth-only, **step2.completion**<br>TC-000625 → step1.moto-auth-only, **step2.completion**

</td>
<td align="left" valign="top">

**Test data defect**<br>(wrong value on follow-on leg)

</td>
<td align="left" valign="top">

**Follow-on leg changes the expiry date from MMYY to YYMM.**<br><br>For a **manually entered (keyed)** card, **Element 12** (Card Discretionary Block Data, p.13-32) says: *"the expiration date is in **MMYY** format"*. Element 12 also says a follow-on should send *"the Expiration Date corresponding to the original PAN"*, i.e. the same expiry as the original transaction.<br><br>In these 5 TCs, step 1 sends the expiry correctly as **MMYY** (e.g. `0530` = May 2030). Step 2 sends the **same date flipped to YYMM** (`3005`). Read as MMYY, as the entry mode requires, `3005` means **month 30**, which is invalid.<br><br>The generator does this correctly elsewhere: in **159 other** manual / COF follow-ons the expiry is carried over unchanged. Only these 5 flip it. (6 other flows legitimately change the expiry because step 2 uses a **second card**, e.g. split tender.)<br><br>**Fix:** copy the step 1 expiry unchanged into step 2.

</td>
<td align="left" valign="top">

**Test case:** **TC-000523** (BR1_TS15_TC18)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Authorization Only, then Purchase/Capture (card issuer declines) → declined"*<br>**Goal:** a keyed **Authorization Only**, followed by a **Purchase/Capture** of it, which the **issuer declines**. The decline must come from the issuer, not from a format error.<br><br>**Step 1 file: `TD-TC-000523.step1.auth-only.json`** (Financial Transaction Request)<br>• **Prompt Code** `3` + `020` (Authorization Only, Credit) ✅<br>• **Account Number** `5194090798640542` ✅<br>• **Card Discretionary Block Data = `0530`** → MMYY → **May 2030** ✅<br>• Segment 111: entry mode **`011`** (keyed) ✅<br><br>**Step 2 file: `TD-TC-000523.step2.completion.json`**<br>• **Prompt Code** `0` + `020`, **Approval Number** `DN1HOC` (from step 1), same Account Number ✅<br>• **Card Discretionary Block Data = `3005`** ❌<br>• Segment 111: entry mode still **`011`** (keyed) ✅<br><br>**What is wrong.** Because the entry mode is still keyed (`01`), the expiry must be MMYY. **`3005`** read as MMYY is **month 30**, which is invalid. It is the same May 2030 date, written the wrong way round. The host may decline for a **bad expiry** instead of the intended **issuer decline**, so the test can't prove what it claims.<br><br>**Corrected version.** Step 2 → **Card Discretionary Block Data `0530`** (same as step 1).

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**1 TC**<br>TC-000950 → TD-TC-000950.json

</td>
<td align="left" valign="top">

**Test design defect**<br>(negative test with no real violation)

</td>
<td align="left" valign="top">

**Segment 123 (token data) is "omitted", but this purchase has no token, so nothing is broken.**<br><br>**Segment 123, NFC Payment Tokenization Data** (§12.19, p.12-50) is required only on *"transactions **involving tokenized data**"* (Mastercard Token, DSRP or Visa TAVV). A **token** is a stand-in card number, such as one from a phone wallet.<br><br>This TC uses a **real card number** with no token. Segment 123 is therefore **not needed**, and leaving it out is correct. The message is valid and practically the same as the happy-path **TC-000001**, which expects approval.<br><br>The page the TC cites, **p.688**, is the **Appendix O token glossary**, which doesn't require Segment 123.<br><br>**Effect:** the TC expects **declined**, but the host should **approve**, so the test will report a false failure.<br><br>**Fix:** use a real Mastercard **token** + token data and then omit Segment 123, or delete the TC.

</td>
<td align="left" valign="top">

**Test case:** **TC-000950** (BR1_TS1_TC5)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture NFC Payment Tokenization Data Segment omitted where requires it → declined"*<br>**Goal:** leave out **Segment 123** where it is required, and expect a **decline**.<br>**File:** `TD-TC-000950.json`, status `requires_review`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, **Number of Segments** = `03` (Segments 100, 111, 130). ✅<br><br>**Step 2: Segment 100.** **Prompt Code** `0` + `020` (Purchase, Credit); **Account Number** = **`5158644613167836`**, a **normal Mastercard number, not a token**; **Nonfuel Amount** `1500`. ✅<br><br>**Step 3: Segment 111.** Entry mode **`051`** (card **inserted into the chip reader**), `031` = `12`, `030` = `0100000004`. ✅<br><br>**Step 4: Segment 130.** Full chip data. ✅ No **Mastercard Token / DSRP** data anywhere.<br><br>**Step 5: Segment 123.** Not sent. That is **correct**, because there is no token.<br><br>**Step 6: Conclusion.** Every part of this message is valid; it matches **TC-000001** (a happy-path purchase expecting approval). No rule is broken, so the expected **"declined"** is wrong.

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**2 TCs**<br>TC-000963 → TD-TC-000963.json<br>TC-000972 → TD-TC-000972.json

</td>
<td align="left" valign="top">

**Test design defect**<br>(negative test with no real violation)

</td>
<td align="left" valign="top">

**Segment 130 (EMV chip data) is "omitted" from transactions that never use the chip.**<br><br>**Segment 130** is required in an **EMV Financial Transaction Request**, the message sent when the **chip is read** (§11.8.1, p.11-43). These two TCs are **not chip reads**:<br>• **TC-000963 = Chip Fallback.** The chip could not be read, so the card was processed **without the chip** (§10.14.4, p.10-83). Entry mode `79`.<br>• **TC-000972 = Magnetic Stripe swipe.** The card was swiped, entry mode `90`.<br><br>Without a chip read there is **no chip data**, so both are sent as a plain **Financial Transaction Request**, which **never contains Segment 130** (§11.1, Ch. 12 table p.12-2). Leaving it out is **correct**.<br><br>The cited pages don't support the TCs either: **p.162** (963) defines fallback, and **p.142** (972) is about payment tokens.<br><br>**Effect:** both expect **declined**, but the host should **approve**, so both give false failures.<br><br>**Fix:** delete both. "Segment 130 missing" is correctly covered by **TC-000958** (an EMV chip request without Segment 130).

</td>
<td align="left" valign="top">

**Test case:** **TC-000963** (BR1_TS6_TC1)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** leave out **Segment 130** where it is required, and expect a **decline**.<br>**File:** `TD-TC-000963.json`, status `requires_review`<br><br>**Step 1: Message type.** **`Financial Transaction Request`** (the **non-chip** message), **Number of Segments** = `02` (Segments 100, 111). ✅<br><br>**Step 2: Segment 100.** **Prompt Code** `0` + `020` (Purchase, Credit); **Account Number** `5198296970195595`; **Card Discretionary Block Data** = **`1229`** (expiry only, Dec 2029); **Nonfuel Amount** `1500`. ✅<br><br>**Step 3: Segment 111.** Entry mode **`791`** → **79** = *chip fallback to manual*, `1` = PIN capable; `031` = `12`. ✅<br><br>**Step 4: Segment 130.** Not sent. **Correct**, because the chip was not used, so there is no chip data, and the non-chip message has no place for Segment 130.<br><br>**Step 5: Conclusion.** This is a valid fallback message, the same as the happy-path fallback **TC-000248**. No rule is broken.<br><br>**Same pattern in TC-000972** (`TD-TC-000972.json`): a magnetic-stripe swipe, entry mode **`901`**, full track data `300510138259706`, Financial Transaction Request, no Segment 130. That is also valid.

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**1 TC**<br>TC-000971 → TD-TC-000971.json

</td>
<td align="left" valign="top">

**Test design defect**<br>(spec conflict + more than one violation)

</td>
<td align="left" valign="top">

**Loyalty Segment 108 is placed inside an EMV chip purchase message, where the spec doesn't clearly allow it.**<br><br>The TC wants to test that **Loyalty Track 2 Data** one character over its maximum (**38**) is declined. To do that, it puts **Segment 108 (Loyalty Card Data)** into an **EMV Financial Transaction Request**.<br><br>**The spec disagrees with itself:**<br>• The **Ch. 12 summary table** (p.12-2) ticks 108 for the EMV request.<br>• The **Ch. 11 message layouts** do not list 108 for the EMV request (§11.8.1, p.11-43/44) or the normal request (§11.1). It appears only in the **Loyalty Card Transaction Request** (§11.2, p.11-12), where it is **Required**.<br>• Ch. 12 itself says to refer to Ch. 11 for specific message contents.<br><br>The segment also has **other problems**: **Segment Type is blank** (should be `108`) and **Loyalty Program ID is blank** (it is **Required**, §12.7).<br><br>**Effect:** if the host declines, it could be because of the segment placement or the blank fields, not the length under test.<br><br>**Fix:** move the test into a **Loyalty Card Transaction Request** (§11.2), fill Segment Type `108` and a Program ID, and raise the spec conflict with BUYPASS.

</td>
<td align="left" valign="top">

**Test case:** **TC-000971** (BR1_TS148_TC1)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit SAMPLE Petroleum POS EMV Contactless Chip Purchase/Capture Loyalty Track 2 Data one byte over its documented maximum length (38) → declined"*<br>**Goal:** send **Loyalty Track 2 Data** of **39** characters (1 over the max of 38) and expect a **decline**.<br>**File:** `TD-TC-000971.json`, status `needs_client_input`<br><br>**Step 1: Message type.** **`EMV Financial Transaction Request`**, **Number of Segments** = `04` (100, **108**, 111, 130). ⚠️ (108 placement is in conflict)<br><br>**Step 2: Segment 100.** **Prompt Code** `0` + `020`; **Account Number** `5178687841566796`; **Nonfuel Amount** `1500`; terminal `KC47645707001`. ✅<br><br>**Step 3: Segment 108 (Loyalty Card Data), Length `060`:**<br>• **Segment Type = blank** ❌ (must be `108`)<br>• **Loyalty Program ID = blank** ❌ (Required)<br>• all other loyalty fields blank<br>• **Loyalty Track 2 Data = `AAAA…A` (39 characters)** ✅ *this is the intended violation*<br><br>**Step 4: Segment 111 and 130.** Entry mode **`071`** (contactless chip) with full chip data. ✅<br><br>**Step 5: Conclusion.** The message breaks **3 things**: the segment placement is in doubt, the Segment Type is blank and the Program ID is blank, in addition to the length under test. A decline can't be traced to the length rule.

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**4 TCs**<br>TC-000950 → TD-TC-000950.json<br>TC-000958 → TD-TC-000958.json<br>TC-000963 → TD-TC-000963.json<br>TC-000972 → TD-TC-000972.json

</td>
<td align="left" valign="top">

**Test case labelling defect**<br>(wrong violated element + wrong spec page)

</td>
<td align="left" valign="top">

**The TC says the broken item is "Prompt Code", but the real item is a missing segment.**<br><br>Every negative TC has a field **`violated_element_name`** that names what is deliberately broken. It is used to **route the defect** to the right owner.<br><br>In all 4 TCs it says **"Prompt Code"** (Element 78), but:<br>• the Prompt Code sent is **`0020`** (Purchase, Credit), which is **valid**,<br>• the item actually left out is **Segment 123** (TC-000950) or **Segment 130** (958, 963, 972).<br><br>The **spec page references** are also wrong:<br>• 950 → p.688 (token glossary)<br>• 958 → **p.77** (§9.3 *Host Totals*)<br>• 963 → p.162 (fallback definition)<br>• 972 → p.142 (tokenization)<br>The correct reference for "Segment 130 required in an EMV request" is **§11.8.1, p.11-43**.<br><br>**Fix:** set `violated_element_name` to the segment, and correct the page. (950, 963 and 972 also have the design defect in rows 6-7.)

</td>
<td align="left" valign="top">

**Test case:** **TC-000958** (BR1_TS1_TC6)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture EMV Request Data Segment omitted where requires it → declined"*<br>**Goal:** leave out **Segment 130** from an EMV chip purchase and expect a **decline**.<br>**File:** `TD-TC-000958.json`, status `needs_client_input`<br><br>**Step 1: Message type.** **`EMV Financial Transaction Request`**, **Number of Segments** = `02` (100, 111). The chip-message type is used ✅<br><br>**Step 2: Segment 100.** **Prompt Code = `0` + `020`** ✅ (**valid**, so not the broken item); **Account Number** `5180544778622934`; full track data `300420162852830`; **Nonfuel Amount** `1500`. ✅<br><br>**Step 3: Segment 111.** Entry mode **`051`** (chip inserted), `031` = `12`, `030` = `0100000004`. ✅<br><br>**Step 4: Segment 130.** **Not sent** ❌. This is the **deliberate, valid violation**: §11.8.1 says Segment 130 is *"the only segment required for all EMV financial transactions"*.<br><br>**Step 5: Labels in the TC.** `violated_element_name` = **"Prompt Code"** ❌ (should be **Segment 130**). Objective cites **"p.77"** ❌ (Host Totals; should be **p.11-43**).<br><br>**Step 6: Conclusion.** The **test data is correct** and the expected **decline is correct**. **Only the labels need fixing.** This is the only one of the four that is a genuine negative.

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**13 TCs** ("single rule broken" / boundary tests)<br>TC-000606 → TD-TC-000606.json (+ chip entry `05`, no chip data)<br>TC-000607 → TD-TC-000607.json (+ chip entry `07`, no chip data)<br>TC-000946 → TD-TC-000946.json (+ Segment 100 Length not recalculated: `071` vs 68)<br>TC-000948 → TD-TC-000948.json (+ Number of Segments missing)<br>TC-000949 → TD-TC-000949.json (+ Segment 130 Length `0054` vs 201)<br>TC-000951 → TD-TC-000951.json (+ Transaction Type `4` instead of `0`)<br>TC-000952 → TD-TC-000952.json (+ card data expiry-only `1030` on a swipe)<br>TC-000953 → TD-TC-000953.json (+ card data expiry-only `0527` on a chip read)<br>TC-000954 → TD-TC-000954.json (+ all other Segment 102 fields blank)<br>TC-000960 → TD-TC-000960.json (+ overflow placed in Table 005, entry mode destroyed; Segment 111 Length `1019` > 3 digits)<br>TC-000961 → TD-TC-000961.json (+ Table 005 = `N`; expiry-only card data)<br>TC-000962 → TD-TC-000962.json (+ Table 005 = `T`; expiry-only card data)<br>TC-000970 → TD-TC-000970.json (+ card data expiry-only `1127` on a chip read)

</td>
<td align="left" valign="top">

**Test design defect**<br>(negative test breaks more than one rule)

</td>
<td align="left" valign="top">

**These negative tests are supposed to break exactly ONE rule, but they break two or more.**<br><br>A **"single rule broken"** test proves one rule works: break only that rule and expect a decline. If the message breaks **extra rules**, the host may decline for one of those instead. The test then "passes" even if the target rule is not enforced, so the result is **unreliable**.<br><br>The extra violation in each TC is shown in brackets in column 2. Typical causes:<br>• a **length field not recalculated** after removing data (946, 949),<br>• a **counter not updated** (948),<br>• **card data reduced to a bare 4-digit expiry** on a chip or swipe read, where full Track 2 data (YYMM + service code) is expected (952, 953, 961, 962, 970),<br>• other fields **blanked or corrupted** alongside the target (954, 960, 961, 962),<br>• an **entry mode that implies chip data** that is not sent (606, 607).<br><br>**Fix:** rebuild each TC from a **valid** message and change **only** the target field (recalculating lengths and counts).

</td>
<td align="left" valign="top">

**Test case:** **TC-000606** (BR1_TS19_TC24)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Manual / Keyed Mail/Phone Authorization Only sent with entry mode 05 (EMV Contact Chip, not supported) → declined (to confirm)"*<br>**Goal:** a **Mail/Phone (MOTO)** order must not claim the card was **read by the chip** (the card isn't present). Send entry mode `05` (chip) and expect a **decline**.<br>**File:** `TD-TC-000606.json`, status `needs_client_input`<br><br>**Step 1: Message type.** **`Financial Transaction Request`** (non-chip message), **Number of Segments** = `02` (100, 111).<br><br>**Step 2: Segment 100.** **Prompt Code** = **`B`** + `020` (**Mail/Phone Authorization Only**, Credit); **Account Number** `5152938499459309`; full track data `290520158263349`; **Nonfuel Amount** `1500`.<br><br>**Step 3: Segment 111.** Entry mode **`051`** → **05 = chip read** ❌ *this is the intended violation (MOTO + chip)*; `031` = `12`.<br><br>**Step 4: Segment 130.** **Not sent** ❌ *extra violation*. Entry mode `05` says "chip was read", and every chip read must send the chip data (**Segment 130**) in an **EMV** request (§11.8.1, §12.20).<br><br>**Step 5: Conclusion.** **Two reasons** to decline: (1) MOTO with chip entry (the target) and (2) chip entry with no chip data (unintended). A decline can't prove rule 1. The TC also marks itself **"(to confirm)"**, because the rule it targets is not quoted from the spec.<br><br>**Fix:** send an **EMV** request with entry `05` **and** proper Segment 130, so only the MOTO rule is broken, after an SME confirms that rule.

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**97 TCs** (every `EMV_FALLBACK` TC)<br>TC-000248 to TC-000299 (52 TCs)<br>TC-000525 to TC-000543 (19 TCs)<br>TC-000671 to TC-000678 (8 TCs)<br>TC-000712, 713, 714, 732, 733, 746, 747<br>TC-000777 to TC-000781 (5 TCs)<br>TC-000797, 798, 806, 937, 944, 963<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Coverage gap**<br>(spec scenario not tested)

</td>
<td align="left" valign="top">

**The spec's real "fallback" (chip card swiped, entry mode `80`) is never tested. All 97 "Chip Fallback" TCs use entry mode `79` instead.**<br><br>**§10.14.4 EMV Fallback** (p.10-83/84) defines fallback as *"the acceptance of chip cards via **magnetic-stripe** processing"*: the chip fails, so the card is **swiped**. The spec says: *"The device is EMV enabled, the card is chip and the card is swiped → **always send the Fallback Entry Mode of '80'**"*.<br><br>**Appendix J** has two fallback codes:<br>• **`80`** = chip card, **swiped** (the §10.14.4 fallback)<br>• **`79`** = chip fallback to **manual** (keyed)<br><br>Every one of the 97 TCs uses **`79`** with only an expiry date in the card data, i.e. keyed fallback. **No TC sends `80`** with swiped track data. The generator's own `coverage_report.json` also lists entry modes **`80`, `86` and `95` as missing**.<br><br>**Fix:** add fallback-to-swipe TCs (entry mode **`80x`**, full Track 2 data with a chip service code `2xx`, no Segment 130). Relabel the current set as "Fallback to manual". Add or SME-exclude **`86`** (dual-interface contactless → contact) and **`95`** (chip, CVV unreliable).

</td>
<td align="left" valign="top">

**Test case:** **TC-000248** (BR1_TS6_TC2, happy path)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Chip Fallback Purchase/Capture → approved"*<br>**Goal:** the basic **chip fallback** purchase, which should be **approved**.<br>**File:** `TD-TC-000248.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `Financial Transaction Request` (non-chip), **Number of Segments** = `02`. ✅ (correct for fallback)<br><br>**Step 2: Segment 100.** **Prompt Code** `0` + `020` (Purchase, Credit); **Account Number** `5198296970195595`; **Card Discretionary Block Data = `1229`** → **expiry only** (keyed, MMYY Dec 2029), no track data; **Nonfuel Amount** `1500`. ✅ *for a keyed message*<br><br>**Step 3: Segment 111.** Entry mode **`791`** → **79 = chip fallback to manual/keyed**, `1` = PIN capable; `031` = `12`. ✅ *valid code*<br><br>**Step 4: What is missing.** The message itself is valid, but it tests **keyed** fallback. The **spec's fallback** (§10.14.4) is a **swiped** chip card:<br>• entry mode **`801`** (not `791`)<br>• **full Track 2 data** after the `=` (e.g. `2912201…`, where service code **`201`** = chip card)<br>• no Segment 130<br><br>**Step 5: Conclusion.** None of the 97 fallback TCs looks like Step 4, so the spec's main fallback path is **untested**.

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**All entry-mode scenarios** (no TC exists)<br>Source: `test_cases\coverage_report.json` → `dimension_codes.entry_mode.missing` = `80`, `86`, `95`<br>(`80` is covered in row 11)

</td>
<td align="left" valign="top">

**Coverage gap**<br>(spec values never tested)

</td>
<td align="left" valign="top">

**Entry modes `86` and `95` from Appendix J are never used by any test case.**<br><br>The **POS Entry Mode** (Table 005) tells the host *how the card was read*. **Appendix J** (p.638, "Valid PAN Entry Mode Codes") lists the allowed codes. Two of them never appear in this run:<br>• **`86`**: *dual-interface contactless chip to contact chip*. The customer taps the card, the tap fails, and the card is then inserted.<br>• **`95`**: *integrated circuit card (ICC) read, CVV data unreliable*. The chip is read, but its card-verification data can't be trusted.<br><br>The generator's own coverage report confirms this: it **expects** 12 codes but only **9** appear in a positive test; `80`, `86` and `95` are **missing**.<br><br>**Effect:** if the host mishandles these entry modes, no test would catch it.<br><br>**Fix:** add at least one happy-path purchase per code (EMV request, Segment 130 present), or record an SME decision that they are out of scope for this merchant.

</td>
<td align="left" valign="top">

**Reference test case:** **TC-000001** (BR1_TS1_TC7)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**Why this one:** it is the basic chip purchase. A `86` or `95` test would be this same message with **only the entry mode changed**.<br>**File:** `TD-TC-000001.json`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, **Number of Segments** `03` (100, 111, 130). ✅<br><br>**Step 2: Segment 100.** **Prompt Code** `0` + `020` (Purchase, Credit); **Account Number** `5158644613167836`; full track data `311020127370826`; **Nonfuel Amount** `1500`. ✅<br><br>**Step 3: Segment 111.** Table `005` **POS Entry Mode** = **`051`** → **05** = chip inserted, **1** = PIN capable. Table `031` = `12`, `030` = `0100000004`. ✅<br><br>**Step 4: Segment 130.** Full chip data. ✅<br><br>**Step 5: What is missing.** No TC in the run sends Table 005 = **`861`** (tap failed → inserted) or **`951`** (chip read, CVV unreliable). Searching all 1,522 files finds only `011`, `021`, `051`, `071`, `101`, `791`, `821`, `901`, `911` (plus 3 deliberately corrupted values in negatives TC-000960 to TC-000962).<br><br>**Step 6: What to add.** Copy this message and set Table 005 = `861` (one TC) and `951` (another TC). Everything else can stay the same.

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**96 scenarios with no test cases** (no TD files exist)<br>• 28 × `@SUPERMARKET-ATTENDED`<br>• 28 × `@UTILITIES-ATTENDED`<br>• 10 × `@GENERAL_RETAIL-UNATTENDED`<br>• 10 × `@HOSPITALITY-UNATTENDED`<br>• 10 × `@SUPERMARKET-UNATTENDED`<br>• 10 × `@UTILITIES-UNATTENDED`<br>Plus **19 skipped templates** for `@PETROLEUM-UNATTENDED` and `@MCC_5542` (not CAT-allowed)<br>Source: `coverage_report.json` → `scenarios.without_test_cases`; `test_case_skips.json` → `plan_skips` (115 records)

</td>
<td align="left" valign="top">

**Coverage gap**<br>(scenarios deferred / skipped)

</td>
<td align="left" valign="top">

**96 of the 196 planned scenarios (49%) produced no test cases at all.**<br><br>A **scenario** is a combination such as *"EMV Contact purchase at an unattended supermarket"*. The generator planned **196** but built test cases for only **100**.<br><br>**Why the others are missing:**<br>• **96 scenarios**: the merchant **context** (supermarket, utilities, general retail, hospitality, attended or unattended) is marked **`deferred_pending_sme`**. The generator is waiting for an SME to say whether these merchant types are in scope.<br>• **19 more templates** for unattended petroleum / MCC 5542 (automated fuel dispensers) were skipped because a step is **not allowed at a customer-activated terminal (CAT)**. §10.1.2 (p.10-4) lists only Purchase/Capture, Authorization Only and a few others as supported CAT transactions. These skips are correct.<br><br>**Effect:** whole merchant types are untested until the SME decides.<br><br>**Fix:** get the SME decision on the 6 deferred contexts, then regenerate.

</td>
<td align="left" valign="top">

**Example scenario (no test data):** **`TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT@GENERAL_RETAIL-UNATTENDED`**<br>**Meaning:** *Mastercard credit, EMV Contact chip **Purchase**, at an **unattended general-retail** terminal (e.g. a self-service kiosk).*<br><br>**Step 1: Is there a TC?** No. Searching `test_cases.jsonl` finds no TC for this scenario, so no `TD-TC-…json` file exists.<br><br>**Step 2: Why not?** `coverage_report.json` gives the reason: *"deferred_pending_sme: context GENERAL_RETAIL-UNATTENDED waits for an SME decision (scenario listed, test cases deferred)"*.<br><br>**Step 3: What the test would look like.** The same message as **TC-000001** (`EMV Financial Transaction Request`, Prompt Code `0020`, entry mode `051`, Segment 130), but sent from an **unattended** terminal profile.<br><br>**Step 4: Contrast with a correct skip.** `TS-ATL105-CREDIT-MASTERCARD-PURCHASE-EMV_CONTACT@PETROLEUM-UNATTENDED`, template `G-VF-35e1056df6`, was skipped because *"a leg category is not CAT-allowed (p.83)"*. That one is a **spec-based exclusion**, not a gap.<br><br>**Step 5: Action.** SME decides on the 6 deferred contexts → regenerate → TCs and TDs are created.

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**All 973 TCs** (rules are only checked inside happy-path tests)<br>Source: `coverage_report.json` → `rules`:<br>• `linked_request_rules` = **576**<br>• `tested_by_own_test_case` = **0**<br>• `referenced_on_happy_paths` = **576**<br>• `response_check_rules` = 14

</td>
<td align="left" valign="top">

**Coverage gap**<br>(no dedicated test per spec rule)

</td>
<td align="left" valign="top">

**None of the 576 request rules has its own dedicated test case.**<br><br>The generator extracted **576 rules** from the spec that apply to the request message (e.g. *"Transaction Type for a purchase must be `0`"*, *"Table 031 must be sent on every transaction"*).<br><br>Every one of them is only **"referenced"**: it is checked as a side condition inside a happy-path test. **0** rules have a test built specifically to prove that **breaking** the rule causes a decline. The 28 negative/boundary TCs (TC-000946 to TC-000973) cover only a handful of fields, and rows 6, 7 and 10 show several of those are flawed.<br><br>**Effect:** a happy path proves a correct message is accepted. It doesn't prove a wrong message is rejected. So most rules have **no negative evidence**.<br><br>**Fix:** treat the rule coverage as *indirect only*. Add focused negative TCs for the high-risk rules (mandatory segments, Prompt Code, amounts, entry mode, expiry), each breaking **one** rule.

</td>
<td align="left" valign="top">

**Example test case:** **TC-000001** (BR1_TS1_TC7)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**File:** `TD-TC-000001.json`, business requirement `BR-12B94100`<br><br>**Step 1: What the TC carries.** **8 `rule_checks`**, for example:<br>• **`LEG-TXN-TYPE`**: Prompt Code position 1 must be in [`0`] (*Appendix G, element 78, p.400-401*)<br>• **`LEG-CARD-TYPE`**: Prompt Code positions 2-4 must be in [`020`] (*Appendix E*)<br><br>**Step 2: What the test data sends.** **Prompt Code** = `0` + **`020`**, so both rules are **satisfied** ✅.<br><br>**Step 3: What this proves.** Only that a **correct** Prompt Code is accepted.<br><br>**Step 4: What is missing.** No TC sends Transaction Type `X` or Card Type `999` **on its own** and expects a decline. TC-000952/953/970 (Prompt Code empty or missing) come close, but row 10 shows they also break the expiry format, so they are not clean.<br><br>**Step 5: Fix.** One negative TC per high-risk rule, e.g. *"Prompt Code card type `999` (not in Appendix E) → declined"*, built from TC-000001 with only that field changed.

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**110 TCs**<br>• **109 `CONTACTLESS_MOBILE` TCs**: TC-000347 to TC-000389, TC-000564 to TC-000582, TC-000687 to TC-000694, TC-000718 to TC-000720, TC-000734, 735, 748, 749, TC-000782 to TC-000786, TC-000799, 800, 807, TC-000846 to TC-000854, TC-000899 to TC-000907, TC-000928 to TC-000931, TC-000938, TC-000945<br>• **TC-000611** (MOTO negative sent with entry mode `82`)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Open item: needs SME confirmation**<br>(possible wrong message type)

</td>
<td align="left" valign="top">

**"Contactless Mobile" transactions are sent as plain (non-chip) messages with no chip data.**<br><br>All 109 Contactless Mobile TCs send POS Entry Mode **`82`** in a plain **Financial Transaction Request**, with **no Segment 130**.<br><br>**Appendix J** defines **`82`** as *"Contactless mobile commerce device"*. It can mean two different things:<br>• **In-app / mobile-commerce payment** (no card tapped): a non-chip message with no Segment 130 is plausible.<br>• **Phone tapped on the terminal** (Apple Pay, Google Pay): this is normally an **EMV contactless** read, sent as entry mode **`07`** in an **EMV Financial Transaction Request** with **Segment 130** chip data (§11.8.1).<br><br>The test names say *"POS Contactless Mobile Commerce Device"*, which sounds like a **tap at the till**. If that is the intent, all 109 TCs use the wrong message type. Main-report §1 also notes the client approval template lists these test-case names with no traceable decision.<br><br>**Action:** SME to confirm which meaning is intended. If it is a phone tap → regenerate as EMV contactless. If it is in-app → keep and rename "In-app / m-commerce".

</td>
<td align="left" valign="top">

**Test case:** **TC-000347** (BR1_TS8_TC1)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Contactless Mobile Commerce Device Purchase/Capture → approved"*<br>**Goal:** the basic **phone/mobile** purchase; it should be **approved**.<br>**File:** `TD-TC-000347.json`, status `pending_sme`<br><br>**Step 1: Message type.** **`Financial Transaction Request`** (the **non-chip** message), **Number of Segments** `02` (100, 111). ⚠️<br><br>**Step 2: Segment 100.** **Prompt Code** `0` + `020` (Purchase, Credit); **Account Number** `5197552283587899`; full track-style data `280620151011379`; **Nonfuel Amount** `1500`. ✅<br><br>**Step 3: Segment 111, Length `026`.** Table `005` **POS Entry Mode** = **`821`** → **82** = contactless mobile commerce device, **1** = PIN capable. Table `031` = `12`. ✅ *valid code*<br><br>**Step 4: Segment 130.** **Not sent.** ⚠️ This is correct only if no chip/NFC read happened.<br><br>**Step 5: The question.** If the customer **tapped a phone** at the POS, the phone's payment app behaves like a contactless chip. The message would then be an **EMV request** with entry mode **`071`** and full **Segment 130**, like **TC-000056** (EMV Contactless). The TC status is already **`pending_sme`**, which confirms the generator is unsure as well.<br><br>**Step 6: Action.** Wait for the SME answer before running these 110 TCs.

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**10 TCs** (Authorization Only → Totals Request flows)<br>TC-000438 → TD-TC-000438.step1.auth-only.json, **step2.totals.json**<br>TC-000460, TC-000484, TC-000503, TC-000522, TC-000541, TC-000561, TC-000580, TC-000594, TC-000624 → same pattern (step 1 auth-only, **step 2 totals**)

</td>
<td align="left" valign="top">

**Open item: needs SME confirmation**<br>(totals values inconsistent with the TC name)

</td>
<td align="left" valign="top">

**The Totals message says Authorization Only = $15.00, but Grand Total = $0.00, while the TC name says "totals include it".**<br><br>A **Totals Request** (§11.4) is the end-of-day message in which the device reports its counts and amounts to the host, broken down by **Card Label** (card bucket) using **Segment 105**.<br><br>In these 10 TCs step 1 is an **Authorization Only** for **$15.00**. In step 2 (Totals):<br>• **Card Label** = **`AO`** = *Authorization only* (valid per **Element 13**, p.13-33) ✅<br>• **Card Type Total Count** = `00001`, **Card Type Total Amount** = **`00001500`** ($15.00) ✅<br>• **Grand Total** = **`00000000`** ($0.00) ⚠️<br><br>**Element 42 Grand Total** (p.13-46) is *"the final total amount"*. The spec doesn't say whether pre-authorizations count towards it. An auth-only is not a sale (no money moves until it is completed), so $0.00 **may be correct**, but then the TC name *"totals include it"* is misleading.<br><br>Device totals are also listed as **client-awaited values**.<br><br>**Action:** SME to confirm whether AO amounts roll into Grand Total, then fix either the data or the TC name.

</td>
<td align="left" valign="top">

**Test case:** **TC-000438** (BR1_TS11_TC22)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Authorization Only, then Totals Request (totals include it) → approved"*<br>**Goal:** after an approved Authorization Only, the next Totals Request must **include** that authorization.<br>**Status:** `requires_review`<br><br>**Step 1 file: `TD-TC-000438.step1.auth-only.json`** (EMV Financial Transaction Request, 3 segments)<br>• **Prompt Code** **`3`** + `020` (**Authorization Only**, Credit); **Account Number** `5184181462205852`; **Nonfuel Amount** **`1500`** ($15.00); **Sequence Number** `004381` ✅<br>• Segment 111 entry mode `051` (chip), Segment 130 present ✅<br><br>**Step 2 file: `TD-TC-000438.step2.totals.json`** (**Totals Request**, 1 segment)<br>• **Segment 105 (Totals Data)**, Length `101`; **Prompt Code** `990`; Totals Date `111111`; **Sequence Number** `004382` (next after step 1) ✅<br>• **Currency Code** `840` ✅<br>• **Card Label** = **`AO  `** (Authorization only, space-filled to 4) ✅<br>• **Card Type Total Count** = `00001`, **Card Type Total Amount** = **`00001500`** ✅ → *the auth is included in its bucket*<br>• **Grand Total** = **`00000000`** ⚠️<br><br>**Step 3: The question.** The bucket says $15.00 but the overall total says $0.00. **Either** Grand Total should be `00001500` (the "include it" reading) **or** AO is excluded from Grand Total and the name should say so.

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**7 TCs** (online-PIN tests)<br>TC-000040 → TD-TC-000040.json<br>TC-000078 → TD-TC-000078.json<br>TC-000151 → TD-TC-000151.json<br>TC-000196 → TD-TC-000196.json<br>TC-000241 → TD-TC-000241.json<br>TC-000291 → TD-TC-000291.json<br>TC-000384 → TD-TC-000384.json

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(placeholder can't pass host validation)

</td>
<td align="left" valign="top">

**The Encrypted PIN Block is a random 36-letter placeholder, not a real encrypted PIN.**<br><br>When a customer types a PIN, the terminal encrypts it and sends it in **Element 33, Encrypted PIN Block Data** (p.13-42): *"For DUKPT PIN encryption, this is a **16- to 20-byte Key Serial Number (KSN)** plus a **16-byte PIN block**"*, max **36** characters. Both parts are **hexadecimal** (`0-9`, `A-F`).<br><br>The placeholder has the right **length (36)** and is alphanumeric, so it passes the format check. But it contains letters such as `G`, `X`, `W`, `Q`, `Z`, which can never appear in hex. The host's **hardware security module** will reject it: *"If composition is invalid … the transaction is declined"* (E33).<br><br>The sidecar marks it **`awaiting_client_value`**, which is allowed, but the TCs can't run until the client provides real PIN blocks from their test PIN pad and keys.<br><br>**Action:** client supplies real DUKPT PIN blocks (with matching KSN) for the test card's PIN. Until then these 7 TCs are blocked.

</td>
<td align="left" valign="top">

**Test case:** **TC-000040** (BR1_TS1_TC46)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture on a POS terminal with online pin → approved"*<br>**Goal:** a chip purchase where the customer enters a **PIN** that is sent **online** to the issuer; it should be **approved**.<br>**File:** `TD-TC-000040.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, **Number of Segments** `03`. ✅<br><br>**Step 2: Segment 100, Length `119`.** **Prompt Code** `0` + `020`; **Account Number** `5158644613167836`; **Nonfuel Amount** `1500` ✅<br>• **Encrypted PIN Block Data** = **`GXWVN0RQQZUCJ8HLEOT9P8UB4D62JP2ZOQEG`** (36 characters) ⚠️<br><br>**Step 3: Segment 111.** Entry mode **`051`** → chip read, **1 = PIN capable** ✅ (matches an online-PIN test). `031` = `12`, `030` = `0100000004` ✅<br><br>**Step 4: Segment 130.** Full chip data ✅<br><br>**Step 5: Why it can't run.** A real value looks like `FFFF9876543210E00001` (20-character **KSN**) + `1A2B3C4D5E6F7A8B` (16-character **PIN block**), all hex. The placeholder contains **`G`, `X`, `W`, `V`, `N`, `R`, `Q`, `Z`, `U`, `J`, `H`, `L`, `O`, `T`, `P`**, which are not hex, so the HSM can't decrypt it and will **decline** the transaction.<br><br>**Step 6: Action.** Replace with the client's real KSN + PIN block before running.

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**27 TCs** (Balance Inquiry)<br>TC-000695 to TC-000720 (26 TCs) → `TD-TC-<id>.json`<br>TC-000973 → TD-TC-000973.json (boundary test)<br>(TC-000948 is also Balance Inquiry but deliberately has no Segment 100)

</td>
<td align="left" valign="top">

**Open item: needs SME confirmation**<br>(amount field rule unclear)

</td>
<td align="left" valign="top">

**Balance Inquiry messages send no amount at all (Nonfuel Amount is empty).**<br><br>A **Balance Inquiry** (Transaction Type **`E`**) asks the issuer *"how much is available on this card?"*. No money is spent, so leaving the amount empty is logical.<br><br>**Element 58, Nonfuel Amount** (p.13-53) has valid values **`1–99999999`**, which has **no zero and no blank**. Its processing rules don't mention Balance Inquiry. The spec therefore doesn't clearly say whether the field may be empty here, or must carry a value such as `0`/`1`.<br><br>All 27 test-data files leave it empty, consistently. The framework validator flagged this on boundary TC-000973.<br><br>**Effect:** if the host requires an amount, all 27 Balance Inquiry TCs will fail.<br><br>**Action:** SME / BUYPASS to confirm the amount rule for Transaction Type `E`.

</td>
<td align="left" valign="top">

**Test case:** **TC-000695** (Balance Inquiry happy path)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Balance Inquiry → approved"*<br>**Goal:** ask for the card's available balance; the issuer should answer (**approved**).<br>**File:** `TD-TC-000695.json`, status `needs_client_input`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`, **Number of Segments** `03` (100, 111, 130). ✅<br><br>**Step 2: Segment 100, Length `079`.**<br>• **Prompt Code** = **`E`** + `020` → **Balance Inquiry**, Credit ✅<br>• **Account Number** `5104705599464813`; full track data `310620132237929` ✅<br>• **Nonfuel Amount** = **empty** ⚠️ (also Fuel, Tax and Cash Amount empty)<br>• **Sequence Number** `006951`, **Partial Approval Indicator** `1` ✅<br><br>**Step 3: Segment 111.** Entry mode `051` (chip), `031` = `12`, `030` = `0100000004` ✅<br><br>**Step 4: Segment 130.** Full chip data ✅<br><br>**Step 5: Compare with a purchase.** TC-000001 has Segment 100 Length `083` with Nonfuel Amount **`1500`**. Here the length is `079` (4 characters shorter) because the amount is empty.<br><br>**Step 6: The question.** Is an empty amount allowed for type `E`, or must it be a value? The answer decides whether all 27 BI files stay as they are.

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**All 973 TCs** (every test-data file)<br>e.g. TC-000001 → TD-TC-000001.json (`JX41894821001`)<br>TC-000860 → TD-TC-000860.step1.auth-only.json (`VZ15598162001`)<br>TC-000971 → TD-TC-000971.json (`KC47645707001`)

</td>
<td align="left" valign="top">

**Open item: waiting for client value**<br>(placeholder merchant / terminal)

</td>
<td align="left" valign="top">

**The Terminal Identifier is a generated placeholder, not a real BUYPASS-registered terminal.**<br><br>**Element 102, Terminal Identifier** (p.13-77) identifies the device by **Device Type**, **State Code**, **BUYPASS Merchant Number** and **Device Number**. The spec says: *"Required for all transactions and messages. **The Terminal Identifier must be assigned by and set up at BUYPASS.**"*<br><br>The generator uses values such as **`JX41894821001`** that have the right **layout** but are invented (the TC metadata says `merchant_provenance = placeholder`). The host will reject any terminal it doesn't know.<br><br>Each TC's `awaiting_inputs` lists this explicitly.<br><br>**Effect:** **no TC can run** until real terminal IDs are supplied.<br><br>**Action:** the client provides the BUYPASS-assigned terminal IDs for each test merchant (MERCHANT 01, SAMPLE Petroleum, SAMPLE Petroleum CAT), and the generator substitutes them.

</td>
<td align="left" valign="top">

**Test case:** **TC-000001** (BR1_TS1_TC7)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br>**File:** `TD-TC-000001.json`, status `needs_client_input`<br><br>**Step 1: Message.** `EMV Financial Transaction Request`, 3 segments. ✅<br><br>**Step 2: Segment 100, Terminal Identifier = `JX41894821001`**, broken down:<br>• **`JX`** = Device Type<br>• **`41`** = State Code (ANSI numeric, Appendix D)<br>• **`894821`** = BUYPASS Merchant Number<br>• **`001`** = Device Number<br>✅ correct **format**; ⚠️ **not** a real registered terminal<br><br>**Step 3: What the TC says.** `awaiting_inputs` = *"Terminal Identifier of merchant M01 registered with the host (merchants.json terminal_id); **JX41894821001 is a same-layout generated value**"*.<br><br>**Step 4: Rest of the message.** All other fields are fine (Prompt Code `0020`, amount `1500`, entry mode `051`, chip data present).<br><br>**Step 5: Action.** Replace `JX41894821001` with MERCHANT 01's real BUYPASS terminal ID in every file for that merchant. Do the same for `VZ15598162001` (SAMPLE Petroleum CAT) and `KC47645707001` (SAMPLE Petroleum).

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**All 973 TCs** by status (`status` field in `test_cases.jsonl`):<br>• **`needs_client_input`**: **585**<br>• **`requires_review`**: **236**<br>• **`pending_sme`**: **149**<br>• **`blocked_verification`**: **2** (TC-000138, TC-000183)<br>• **`ready`**: **1** (TC-000948)

</td>
<td align="left" valign="top">

**Execution readiness blocker**

</td>
<td align="left" valign="top">

**Only 1 of 973 test cases is marked ready to run, and that one is a deliberate negative test.**<br><br>The generator gives every TC a **status**:<br>• **`needs_client_input`** (585): waiting for client values such as real card numbers, PIN blocks, AVS address and terminal ID (rows 1-3, 17, 19).<br>• **`requires_review`** (236): a reviewer must check the TC (e.g. the negatives in rows 6-10, the totals in row 16).<br>• **`pending_sme`** (149): waiting for an SME decision (e.g. Contactless Mobile in row 15).<br>• **`blocked_verification`** (2): TC-000138 and TC-000183 (**Track 1** magstripe tests). Their open item says *"AVS-mismatch test card/address"*, which doesn't match a Track 1 test, so the blocker reason itself looks wrong.<br>• **`ready`** (1): **TC-000948** only.<br><br>**Effect:** the run set is **structurally sound** (main-report §2), but **almost none of it can be executed yet**. No happy-path TC is ready.<br><br>**Action:** collect the client values (row 19 unblocks the most), get SME answers (rows 15, 16, 18), and recheck the blocker text on TC-000138/183.

</td>
<td align="left" valign="top">

**Test case:** **TC-000948** (BR1_TS29_TC2), the only `ready` TC<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS EMV Contact Chip Balance Inquiry required Standard Message Data Segment omitted → declined"*<br>**Goal:** leave out **Segment 100** (the mandatory core segment) and expect a **decline**.<br>**File:** `TD-TC-000948.json`<br><br>**Step 1: Message type.** `EMV Financial Transaction Request`. **Number of Segments** = **missing** ❌ (see row 10)<br><br>**Step 2: Segment 100.** **Not sent** ✅ *intended violation: no card number, amount or terminal*<br><br>**Step 3: Segment 111.** `005` = `051`, `031` = `12`, `030` = `0100000004`.<br><br>**Step 4: Segment 130.** Present.<br><br>**Step 5: Why it is "ready".** Without Segment 100 there is **no Terminal ID or card number** to wait for, so it needs no client values.<br><br>**Step 6: Contrast with a normal TC.** **TC-000001** (basic purchase) is `needs_client_input` because of the placeholder **Terminal ID** `JX41894821001` (row 19). Every happy path is in the same position.

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**864 TCs** affected; **1,913 findings** (no test-data change needed)<br>Validator rule → findings / TCs:<br>• `SEG130-R-017/R-001` → 603 / 577<br>• `TRACK2-EXPIRY-YYMM` → 501 / 336<br>• `BR-SEG100-APPT-TABLE-ID-MATCH` → 289 / 283<br>• `BR-SEG100-APPT-EMV-TABLE-DATA` → 289 / 283<br>• `TRACK2-SERVICE-CODE-CHIP` → 128 / 125<br>• `FOLLOW-ON-SAME-ENTRY` → 64 / 55<br>• `SPLIT-TENDER-9F02` → 15 / 15<br>• `SEG105-E13-VALUE` → 10 / 10<br>• `SEG102-TOTAL` → 10 / 10<br>• `SEG100-R-041` → 2 / 2<br>• `SEG100-R-042` → 2 / 2

</td>
<td align="left" valign="top">

**Validator (framework) defect**<br>(false positives, not a TD/TC problem)

</td>
<td align="left" valign="top">

**The framework's field validator (`TestDataSpecFieldValidationRunner`) wrongly marked correct test data as FAIL.**<br><br>The validator flagged a FAIL on all 973 TCs. Checked against the 2026-4 spec, **1,913 of its 2,165 FAIL findings (88%)** are wrong:<br>• **Segment 130 required everywhere:** it demands chip data even on swiped, keyed, stored-card and fallback transactions. Segment 130 belongs only to the EMV request (§11.8.1, §12.20).<br>• **Expiry always YYMM:** Element 12 (p.13-32) says a keyed card's expiry is **MMYY**.<br>• **Appendix T misread:** it reads `EMVYES` as if the Table ID were inside it. App. T-1 puts Table ID `001` and Length `006` in separate fields, so `EMVYES` is correct.<br>• **Chip service code on swipes:** `101` is valid for a magstripe card; this is not an ATL105 rule.<br>• **Entry mode on follow-ons:** App. J footnote 1 says follow-ons of an original sent as `90` must use **`02`**. The validator wants `90`.<br>• **Split tender 9F02:** checks a chip tag on legs that have no chip data.<br>• **Card Label `AO`:** valid per E13; the validator only accepts `CC`.<br>• **Product total:** side effect of row 4's bad Unit Price.<br>• **Track 1 (`^`) data:** the validator only understands Track 2.<br>Also, it still cites spec **2026-3**, while this run is **2026-4**.<br><br>**Action (framework owners):** fix these rules before the next run. **Don't raise them as test-data defects.**

</td>
<td align="left" valign="top">

**Test case:** **TC-000108** (BR1_TS3_TC2)<br>**Name:** *"BUYPASS ATL105 MasterCard Credit MERCHANT 01 POS Magnetic Stripe Purchase/Capture, then Purchase Reversal (Purchase Reversal with Transaction Link Identifier) → approved"*<br>**Goal:** a swiped purchase, then a **reversal** linked to it.<br>The validator gave **3 FAILs**, all wrong.<br><br>**Step 1 file: `TD-TC-000108.step1.purchase.json`** (Financial Transaction Request)<br>• **Prompt Code** `0` + `020`; **Account Number** `5149498443786600`; **Card Discretionary Block Data** = **`320110145108755`** → expiry **`3201`** (YYMM, Jan 2032) + **service code `101`** ✅<br>• Segment 111: entry mode **`901`** (**90** = magstripe full track) ✅, `031` = `12`, `049` = `221Y` ✅<br>• No Segment 130 ✅<br>❌→✅ **FAIL 1** *"Segment 130 missing"*: wrong, because a swipe has no chip data.<br>❌→✅ **FAIL 2** *"service code must be 2xx/6xx"*: wrong, because `101` is a normal magstripe card.<br><br>**Step 2 file: `TD-TC-000108.step2.reversal.json`**<br>• **Prompt Code** **`8`** + `020` (**Purchase Reversal**); same Account Number; **expiry `3201`** only; **Approval Number** `R9YXCZ` (from step 1) ✅<br>• Segment 111: entry mode **`021`** (**02** = partial track), Table `072` **Transaction Link Identifier** `5GTJF7MQILJ4UAOJ3HYJ5E` ✅<br>❌→✅ **FAIL 3** *"entry mode must equal original (`901`)"*: wrong, because App. J footnote 1 requires **`02`** after a `90` original.<br><br>**Conclusion:** this TC's test data is **fully correct**. All 3 FAILs are validator bugs.

</td>
</tr>
</tbody>
</table>
