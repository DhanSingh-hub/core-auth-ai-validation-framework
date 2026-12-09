# Full Run ATL105 (02-12-2026): EMV Chip Related Defects (ATL105 2026-4)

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

Source (defects sheet)

</td>
<td align="left" valign="top">

[ATL105_FullRun_02-12-2026_All_BR_Real_Defects.md](./ATL105_FullRun_02-12-2026_All_BR_Real_Defects.md) - 446 real defects (S.No 1-446). This file keeps only the EMV chip related rows. The cells of every Part A row (test cases, defect type, description, example test data) are copied **unchanged**; only S.No is renumbered.

</td>
</tr>
<tr>
<td align="left" valign="top">

Full report

</td>
<td align="left" valign="top">

[ATL105_FullRun_02-12-2026_All_BR_Defect_Summary.md](./ATL105_FullRun_02-12-2026_All_BR_Defect_Summary.md) (1,140 rows) - used for the full-report S.No of each row and for the reference list of EMV items that are not defects (last section)

</td>
</tr>
<tr>
<td align="left" valign="top">

Run analysed

</td>
<td align="left" valign="top">

`C:\Users\F5QGZOJ\Downloads\FullRun-ATL 105\final_run` - same run and builds as the source (run_id `20261127T140204857886Z`, spec_version `2026-4`)

</td>
</tr>
<tr>
<td align="left" valign="top">

Specification

</td>
<td align="left" valign="top">

BUYPASS Platform ATL105 Message Format Specifications **2026-4** (October 09, 2026). Page numbers are PDF pages of `BUYPASS_Platform_ATL105_Message_Format_Specifications_2026-4.pdf`

</td>
</tr>
<tr>
<td align="left" valign="top">

How the rows were selected

</td>
<td align="left" valign="top">

**Part A - EMV chip defects:** every row of the two patterns whose broken rule is an EMV chip rule: *EMV chip transactions for cards not listed in §10.14.2.3* and *PINless EMV without a US Common Debit AID (§10.3.1)*. Every TC of these rows is an EMV chip TC.<br><br>**Part B - defects with an EMV chip part:** rows of other patterns where some TCs are chip TCs (Segment 130 sent, POS Entry Mode `05`/`07`/`79`/`80`/`86`/`95`, or a CA Public Key File Load request) **and** the fault in those TCs is EMV content: the chip-fallback entry mode, the PIN block of an EMV PINless request, the CA Public Key File Load segment, an EMV element, or the EMV target of a negative test. Only those chip TCs are listed; the full row stays in the source.<br><br>**Not included:** rows whose TCs merely include chip transactions while the broken rule has nothing to do with EMV (e.g. wrong Prompt Code card type); they are counted in *Filter check* below.

</td>
</tr>
<tr>
<td align="left" valign="top">

Result

</td>
<td align="left" valign="top">

**89 rows** of the 446: **49 EMV chip defects** (Part A, EMV S.No 1-49) + **40 defects with an EMV chip part** (Part B, EMV S.No 50-89); **5,749 distinct chip TCs**

</td>
</tr>
<tr>
<td align="left" valign="top">

Numbering

</td>
<td align="left" valign="top">

EMV S.No is new and continuous. Every BR line (Part A) and table row (Part B) also gives the **Real Defects S.No** (source) and the **full-report S.No**, so each row can be traced back

</td>
</tr>
<tr>
<td align="left" valign="top">

Evidence

</td>
<td align="left" valign="top">

`ATL105_FullRun_02-12_Validation_Evidence\real_defect_register.csv` - every TC of every row by Real Defects S.No. The chip / non-chip split of each TC was read from its test-data files in the run folder (all 27,745 files of the 446 rows resolve)

</td>
</tr>
</tbody>
</table>

**How to read the example test data:** a test-data file is the request message sent to BUYPASS. It is built from **segments** (numbered blocks such as **Segment 100** Standard Message, **Segment 111** Variable Information and **Segment 130** EMV chip data). **Segment 111** holds small **tables**. Each table has a **Table ID** (`VariableInformationIndicator`), a **Length** (`VariableInformationLength`) and the **Data** (`VariableInformation`). The **Prompt Code** in Segment 100 = 1-character Transaction Type (Appendix G) + 3-character Card Type (Appendix E). Signs: ❌ = defect in this field, ⚠️ = value still waiting for a client value or SME decision (tracked in the BA sheets, not counted as a defect here), ✅ = checked and correct.

**EMV quick reference (ATL105 2026-4):**

<table>
<thead>
<tr>
<th align="left" valign="top">Topic</th>
<th align="left" valign="top">What the spec says</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

EMV request (Segment 130)

</td>
<td align="left" valign="top">

**§12.20 EMV Request Data Segment** (Data Segment No. 130, p.270-271), sent in an `EMV Financial Transaction Request`. It carries the CA Public Key File Checksum (Element 187: *"Identifies the checksum received in the last CA Public Key download and currently in use at the host and device"*), the EMV Chip Data (Element 190; the AID is in tags `84` / `9F06`) and the EMV Additional Information Indicator (Element 191, p.479: valid value `001` *EMV table data*).

</td>
</tr>
<tr>
<td align="left" valign="top">

Chip entry modes

</td>
<td align="left" valign="top">

**Appendix J** (p.638), first two digits of Table 005 POS Entry Mode: `05` *Integrated circuit card (ICC) read – CVV data reliable (used for EMV chip read)*; `07` *Contactless chip read (used for contactless chip)*; `79` *Contact and Contactless chip fallback to manual*; `80` *Chip card capable – unaltered track data read (used for contact EMV fall back to swiped)*; `86` *Dual interface contactless chip to contact chip*; `95` *Integrated circuit card (ICC) read – CVV data unreliable*.

</td>
</tr>
<tr>
<td align="left" valign="top">

Cards supported for EMV

</td>
<td align="left" valign="top">

**§10.14.2.3 Supported Cards** (p.160-161): credit - American Express, Discover, MasterCard, Visa, STAR Signature Debit; debit - Interlink, Maestro, STAR West, STAR Southeast, STAR Northeast, NYCE, PULSE, Accel, Shazam; proprietary and fleet - Generic Proprietary (some issuers participating), Voyager, Wright Express.

</td>
</tr>
<tr>
<td align="left" valign="top">

PINless EMV

</td>
<td align="left" valign="top">

**§10.3.1** (p.106): *"Note: For EMV, POS PINless transactions are ONLY eligible with the US Common Debit AID as ‘No CVM’ and ‘No PIN Block’."*; card requirements *"For MSR, Card must be swiped at a POS device"*, *"For EMV, the card may be dipped or tapped"*.

</td>
</tr>
<tr>
<td align="left" valign="top">

EMV fallback

</td>
<td align="left" valign="top">

**§10.14.4 EMV Fallback Transaction Processing** (p.162): fallback is *"the acceptance of chip cards via magnetic-stripe processing at a chip-capable device"*; a chip card swiped at an EMV-enabled device must send entry mode `80`.

</td>
</tr>
<tr>
<td align="left" valign="top">

CA public keys

</td>
<td align="left" valign="top">

**§10.14.1** (p.159): *"In order to perform offline data authentication, a terminal must be configured with the necessary card scheme public keys."* The keys are loaded with the **CA Public Key File Load** (§11.9, p.212; Data Segment No. 132, §12.22, p.274-275).

</td>
</tr>
</tbody>
</table>

## Summary

- **89 EMV chip related real defects** of the 446 in the source, in **51 BRs / parts**: **49 EMV chip defects** (Part A) and **40 defects with an EMV chip part** (Part B) - **22 test data defects** and **67 test design / labelling defects**.
- They name **5,749 distinct chip TCs**: **5,163** in Part A (every TC of these rows is an `EMV Financial Transaction Request` with Segment 130: 2,638 contact `05`, 2,525 contactless `07`) and **620** in Part B.
- **Part A, 42 BRs:** EMV chip transactions are generated for a card that §10.14.2.3 does not list for EMV - 16 EBT, 10 stored value, 5 check, 1 loyalty and 10 PINless POS Debit networks that are not on the EMV debit list. The positives expect approval of a chip read the spec does not support for the card.
- **Part A, 7 PINless BRs of EMV debit networks** send PINless chip transactions with an AID that is not a US Common Debit AID - `A0000000041010` (BR9, BR11, BR20, BR27, BR65), `A0000000043060` (BR41), `A0000000033010` (BR55) - so by §10.3.1 they are not PINless-eligible.
- **4,944 of the 5,163 Part A TCs carry AID `A0000000041010`** - the AID this run uses for MasterCard credit (BR3) - as a stand-in for the card's own application; 90 carry `A0000000043060`; 86 carry `A0000000033010`; 43 have no AID in their chip data.
- **Part B:** chip fallback to manual `79` in the 17 PINless BRs (528 TCs); a PIN block in PINless chip TCs (51 TCs); CA Public Key File Load requests with a Segment 132 length above the maximum (51 TCs) and an 8-character Hardware Version (50 TCs); an EMV boundary TC with EMV Additional Information Indicator `000` (1 TC); EMV negatives without the violated element (8 TCs).
- More chip TCs sit in rows of non-EMV patterns (wrong Prompt Code card type, missing PINless Table 021, ...). Those rules are not EMV rules, so the rows are not EMV defects, but fixing the EMV rows alone will not make those TCs pass - see *Filter check*.

### EMV defect patterns

<table>
<thead>
<tr>
<th align="left" valign="top">Pattern (source)</th>
<th align="left" valign="top">Part</th>
<th align="left" valign="top">Defect group</th>
<th align="left" valign="top">BRs affected</th>
<th align="left" valign="top">Rows</th>
<th align="left" valign="top">TCs in the rows</th>
<th align="left" valign="top">Chip TCs</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

EMV chip transactions for cards not listed in §10.14.2.3 (EBT, stored value, check, loyalty, non-EMV PINless networks)

</td>
<td align="left" valign="top">

A (EMV S.No 3-49)

</td>
<td align="left" valign="top">

Test design / labelling defect

</td>
<td align="left" valign="top">

42: BR12, BR13, BR17, BR18, BR23, BR24, BR25, BR33, BR37, BR38, BR43, BR45, BR47, BR49, BR51, BR52, BR53, BR56, BR57, BR58, BR59, BR60, BR61, BR66, BR67, BR69, BR70, BR71, BR72, BR73, BR74, BR76, BR77, BR80, BR81, BR83, BR84, BR86, BR87, BR91, BR92, BR98

</td>
<td align="left" valign="top">

42

</td>
<td align="left" valign="top">

4,557

</td>
<td align="left" valign="top">

4,557

</td>
</tr>
<tr>
<td align="left" valign="top">

PINless EMV without a US Common Debit AID (§10.3.1)

</td>
<td align="left" valign="top">

A (EMV S.No 1-30)

</td>
<td align="left" valign="top">

Test design / labelling defect

</td>
<td align="left" valign="top">

7: BR9, BR11, BR20, BR27, BR41, BR55, BR65

</td>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

606

</td>
<td align="left" valign="top">

606

</td>
</tr>
<tr>
<td align="left" valign="top">

PINless keyed / fallback-to-manual entry (§10.3.1) - **B1: PINless chip fallback to manual entry (`79`)**

</td>
<td align="left" valign="top">

B (EMV S.No 50-66)

</td>
<td align="left" valign="top">

Test design / labelling defect

</td>
<td align="left" valign="top">

17: BR9, BR11, BR20, BR27, BR37, BR41, BR43, BR45, BR47, BR49, BR51, BR55, BR65, BR69, BR76, BR91, BR98

</td>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

1,056

</td>
<td align="left" valign="top">

528

</td>
</tr>
<tr>
<td align="left" valign="top">

PINless tests send an Encrypted PIN Block (§10.3.1) - **B2: PINless chip TCs that send a PIN block**

</td>
<td align="left" valign="top">

B (EMV S.No 67-83)

</td>
<td align="left" valign="top">

Test data defect

</td>
<td align="left" valign="top">

17: BR9, BR11, BR20, BR27, BR37, BR41, BR43, BR45, BR47, BR49, BR51, BR55, BR65, BR69, BR76, BR91, BR98

</td>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

119

</td>
<td align="left" valign="top">

51

</td>
</tr>
<tr>
<td align="left" valign="top">

CA Public Key File Segment 132 length counts an FS after every field, above its 77 maximum (§12.22) - **B3: CA Public Key File Load: Segment 132 length**

</td>
<td align="left" valign="top">

B (EMV S.No 84-85)

</td>
<td align="left" valign="top">

Test data defect

</td>
<td align="left" valign="top">

2: BRDE, BROP

</td>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

51

</td>
<td align="left" valign="top">

51

</td>
</tr>
<tr>
<td align="left" valign="top">

Hardware Version 8 characters where the layout gives 4 (Table / Software Load §11.7; CA Public Key File §12.22) - **B4: CA Public Key File Load: Hardware Version length**

</td>
<td align="left" valign="top">

B (EMV S.No 86-87)

</td>
<td align="left" valign="top">

Test data defect

</td>
<td align="left" valign="top">

2: BRDE, BROP

</td>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

96

</td>
<td align="left" valign="top">

50

</td>
</tr>
<tr>
<td align="left" valign="top">

Boundary tests that expect approval but send invalid values (Elements 12/41/44/49/58/79/99/191) - **B5: EMV Additional Information Indicator (Element 191) in a boundary test**

</td>
<td align="left" valign="top">

B (EMV S.No 88)

</td>
<td align="left" valign="top">

Test data defect

</td>
<td align="left" valign="top">

1: BRDE

</td>
<td align="left" valign="top">

1

</td>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

1

</td>
</tr>
<tr>
<td align="left" valign="top">

Negative tests that do not record the violated element (`violated_element_name` empty) - **B6: Negative tests of EMV structures that do not record the violated element**

</td>
<td align="left" valign="top">

B (EMV S.No 89)

</td>
<td align="left" valign="top">

Test design / labelling defect

</td>
<td align="left" valign="top">

1: BRDE

</td>
<td align="left" valign="top">

1

</td>
<td align="left" valign="top">

55

</td>
<td align="left" valign="top">

8

</td>
</tr>
<tr>
<td align="left" valign="top">

**Total**

</td>
<td align="left" valign="top">



</td>
<td align="left" valign="top">



</td>
<td align="left" valign="top">

51 BRs / parts

</td>
<td align="left" valign="top">

**89**

</td>
<td align="left" valign="top">

6,549

</td>
<td align="left" valign="top">

**5,749** distinct

</td>
</tr>
</tbody>
</table>

## EMV defects per BR

<table>
<thead>
<tr>
<th align="left" valign="top">#</th>
<th align="left" valign="top">BR</th>
<th align="left" valign="top">Network / program</th>
<th align="left" valign="top">EMV S.No</th>
<th align="left" valign="top">Real Defects S.No</th>
<th align="left" valign="top">EMV defects</th>
<th align="left" valign="top">Chip TCs with an EMV defect</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

1

</td>
<td align="left" valign="top">

**BR9**

</td>
<td align="left" valign="top">

PULSE PINless POS Debit

</td>
<td align="left" valign="top">

1, 50, 67

</td>
<td align="left" valign="top">

18, 16, 13

</td>
<td align="left" valign="top">

A: PINless EMV without US Common Debit AID<br>B1: chip fallback `79` in PINless<br>B2: PIN block in PINless chip TCs

</td>
<td align="left" valign="top">

117

</td>
</tr>
<tr>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**BR11**

</td>
<td align="left" valign="top">

STAR PINless POS Debit

</td>
<td align="left" valign="top">

2, 51, 68

</td>
<td align="left" valign="top">

27, 25, 22

</td>
<td align="left" valign="top">

A: PINless EMV without US Common Debit AID<br>B1: chip fallback `79` in PINless<br>B2: PIN block in PINless chip TCs

</td>
<td align="left" valign="top">

117

</td>
</tr>
<tr>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

**BR12**

</td>
<td align="left" valign="top">

Certegy Check

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

31

</td>
<td align="left" valign="top">

A: card not EMV-supported (§10.14.2.3)

</td>
<td align="left" valign="top">

59

</td>
</tr>
<tr>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

**BR13**

</td>
<td align="left" valign="top">

ECA/ TeleCheck Service Check

</td>
<td align="left" valign="top">

4

</td>
<td align="left" valign="top">

38

</td>
<td align="left" valign="top">

A: card not EMV-supported (§10.14.2.3)

</td>
<td align="left" valign="top">

58

</td>
</tr>
<tr>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

**BR17**

</td>
<td align="left" valign="top">

InComm Stored Value

</td>
<td align="left" valign="top">

5

</td>
<td align="left" valign="top">

49

</td>
<td align="left" valign="top">

A: card not EMV-supported (§10.14.2.3)

</td>
<td align="left" valign="top">

146

</td>
</tr>
<tr>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**BR18**

</td>
<td align="left" valign="top">

Safeway Stored Value

</td>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

56

</td>
<td align="left" valign="top">

A: card not EMV-supported (§10.14.2.3)

</td>
<td align="left" valign="top">

145

</td>
</tr>
<tr>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**BR20**

</td>
<td align="left" valign="top">

Accel PINless POS Debit

</td>
<td align="left" valign="top">

7, 52, 69

</td>
<td align="left" valign="top">

67, 65, 62

</td>
<td align="left" valign="top">

A: PINless EMV without US Common Debit AID<br>B1: chip fallback `79` in PINless<br>B2: PIN block in PINless chip TCs

</td>
<td align="left" valign="top">

117

</td>
</tr>
<tr>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

**BR23**

</td>
<td align="left" valign="top">

NetSpend Stored Value

</td>
<td align="left" valign="top">

8

</td>
<td align="left" valign="top">

78

</td>
<td align="left" valign="top">

A: card not EMV-supported (§10.14.2.3)

</td>
<td align="left" valign="top">

145

</td>
</tr>
<tr>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**BR24**

</td>
<td align="left" valign="top">

ESI Loyalty (Canada) Stored Value

</td>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

86

</td>
<td align="left" valign="top">

A: card not EMV-supported (§10.14.2.3)

</td>
<td align="left" valign="top">

145

</td>
</tr>
<tr>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

**BR25**

</td>
<td align="left" valign="top">

Everywhere Gift Card Stored Value

</td>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

94

</td>
<td align="left" valign="top">

A: card not EMV-supported (§10.14.2.3)

</td>
<td align="left" valign="top">

145

</td>
</tr>
<tr>
<td align="left" valign="top">

11

</td>
<td align="left" valign="top">

**BR27**

</td>
<td align="left" valign="top">

NYCE PINless POS Debit

</td>
<td align="left" valign="top">

11, 53, 70

</td>
<td align="left" valign="top">

105, 103, 100

</td>
<td align="left" valign="top">

A: PINless EMV without US Common Debit AID<br>B1: chip fallback `79` in PINless<br>B2: PIN block in PINless chip TCs

</td>
<td align="left" valign="top">

117

</td>
</tr>
<tr>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

**BR33**

</td>
<td align="left" valign="top">

First Data Loyalty solutions Loyalty

</td>
<td align="left" valign="top">

12

</td>
<td align="left" valign="top">

120

</td>
<td align="left" valign="top">

A: card not EMV-supported (§10.14.2.3)

</td>
<td align="left" valign="top">

87

</td>
</tr>
<tr>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

**BR37**

</td>
<td align="left" valign="top">

A Toda Hora Banco Popular PINless POS Debit

</td>
<td align="left" valign="top">

13, 54, 71

</td>
<td align="left" valign="top">

132, 135, 131

</td>
<td align="left" valign="top">

A: card not EMV-supported (§10.14.2.3)<br>B1: chip fallback `79` in PINless<br>B2: PIN block in PINless chip TCs

</td>
<td align="left" valign="top">

119

</td>
</tr>
<tr>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

**BR38**

</td>
<td align="left" valign="top">

A Toda Hora Banco Popular EBT

</td>
<td align="left" valign="top">

14

</td>
<td align="left" valign="top">

138

</td>
<td align="left" valign="top">

A: card not EMV-supported (§10.14.2.3)

</td>
<td align="left" valign="top">

114

</td>
</tr>
<tr>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

**BR41**

</td>
<td align="left" valign="top">

Maestro Direct PINless POS Debit

</td>
<td align="left" valign="top">

15, 55, 72

</td>
<td align="left" valign="top">

153, 151, 148

</td>
<td align="left" valign="top">

A: PINless EMV without US Common Debit AID<br>B1: chip fallback `79` in PINless<br>B2: PIN block in PINless chip TCs

</td>
<td align="left" valign="top">

122

</td>
</tr>
<tr>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

**BR43**

</td>
<td align="left" valign="top">

Bank of America PayPoint PINless POS Debit

</td>
<td align="left" valign="top">

16, 56, 73

</td>
<td align="left" valign="top">

158, 161, 157

</td>
<td align="left" valign="top">

A: card not EMV-supported (§10.14.2.3)<br>B1: chip fallback `79` in PINless<br>B2: PIN block in PINless chip TCs

</td>
<td align="left" valign="top">

119

</td>
</tr>
<tr>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

**BR45**

</td>
<td align="left" valign="top">

Wells Fargo PayPoint PINless POS Debit

</td>
<td align="left" valign="top">

17, 57, 74

</td>
<td align="left" valign="top">

167, 170, 166

</td>
<td align="left" valign="top">

A: card not EMV-supported (§10.14.2.3)<br>B1: chip fallback `79` in PINless<br>B2: PIN block in PINless chip TCs

</td>
<td align="left" valign="top">

119

</td>
</tr>
<tr>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

**BR47**

</td>
<td align="left" valign="top">

Bank of America Direct PINless POS Debit

</td>
<td align="left" valign="top">

18, 58, 75

</td>
<td align="left" valign="top">

176, 179, 175

</td>
<td align="left" valign="top">

A: card not EMV-supported (§10.14.2.3)<br>B1: chip fallback `79` in PINless<br>B2: PIN block in PINless chip TCs

</td>
<td align="left" valign="top">

119

</td>
</tr>
<tr>
<td align="left" valign="top">

19

</td>
<td align="left" valign="top">

**BR49**

</td>
<td align="left" valign="top">

ConnectPay PINless POS Debit

</td>
<td align="left" valign="top">

19, 59, 76

</td>
<td align="left" valign="top">

185, 188, 184

</td>
<td align="left" valign="top">

A: card not EMV-supported (§10.14.2.3)<br>B1: chip fallback `79` in PINless<br>B2: PIN block in PINless chip TCs

</td>
<td align="left" valign="top">

119

</td>
</tr>
<tr>
<td align="left" valign="top">

20

</td>
<td align="left" valign="top">

**BR51**

</td>
<td align="left" valign="top">

Wells Fargo Direct PINless POS Debit

</td>
<td align="left" valign="top">

20, 60, 77

</td>
<td align="left" valign="top">

194, 197, 193

</td>
<td align="left" valign="top">

A: card not EMV-supported (§10.14.2.3)<br>B1: chip fallback `79` in PINless<br>B2: PIN block in PINless chip TCs

</td>
<td align="left" valign="top">

119

</td>
</tr>
<tr>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

**BR52**

</td>
<td align="left" valign="top">

PayPoint Stored Value

</td>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

204

</td>
<td align="left" valign="top">

A: card not EMV-supported (§10.14.2.3)

</td>
<td align="left" valign="top">

145

</td>
</tr>
<tr>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

**BR53**

</td>
<td align="left" valign="top">

PayPoint Check

</td>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

210

</td>
<td align="left" valign="top">

A: card not EMV-supported (§10.14.2.3)

</td>
<td align="left" valign="top">

59

</td>
</tr>
<tr>
<td align="left" valign="top">

23

</td>
<td align="left" valign="top">

**BR55**

</td>
<td align="left" valign="top">

Interlink PINless POS Debit

</td>
<td align="left" valign="top">

23, 61, 78

</td>
<td align="left" valign="top">

221, 219, 216

</td>
<td align="left" valign="top">

A: PINless EMV without US Common Debit AID<br>B1: chip fallback `79` in PINless<br>B2: PIN block in PINless chip TCs

</td>
<td align="left" valign="top">

117

</td>
</tr>
<tr>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

**BR56**

</td>
<td align="left" valign="top">

HRS Stored Value

</td>
<td align="left" valign="top">

24

</td>
<td align="left" valign="top">

227

</td>
<td align="left" valign="top">

A: card not EMV-supported (§10.14.2.3)

</td>
<td align="left" valign="top">

145

</td>
</tr>
<tr>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

**BR57**

</td>
<td align="left" valign="top">

Walmart MDEX EBT

</td>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

231

</td>
<td align="left" valign="top">

A: card not EMV-supported (§10.14.2.3)

</td>
<td align="left" valign="top">

114

</td>
</tr>
<tr>
<td align="left" valign="top">

26

</td>
<td align="left" valign="top">

**BR58**

</td>
<td align="left" valign="top">

Bank of America/Deluxe EBT

</td>
<td align="left" valign="top">

26

</td>
<td align="left" valign="top">

236

</td>
<td align="left" valign="top">

A: card not EMV-supported (§10.14.2.3)

</td>
<td align="left" valign="top">

114

</td>
</tr>
<tr>
<td align="left" valign="top">

27

</td>
<td align="left" valign="top">

**BR59**

</td>
<td align="left" valign="top">

Transactive EBT (Texas) EBT

</td>
<td align="left" valign="top">

27

</td>
<td align="left" valign="top">

241

</td>
<td align="left" valign="top">

A: card not EMV-supported (§10.14.2.3)

</td>
<td align="left" valign="top">

114

</td>
</tr>
<tr>
<td align="left" valign="top">

28

</td>
<td align="left" valign="top">

**BR60**

</td>
<td align="left" valign="top">

The Home Depot Gift Card Stored Value

</td>
<td align="left" valign="top">

28

</td>
<td align="left" valign="top">

250

</td>
<td align="left" valign="top">

A: card not EMV-supported (§10.14.2.3)

</td>
<td align="left" valign="top">

145

</td>
</tr>
<tr>
<td align="left" valign="top">

29

</td>
<td align="left" valign="top">

**BR61**

</td>
<td align="left" valign="top">

First Data Standard Gift Card Stored Value

</td>
<td align="left" valign="top">

29

</td>
<td align="left" valign="top">

258

</td>
<td align="left" valign="top">

A: card not EMV-supported (§10.14.2.3)

</td>
<td align="left" valign="top">

145

</td>
</tr>
<tr>
<td align="left" valign="top">

30

</td>
<td align="left" valign="top">

**BR65**

</td>
<td align="left" valign="top">

Shazam PINless POS Debit

</td>
<td align="left" valign="top">

30, 62, 79

</td>
<td align="left" valign="top">

275, 273, 270

</td>
<td align="left" valign="top">

A: PINless EMV without US Common Debit AID<br>B1: chip fallback `79` in PINless<br>B2: PIN block in PINless chip TCs

</td>
<td align="left" valign="top">

117

</td>
</tr>
<tr>
<td align="left" valign="top">

31

</td>
<td align="left" valign="top">

**BR66**

</td>
<td align="left" valign="top">

Deluxe EBT

</td>
<td align="left" valign="top">

31

</td>
<td align="left" valign="top">

277

</td>
<td align="left" valign="top">

A: card not EMV-supported (§10.14.2.3)

</td>
<td align="left" valign="top">

114

</td>
</tr>
<tr>
<td align="left" valign="top">

32

</td>
<td align="left" valign="top">

**BR67**

</td>
<td align="left" valign="top">

Transactive EBT (Illinois) EBT

</td>
<td align="left" valign="top">

32

</td>
<td align="left" valign="top">

282

</td>
<td align="left" valign="top">

A: card not EMV-supported (§10.14.2.3)

</td>
<td align="left" valign="top">

114

</td>
</tr>
<tr>
<td align="left" valign="top">

33

</td>
<td align="left" valign="top">

**BR69**

</td>
<td align="left" valign="top">

A Toda Hora Global PINless POS Debit

</td>
<td align="left" valign="top">

33, 63, 80

</td>
<td align="left" valign="top">

290, 293, 289

</td>
<td align="left" valign="top">

A: card not EMV-supported (§10.14.2.3)<br>B1: chip fallback `79` in PINless<br>B2: PIN block in PINless chip TCs

</td>
<td align="left" valign="top">

119

</td>
</tr>
<tr>
<td align="left" valign="top">

34

</td>
<td align="left" valign="top">

**BR70**

</td>
<td align="left" valign="top">

A Toda Hora Global EBT

</td>
<td align="left" valign="top">

34

</td>
<td align="left" valign="top">

296

</td>
<td align="left" valign="top">

A: card not EMV-supported (§10.14.2.3)

</td>
<td align="left" valign="top">

114

</td>
</tr>
<tr>
<td align="left" valign="top">

35

</td>
<td align="left" valign="top">

**BR71**

</td>
<td align="left" valign="top">

Northeast Coalition of States EBT

</td>
<td align="left" valign="top">

35

</td>
<td align="left" valign="top">

301

</td>
<td align="left" valign="top">

A: card not EMV-supported (§10.14.2.3)

</td>
<td align="left" valign="top">

114

</td>
</tr>
<tr>
<td align="left" valign="top">

36

</td>
<td align="left" valign="top">

**BR72**

</td>
<td align="left" valign="top">

Western States EBT Association EBT

</td>
<td align="left" valign="top">

36

</td>
<td align="left" valign="top">

306

</td>
<td align="left" valign="top">

A: card not EMV-supported (§10.14.2.3)

</td>
<td align="left" valign="top">

114

</td>
</tr>
<tr>
<td align="left" valign="top">

37

</td>
<td align="left" valign="top">

**BR73**

</td>
<td align="left" valign="top">

Southern Alliance of States EBT

</td>
<td align="left" valign="top">

37

</td>
<td align="left" valign="top">

311

</td>
<td align="left" valign="top">

A: card not EMV-supported (§10.14.2.3)

</td>
<td align="left" valign="top">

114

</td>
</tr>
<tr>
<td align="left" valign="top">

38

</td>
<td align="left" valign="top">

**BR74**

</td>
<td align="left" valign="top">

Lockheed Martin INS EBT

</td>
<td align="left" valign="top">

38

</td>
<td align="left" valign="top">

316

</td>
<td align="left" valign="top">

A: card not EMV-supported (§10.14.2.3)

</td>
<td align="left" valign="top">

114

</td>
</tr>
<tr>
<td align="left" valign="top">

39

</td>
<td align="left" valign="top">

**BR76**

</td>
<td align="left" valign="top">

Credit Union 24-FID PINless POS Debit

</td>
<td align="left" valign="top">

39, 64, 81

</td>
<td align="left" valign="top">

324, 327, 323

</td>
<td align="left" valign="top">

A: card not EMV-supported (§10.14.2.3)<br>B1: chip fallback `79` in PINless<br>B2: PIN block in PINless chip TCs

</td>
<td align="left" valign="top">

119

</td>
</tr>
<tr>
<td align="left" valign="top">

40

</td>
<td align="left" valign="top">

**BR77**

</td>
<td align="left" valign="top">

Stored Value Systems Stored Value

</td>
<td align="left" valign="top">

40

</td>
<td align="left" valign="top">

334

</td>
<td align="left" valign="top">

A: card not EMV-supported (§10.14.2.3)

</td>
<td align="left" valign="top">

145

</td>
</tr>
<tr>
<td align="left" valign="top">

41

</td>
<td align="left" valign="top">

**BR80**

</td>
<td align="left" valign="top">

Nevada EBT

</td>
<td align="left" valign="top">

41

</td>
<td align="left" valign="top">

347

</td>
<td align="left" valign="top">

A: card not EMV-supported (§10.14.2.3)

</td>
<td align="left" valign="top">

121

</td>
</tr>
<tr>
<td align="left" valign="top">

42

</td>
<td align="left" valign="top">

**BR81**

</td>
<td align="left" valign="top">

Kentucky EBT

</td>
<td align="left" valign="top">

42

</td>
<td align="left" valign="top">

354

</td>
<td align="left" valign="top">

A: card not EMV-supported (§10.14.2.3)

</td>
<td align="left" valign="top">

121

</td>
</tr>
<tr>
<td align="left" valign="top">

43

</td>
<td align="left" valign="top">

**BR83**

</td>
<td align="left" valign="top">

ACS Direct EBT

</td>
<td align="left" valign="top">

43

</td>
<td align="left" valign="top">

362

</td>
<td align="left" valign="top">

A: card not EMV-supported (§10.14.2.3)

</td>
<td align="left" valign="top">

114

</td>
</tr>
<tr>
<td align="left" valign="top">

44

</td>
<td align="left" valign="top">

**BR84**

</td>
<td align="left" valign="top">

BUYCheck Check

</td>
<td align="left" valign="top">

44

</td>
<td align="left" valign="top">

369

</td>
<td align="left" valign="top">

A: card not EMV-supported (§10.14.2.3)

</td>
<td align="left" valign="top">

59

</td>
</tr>
<tr>
<td align="left" valign="top">

45

</td>
<td align="left" valign="top">

**BR86**

</td>
<td align="left" valign="top">

EDS EBT

</td>
<td align="left" valign="top">

45

</td>
<td align="left" valign="top">

376

</td>
<td align="left" valign="top">

A: card not EMV-supported (§10.14.2.3)

</td>
<td align="left" valign="top">

114

</td>
</tr>
<tr>
<td align="left" valign="top">

46

</td>
<td align="left" valign="top">

**BR87**

</td>
<td align="left" valign="top">

ACS WIC EBT

</td>
<td align="left" valign="top">

46

</td>
<td align="left" valign="top">

383

</td>
<td align="left" valign="top">

A: card not EMV-supported (§10.14.2.3)

</td>
<td align="left" valign="top">

121

</td>
</tr>
<tr>
<td align="left" valign="top">

47

</td>
<td align="left" valign="top">

**BR91**

</td>
<td align="left" valign="top">

Optis (Omaha) Cycle PINless POS Debit

</td>
<td align="left" valign="top">

47, 65, 82

</td>
<td align="left" valign="top">

396, 399, 395

</td>
<td align="left" valign="top">

A: card not EMV-supported (§10.14.2.3)<br>B1: chip fallback `79` in PINless<br>B2: PIN block in PINless chip TCs

</td>
<td align="left" valign="top">

119

</td>
</tr>
<tr>
<td align="left" valign="top">

48

</td>
<td align="left" valign="top">

**BR92**

</td>
<td align="left" valign="top">

LML Check Service Check

</td>
<td align="left" valign="top">

48

</td>
<td align="left" valign="top">

404

</td>
<td align="left" valign="top">

A: card not EMV-supported (§10.14.2.3)

</td>
<td align="left" valign="top">

59

</td>
</tr>
<tr>
<td align="left" valign="top">

49

</td>
<td align="left" valign="top">

**BR98**

</td>
<td align="left" valign="top">

Jeanie Direct PINless POS Debit

</td>
<td align="left" valign="top">

49, 66, 83

</td>
<td align="left" valign="top">

424, 427, 423

</td>
<td align="left" valign="top">

A: card not EMV-supported (§10.14.2.3)<br>B1: chip fallback `79` in PINless<br>B2: PIN block in PINless chip TCs

</td>
<td align="left" valign="top">

119

</td>
</tr>
<tr>
<td align="left" valign="top">

50

</td>
<td align="left" valign="top">

**BRDE**

</td>
<td align="left" valign="top">

Data Element Validation (shared part)

</td>
<td align="left" valign="top">

84, 86, 88, 89

</td>
<td align="left" valign="top">

437, 436, 434, 442

</td>
<td align="left" valign="top">

B3: Segment 132 length<br>B4: Hardware Version (CA Public Key File)<br>B5: Element 191 value<br>B6: EMV negatives without violated element

</td>
<td align="left" valign="top">

56

</td>
</tr>
<tr>
<td align="left" valign="top">

51

</td>
<td align="left" valign="top">

**BROP**

</td>
<td align="left" valign="top">

Terminal & Host Operations (shared part)

</td>
<td align="left" valign="top">

85, 87

</td>
<td align="left" valign="top">

445, 444

</td>
<td align="left" valign="top">

B3: Segment 132 length<br>B4: Hardware Version (CA Public Key File)

</td>
<td align="left" valign="top">

2

</td>
</tr>
</tbody>
</table>

## Part A - EMV chip defects (EMV S.No 1-49)

Rows copied unchanged from the source; only the S.No cell carries the new EMV S.No. Each BR line gives the Real Defects S.No and the full-report S.No of the row.

### BR9 - PULSE PINless POS Debit (EMV S.No 1)

Folder `final_run\pulse_pinless_debit` · 280 TCs · 384 test-data files · build `atl105-full-generated-942519bf44` · Real Defects S.No 18 · full-report S.No 83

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

**86 TCs**<br>TC-015267 to TC-015329 (63 TCs)<br>TC-015508 to TC-015515 (8 TCs)<br>TC-015534 to TC-015535 (2 TCs)<br>TC-015541 to TC-015544 (4 TCs)<br>TC-015550 to TC-015551 (2 TCs)<br>TC-015557 to TC-015558 (2 TCs)<br>TC-015564 to TC-015566 (3 TCs)<br>TC-015569 to TC-015570 (2 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(wrong chip application for PINless)

</td>
<td align="left" valign="top">

**PINless EMV requests use the MasterCard AID instead of a US Common Debit AID.**<br><br>**§10.3.1** (p.106): *"Note: For EMV, POS PINless transactions are ONLY eligible with the US Common Debit AID as ‘No CVM’ and ‘No PIN Block’."* (§10.14.1, p.159-160, describes the Common AIDs: Visa Common AID, US Maestro AID, DNA Shared Debit AID, Discover Common AID.)<br><br>**86 TCs** carry AID `A0000000041010` - the AID this run uses for MasterCard credit (BR3).<br><br>**Effect:** by the spec these chip transactions are not PINless-eligible.<br><br>**Fix:** use the US Common Debit AID of the client's PINless test card (tags 9F06/84) with No-CVM chip data.

</td>
<td align="left" valign="top">

**Test case:** **TC-015267** (BR9_TS1_TC3)<br><br>**Name:** *"BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br><br>**Goal:** a PINless EMV purchase.<br><br>**File:** `TD-TC-015267.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `05` (Segments 100, 101, 102, 111, 130). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `088`.** **Prompt Code** = `0` + `001` (POS Purchase/Capture, BUYPASS fleet) ✅; **Account Number** = `5562714365202345`; **Card Discretionary Block Data** = `28102019059385889512`; **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `152671`; **Terminal Identifier** = `JX41894821001`.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `042`:**<br>• Table `005` POS Entry Mode = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` Terminal Capability = `12`<br>• Table `030` POS Condition Code = `0100000004`<br><br>**Step 4:** **Segment 130 (EMV chip data), Length `0204`.** Chip data length `147`, AID `A0000000041010` ❌; additional info `001`/`EMVYES`.<br><br>**Step 5:** **Segment 102 (Product Code Data), Length `029`.** Product `400`, Unit `U`, Qty `01`, Unit Price `21500`, Product Amount `1500`.<br><br>**Step 6:** **Segment 101 (Fleet Data), Length `035`.** Odometer `0128345`, VehicleNumber `0042`.<br><br>**Step 7: What is wrong.** AID `A0000000041010` is not a US Common Debit AID.<br><br>**Step 8: Corrected version.** Chip data built with the test card's US Common Debit AID (9F06/84) and No-CVM results.

</td>
</tr>
</tbody>
</table>

### BR11 - STAR PINless POS Debit (EMV S.No 2)

Folder `final_run\star_pinless_debit` · 280 TCs · 384 test-data files · build `atl105-full-generated-3b83af6455` · Real Defects S.No 27 · full-report S.No 110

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

**86 TCs**<br>TC-016082 to TC-016144 (63 TCs)<br>TC-016323 to TC-016330 (8 TCs)<br>TC-016349 to TC-016350 (2 TCs)<br>TC-016356 to TC-016359 (4 TCs)<br>TC-016365 to TC-016366 (2 TCs)<br>TC-016372 to TC-016373 (2 TCs)<br>TC-016379 to TC-016381 (3 TCs)<br>TC-016384 to TC-016385 (2 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(wrong chip application for PINless)

</td>
<td align="left" valign="top">

**PINless EMV requests use the MasterCard AID instead of a US Common Debit AID.**<br><br>**§10.3.1** (p.106): *"Note: For EMV, POS PINless transactions are ONLY eligible with the US Common Debit AID as ‘No CVM’ and ‘No PIN Block’."* (§10.14.1, p.159-160, describes the Common AIDs: Visa Common AID, US Maestro AID, DNA Shared Debit AID, Discover Common AID.)<br><br>**86 TCs** carry AID `A0000000041010` - the AID this run uses for MasterCard credit (BR3).<br><br>**Effect:** by the spec these chip transactions are not PINless-eligible.<br><br>**Fix:** use the US Common Debit AID of the client's PINless test card (tags 9F06/84) with No-CVM chip data.

</td>
<td align="left" valign="top">

**Test case:** **TC-016082** (BR11_TS1_TC3)<br><br>**Name:** *"BUYPASS ATL105 STAR PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br><br>**Goal:** a PINless EMV purchase.<br><br>**File:** `TD-TC-016082.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `05` (Segments 100, 101, 102, 111, 130). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `088`.** **Prompt Code** = `0` + `001` (POS Purchase/Capture, BUYPASS fleet) ✅; **Account Number** = `5533769022256650`; **Card Discretionary Block Data** = `29082010075718467812`; **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `160821`; **Terminal Identifier** = `JX41894821001`.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `042`:**<br>• Table `005` POS Entry Mode = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` Terminal Capability = `12`<br>• Table `030` POS Condition Code = `0100000004`<br><br>**Step 4:** **Segment 130 (EMV chip data), Length `0204`.** Chip data length `147`, AID `A0000000041010` ❌; additional info `001`/`EMVYES`.<br><br>**Step 5:** **Segment 102 (Product Code Data), Length `029`.** Product `400`, Unit `U`, Qty `01`, Unit Price `21500`, Product Amount `1500`.<br><br>**Step 6:** **Segment 101 (Fleet Data), Length `035`.** Odometer `0128345`, VehicleNumber `0042`.<br><br>**Step 7: What is wrong.** AID `A0000000041010` is not a US Common Debit AID.<br><br>**Step 8: Corrected version.** Chip data built with the test card's US Common Debit AID (9F06/84) and No-CVM results.

</td>
</tr>
</tbody>
</table>

### BR12 - Certegy Check (EMV S.No 3)

Folder `final_run\certegy_check` · 177 TCs · 185 test-data files · build `atl105-full-generated-f4f14f1f9a` · Real Defects S.No 31 · full-report S.No 122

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

**59 TCs**<br>TC-016389 to TC-016409 (21 TCs)<br>TC-016411 to TC-016431 (21 TCs)<br>TC-016433<br>TC-016566 to TC-016567 (2 TCs)<br>TC-016573 to TC-016576 (4 TCs)<br>TC-016582 to TC-016583 (2 TCs)<br>TC-016592 to TC-016594 (3 TCs)<br>TC-016598 to TC-016599 (2 TCs)<br>TC-016601 to TC-016603 (3 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(scenario not supported for this card)

</td>
<td align="left" valign="top">

**EMV chip transactions are generated for a card the spec does not list as EMV-supported.**<br><br>§10.14.2.3 *Supported Cards* (PDF p.160-161): credit cards supported for EMV processing = **American Express, Discover, MasterCard, Visa, STAR Signature Debit**; debit cards = **Interlink, Maestro, STAR West/Southeast/Northeast, NYCE, PULSE, Accel, Shazam**; proprietary and fleet cards = **Generic Proprietary (some issuers participating), Voyager, Wright Express**.<br><br>**Certegy Check** is not in these lists, yet **59 TCs** (51 positive) send an **EMV Financial Transaction Request** with Segment 130 chip data (AID `A0000000041010` - the value this run uses for MasterCard credit). The TCs themselves carry the note *"EMV AID for CERTEGY CHECK pending SME (SME-EMV-01)"*.<br><br>**Effect:** positives expect approval of a chip read the spec does not support for this card; the result says nothing about this BR's real processing.<br><br>**Fix:** drop the EMV contact / contactless / chip-fallback scenarios for this BR (use swipe/manual per its Ch. 10 section), unless BUYPASS confirms EMV support in writing.

</td>
<td align="left" valign="top">

**Test case:** **TC-016389** (BR12_TS1_TC4)<br><br>**Name:** *"BUYPASS ATL105 Certegy Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br><br>**Goal:** a chip-card transaction of this BR.<br><br>**File:** `TD-TC-016389.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `088`.** **Prompt Code** = `0` + `041` (POS Purchase/Capture, Certegy (Formerly Telecredit) Check) ✅; **Account Number** = `5560878923628432`; **Card Discretionary Block Data** = `31072017115628472710`; **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `163891`; **Terminal Identifier** = `JX41894821001`.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `042`:**<br>• Table `005` POS Entry Mode = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` Terminal Capability = `12`<br>• Table `030` POS Condition Code = `0100000004`<br><br>**Step 4:** **Segment 130 (EMV chip data), Length `0204`.** Chip data length `147`, AID `A0000000041010` ❌; additional info `001`/`EMVYES`. ❌<br><br>**Step 5: What is wrong.** An EMV request with chip data is sent for Certegy Check, which §10.14.2.3 does not list for EMV processing; the AID `A0000000041010` is a stand-in.<br><br>**Step 6: Corrected version.** Not applicable - remove the EMV scenario (or keep it only after written BUYPASS confirmation and with the card's real AID).

</td>
</tr>
</tbody>
</table>

### BR13 - ECA/ TeleCheck Service Check (EMV S.No 4)

Folder `final_run\eca_telecheck_service_check` · 178 TCs · 186 test-data files · build `atl105-full-generated-afcbdad2d0` · Real Defects S.No 38 · full-report S.No 135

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

**58 TCs**<br>TC-016604 to TC-016625 (22 TCs)<br>TC-016627 to TC-016648 (22 TCs)<br>TC-016650<br>TC-016784 to TC-016785 (2 TCs)<br>TC-016791 to TC-016794 (4 TCs)<br>TC-016800 to TC-016801 (2 TCs)<br>TC-016809 to TC-016811 (3 TCs)<br>TC-016815 to TC-016816 (2 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(scenario not supported for this card)

</td>
<td align="left" valign="top">

**EMV chip transactions are generated for a card the spec does not list as EMV-supported.**<br><br>§10.14.2.3 *Supported Cards* (PDF p.160-161): credit cards supported for EMV processing = **American Express, Discover, MasterCard, Visa, STAR Signature Debit**; debit cards = **Interlink, Maestro, STAR West/Southeast/Northeast, NYCE, PULSE, Accel, Shazam**; proprietary and fleet cards = **Generic Proprietary (some issuers participating), Voyager, Wright Express**.<br><br>**ECA/ TeleCheck Service Check** is not in these lists, yet **58 TCs** (53 positive) send an **EMV Financial Transaction Request** with Segment 130 chip data (AID `A0000000041010` - the value this run uses for MasterCard credit). The TCs themselves carry the note *"EMV AID for ECA_TELECHECK_SERVICE CHECK pending SME (SME-EMV-01)"*.<br><br>**Effect:** positives expect approval of a chip read the spec does not support for this card; the result says nothing about this BR's real processing.<br><br>**Fix:** drop the EMV contact / contactless / chip-fallback scenarios for this BR (use swipe/manual per its Ch. 10 section), unless BUYPASS confirms EMV support in writing.

</td>
<td align="left" valign="top">

**Test case:** **TC-016604** (BR13_TS1_TC4)<br><br>**Name:** *"BUYPASS ATL105 ECA/ TeleCheck Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br><br>**Goal:** a chip-card transaction of this BR.<br><br>**File:** `TD-TC-016604.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `088`.** **Prompt Code** = `0` + `041` (POS Purchase/Capture, Certegy (Formerly Telecredit) Check) ✅; **Account Number** = `5560964278540875`; **Card Discretionary Block Data** = `27092015127333912110`; **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `166041`; **Terminal Identifier** = `JX41894821001`.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `042`:**<br>• Table `005` POS Entry Mode = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` Terminal Capability = `12`<br>• Table `030` POS Condition Code = `0100000004`<br><br>**Step 4:** **Segment 130 (EMV chip data), Length `0204`.** Chip data length `147`, AID `A0000000041010` ❌; additional info `001`/`EMVYES`. ❌<br><br>**Step 5: What is wrong.** An EMV request with chip data is sent for ECA/ TeleCheck Service Check, which §10.14.2.3 does not list for EMV processing; the AID `A0000000041010` is a stand-in.<br><br>**Step 6: Corrected version.** Not applicable - remove the EMV scenario (or keep it only after written BUYPASS confirmation and with the card's real AID).

</td>
</tr>
</tbody>
</table>

### BR17 - InComm Stored Value (EMV S.No 5)

Folder `final_run\incomm_stored_value` · 555 TCs · 924 test-data files · build `atl105-full-generated-131df00c61` · Real Defects S.No 49 · full-report S.No 173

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

**146 TCs**<br>TC-018177 to TC-018192 (16 TCs)<br>TC-018194 to TC-018209 (16 TCs)<br>TC-018308 to TC-018344 (37 TCs)<br>TC-018346 to TC-018382 (37 TCs)<br>TC-018384<br>TC-018589 to TC-018591 (3 TCs)<br>TC-018593 to TC-018595 (3 TCs)<br>TC-018615 to TC-018617 (3 TCs)<br>TC-018619 to TC-018621 (3 TCs)<br>TC-018761 to TC-018762 (2 TCs)<br>TC-018768 to TC-018769 (2 TCs)<br>TC-018775 to TC-018778 (4 TCs)<br>TC-018789 to TC-018790 (2 TCs)<br>TC-018792 to TC-018793 (2 TCs)<br>TC-018805 to TC-018806 (2 TCs)<br>TC-018812 to TC-018813 (2 TCs)<br>TC-018820 to TC-018823 (4 TCs)<br>TC-018825 to TC-018831 (7 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(scenario not supported for this card)

</td>
<td align="left" valign="top">

**EMV chip transactions are generated for a card the spec does not list as EMV-supported.**<br><br>§10.14.2.3 *Supported Cards* (PDF p.160-161): credit cards supported for EMV processing = **American Express, Discover, MasterCard, Visa, STAR Signature Debit**; debit cards = **Interlink, Maestro, STAR West/Southeast/Northeast, NYCE, PULSE, Accel, Shazam**; proprietary and fleet cards = **Generic Proprietary (some issuers participating), Voyager, Wright Express**.<br><br>**InComm Stored Value** is not in these lists, yet **146 TCs** (109 positive) send an **EMV Financial Transaction Request** with Segment 130 chip data (AID `A0000000041010` - the value this run uses for MasterCard credit). The TCs themselves carry the note *"EMV AID for INCOMM STORED_VALUE pending SME (SME-EMV-01)"*.<br><br>**Effect:** positives expect approval of a chip read the spec does not support for this card; the result says nothing about this BR's real processing.<br><br>**Fix:** drop the EMV contact / contactless / chip-fallback scenarios for this BR (use swipe/manual per its Ch. 10 section), unless BUYPASS confirms EMV support in writing.

</td>
<td align="left" valign="top">

**Test case:** **TC-018177** (BR17_TS1_TC2)<br><br>**Name:** *"BUYPASS ATL105 InComm Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br><br>**Goal:** a chip-card transaction of this BR.<br><br>**File:** `TD-TC-018177.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `088`.** **Prompt Code** = `0` + `078` (POS Purchase/Capture, Phone (stored value)) ✅; **Account Number** = `5564258098230916`; **Card Discretionary Block Data** = `31012013746667380410`; **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `181771`; **Terminal Identifier** = `JX41894821001`.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `042`:**<br>• Table `005` POS Entry Mode = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` Terminal Capability = `12`<br>• Table `030` POS Condition Code = `0100000004`<br><br>**Step 4:** **Segment 130 (EMV chip data), Length `0204`.** Chip data length `147`, AID `A0000000041010` ❌; additional info `001`/`EMVYES`. ❌<br><br>**Step 5: What is wrong.** An EMV request with chip data is sent for InComm Stored Value, which §10.14.2.3 does not list for EMV processing; the AID `A0000000041010` is a stand-in.<br><br>**Step 6: Corrected version.** Not applicable - remove the EMV scenario (or keep it only after written BUYPASS confirmation and with the card's real AID).

</td>
</tr>
</tbody>
</table>

### BR18 - Safeway Stored Value (EMV S.No 6)

Folder `final_run\safeway_stored_value` · 542 TCs · 905 test-data files · build `atl105-full-generated-51fcacc8c8` · Real Defects S.No 56 · full-report S.No 186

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

**145 TCs**<br>TC-018832 to TC-018847 (16 TCs)<br>TC-018849 to TC-018864 (16 TCs)<br>TC-018963 to TC-018999 (37 TCs)<br>TC-019001 to TC-019037 (37 TCs)<br>TC-019039<br>TC-019245 to TC-019247 (3 TCs)<br>TC-019249 to TC-019251 (3 TCs)<br>TC-019271 to TC-019273 (3 TCs)<br>TC-019275 to TC-019277 (3 TCs)<br>TC-019397 to TC-019398 (2 TCs)<br>TC-019404 to TC-019405 (2 TCs)<br>TC-019411 to TC-019414 (4 TCs)<br>TC-019425 to TC-019426 (2 TCs)<br>TC-019428 to TC-019429 (2 TCs)<br>TC-019441 to TC-019442 (2 TCs)<br>TC-019448 to TC-019449 (2 TCs)<br>TC-019456<br>TC-019458 to TC-019460 (3 TCs)<br>TC-019462 to TC-019467 (6 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(scenario not supported for this card)

</td>
<td align="left" valign="top">

**EMV chip transactions are generated for a card the spec does not list as EMV-supported.**<br><br>§10.14.2.3 *Supported Cards* (PDF p.160-161): credit cards supported for EMV processing = **American Express, Discover, MasterCard, Visa, STAR Signature Debit**; debit cards = **Interlink, Maestro, STAR West/Southeast/Northeast, NYCE, PULSE, Accel, Shazam**; proprietary and fleet cards = **Generic Proprietary (some issuers participating), Voyager, Wright Express**.<br><br>**Safeway Stored Value** is not in these lists, yet **145 TCs** (109 positive) send an **EMV Financial Transaction Request** with Segment 130 chip data (AID `A0000000041010` - the value this run uses for MasterCard credit). The TCs themselves carry the note *"EMV AID for SAFEWAY STORED_VALUE pending SME (SME-EMV-01)"*.<br><br>**Effect:** positives expect approval of a chip read the spec does not support for this card; the result says nothing about this BR's real processing.<br><br>**Fix:** drop the EMV contact / contactless / chip-fallback scenarios for this BR (use swipe/manual per its Ch. 10 section), unless BUYPASS confirms EMV support in writing.

</td>
<td align="left" valign="top">

**Test case:** **TC-018832** (BR18_TS1_TC2)<br><br>**Name:** *"BUYPASS ATL105 Safeway Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br><br>**Goal:** a chip-card transaction of this BR.<br><br>**File:** `TD-TC-018832.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `088`.** **Prompt Code** = `0` + `078` (POS Purchase/Capture, Phone (stored value)) ✅; **Account Number** = `5533154423091024`; **Card Discretionary Block Data** = `32072017784093151510`; **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `188321`; **Terminal Identifier** = `JX41894821001`.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `042`:**<br>• Table `005` POS Entry Mode = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` Terminal Capability = `12`<br>• Table `030` POS Condition Code = `0100000004`<br><br>**Step 4:** **Segment 130 (EMV chip data), Length `0204`.** Chip data length `147`, AID `A0000000041010` ❌; additional info `001`/`EMVYES`. ❌<br><br>**Step 5: What is wrong.** An EMV request with chip data is sent for Safeway Stored Value, which §10.14.2.3 does not list for EMV processing; the AID `A0000000041010` is a stand-in.<br><br>**Step 6: Corrected version.** Not applicable - remove the EMV scenario (or keep it only after written BUYPASS confirmation and with the card's real AID).

</td>
</tr>
</tbody>
</table>

### BR20 - Accel PINless POS Debit (EMV S.No 7)

Folder `final_run\accel_pinless_debit` · 279 TCs · 383 test-data files · build `atl105-full-generated-78ea30b40d` · Real Defects S.No 67 · full-report S.No 213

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

**86 TCs**<br>TC-019975 to TC-020037 (63 TCs)<br>TC-020215 to TC-020222 (8 TCs)<br>TC-020241 to TC-020242 (2 TCs)<br>TC-020248 to TC-020251 (4 TCs)<br>TC-020257 to TC-020258 (2 TCs)<br>TC-020264 to TC-020265 (2 TCs)<br>TC-020271 to TC-020273 (3 TCs)<br>TC-020276 to TC-020277 (2 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(wrong chip application for PINless)

</td>
<td align="left" valign="top">

**PINless EMV requests use the MasterCard AID instead of a US Common Debit AID.**<br><br>**§10.3.1** (p.106): *"Note: For EMV, POS PINless transactions are ONLY eligible with the US Common Debit AID as ‘No CVM’ and ‘No PIN Block’."* (§10.14.1, p.159-160, describes the Common AIDs: Visa Common AID, US Maestro AID, DNA Shared Debit AID, Discover Common AID.)<br><br>**86 TCs** carry AID `A0000000041010` - the AID this run uses for MasterCard credit (BR3).<br><br>**Effect:** by the spec these chip transactions are not PINless-eligible.<br><br>**Fix:** use the US Common Debit AID of the client's PINless test card (tags 9F06/84) with No-CVM chip data.

</td>
<td align="left" valign="top">

**Test case:** **TC-019975** (BR20_TS1_TC3)<br><br>**Name:** *"BUYPASS ATL105 Accel PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br><br>**Goal:** a PINless EMV purchase.<br><br>**File:** `TD-TC-019975.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `05` (Segments 100, 101, 102, 111, 130). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `088`.** **Prompt Code** = `0` + `001` (POS Purchase/Capture, BUYPASS fleet) ✅; **Account Number** = `5532405945153473`; **Card Discretionary Block Data** = `27112010510471945712`; **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `199751`; **Terminal Identifier** = `JX41894821001`.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `042`:**<br>• Table `005` POS Entry Mode = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` Terminal Capability = `12`<br>• Table `030` POS Condition Code = `0100000004`<br><br>**Step 4:** **Segment 130 (EMV chip data), Length `0204`.** Chip data length `147`, AID `A0000000041010` ❌; additional info `001`/`EMVYES`.<br><br>**Step 5:** **Segment 102 (Product Code Data), Length `029`.** Product `400`, Unit `U`, Qty `01`, Unit Price `21500`, Product Amount `1500`.<br><br>**Step 6:** **Segment 101 (Fleet Data), Length `035`.** Odometer `0128345`, VehicleNumber `0042`.<br><br>**Step 7: What is wrong.** AID `A0000000041010` is not a US Common Debit AID.<br><br>**Step 8: Corrected version.** Chip data built with the test card's US Common Debit AID (9F06/84) and No-CVM results.

</td>
</tr>
</tbody>
</table>

### BR23 - NetSpend Stored Value (EMV S.No 8)

Folder `final_run\netspend_stored_value` · 542 TCs · 905 test-data files · build `atl105-full-generated-a6ac512e84` · Real Defects S.No 78 · full-report S.No 245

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

**145 TCs**<br>TC-021084 to TC-021099 (16 TCs)<br>TC-021101 to TC-021116 (16 TCs)<br>TC-021215 to TC-021251 (37 TCs)<br>TC-021253 to TC-021289 (37 TCs)<br>TC-021291<br>TC-021497 to TC-021499 (3 TCs)<br>TC-021501 to TC-021503 (3 TCs)<br>TC-021523 to TC-021525 (3 TCs)<br>TC-021527 to TC-021529 (3 TCs)<br>TC-021649 to TC-021650 (2 TCs)<br>TC-021656 to TC-021657 (2 TCs)<br>TC-021663 to TC-021666 (4 TCs)<br>TC-021677 to TC-021678 (2 TCs)<br>TC-021680 to TC-021681 (2 TCs)<br>TC-021693 to TC-021694 (2 TCs)<br>TC-021700 to TC-021701 (2 TCs)<br>TC-021708<br>TC-021710 to TC-021712 (3 TCs)<br>TC-021714 to TC-021719 (6 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(scenario not supported for this card)

</td>
<td align="left" valign="top">

**EMV chip transactions are generated for a card the spec does not list as EMV-supported.**<br><br>§10.14.2.3 *Supported Cards* (PDF p.160-161): credit cards supported for EMV processing = **American Express, Discover, MasterCard, Visa, STAR Signature Debit**; debit cards = **Interlink, Maestro, STAR West/Southeast/Northeast, NYCE, PULSE, Accel, Shazam**; proprietary and fleet cards = **Generic Proprietary (some issuers participating), Voyager, Wright Express**.<br><br>**NetSpend Stored Value** is not in these lists, yet **145 TCs** (109 positive) send an **EMV Financial Transaction Request** with Segment 130 chip data (AID `A0000000041010` - the value this run uses for MasterCard credit). The TCs themselves carry the note *"EMV AID for NETSPEND STORED_VALUE pending SME (SME-EMV-01)"*.<br><br>**Effect:** positives expect approval of a chip read the spec does not support for this card; the result says nothing about this BR's real processing.<br><br>**Fix:** drop the EMV contact / contactless / chip-fallback scenarios for this BR (use swipe/manual per its Ch. 10 section), unless BUYPASS confirms EMV support in writing.

</td>
<td align="left" valign="top">

**Test case:** **TC-021084** (BR23_TS1_TC2)<br><br>**Name:** *"BUYPASS ATL105 NetSpend Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br><br>**Goal:** a chip-card transaction of this BR.<br><br>**File:** `TD-TC-021084.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `088`.** **Prompt Code** = `0` + `078` (POS Purchase/Capture, Phone (stored value)) ✅; **Account Number** = `5561249731599802`; **Card Discretionary Block Data** = `27082018439883549210`; **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `210841`; **Terminal Identifier** = `JX41894821001`.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `042`:**<br>• Table `005` POS Entry Mode = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` Terminal Capability = `12`<br>• Table `030` POS Condition Code = `0100000004`<br><br>**Step 4:** **Segment 130 (EMV chip data), Length `0204`.** Chip data length `147`, AID `A0000000041010` ❌; additional info `001`/`EMVYES`. ❌<br><br>**Step 5: What is wrong.** An EMV request with chip data is sent for NetSpend Stored Value, which §10.14.2.3 does not list for EMV processing; the AID `A0000000041010` is a stand-in.<br><br>**Step 6: Corrected version.** Not applicable - remove the EMV scenario (or keep it only after written BUYPASS confirmation and with the card's real AID).

</td>
</tr>
</tbody>
</table>

### BR24 - ESI Loyalty (Canada) Stored Value (EMV S.No 9)

Folder `final_run\esi_loyalty_canada_stored_value` · 542 TCs · 905 test-data files · build `atl105-full-generated-ed6f951890` · Real Defects S.No 86 · full-report S.No 259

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

**145 TCs**<br>TC-021720 to TC-021735 (16 TCs)<br>TC-021737 to TC-021752 (16 TCs)<br>TC-021851 to TC-021887 (37 TCs)<br>TC-021889 to TC-021925 (37 TCs)<br>TC-021927<br>TC-022133 to TC-022135 (3 TCs)<br>TC-022137 to TC-022139 (3 TCs)<br>TC-022159 to TC-022161 (3 TCs)<br>TC-022163 to TC-022165 (3 TCs)<br>TC-022285 to TC-022286 (2 TCs)<br>TC-022292 to TC-022293 (2 TCs)<br>TC-022299 to TC-022302 (4 TCs)<br>TC-022313 to TC-022314 (2 TCs)<br>TC-022316 to TC-022317 (2 TCs)<br>TC-022329 to TC-022330 (2 TCs)<br>TC-022336 to TC-022337 (2 TCs)<br>TC-022344<br>TC-022346 to TC-022348 (3 TCs)<br>TC-022350 to TC-022355 (6 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(scenario not supported for this card)

</td>
<td align="left" valign="top">

**EMV chip transactions are generated for a card the spec does not list as EMV-supported.**<br><br>§10.14.2.3 *Supported Cards* (PDF p.160-161): credit cards supported for EMV processing = **American Express, Discover, MasterCard, Visa, STAR Signature Debit**; debit cards = **Interlink, Maestro, STAR West/Southeast/Northeast, NYCE, PULSE, Accel, Shazam**; proprietary and fleet cards = **Generic Proprietary (some issuers participating), Voyager, Wright Express**.<br><br>**ESI Loyalty (Canada) Stored Value** is not in these lists, yet **145 TCs** (109 positive) send an **EMV Financial Transaction Request** with Segment 130 chip data (AID `A0000000041010` - the value this run uses for MasterCard credit). The TCs themselves carry the note *"EMV AID for ESI_LOYALTY_CANADA STORED_VALUE pending SME (SME-EMV-01)"*.<br><br>**Effect:** positives expect approval of a chip read the spec does not support for this card; the result says nothing about this BR's real processing.<br><br>**Fix:** drop the EMV contact / contactless / chip-fallback scenarios for this BR (use swipe/manual per its Ch. 10 section), unless BUYPASS confirms EMV support in writing.

</td>
<td align="left" valign="top">

**Test case:** **TC-021720** (BR24_TS1_TC2)<br><br>**Name:** *"BUYPASS ATL105 ESI Loyalty (Canada) Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br><br>**Goal:** a chip-card transaction of this BR.<br><br>**File:** `TD-TC-021720.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `088`.** **Prompt Code** = `0` + `078` (POS Purchase/Capture, Phone (stored value)) ✅; **Account Number** = `5563665426020051`; **Card Discretionary Block Data** = `28122013897230864810`; **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `217201`; **Terminal Identifier** = `JX41894821001`.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `042`:**<br>• Table `005` POS Entry Mode = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` Terminal Capability = `12`<br>• Table `030` POS Condition Code = `0100000004`<br><br>**Step 4:** **Segment 130 (EMV chip data), Length `0204`.** Chip data length `147`, AID `A0000000041010` ❌; additional info `001`/`EMVYES`. ❌<br><br>**Step 5: What is wrong.** An EMV request with chip data is sent for ESI Loyalty (Canada) Stored Value, which §10.14.2.3 does not list for EMV processing; the AID `A0000000041010` is a stand-in.<br><br>**Step 6: Corrected version.** Not applicable - remove the EMV scenario (or keep it only after written BUYPASS confirmation and with the card's real AID).

</td>
</tr>
</tbody>
</table>

### BR25 - Everywhere Gift Card Stored Value (EMV S.No 10)

Folder `final_run\everywhere_gift_card_stored_value` · 542 TCs · 905 test-data files · build `atl105-full-generated-8b395fc765` · Real Defects S.No 94 · full-report S.No 273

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

**145 TCs**<br>TC-022356 to TC-022371 (16 TCs)<br>TC-022373 to TC-022388 (16 TCs)<br>TC-022487 to TC-022523 (37 TCs)<br>TC-022525 to TC-022561 (37 TCs)<br>TC-022563<br>TC-022769 to TC-022771 (3 TCs)<br>TC-022773 to TC-022775 (3 TCs)<br>TC-022795 to TC-022797 (3 TCs)<br>TC-022799 to TC-022801 (3 TCs)<br>TC-022921 to TC-022922 (2 TCs)<br>TC-022928 to TC-022929 (2 TCs)<br>TC-022935 to TC-022938 (4 TCs)<br>TC-022949 to TC-022950 (2 TCs)<br>TC-022952 to TC-022953 (2 TCs)<br>TC-022965 to TC-022966 (2 TCs)<br>TC-022972 to TC-022973 (2 TCs)<br>TC-022980<br>TC-022982 to TC-022984 (3 TCs)<br>TC-022986 to TC-022991 (6 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(scenario not supported for this card)

</td>
<td align="left" valign="top">

**EMV chip transactions are generated for a card the spec does not list as EMV-supported.**<br><br>§10.14.2.3 *Supported Cards* (PDF p.160-161): credit cards supported for EMV processing = **American Express, Discover, MasterCard, Visa, STAR Signature Debit**; debit cards = **Interlink, Maestro, STAR West/Southeast/Northeast, NYCE, PULSE, Accel, Shazam**; proprietary and fleet cards = **Generic Proprietary (some issuers participating), Voyager, Wright Express**.<br><br>**Everywhere Gift Card Stored Value** is not in these lists, yet **145 TCs** (109 positive) send an **EMV Financial Transaction Request** with Segment 130 chip data (AID `A0000000041010` - the value this run uses for MasterCard credit). The TCs themselves carry the note *"EMV AID for EVERYWHERE_GIFT_CARD STORED_VALUE pending SME (SME-EMV-01)"*.<br><br>**Effect:** positives expect approval of a chip read the spec does not support for this card; the result says nothing about this BR's real processing.<br><br>**Fix:** drop the EMV contact / contactless / chip-fallback scenarios for this BR (use swipe/manual per its Ch. 10 section), unless BUYPASS confirms EMV support in writing.

</td>
<td align="left" valign="top">

**Test case:** **TC-022356** (BR25_TS1_TC2)<br><br>**Name:** *"BUYPASS ATL105 Everywhere Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br><br>**Goal:** a chip-card transaction of this BR.<br><br>**File:** `TD-TC-022356.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `088`.** **Prompt Code** = `0` + `078` (POS Purchase/Capture, Phone (stored value)) ✅; **Account Number** = `5532890389793506`; **Card Discretionary Block Data** = `28022011513364186910`; **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `223561`; **Terminal Identifier** = `JX41894821001`.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `042`:**<br>• Table `005` POS Entry Mode = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` Terminal Capability = `12`<br>• Table `030` POS Condition Code = `0100000004`<br><br>**Step 4:** **Segment 130 (EMV chip data), Length `0204`.** Chip data length `147`, AID `A0000000041010` ❌; additional info `001`/`EMVYES`. ❌<br><br>**Step 5: What is wrong.** An EMV request with chip data is sent for Everywhere Gift Card Stored Value, which §10.14.2.3 does not list for EMV processing; the AID `A0000000041010` is a stand-in.<br><br>**Step 6: Corrected version.** Not applicable - remove the EMV scenario (or keep it only after written BUYPASS confirmation and with the card's real AID).

</td>
</tr>
</tbody>
</table>

### BR27 - NYCE PINless POS Debit (EMV S.No 11)

Folder `final_run\nyce_pinless_debit` · 280 TCs · 384 test-data files · build `atl105-full-generated-dd57f4c244` · Real Defects S.No 105 · full-report S.No 298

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

**86 TCs**<br>TC-023461 to TC-023523 (63 TCs)<br>TC-023702 to TC-023709 (8 TCs)<br>TC-023728 to TC-023729 (2 TCs)<br>TC-023735 to TC-023738 (4 TCs)<br>TC-023744 to TC-023745 (2 TCs)<br>TC-023751 to TC-023752 (2 TCs)<br>TC-023758 to TC-023760 (3 TCs)<br>TC-023763 to TC-023764 (2 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(wrong chip application for PINless)

</td>
<td align="left" valign="top">

**PINless EMV requests use the MasterCard AID instead of a US Common Debit AID.**<br><br>**§10.3.1** (p.106): *"Note: For EMV, POS PINless transactions are ONLY eligible with the US Common Debit AID as ‘No CVM’ and ‘No PIN Block’."* (§10.14.1, p.159-160, describes the Common AIDs: Visa Common AID, US Maestro AID, DNA Shared Debit AID, Discover Common AID.)<br><br>**86 TCs** carry AID `A0000000041010` - the AID this run uses for MasterCard credit (BR3).<br><br>**Effect:** by the spec these chip transactions are not PINless-eligible.<br><br>**Fix:** use the US Common Debit AID of the client's PINless test card (tags 9F06/84) with No-CVM chip data.

</td>
<td align="left" valign="top">

**Test case:** **TC-023461** (BR27_TS1_TC3)<br><br>**Name:** *"BUYPASS ATL105 NYCE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br><br>**Goal:** a PINless EMV purchase.<br><br>**File:** `TD-TC-023461.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `05` (Segments 100, 101, 102, 111, 130). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `088`.** **Prompt Code** = `0` + `001` (POS Purchase/Capture, BUYPASS fleet) ✅; **Account Number** = `5560915770441822`; **Card Discretionary Block Data** = `32052012607347569212`; **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `234611`; **Terminal Identifier** = `JX41894821001`.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `042`:**<br>• Table `005` POS Entry Mode = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` Terminal Capability = `12`<br>• Table `030` POS Condition Code = `0100000004`<br><br>**Step 4:** **Segment 130 (EMV chip data), Length `0204`.** Chip data length `147`, AID `A0000000041010` ❌; additional info `001`/`EMVYES`.<br><br>**Step 5:** **Segment 102 (Product Code Data), Length `029`.** Product `400`, Unit `U`, Qty `01`, Unit Price `21500`, Product Amount `1500`.<br><br>**Step 6:** **Segment 101 (Fleet Data), Length `035`.** Odometer `0128345`, VehicleNumber `0042`.<br><br>**Step 7: What is wrong.** AID `A0000000041010` is not a US Common Debit AID.<br><br>**Step 8: Corrected version.** Chip data built with the test card's US Common Debit AID (9F06/84) and No-CVM results.

</td>
</tr>
</tbody>
</table>

### BR33 - First Data Loyalty solutions Loyalty (EMV S.No 12)

Folder `final_run\first_data_loyalty_solutions_loyalty` · 234 TCs · 391 test-data files · build `atl105-full-generated-dca57bd4bb` · Real Defects S.No 120 · full-report S.No 354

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

**87 TCs**<br>TC-025889 to TC-025922 (34 TCs)<br>TC-025924 to TC-025957 (34 TCs)<br>TC-025959<br>TC-026177 to TC-026178 (2 TCs)<br>TC-026184 to TC-026189 (6 TCs)<br>TC-026200 to TC-026201 (2 TCs)<br>TC-026207 to TC-026210 (4 TCs)<br>TC-026212 to TC-026213 (2 TCs)<br>TC-026215 to TC-026216 (2 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(scenario not supported for this card)

</td>
<td align="left" valign="top">

**EMV chip transactions are generated for a card the spec does not list as EMV-supported.**<br><br>§10.14.2.3 *Supported Cards* (PDF p.160-161): credit cards supported for EMV processing = **American Express, Discover, MasterCard, Visa, STAR Signature Debit**; debit cards = **Interlink, Maestro, STAR West/Southeast/Northeast, NYCE, PULSE, Accel, Shazam**; proprietary and fleet cards = **Generic Proprietary (some issuers participating), Voyager, Wright Express**.<br><br>**First Data Loyalty solutions Loyalty** is not in these lists, yet **87 TCs** (65 positive) send an **EMV Financial Transaction Request** with Segment 130 chip data (AID `A0000000041010` - the value this run uses for MasterCard credit). The TCs themselves carry the note *"EMV AID for FIRST_DATA_LOYALTY_SOLUTIONS LOYALTY pending SME (SME-EMV-01)"*.<br><br>**Effect:** positives expect approval of a chip read the spec does not support for this card; the result says nothing about this BR's real processing.<br><br>**Fix:** drop the EMV contact / contactless / chip-fallback scenarios for this BR (use swipe/manual per its Ch. 10 section), unless BUYPASS confirms EMV support in writing.

</td>
<td align="left" valign="top">

**Test case:** **TC-025889** (BR33_TS1_TC4)<br><br>**Name:** *"BUYPASS ATL105 First Data Loyalty solutions Loyalty MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br><br>**Goal:** a chip-card transaction of this BR.<br><br>**File:** `TD-TC-025889.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `088`.** **Prompt Code** = `0` + `040` (POS Purchase/Capture, Loyalty) ✅; **Account Number** = `5533294894393242`; **Card Discretionary Block Data** = `29022013975403846910`; **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `258891`; **Terminal Identifier** = `JX41894821001`.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `042`:**<br>• Table `005` POS Entry Mode = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` Terminal Capability = `12`<br>• Table `030` POS Condition Code = `0100000004`<br><br>**Step 4:** **Segment 130 (EMV chip data), Length `0204`.** Chip data length `147`, AID `A0000000041010` ❌; additional info `001`/`EMVYES`. ❌<br><br>**Step 5: What is wrong.** An EMV request with chip data is sent for First Data Loyalty solutions Loyalty, which §10.14.2.3 does not list for EMV processing; the AID `A0000000041010` is a stand-in.<br><br>**Step 6: Corrected version.** Not applicable - remove the EMV scenario (or keep it only after written BUYPASS confirmation and with the card's real AID).

</td>
</tr>
</tbody>
</table>

### BR37 - A Toda Hora Banco Popular PINless POS Debit (EMV S.No 13)

Folder `final_run\a_toda_hora_banco_popular_pinless_debit` · 279 TCs · 383 test-data files · build `atl105-full-generated-f03f48600e` · Real Defects S.No 132 · full-report S.No 389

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

**88 TCs**<br>TC-027414 to TC-027476 (63 TCs)<br>TC-027654 to TC-027661 (8 TCs)<br>TC-027680 to TC-027681 (2 TCs)<br>TC-027687 to TC-027690 (4 TCs)<br>TC-027696 to TC-027697 (2 TCs)<br>TC-027703 to TC-027704 (2 TCs)<br>TC-027710 to TC-027712 (3 TCs)<br>TC-027715 to TC-027716 (2 TCs)<br>TC-027718 to TC-027719 (2 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(scenario not supported for this card)

</td>
<td align="left" valign="top">

**EMV chip transactions are generated for a card the spec does not list as EMV-supported.**<br><br>§10.14.2.3 *Supported Cards* (PDF p.160-161): credit cards supported for EMV processing = **American Express, Discover, MasterCard, Visa, STAR Signature Debit**; debit cards = **Interlink, Maestro, STAR West/Southeast/Northeast, NYCE, PULSE, Accel, Shazam**; proprietary and fleet cards = **Generic Proprietary (some issuers participating), Voyager, Wright Express**.<br><br>**A Toda Hora Banco Popular PINless POS Debit** is not in these lists, yet **88 TCs** (69 positive) send an **EMV Financial Transaction Request** with Segment 130 chip data (AID `A0000000041010` - the value this run uses for MasterCard credit). The TCs themselves carry the note *"EMV AID for A_TODA_HORA_BANCO_POPULAR PINLESS_DEBIT pending SME (SME-EMV-01)"*.<br><br>**Effect:** positives expect approval of a chip read the spec does not support for this card; the result says nothing about this BR's real processing.<br><br>**Fix:** drop the EMV contact / contactless / chip-fallback scenarios for this BR (use swipe/manual per its Ch. 10 section), unless BUYPASS confirms EMV support in writing.

</td>
<td align="left" valign="top">

**Test case:** **TC-027414** (BR37_TS1_TC3)<br><br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br><br>**Goal:** a chip-card transaction of this BR.<br><br>**File:** `TD-TC-027414.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `05` (Segments 100, 101, 102, 111, 130). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `088`.** **Prompt Code** = `0` + `001` (POS Purchase/Capture, BUYPASS fleet) ✅; **Account Number** = `5562153598635205`; **Card Discretionary Block Data** = `28102016081796738912`; **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `274141`; **Terminal Identifier** = `JX41894821001`.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `042`:**<br>• Table `005` POS Entry Mode = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` Terminal Capability = `12`<br>• Table `030` POS Condition Code = `0100000004`<br><br>**Step 4:** **Segment 130 (EMV chip data), Length `0204`.** Chip data length `147`, AID `A0000000041010` ❌; additional info `001`/`EMVYES`. ❌<br><br>**Step 5:** **Segment 102 (Product Code Data), Length `029`.** Product `400`, Unit `U`, Qty `01`, Unit Price `21500`, Product Amount `1500`.<br><br>**Step 6:** **Segment 101 (Fleet Data), Length `035`.** Odometer `0128345`, VehicleNumber `0042`.<br><br>**Step 7: What is wrong.** An EMV request with chip data is sent for A Toda Hora Banco Popular PINless POS Debit, which §10.14.2.3 does not list for EMV processing; the AID `A0000000041010` is a stand-in.<br><br>**Step 8: Corrected version.** Not applicable - remove the EMV scenario (or keep it only after written BUYPASS confirmation and with the card's real AID).

</td>
</tr>
</tbody>
</table>

### BR38 - A Toda Hora Banco Popular EBT (EMV S.No 14)

Folder `final_run\a_toda_hora_banco_popular_ebt` · 365 TCs · 589 test-data files · build `atl105-full-generated-5458f00384` · Real Defects S.No 138 · full-report S.No 402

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

**114 TCs**<br>TC-027720 to TC-027754 (35 TCs)<br>TC-027756 to TC-027790 (35 TCs)<br>TC-027792<br>TC-027998 to TC-028005 (8 TCs)<br>TC-028007 to TC-028014 (8 TCs)<br>TC-028065 to TC-028067 (3 TCs)<br>TC-028069 to TC-028071 (3 TCs)<br>TC-028091 to TC-028092 (2 TCs)<br>TC-028098 to TC-028103 (6 TCs)<br>TC-028114 to TC-028115 (2 TCs)<br>TC-028121 to TC-028122 (2 TCs)<br>TC-028128 to TC-028134 (7 TCs)<br>TC-028137<br>TC-028139<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(scenario not supported for this card)

</td>
<td align="left" valign="top">

**EMV chip transactions are generated for a card the spec does not list as EMV-supported.**<br><br>§10.14.2.3 *Supported Cards* (PDF p.160-161): credit cards supported for EMV processing = **American Express, Discover, MasterCard, Visa, STAR Signature Debit**; debit cards = **Interlink, Maestro, STAR West/Southeast/Northeast, NYCE, PULSE, Accel, Shazam**; proprietary and fleet cards = **Generic Proprietary (some issuers participating), Voyager, Wright Express**.<br><br>**A Toda Hora Banco Popular EBT** is not in these lists, yet **114 TCs** (85 positive) send an **EMV Financial Transaction Request** with Segment 130 chip data (AID `A0000000041010` - the value this run uses for MasterCard credit). The TCs themselves carry the note *"EMV AID for A_TODA_HORA_BANCO_POPULAR EBT pending SME (SME-EMV-01)"*.<br><br>**Effect:** positives expect approval of a chip read the spec does not support for this card; the result says nothing about this BR's real processing.<br><br>**Fix:** drop the EMV contact / contactless / chip-fallback scenarios for this BR (use swipe/manual per its Ch. 10 section), unless BUYPASS confirms EMV support in writing.

</td>
<td align="left" valign="top">

**Test case:** **TC-027720** (BR38_TS1_TC4)<br><br>**Name:** *"BUYPASS ATL105 A Toda Hora Banco Popular EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br><br>**Goal:** a chip-card transaction of this BR.<br><br>**File:** `TD-TC-027720.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `124`.** **Prompt Code** = `0` + `073` (POS Purchase/Capture, EBT food stamps) ✅; **Account Number** = `5533327559956778`; **Card Discretionary Block Data** = `28072012846716561310`; **Encrypted PIN Block** = `E169853C88E64CE63B6B2222E80CB11A301B`; **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `277201`; **Terminal Identifier** = `JX41894821001`.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `042`:**<br>• Table `005` POS Entry Mode = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` Terminal Capability = `12`<br>• Table `030` POS Condition Code = `0100000004`<br><br>**Step 4:** **Segment 130 (EMV chip data), Length `0204`.** Chip data length `147`, AID `A0000000041010` ❌; additional info `001`/`EMVYES`. ❌<br><br>**Step 5: What is wrong.** An EMV request with chip data is sent for A Toda Hora Banco Popular EBT, which §10.14.2.3 does not list for EMV processing; the AID `A0000000041010` is a stand-in.<br><br>**Step 6: Corrected version.** Not applicable - remove the EMV scenario (or keep it only after written BUYPASS confirmation and with the card's real AID).

</td>
</tr>
</tbody>
</table>

### BR41 - Maestro Direct PINless POS Debit (EMV S.No 15)

Folder `final_run\maestro_direct_pinless_debit` · 288 TCs · 392 test-data files · build `atl105-full-generated-db31569dd2` · Real Defects S.No 153 · full-report S.No 438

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

**90 TCs**<br>TC-029067 to TC-029133 (67 TCs)<br>TC-029322 to TC-029329 (8 TCs)<br>TC-029348 to TC-029349 (2 TCs)<br>TC-029355 to TC-029358 (4 TCs)<br>TC-029364 to TC-029365 (2 TCs)<br>TC-029371 to TC-029372 (2 TCs)<br>TC-029378 to TC-029380 (3 TCs)<br>TC-029383 to TC-029384 (2 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(wrong chip application for PINless)

</td>
<td align="left" valign="top">

**PINless EMV requests use the MasterCard AID instead of a US Common Debit AID.**<br><br>**§10.3.1** (p.106): *"Note: For EMV, POS PINless transactions are ONLY eligible with the US Common Debit AID as ‘No CVM’ and ‘No PIN Block’."* (§10.14.1, p.159-160, describes the Common AIDs: Visa Common AID, US Maestro AID, DNA Shared Debit AID, Discover Common AID.)<br><br>**90 TCs** carry AID `A0000000043060` - the AID this run uses for MasterCard credit (BR3).<br><br>**Effect:** by the spec these chip transactions are not PINless-eligible.<br><br>**Fix:** use the US Common Debit AID of the client's PINless test card (tags 9F06/84) with No-CVM chip data.

</td>
<td align="left" valign="top">

**Test case:** **TC-029067** (BR41_TS1_TC3)<br><br>**Name:** *"BUYPASS ATL105 Maestro Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br><br>**Goal:** a PINless EMV purchase.<br><br>**File:** `TD-TC-029067.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `05` (Segments 100, 101, 102, 111, 130). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `088`.** **Prompt Code** = `0` + `001` (POS Purchase/Capture, BUYPASS fleet) ✅; **Account Number** = `5560871424938491`; **Card Discretionary Block Data** = `30082014565831551712`; **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `290671`; **Terminal Identifier** = `JX41894821001`.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `042`:**<br>• Table `005` POS Entry Mode = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` Terminal Capability = `12`<br>• Table `030` POS Condition Code = `0100000004`<br><br>**Step 4:** **Segment 130 (EMV chip data), Length `0204`.** Chip data length `147`, AID `A0000000043060` ❌; additional info `001`/`EMVYES`.<br><br>**Step 5:** **Segment 102 (Product Code Data), Length `029`.** Product `400`, Unit `U`, Qty `01`, Unit Price `21500`, Product Amount `1500`.<br><br>**Step 6:** **Segment 101 (Fleet Data), Length `035`.** Odometer `0128345`, VehicleNumber `0042`.<br><br>**Step 7: What is wrong.** AID `A0000000043060` is not a US Common Debit AID.<br><br>**Step 8: Corrected version.** Chip data built with the test card's US Common Debit AID (9F06/84) and No-CVM results.

</td>
</tr>
</tbody>
</table>

### BR43 - Bank of America PayPoint PINless POS Debit (EMV S.No 16)

Folder `final_run\bank_of_america_paypoint_pinless_debit` · 279 TCs · 383 test-data files · build `atl105-full-generated-0187a74596` · Real Defects S.No 158 · full-report S.No 457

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

**88 TCs**<br>TC-029701 to TC-029763 (63 TCs)<br>TC-029941 to TC-029948 (8 TCs)<br>TC-029967 to TC-029968 (2 TCs)<br>TC-029974 to TC-029977 (4 TCs)<br>TC-029983 to TC-029984 (2 TCs)<br>TC-029990 to TC-029991 (2 TCs)<br>TC-029997 to TC-029999 (3 TCs)<br>TC-030002 to TC-030003 (2 TCs)<br>TC-030005 to TC-030006 (2 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(scenario not supported for this card)

</td>
<td align="left" valign="top">

**EMV chip transactions are generated for a card the spec does not list as EMV-supported.**<br><br>§10.14.2.3 *Supported Cards* (PDF p.160-161): credit cards supported for EMV processing = **American Express, Discover, MasterCard, Visa, STAR Signature Debit**; debit cards = **Interlink, Maestro, STAR West/Southeast/Northeast, NYCE, PULSE, Accel, Shazam**; proprietary and fleet cards = **Generic Proprietary (some issuers participating), Voyager, Wright Express**.<br><br>**Bank of America PayPoint PINless POS Debit** is not in these lists, yet **88 TCs** (69 positive) send an **EMV Financial Transaction Request** with Segment 130 chip data (AID `A0000000041010` - the value this run uses for MasterCard credit). The TCs themselves carry the note *"EMV AID for BANK_OF_AMERICA_PAYPOINT PINLESS_DEBIT pending SME (SME-EMV-01)"*.<br><br>**Effect:** positives expect approval of a chip read the spec does not support for this card; the result says nothing about this BR's real processing.<br><br>**Fix:** drop the EMV contact / contactless / chip-fallback scenarios for this BR (use swipe/manual per its Ch. 10 section), unless BUYPASS confirms EMV support in writing.

</td>
<td align="left" valign="top">

**Test case:** **TC-029701** (BR43_TS1_TC3)<br><br>**Name:** *"BUYPASS ATL105 Bank of America PayPoint PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br><br>**Goal:** a chip-card transaction of this BR.<br><br>**File:** `TD-TC-029701.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `05` (Segments 100, 101, 102, 111, 130). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `088`.** **Prompt Code** = `0` + `001` (POS Purchase/Capture, BUYPASS fleet) ✅; **Account Number** = `5532418054685938`; **Card Discretionary Block Data** = `31122015002577178612`; **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `297011`; **Terminal Identifier** = `JX41894821001`.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `042`:**<br>• Table `005` POS Entry Mode = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` Terminal Capability = `12`<br>• Table `030` POS Condition Code = `0100000004`<br><br>**Step 4:** **Segment 130 (EMV chip data), Length `0204`.** Chip data length `147`, AID `A0000000041010` ❌; additional info `001`/`EMVYES`. ❌<br><br>**Step 5:** **Segment 102 (Product Code Data), Length `029`.** Product `400`, Unit `U`, Qty `01`, Unit Price `21500`, Product Amount `1500`.<br><br>**Step 6:** **Segment 101 (Fleet Data), Length `035`.** Odometer `0128345`, VehicleNumber `0042`.<br><br>**Step 7: What is wrong.** An EMV request with chip data is sent for Bank of America PayPoint PINless POS Debit, which §10.14.2.3 does not list for EMV processing; the AID `A0000000041010` is a stand-in.<br><br>**Step 8: Corrected version.** Not applicable - remove the EMV scenario (or keep it only after written BUYPASS confirmation and with the card's real AID).

</td>
</tr>
</tbody>
</table>

### BR45 - Wells Fargo PayPoint PINless POS Debit (EMV S.No 17)

Folder `final_run\wells_fargo_paypoint_pinless_debit` · 279 TCs · 383 test-data files · build `atl105-full-generated-421d64a997` · Real Defects S.No 167 · full-report S.No 479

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

**88 TCs**<br>TC-030320 to TC-030382 (63 TCs)<br>TC-030560 to TC-030567 (8 TCs)<br>TC-030586 to TC-030587 (2 TCs)<br>TC-030593 to TC-030596 (4 TCs)<br>TC-030602 to TC-030603 (2 TCs)<br>TC-030609 to TC-030610 (2 TCs)<br>TC-030616 to TC-030618 (3 TCs)<br>TC-030621 to TC-030622 (2 TCs)<br>TC-030624 to TC-030625 (2 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(scenario not supported for this card)

</td>
<td align="left" valign="top">

**EMV chip transactions are generated for a card the spec does not list as EMV-supported.**<br><br>§10.14.2.3 *Supported Cards* (PDF p.160-161): credit cards supported for EMV processing = **American Express, Discover, MasterCard, Visa, STAR Signature Debit**; debit cards = **Interlink, Maestro, STAR West/Southeast/Northeast, NYCE, PULSE, Accel, Shazam**; proprietary and fleet cards = **Generic Proprietary (some issuers participating), Voyager, Wright Express**.<br><br>**Wells Fargo PayPoint PINless POS Debit** is not in these lists, yet **88 TCs** (69 positive) send an **EMV Financial Transaction Request** with Segment 130 chip data (AID `A0000000041010` - the value this run uses for MasterCard credit). The TCs themselves carry the note *"EMV AID for WELLS_FARGO_PAYPOINT PINLESS_DEBIT pending SME (SME-EMV-01)"*.<br><br>**Effect:** positives expect approval of a chip read the spec does not support for this card; the result says nothing about this BR's real processing.<br><br>**Fix:** drop the EMV contact / contactless / chip-fallback scenarios for this BR (use swipe/manual per its Ch. 10 section), unless BUYPASS confirms EMV support in writing.

</td>
<td align="left" valign="top">

**Test case:** **TC-030320** (BR45_TS1_TC3)<br><br>**Name:** *"BUYPASS ATL105 Wells Fargo PayPoint PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br><br>**Goal:** a chip-card transaction of this BR.<br><br>**File:** `TD-TC-030320.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `05` (Segments 100, 101, 102, 111, 130). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `088`.** **Prompt Code** = `0` + `001` (POS Purchase/Capture, BUYPASS fleet) ✅; **Account Number** = `5567606155365727`; **Card Discretionary Block Data** = `32052015487174275512`; **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `303201`; **Terminal Identifier** = `JX41894821001`.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `042`:**<br>• Table `005` POS Entry Mode = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` Terminal Capability = `12`<br>• Table `030` POS Condition Code = `0100000004`<br><br>**Step 4:** **Segment 130 (EMV chip data), Length `0204`.** Chip data length `147`, AID `A0000000041010` ❌; additional info `001`/`EMVYES`. ❌<br><br>**Step 5:** **Segment 102 (Product Code Data), Length `029`.** Product `400`, Unit `U`, Qty `01`, Unit Price `21500`, Product Amount `1500`.<br><br>**Step 6:** **Segment 101 (Fleet Data), Length `035`.** Odometer `0128345`, VehicleNumber `0042`.<br><br>**Step 7: What is wrong.** An EMV request with chip data is sent for Wells Fargo PayPoint PINless POS Debit, which §10.14.2.3 does not list for EMV processing; the AID `A0000000041010` is a stand-in.<br><br>**Step 8: Corrected version.** Not applicable - remove the EMV scenario (or keep it only after written BUYPASS confirmation and with the card's real AID).

</td>
</tr>
</tbody>
</table>

### BR47 - Bank of America Direct PINless POS Debit (EMV S.No 18)

Folder `final_run\bank_of_america_direct_pinless_debit` · 279 TCs · 383 test-data files · build `atl105-full-generated-0a5a4265d9` · Real Defects S.No 176 · full-report S.No 501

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

**88 TCs**<br>TC-030939 to TC-031001 (63 TCs)<br>TC-031179 to TC-031186 (8 TCs)<br>TC-031205 to TC-031206 (2 TCs)<br>TC-031212 to TC-031215 (4 TCs)<br>TC-031221 to TC-031222 (2 TCs)<br>TC-031228 to TC-031229 (2 TCs)<br>TC-031235 to TC-031237 (3 TCs)<br>TC-031240 to TC-031241 (2 TCs)<br>TC-031243 to TC-031244 (2 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(scenario not supported for this card)

</td>
<td align="left" valign="top">

**EMV chip transactions are generated for a card the spec does not list as EMV-supported.**<br><br>§10.14.2.3 *Supported Cards* (PDF p.160-161): credit cards supported for EMV processing = **American Express, Discover, MasterCard, Visa, STAR Signature Debit**; debit cards = **Interlink, Maestro, STAR West/Southeast/Northeast, NYCE, PULSE, Accel, Shazam**; proprietary and fleet cards = **Generic Proprietary (some issuers participating), Voyager, Wright Express**.<br><br>**Bank of America Direct PINless POS Debit** is not in these lists, yet **88 TCs** (69 positive) send an **EMV Financial Transaction Request** with Segment 130 chip data (AID `A0000000041010` - the value this run uses for MasterCard credit). The TCs themselves carry the note *"EMV AID for BANK_OF_AMERICA_DIRECT PINLESS_DEBIT pending SME (SME-EMV-01)"*.<br><br>**Effect:** positives expect approval of a chip read the spec does not support for this card; the result says nothing about this BR's real processing.<br><br>**Fix:** drop the EMV contact / contactless / chip-fallback scenarios for this BR (use swipe/manual per its Ch. 10 section), unless BUYPASS confirms EMV support in writing.

</td>
<td align="left" valign="top">

**Test case:** **TC-030939** (BR47_TS1_TC3)<br><br>**Name:** *"BUYPASS ATL105 Bank of America Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br><br>**Goal:** a chip-card transaction of this BR.<br><br>**File:** `TD-TC-030939.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `05` (Segments 100, 101, 102, 111, 130). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `088`.** **Prompt Code** = `0` + `001` (POS Purchase/Capture, BUYPASS fleet) ✅; **Account Number** = `5567005151967265`; **Card Discretionary Block Data** = `29112010502228147112`; **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `309391`; **Terminal Identifier** = `JX41894821001`.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `042`:**<br>• Table `005` POS Entry Mode = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` Terminal Capability = `12`<br>• Table `030` POS Condition Code = `0100000004`<br><br>**Step 4:** **Segment 130 (EMV chip data), Length `0204`.** Chip data length `147`, AID `A0000000041010` ❌; additional info `001`/`EMVYES`. ❌<br><br>**Step 5:** **Segment 102 (Product Code Data), Length `029`.** Product `400`, Unit `U`, Qty `01`, Unit Price `21500`, Product Amount `1500`.<br><br>**Step 6:** **Segment 101 (Fleet Data), Length `035`.** Odometer `0128345`, VehicleNumber `0042`.<br><br>**Step 7: What is wrong.** An EMV request with chip data is sent for Bank of America Direct PINless POS Debit, which §10.14.2.3 does not list for EMV processing; the AID `A0000000041010` is a stand-in.<br><br>**Step 8: Corrected version.** Not applicable - remove the EMV scenario (or keep it only after written BUYPASS confirmation and with the card's real AID).

</td>
</tr>
</tbody>
</table>

### BR49 - ConnectPay PINless POS Debit (EMV S.No 19)

Folder `final_run\connectpay_pinless_debit` · 279 TCs · 383 test-data files · build `atl105-full-generated-df89ee97bb` · Real Defects S.No 185 · full-report S.No 523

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

**88 TCs**<br>TC-031558 to TC-031620 (63 TCs)<br>TC-031798 to TC-031805 (8 TCs)<br>TC-031824 to TC-031825 (2 TCs)<br>TC-031831 to TC-031834 (4 TCs)<br>TC-031840 to TC-031841 (2 TCs)<br>TC-031847 to TC-031848 (2 TCs)<br>TC-031854 to TC-031856 (3 TCs)<br>TC-031859 to TC-031860 (2 TCs)<br>TC-031862 to TC-031863 (2 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(scenario not supported for this card)

</td>
<td align="left" valign="top">

**EMV chip transactions are generated for a card the spec does not list as EMV-supported.**<br><br>§10.14.2.3 *Supported Cards* (PDF p.160-161): credit cards supported for EMV processing = **American Express, Discover, MasterCard, Visa, STAR Signature Debit**; debit cards = **Interlink, Maestro, STAR West/Southeast/Northeast, NYCE, PULSE, Accel, Shazam**; proprietary and fleet cards = **Generic Proprietary (some issuers participating), Voyager, Wright Express**.<br><br>**ConnectPay PINless POS Debit** is not in these lists, yet **88 TCs** (69 positive) send an **EMV Financial Transaction Request** with Segment 130 chip data (AID `A0000000041010` - the value this run uses for MasterCard credit). The TCs themselves carry the note *"EMV AID for CONNECTPAY PINLESS_DEBIT pending SME (SME-EMV-01)"*.<br><br>**Effect:** positives expect approval of a chip read the spec does not support for this card; the result says nothing about this BR's real processing.<br><br>**Fix:** drop the EMV contact / contactless / chip-fallback scenarios for this BR (use swipe/manual per its Ch. 10 section), unless BUYPASS confirms EMV support in writing.

</td>
<td align="left" valign="top">

**Test case:** **TC-031558** (BR49_TS1_TC3)<br><br>**Name:** *"BUYPASS ATL105 ConnectPay PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br><br>**Goal:** a chip-card transaction of this BR.<br><br>**File:** `TD-TC-031558.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `05` (Segments 100, 101, 102, 111, 130). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `088`.** **Prompt Code** = `0` + `001` (POS Purchase/Capture, BUYPASS fleet) ✅; **Account Number** = `5568435582507217`; **Card Discretionary Block Data** = `31042010588388957712`; **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `315581`; **Terminal Identifier** = `JX41894821001`.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `042`:**<br>• Table `005` POS Entry Mode = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` Terminal Capability = `12`<br>• Table `030` POS Condition Code = `0100000004`<br><br>**Step 4:** **Segment 130 (EMV chip data), Length `0204`.** Chip data length `147`, AID `A0000000041010` ❌; additional info `001`/`EMVYES`. ❌<br><br>**Step 5:** **Segment 102 (Product Code Data), Length `029`.** Product `400`, Unit `U`, Qty `01`, Unit Price `21500`, Product Amount `1500`.<br><br>**Step 6:** **Segment 101 (Fleet Data), Length `035`.** Odometer `0128345`, VehicleNumber `0042`.<br><br>**Step 7: What is wrong.** An EMV request with chip data is sent for ConnectPay PINless POS Debit, which §10.14.2.3 does not list for EMV processing; the AID `A0000000041010` is a stand-in.<br><br>**Step 8: Corrected version.** Not applicable - remove the EMV scenario (or keep it only after written BUYPASS confirmation and with the card's real AID).

</td>
</tr>
</tbody>
</table>

### BR51 - Wells Fargo Direct PINless POS Debit (EMV S.No 20)

Folder `final_run\wells_fargo_direct_pinless_debit` · 279 TCs · 383 test-data files · build `atl105-full-generated-dcaed6cdbc` · Real Defects S.No 194 · full-report S.No 545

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

**88 TCs**<br>TC-032177 to TC-032239 (63 TCs)<br>TC-032417 to TC-032424 (8 TCs)<br>TC-032443 to TC-032444 (2 TCs)<br>TC-032450 to TC-032453 (4 TCs)<br>TC-032459 to TC-032460 (2 TCs)<br>TC-032466 to TC-032467 (2 TCs)<br>TC-032473 to TC-032475 (3 TCs)<br>TC-032478 to TC-032479 (2 TCs)<br>TC-032481 to TC-032482 (2 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(scenario not supported for this card)

</td>
<td align="left" valign="top">

**EMV chip transactions are generated for a card the spec does not list as EMV-supported.**<br><br>§10.14.2.3 *Supported Cards* (PDF p.160-161): credit cards supported for EMV processing = **American Express, Discover, MasterCard, Visa, STAR Signature Debit**; debit cards = **Interlink, Maestro, STAR West/Southeast/Northeast, NYCE, PULSE, Accel, Shazam**; proprietary and fleet cards = **Generic Proprietary (some issuers participating), Voyager, Wright Express**.<br><br>**Wells Fargo Direct PINless POS Debit** is not in these lists, yet **88 TCs** (69 positive) send an **EMV Financial Transaction Request** with Segment 130 chip data (AID `A0000000041010` - the value this run uses for MasterCard credit). The TCs themselves carry the note *"EMV AID for WELLS_FARGO_DIRECT PINLESS_DEBIT pending SME (SME-EMV-01)"*.<br><br>**Effect:** positives expect approval of a chip read the spec does not support for this card; the result says nothing about this BR's real processing.<br><br>**Fix:** drop the EMV contact / contactless / chip-fallback scenarios for this BR (use swipe/manual per its Ch. 10 section), unless BUYPASS confirms EMV support in writing.

</td>
<td align="left" valign="top">

**Test case:** **TC-032177** (BR51_TS1_TC3)<br><br>**Name:** *"BUYPASS ATL105 Wells Fargo Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br><br>**Goal:** a chip-card transaction of this BR.<br><br>**File:** `TD-TC-032177.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `05` (Segments 100, 101, 102, 111, 130). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `088`.** **Prompt Code** = `0` + `001` (POS Purchase/Capture, BUYPASS fleet) ✅; **Account Number** = `5560868010313063`; **Card Discretionary Block Data** = `30022018705436595612`; **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `321771`; **Terminal Identifier** = `JX41894821001`.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `042`:**<br>• Table `005` POS Entry Mode = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` Terminal Capability = `12`<br>• Table `030` POS Condition Code = `0100000004`<br><br>**Step 4:** **Segment 130 (EMV chip data), Length `0204`.** Chip data length `147`, AID `A0000000041010` ❌; additional info `001`/`EMVYES`. ❌<br><br>**Step 5:** **Segment 102 (Product Code Data), Length `029`.** Product `400`, Unit `U`, Qty `01`, Unit Price `21500`, Product Amount `1500`.<br><br>**Step 6:** **Segment 101 (Fleet Data), Length `035`.** Odometer `0128345`, VehicleNumber `0042`.<br><br>**Step 7: What is wrong.** An EMV request with chip data is sent for Wells Fargo Direct PINless POS Debit, which §10.14.2.3 does not list for EMV processing; the AID `A0000000041010` is a stand-in.<br><br>**Step 8: Corrected version.** Not applicable - remove the EMV scenario (or keep it only after written BUYPASS confirmation and with the card's real AID).

</td>
</tr>
</tbody>
</table>

### BR52 - PayPoint Stored Value (EMV S.No 21)

Folder `final_run\paypoint_stored_value` · 542 TCs · 905 test-data files · build `atl105-full-generated-2dbee37928` · Real Defects S.No 204 · full-report S.No 562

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

**145 TCs**<br>TC-032483 to TC-032498 (16 TCs)<br>TC-032500 to TC-032515 (16 TCs)<br>TC-032614 to TC-032650 (37 TCs)<br>TC-032652 to TC-032688 (37 TCs)<br>TC-032690<br>TC-032896 to TC-032898 (3 TCs)<br>TC-032900 to TC-032902 (3 TCs)<br>TC-032922 to TC-032924 (3 TCs)<br>TC-032926 to TC-032928 (3 TCs)<br>TC-033048 to TC-033049 (2 TCs)<br>TC-033055 to TC-033056 (2 TCs)<br>TC-033062 to TC-033065 (4 TCs)<br>TC-033076 to TC-033077 (2 TCs)<br>TC-033079 to TC-033080 (2 TCs)<br>TC-033092 to TC-033093 (2 TCs)<br>TC-033099 to TC-033100 (2 TCs)<br>TC-033107<br>TC-033109 to TC-033111 (3 TCs)<br>TC-033113 to TC-033118 (6 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(scenario not supported for this card)

</td>
<td align="left" valign="top">

**EMV chip transactions are generated for a card the spec does not list as EMV-supported.**<br><br>§10.14.2.3 *Supported Cards* (PDF p.160-161): credit cards supported for EMV processing = **American Express, Discover, MasterCard, Visa, STAR Signature Debit**; debit cards = **Interlink, Maestro, STAR West/Southeast/Northeast, NYCE, PULSE, Accel, Shazam**; proprietary and fleet cards = **Generic Proprietary (some issuers participating), Voyager, Wright Express**.<br><br>**PayPoint Stored Value** is not in these lists, yet **145 TCs** (109 positive) send an **EMV Financial Transaction Request** with Segment 130 chip data (AID `A0000000041010` - the value this run uses for MasterCard credit). The TCs themselves carry the note *"EMV AID for PAYPOINT STORED_VALUE pending SME (SME-EMV-01)"*.<br><br>**Effect:** positives expect approval of a chip read the spec does not support for this card; the result says nothing about this BR's real processing.<br><br>**Fix:** drop the EMV contact / contactless / chip-fallback scenarios for this BR (use swipe/manual per its Ch. 10 section), unless BUYPASS confirms EMV support in writing.

</td>
<td align="left" valign="top">

**Test case:** **TC-032483** (BR52_TS1_TC2)<br><br>**Name:** *"BUYPASS ATL105 PayPoint Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br><br>**Goal:** a chip-card transaction of this BR.<br><br>**File:** `TD-TC-032483.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `088`.** **Prompt Code** = `0` + `078` (POS Purchase/Capture, Phone (stored value)) ✅; **Account Number** = `5568644804779864`; **Card Discretionary Block Data** = `29022013988756529510`; **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `324831`; **Terminal Identifier** = `JX41894821001`.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `042`:**<br>• Table `005` POS Entry Mode = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` Terminal Capability = `12`<br>• Table `030` POS Condition Code = `0100000004`<br><br>**Step 4:** **Segment 130 (EMV chip data), Length `0204`.** Chip data length `147`, AID `A0000000041010` ❌; additional info `001`/`EMVYES`. ❌<br><br>**Step 5: What is wrong.** An EMV request with chip data is sent for PayPoint Stored Value, which §10.14.2.3 does not list for EMV processing; the AID `A0000000041010` is a stand-in.<br><br>**Step 6: Corrected version.** Not applicable - remove the EMV scenario (or keep it only after written BUYPASS confirmation and with the card's real AID).

</td>
</tr>
</tbody>
</table>

### BR53 - PayPoint Check (EMV S.No 22)

Folder `final_run\paypoint_check` · 177 TCs · 185 test-data files · build `atl105-full-generated-cd7593a75c` · Real Defects S.No 210 · full-report S.No 574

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

**59 TCs**<br>TC-033119 to TC-033139 (21 TCs)<br>TC-033141 to TC-033161 (21 TCs)<br>TC-033163<br>TC-033296 to TC-033297 (2 TCs)<br>TC-033303 to TC-033306 (4 TCs)<br>TC-033312 to TC-033313 (2 TCs)<br>TC-033322 to TC-033324 (3 TCs)<br>TC-033328 to TC-033329 (2 TCs)<br>TC-033331 to TC-033333 (3 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(scenario not supported for this card)

</td>
<td align="left" valign="top">

**EMV chip transactions are generated for a card the spec does not list as EMV-supported.**<br><br>§10.14.2.3 *Supported Cards* (PDF p.160-161): credit cards supported for EMV processing = **American Express, Discover, MasterCard, Visa, STAR Signature Debit**; debit cards = **Interlink, Maestro, STAR West/Southeast/Northeast, NYCE, PULSE, Accel, Shazam**; proprietary and fleet cards = **Generic Proprietary (some issuers participating), Voyager, Wright Express**.<br><br>**PayPoint Check** is not in these lists, yet **59 TCs** (51 positive) send an **EMV Financial Transaction Request** with Segment 130 chip data (AID `A0000000041010` - the value this run uses for MasterCard credit). The TCs themselves carry the note *"EMV AID for PAYPOINT CHECK pending SME (SME-EMV-01)"*.<br><br>**Effect:** positives expect approval of a chip read the spec does not support for this card; the result says nothing about this BR's real processing.<br><br>**Fix:** drop the EMV contact / contactless / chip-fallback scenarios for this BR (use swipe/manual per its Ch. 10 section), unless BUYPASS confirms EMV support in writing.

</td>
<td align="left" valign="top">

**Test case:** **TC-033119** (BR53_TS1_TC4)<br><br>**Name:** *"BUYPASS ATL105 PayPoint Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br><br>**Goal:** a chip-card transaction of this BR.<br><br>**File:** `TD-TC-033119.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `088`.** **Prompt Code** = `0` + `041` (POS Purchase/Capture, Certegy (Formerly Telecredit) Check) ✅; **Account Number** = `5532826341905184`; **Card Discretionary Block Data** = `27122012185988261310`; **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `331191`; **Terminal Identifier** = `JX41894821001`.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `042`:**<br>• Table `005` POS Entry Mode = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` Terminal Capability = `12`<br>• Table `030` POS Condition Code = `0100000004`<br><br>**Step 4:** **Segment 130 (EMV chip data), Length `0204`.** Chip data length `147`, AID `A0000000041010` ❌; additional info `001`/`EMVYES`. ❌<br><br>**Step 5: What is wrong.** An EMV request with chip data is sent for PayPoint Check, which §10.14.2.3 does not list for EMV processing; the AID `A0000000041010` is a stand-in.<br><br>**Step 6: Corrected version.** Not applicable - remove the EMV scenario (or keep it only after written BUYPASS confirmation and with the card's real AID).

</td>
</tr>
</tbody>
</table>

### BR55 - Interlink PINless POS Debit (EMV S.No 23)

Folder `final_run\interlink_pinless_debit` · 279 TCs · 383 test-data files · build `atl105-full-generated-f9c5eb4d0a` · Real Defects S.No 221 · full-report S.No 598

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

**86 TCs**<br>TC-033804 to TC-033866 (63 TCs)<br>TC-034044 to TC-034051 (8 TCs)<br>TC-034070 to TC-034071 (2 TCs)<br>TC-034077 to TC-034080 (4 TCs)<br>TC-034086 to TC-034087 (2 TCs)<br>TC-034093 to TC-034094 (2 TCs)<br>TC-034100 to TC-034102 (3 TCs)<br>TC-034105 to TC-034106 (2 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(wrong chip application for PINless)

</td>
<td align="left" valign="top">

**PINless EMV requests use the MasterCard AID instead of a US Common Debit AID.**<br><br>**§10.3.1** (p.106): *"Note: For EMV, POS PINless transactions are ONLY eligible with the US Common Debit AID as ‘No CVM’ and ‘No PIN Block’."* (§10.14.1, p.159-160, describes the Common AIDs: Visa Common AID, US Maestro AID, DNA Shared Debit AID, Discover Common AID.)<br><br>**86 TCs** carry AID `A0000000033010` - the AID this run uses for MasterCard credit (BR3).<br><br>**Effect:** by the spec these chip transactions are not PINless-eligible.<br><br>**Fix:** use the US Common Debit AID of the client's PINless test card (tags 9F06/84) with No-CVM chip data.

</td>
<td align="left" valign="top">

**Test case:** **TC-033804** (BR55_TS1_TC3)<br><br>**Name:** *"BUYPASS ATL105 Interlink PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br><br>**Goal:** a PINless EMV purchase.<br><br>**File:** `TD-TC-033804.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `05` (Segments 100, 101, 102, 111, 130). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `088`.** **Prompt Code** = `0` + `001` (POS Purchase/Capture, BUYPASS fleet) ✅; **Account Number** = `5532503856898316`; **Card Discretionary Block Data** = `30082018279470563412`; **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `338041`; **Terminal Identifier** = `JX41894821001`.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `042`:**<br>• Table `005` POS Entry Mode = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` Terminal Capability = `12`<br>• Table `030` POS Condition Code = `0100000004`<br><br>**Step 4:** **Segment 130 (EMV chip data), Length `0204`.** Chip data length `147`, AID `A0000000033010` ❌; additional info `001`/`EMVYES`.<br><br>**Step 5:** **Segment 102 (Product Code Data), Length `029`.** Product `400`, Unit `U`, Qty `01`, Unit Price `21500`, Product Amount `1500`.<br><br>**Step 6:** **Segment 101 (Fleet Data), Length `035`.** Odometer `0128345`, VehicleNumber `0042`.<br><br>**Step 7: What is wrong.** AID `A0000000033010` is not a US Common Debit AID.<br><br>**Step 8: Corrected version.** Chip data built with the test card's US Common Debit AID (9F06/84) and No-CVM results.

</td>
</tr>
</tbody>
</table>

### BR56 - HRS Stored Value (EMV S.No 24)

Folder `final_run\hrs_stored_value` · 542 TCs · 905 test-data files · build `atl105-full-generated-3248f7a71f` · Real Defects S.No 227 · full-report S.No 612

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

**145 TCs**<br>TC-034110 to TC-034125 (16 TCs)<br>TC-034127 to TC-034142 (16 TCs)<br>TC-034241 to TC-034277 (37 TCs)<br>TC-034279 to TC-034315 (37 TCs)<br>TC-034317<br>TC-034523 to TC-034525 (3 TCs)<br>TC-034527 to TC-034529 (3 TCs)<br>TC-034549 to TC-034551 (3 TCs)<br>TC-034553 to TC-034555 (3 TCs)<br>TC-034675 to TC-034676 (2 TCs)<br>TC-034682 to TC-034683 (2 TCs)<br>TC-034689 to TC-034692 (4 TCs)<br>TC-034703 to TC-034704 (2 TCs)<br>TC-034706 to TC-034707 (2 TCs)<br>TC-034719 to TC-034720 (2 TCs)<br>TC-034726 to TC-034727 (2 TCs)<br>TC-034734<br>TC-034736 to TC-034738 (3 TCs)<br>TC-034740 to TC-034745 (6 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(scenario not supported for this card)

</td>
<td align="left" valign="top">

**EMV chip transactions are generated for a card the spec does not list as EMV-supported.**<br><br>§10.14.2.3 *Supported Cards* (PDF p.160-161): credit cards supported for EMV processing = **American Express, Discover, MasterCard, Visa, STAR Signature Debit**; debit cards = **Interlink, Maestro, STAR West/Southeast/Northeast, NYCE, PULSE, Accel, Shazam**; proprietary and fleet cards = **Generic Proprietary (some issuers participating), Voyager, Wright Express**.<br><br>**HRS Stored Value** is not in these lists, yet **145 TCs** (109 positive) send an **EMV Financial Transaction Request** with Segment 130 chip data (AID `A0000000041010` - the value this run uses for MasterCard credit). The TCs themselves carry the note *"EMV AID for HRS STORED_VALUE pending SME (SME-EMV-01)"*.<br><br>**Effect:** positives expect approval of a chip read the spec does not support for this card; the result says nothing about this BR's real processing.<br><br>**Fix:** drop the EMV contact / contactless / chip-fallback scenarios for this BR (use swipe/manual per its Ch. 10 section), unless BUYPASS confirms EMV support in writing.

</td>
<td align="left" valign="top">

**Test case:** **TC-034110** (BR56_TS1_TC2)<br><br>**Name:** *"BUYPASS ATL105 HRS Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br><br>**Goal:** a chip-card transaction of this BR.<br><br>**File:** `TD-TC-034110.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `088`.** **Prompt Code** = `0` + `078` (POS Purchase/Capture, Phone (stored value)) ✅; **Account Number** = `5560856695995932`; **Card Discretionary Block Data** = `29062017557564407810`; **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `341101`; **Terminal Identifier** = `JX41894821001`.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `042`:**<br>• Table `005` POS Entry Mode = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` Terminal Capability = `12`<br>• Table `030` POS Condition Code = `0100000004`<br><br>**Step 4:** **Segment 130 (EMV chip data), Length `0204`.** Chip data length `147`, AID `A0000000041010` ❌; additional info `001`/`EMVYES`. ❌<br><br>**Step 5: What is wrong.** An EMV request with chip data is sent for HRS Stored Value, which §10.14.2.3 does not list for EMV processing; the AID `A0000000041010` is a stand-in.<br><br>**Step 6: Corrected version.** Not applicable - remove the EMV scenario (or keep it only after written BUYPASS confirmation and with the card's real AID).

</td>
</tr>
</tbody>
</table>

### BR57 - Walmart MDEX EBT (EMV S.No 25)

Folder `final_run\walmart_mdex_ebt` · 365 TCs · 589 test-data files · build `atl105-full-generated-2d8263e1d1` · Real Defects S.No 231 · full-report S.No 622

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

**114 TCs**<br>TC-034746 to TC-034780 (35 TCs)<br>TC-034782 to TC-034816 (35 TCs)<br>TC-034818<br>TC-035024 to TC-035031 (8 TCs)<br>TC-035033 to TC-035040 (8 TCs)<br>TC-035091 to TC-035093 (3 TCs)<br>TC-035095 to TC-035097 (3 TCs)<br>TC-035117 to TC-035118 (2 TCs)<br>TC-035124 to TC-035129 (6 TCs)<br>TC-035140 to TC-035141 (2 TCs)<br>TC-035147 to TC-035148 (2 TCs)<br>TC-035154 to TC-035160 (7 TCs)<br>TC-035163<br>TC-035165<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(scenario not supported for this card)

</td>
<td align="left" valign="top">

**EMV chip transactions are generated for a card the spec does not list as EMV-supported.**<br><br>§10.14.2.3 *Supported Cards* (PDF p.160-161): credit cards supported for EMV processing = **American Express, Discover, MasterCard, Visa, STAR Signature Debit**; debit cards = **Interlink, Maestro, STAR West/Southeast/Northeast, NYCE, PULSE, Accel, Shazam**; proprietary and fleet cards = **Generic Proprietary (some issuers participating), Voyager, Wright Express**.<br><br>**Walmart MDEX EBT** is not in these lists, yet **114 TCs** (85 positive) send an **EMV Financial Transaction Request** with Segment 130 chip data (AID `A0000000041010` - the value this run uses for MasterCard credit). The TCs themselves carry the note *"EMV AID for WALMART_MDEX EBT pending SME (SME-EMV-01)"*.<br><br>**Effect:** positives expect approval of a chip read the spec does not support for this card; the result says nothing about this BR's real processing.<br><br>**Fix:** drop the EMV contact / contactless / chip-fallback scenarios for this BR (use swipe/manual per its Ch. 10 section), unless BUYPASS confirms EMV support in writing.

</td>
<td align="left" valign="top">

**Test case:** **TC-034746** (BR57_TS1_TC4)<br><br>**Name:** *"BUYPASS ATL105 Walmart MDEX EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br><br>**Goal:** a chip-card transaction of this BR.<br><br>**File:** `TD-TC-034746.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `124`.** **Prompt Code** = `0` + `073` (POS Purchase/Capture, EBT food stamps) ✅; **Account Number** = `5560851509802820`; **Card Discretionary Block Data** = `32052015195894249610`; **Encrypted PIN Block** = `C43529A9F70F3F2488C2F33776C5457A9C2D`; **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `347461`; **Terminal Identifier** = `JX41894821001`.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `042`:**<br>• Table `005` POS Entry Mode = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` Terminal Capability = `12`<br>• Table `030` POS Condition Code = `0100000004`<br><br>**Step 4:** **Segment 130 (EMV chip data), Length `0204`.** Chip data length `147`, AID `A0000000041010` ❌; additional info `001`/`EMVYES`. ❌<br><br>**Step 5: What is wrong.** An EMV request with chip data is sent for Walmart MDEX EBT, which §10.14.2.3 does not list for EMV processing; the AID `A0000000041010` is a stand-in.<br><br>**Step 6: Corrected version.** Not applicable - remove the EMV scenario (or keep it only after written BUYPASS confirmation and with the card's real AID).

</td>
</tr>
</tbody>
</table>

### BR58 - Bank of America/Deluxe EBT (EMV S.No 26)

Folder `final_run\bank_of_america_deluxe_ebt` · 365 TCs · 589 test-data files · build `atl105-full-generated-980e0013ed` · Real Defects S.No 236 · full-report S.No 635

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

**114 TCs**<br>TC-035166 to TC-035200 (35 TCs)<br>TC-035202 to TC-035236 (35 TCs)<br>TC-035238<br>TC-035444 to TC-035451 (8 TCs)<br>TC-035453 to TC-035460 (8 TCs)<br>TC-035511 to TC-035513 (3 TCs)<br>TC-035515 to TC-035517 (3 TCs)<br>TC-035537 to TC-035538 (2 TCs)<br>TC-035544 to TC-035549 (6 TCs)<br>TC-035560 to TC-035561 (2 TCs)<br>TC-035567 to TC-035568 (2 TCs)<br>TC-035574 to TC-035580 (7 TCs)<br>TC-035583<br>TC-035585<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(scenario not supported for this card)

</td>
<td align="left" valign="top">

**EMV chip transactions are generated for a card the spec does not list as EMV-supported.**<br><br>§10.14.2.3 *Supported Cards* (PDF p.160-161): credit cards supported for EMV processing = **American Express, Discover, MasterCard, Visa, STAR Signature Debit**; debit cards = **Interlink, Maestro, STAR West/Southeast/Northeast, NYCE, PULSE, Accel, Shazam**; proprietary and fleet cards = **Generic Proprietary (some issuers participating), Voyager, Wright Express**.<br><br>**Bank of America/Deluxe EBT** is not in these lists, yet **114 TCs** (85 positive) send an **EMV Financial Transaction Request** with Segment 130 chip data (AID `A0000000041010` - the value this run uses for MasterCard credit). The TCs themselves carry the note *"EMV AID for BANK_OF_AMERICA_DELUXE EBT pending SME (SME-EMV-01)"*.<br><br>**Effect:** positives expect approval of a chip read the spec does not support for this card; the result says nothing about this BR's real processing.<br><br>**Fix:** drop the EMV contact / contactless / chip-fallback scenarios for this BR (use swipe/manual per its Ch. 10 section), unless BUYPASS confirms EMV support in writing.

</td>
<td align="left" valign="top">

**Test case:** **TC-035166** (BR58_TS1_TC4)<br><br>**Name:** *"BUYPASS ATL105 Bank of America/Deluxe EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br><br>**Goal:** a chip-card transaction of this BR.<br><br>**File:** `TD-TC-035166.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `124`.** **Prompt Code** = `0` + `073` (POS Purchase/Capture, EBT food stamps) ✅; **Account Number** = `5569535858361790`; **Card Discretionary Block Data** = `29062019933041610910`; **Encrypted PIN Block** = `868F9352EB677F590007AF3F6D7494D49520`; **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `351661`; **Terminal Identifier** = `JX41894821001`.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `042`:**<br>• Table `005` POS Entry Mode = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` Terminal Capability = `12`<br>• Table `030` POS Condition Code = `0100000004`<br><br>**Step 4:** **Segment 130 (EMV chip data), Length `0204`.** Chip data length `147`, AID `A0000000041010` ❌; additional info `001`/`EMVYES`. ❌<br><br>**Step 5: What is wrong.** An EMV request with chip data is sent for Bank of America/Deluxe EBT, which §10.14.2.3 does not list for EMV processing; the AID `A0000000041010` is a stand-in.<br><br>**Step 6: Corrected version.** Not applicable - remove the EMV scenario (or keep it only after written BUYPASS confirmation and with the card's real AID).

</td>
</tr>
</tbody>
</table>

### BR59 - Transactive EBT (Texas) EBT (EMV S.No 27)

Folder `final_run\transactive_ebt_texas_ebt` · 365 TCs · 589 test-data files · build `atl105-full-generated-88e751ce98` · Real Defects S.No 241 · full-report S.No 647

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

**114 TCs**<br>TC-035586 to TC-035620 (35 TCs)<br>TC-035622 to TC-035656 (35 TCs)<br>TC-035658<br>TC-035864 to TC-035871 (8 TCs)<br>TC-035873 to TC-035880 (8 TCs)<br>TC-035931 to TC-035933 (3 TCs)<br>TC-035935 to TC-035937 (3 TCs)<br>TC-035957 to TC-035958 (2 TCs)<br>TC-035964 to TC-035969 (6 TCs)<br>TC-035980 to TC-035981 (2 TCs)<br>TC-035987 to TC-035988 (2 TCs)<br>TC-035994 to TC-036000 (7 TCs)<br>TC-036003<br>TC-036005<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(scenario not supported for this card)

</td>
<td align="left" valign="top">

**EMV chip transactions are generated for a card the spec does not list as EMV-supported.**<br><br>§10.14.2.3 *Supported Cards* (PDF p.160-161): credit cards supported for EMV processing = **American Express, Discover, MasterCard, Visa, STAR Signature Debit**; debit cards = **Interlink, Maestro, STAR West/Southeast/Northeast, NYCE, PULSE, Accel, Shazam**; proprietary and fleet cards = **Generic Proprietary (some issuers participating), Voyager, Wright Express**.<br><br>**Transactive EBT (Texas) EBT** is not in these lists, yet **114 TCs** (85 positive) send an **EMV Financial Transaction Request** with Segment 130 chip data (AID `A0000000041010` - the value this run uses for MasterCard credit). The TCs themselves carry the note *"EMV AID for TRANSACTIVE_EBT_TEXAS EBT pending SME (SME-EMV-01)"*.<br><br>**Effect:** positives expect approval of a chip read the spec does not support for this card; the result says nothing about this BR's real processing.<br><br>**Fix:** drop the EMV contact / contactless / chip-fallback scenarios for this BR (use swipe/manual per its Ch. 10 section), unless BUYPASS confirms EMV support in writing.

</td>
<td align="left" valign="top">

**Test case:** **TC-035586** (BR59_TS1_TC4)<br><br>**Name:** *"BUYPASS ATL105 Transactive EBT (Texas) EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br><br>**Goal:** a chip-card transaction of this BR.<br><br>**File:** `TD-TC-035586.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `124`.** **Prompt Code** = `0` + `073` (POS Purchase/Capture, EBT food stamps) ✅; **Account Number** = `5564736961175524`; **Card Discretionary Block Data** = `29062014797705322510`; **Encrypted PIN Block** = `6AAFC703C0E26C48593F9B9B9221BC8E5BBD`; **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `355861`; **Terminal Identifier** = `JX41894821001`.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `042`:**<br>• Table `005` POS Entry Mode = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` Terminal Capability = `12`<br>• Table `030` POS Condition Code = `0100000004`<br><br>**Step 4:** **Segment 130 (EMV chip data), Length `0204`.** Chip data length `147`, AID `A0000000041010` ❌; additional info `001`/`EMVYES`. ❌<br><br>**Step 5: What is wrong.** An EMV request with chip data is sent for Transactive EBT (Texas) EBT, which §10.14.2.3 does not list for EMV processing; the AID `A0000000041010` is a stand-in.<br><br>**Step 6: Corrected version.** Not applicable - remove the EMV scenario (or keep it only after written BUYPASS confirmation and with the card's real AID).

</td>
</tr>
</tbody>
</table>

### BR60 - The Home Depot Gift Card Stored Value (EMV S.No 28)

Folder `final_run\the_home_depot_gift_card_stored_value` · 542 TCs · 905 test-data files · build `atl105-full-generated-587408a3ed` · Real Defects S.No 250 · full-report S.No 663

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

**145 TCs**<br>TC-036006 to TC-036021 (16 TCs)<br>TC-036023 to TC-036038 (16 TCs)<br>TC-036137 to TC-036173 (37 TCs)<br>TC-036175 to TC-036211 (37 TCs)<br>TC-036213<br>TC-036419 to TC-036421 (3 TCs)<br>TC-036423 to TC-036425 (3 TCs)<br>TC-036445 to TC-036447 (3 TCs)<br>TC-036449 to TC-036451 (3 TCs)<br>TC-036571 to TC-036572 (2 TCs)<br>TC-036578 to TC-036579 (2 TCs)<br>TC-036585 to TC-036588 (4 TCs)<br>TC-036599 to TC-036600 (2 TCs)<br>TC-036602 to TC-036603 (2 TCs)<br>TC-036615 to TC-036616 (2 TCs)<br>TC-036622 to TC-036623 (2 TCs)<br>TC-036630<br>TC-036632 to TC-036634 (3 TCs)<br>TC-036636 to TC-036641 (6 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(scenario not supported for this card)

</td>
<td align="left" valign="top">

**EMV chip transactions are generated for a card the spec does not list as EMV-supported.**<br><br>§10.14.2.3 *Supported Cards* (PDF p.160-161): credit cards supported for EMV processing = **American Express, Discover, MasterCard, Visa, STAR Signature Debit**; debit cards = **Interlink, Maestro, STAR West/Southeast/Northeast, NYCE, PULSE, Accel, Shazam**; proprietary and fleet cards = **Generic Proprietary (some issuers participating), Voyager, Wright Express**.<br><br>**The Home Depot Gift Card Stored Value** is not in these lists, yet **145 TCs** (109 positive) send an **EMV Financial Transaction Request** with Segment 130 chip data (AID `A0000000041010` - the value this run uses for MasterCard credit). The TCs themselves carry the note *"EMV AID for THE_HOME_DEPOT_GIFT_CARD STORED_VALUE pending SME (SME-EMV-01)"*.<br><br>**Effect:** positives expect approval of a chip read the spec does not support for this card; the result says nothing about this BR's real processing.<br><br>**Fix:** drop the EMV contact / contactless / chip-fallback scenarios for this BR (use swipe/manual per its Ch. 10 section), unless BUYPASS confirms EMV support in writing.

</td>
<td align="left" valign="top">

**Test case:** **TC-036006** (BR60_TS1_TC2)<br><br>**Name:** *"BUYPASS ATL105 The Home Depot Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br><br>**Goal:** a chip-card transaction of this BR.<br><br>**File:** `TD-TC-036006.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `088`.** **Prompt Code** = `0` + `078` (POS Purchase/Capture, Phone (stored value)) ✅; **Account Number** = `5560981367328814`; **Card Discretionary Block Data** = `27122014256289121410`; **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `360061`; **Terminal Identifier** = `JX41894821001`.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `042`:**<br>• Table `005` POS Entry Mode = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` Terminal Capability = `12`<br>• Table `030` POS Condition Code = `0100000004`<br><br>**Step 4:** **Segment 130 (EMV chip data), Length `0204`.** Chip data length `147`, AID `A0000000041010` ❌; additional info `001`/`EMVYES`. ❌<br><br>**Step 5: What is wrong.** An EMV request with chip data is sent for The Home Depot Gift Card Stored Value, which §10.14.2.3 does not list for EMV processing; the AID `A0000000041010` is a stand-in.<br><br>**Step 6: Corrected version.** Not applicable - remove the EMV scenario (or keep it only after written BUYPASS confirmation and with the card's real AID).

</td>
</tr>
</tbody>
</table>

### BR61 - First Data Standard Gift Card Stored Value (EMV S.No 29)

Folder `final_run\first_data_standard_gift_card_stored_value` · 542 TCs · 905 test-data files · build `atl105-full-generated-e3f92035b0` · Real Defects S.No 258 · full-report S.No 677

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

**145 TCs**<br>TC-036642 to TC-036657 (16 TCs)<br>TC-036659 to TC-036674 (16 TCs)<br>TC-036773 to TC-036809 (37 TCs)<br>TC-036811 to TC-036847 (37 TCs)<br>TC-036849<br>TC-037055 to TC-037057 (3 TCs)<br>TC-037059 to TC-037061 (3 TCs)<br>TC-037081 to TC-037083 (3 TCs)<br>TC-037085 to TC-037087 (3 TCs)<br>TC-037207 to TC-037208 (2 TCs)<br>TC-037214 to TC-037215 (2 TCs)<br>TC-037221 to TC-037224 (4 TCs)<br>TC-037235 to TC-037236 (2 TCs)<br>TC-037238 to TC-037239 (2 TCs)<br>TC-037251 to TC-037252 (2 TCs)<br>TC-037258 to TC-037259 (2 TCs)<br>TC-037266<br>TC-037268 to TC-037270 (3 TCs)<br>TC-037272 to TC-037277 (6 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(scenario not supported for this card)

</td>
<td align="left" valign="top">

**EMV chip transactions are generated for a card the spec does not list as EMV-supported.**<br><br>§10.14.2.3 *Supported Cards* (PDF p.160-161): credit cards supported for EMV processing = **American Express, Discover, MasterCard, Visa, STAR Signature Debit**; debit cards = **Interlink, Maestro, STAR West/Southeast/Northeast, NYCE, PULSE, Accel, Shazam**; proprietary and fleet cards = **Generic Proprietary (some issuers participating), Voyager, Wright Express**.<br><br>**First Data Standard Gift Card Stored Value** is not in these lists, yet **145 TCs** (109 positive) send an **EMV Financial Transaction Request** with Segment 130 chip data (AID `A0000000041010` - the value this run uses for MasterCard credit). The TCs themselves carry the note *"EMV AID for FIRST_DATA_STANDARD_GIFT_CARD STORED_VALUE pending SME (SME-EMV-01)"*.<br><br>**Effect:** positives expect approval of a chip read the spec does not support for this card; the result says nothing about this BR's real processing.<br><br>**Fix:** drop the EMV contact / contactless / chip-fallback scenarios for this BR (use swipe/manual per its Ch. 10 section), unless BUYPASS confirms EMV support in writing.

</td>
<td align="left" valign="top">

**Test case:** **TC-036642** (BR61_TS1_TC2)<br><br>**Name:** *"BUYPASS ATL105 First Data Standard Gift Card Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br><br>**Goal:** a chip-card transaction of this BR.<br><br>**File:** `TD-TC-036642.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `088`.** **Prompt Code** = `0` + `078` (POS Purchase/Capture, Phone (stored value)) ✅; **Account Number** = `5560854884524332`; **Card Discretionary Block Data** = `29102012335189719410`; **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `366421`; **Terminal Identifier** = `JX41894821001`.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `042`:**<br>• Table `005` POS Entry Mode = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` Terminal Capability = `12`<br>• Table `030` POS Condition Code = `0100000004`<br><br>**Step 4:** **Segment 130 (EMV chip data), Length `0204`.** Chip data length `147`, AID `A0000000041010` ❌; additional info `001`/`EMVYES`. ❌<br><br>**Step 5: What is wrong.** An EMV request with chip data is sent for First Data Standard Gift Card Stored Value, which §10.14.2.3 does not list for EMV processing; the AID `A0000000041010` is a stand-in.<br><br>**Step 6: Corrected version.** Not applicable - remove the EMV scenario (or keep it only after written BUYPASS confirmation and with the card's real AID).

</td>
</tr>
</tbody>
</table>

### BR65 - Shazam PINless POS Debit (EMV S.No 30)

Folder `final_run\shazam_pinless_debit` · 279 TCs · 383 test-data files · build `atl105-full-generated-c6a5f0a68e` · Real Defects S.No 275 · full-report S.No 721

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

**86 TCs**<br>TC-038604 to TC-038666 (63 TCs)<br>TC-038844 to TC-038851 (8 TCs)<br>TC-038870 to TC-038871 (2 TCs)<br>TC-038877 to TC-038880 (4 TCs)<br>TC-038886 to TC-038887 (2 TCs)<br>TC-038893 to TC-038894 (2 TCs)<br>TC-038900 to TC-038902 (3 TCs)<br>TC-038905 to TC-038906 (2 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(wrong chip application for PINless)

</td>
<td align="left" valign="top">

**PINless EMV requests use the MasterCard AID instead of a US Common Debit AID.**<br><br>**§10.3.1** (p.106): *"Note: For EMV, POS PINless transactions are ONLY eligible with the US Common Debit AID as ‘No CVM’ and ‘No PIN Block’."* (§10.14.1, p.159-160, describes the Common AIDs: Visa Common AID, US Maestro AID, DNA Shared Debit AID, Discover Common AID.)<br><br>**86 TCs** carry AID `A0000000041010` - the AID this run uses for MasterCard credit (BR3).<br><br>**Effect:** by the spec these chip transactions are not PINless-eligible.<br><br>**Fix:** use the US Common Debit AID of the client's PINless test card (tags 9F06/84) with No-CVM chip data.

</td>
<td align="left" valign="top">

**Test case:** **TC-038604** (BR65_TS1_TC3)<br><br>**Name:** *"BUYPASS ATL105 Shazam PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br><br>**Goal:** a PINless EMV purchase.<br><br>**File:** `TD-TC-038604.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `05` (Segments 100, 101, 102, 111, 130). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `088`.** **Prompt Code** = `0` + `001` (POS Purchase/Capture, BUYPASS fleet) ✅; **Account Number** = `5532461943351874`; **Card Discretionary Block Data** = `29012018227999796212`; **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `386041`; **Terminal Identifier** = `JX41894821001`.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `042`:**<br>• Table `005` POS Entry Mode = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` Terminal Capability = `12`<br>• Table `030` POS Condition Code = `0100000004`<br><br>**Step 4:** **Segment 130 (EMV chip data), Length `0204`.** Chip data length `147`, AID `A0000000041010` ❌; additional info `001`/`EMVYES`.<br><br>**Step 5:** **Segment 102 (Product Code Data), Length `029`.** Product `400`, Unit `U`, Qty `01`, Unit Price `21500`, Product Amount `1500`.<br><br>**Step 6:** **Segment 101 (Fleet Data), Length `035`.** Odometer `0128345`, VehicleNumber `0042`.<br><br>**Step 7: What is wrong.** AID `A0000000041010` is not a US Common Debit AID.<br><br>**Step 8: Corrected version.** Chip data built with the test card's US Common Debit AID (9F06/84) and No-CVM results.

</td>
</tr>
</tbody>
</table>

### BR66 - Deluxe EBT (EMV S.No 31)

Folder `final_run\deluxe_ebt` · 365 TCs · 589 test-data files · build `atl105-full-generated-d5b8931ae6` · Real Defects S.No 277 · full-report S.No 731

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

**114 TCs**<br>TC-038910 to TC-038944 (35 TCs)<br>TC-038946 to TC-038980 (35 TCs)<br>TC-038982<br>TC-039188 to TC-039195 (8 TCs)<br>TC-039197 to TC-039204 (8 TCs)<br>TC-039255 to TC-039257 (3 TCs)<br>TC-039259 to TC-039261 (3 TCs)<br>TC-039281 to TC-039282 (2 TCs)<br>TC-039288 to TC-039293 (6 TCs)<br>TC-039304 to TC-039305 (2 TCs)<br>TC-039311 to TC-039312 (2 TCs)<br>TC-039318 to TC-039324 (7 TCs)<br>TC-039327<br>TC-039329<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(scenario not supported for this card)

</td>
<td align="left" valign="top">

**EMV chip transactions are generated for a card the spec does not list as EMV-supported.**<br><br>§10.14.2.3 *Supported Cards* (PDF p.160-161): credit cards supported for EMV processing = **American Express, Discover, MasterCard, Visa, STAR Signature Debit**; debit cards = **Interlink, Maestro, STAR West/Southeast/Northeast, NYCE, PULSE, Accel, Shazam**; proprietary and fleet cards = **Generic Proprietary (some issuers participating), Voyager, Wright Express**.<br><br>**Deluxe EBT** is not in these lists, yet **114 TCs** (85 positive) send an **EMV Financial Transaction Request** with Segment 130 chip data (AID `A0000000041010` - the value this run uses for MasterCard credit). The TCs themselves carry the note *"EMV AID for DELUXE EBT pending SME (SME-EMV-01)"*.<br><br>**Effect:** positives expect approval of a chip read the spec does not support for this card; the result says nothing about this BR's real processing.<br><br>**Fix:** drop the EMV contact / contactless / chip-fallback scenarios for this BR (use swipe/manual per its Ch. 10 section), unless BUYPASS confirms EMV support in writing.

</td>
<td align="left" valign="top">

**Test case:** **TC-038910** (BR66_TS1_TC4)<br><br>**Name:** *"BUYPASS ATL105 Deluxe EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br><br>**Goal:** a chip-card transaction of this BR.<br><br>**File:** `TD-TC-038910.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `124`.** **Prompt Code** = `0` + `073` (POS Purchase/Capture, EBT food stamps) ✅; **Account Number** = `5568864927931511`; **Card Discretionary Block Data** = `30092012757170565410`; **Encrypted PIN Block** = `BB2B8673809A718A3A2E7133A9E1AE239089`; **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `389101`; **Terminal Identifier** = `JX41894821001`.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `042`:**<br>• Table `005` POS Entry Mode = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` Terminal Capability = `12`<br>• Table `030` POS Condition Code = `0100000004`<br><br>**Step 4:** **Segment 130 (EMV chip data), Length `0204`.** Chip data length `147`, AID `A0000000041010` ❌; additional info `001`/`EMVYES`. ❌<br><br>**Step 5: What is wrong.** An EMV request with chip data is sent for Deluxe EBT, which §10.14.2.3 does not list for EMV processing; the AID `A0000000041010` is a stand-in.<br><br>**Step 6: Corrected version.** Not applicable - remove the EMV scenario (or keep it only after written BUYPASS confirmation and with the card's real AID).

</td>
</tr>
</tbody>
</table>

### BR67 - Transactive EBT (Illinois) EBT (EMV S.No 32)

Folder `final_run\transactive_ebt_illinois_ebt` · 365 TCs · 589 test-data files · build `atl105-full-generated-014a5eb5b0` · Real Defects S.No 282 · full-report S.No 743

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

**114 TCs**<br>TC-039330 to TC-039364 (35 TCs)<br>TC-039366 to TC-039400 (35 TCs)<br>TC-039402<br>TC-039608 to TC-039615 (8 TCs)<br>TC-039617 to TC-039624 (8 TCs)<br>TC-039675 to TC-039677 (3 TCs)<br>TC-039679 to TC-039681 (3 TCs)<br>TC-039701 to TC-039702 (2 TCs)<br>TC-039708 to TC-039713 (6 TCs)<br>TC-039724 to TC-039725 (2 TCs)<br>TC-039731 to TC-039732 (2 TCs)<br>TC-039738 to TC-039744 (7 TCs)<br>TC-039747<br>TC-039749<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(scenario not supported for this card)

</td>
<td align="left" valign="top">

**EMV chip transactions are generated for a card the spec does not list as EMV-supported.**<br><br>§10.14.2.3 *Supported Cards* (PDF p.160-161): credit cards supported for EMV processing = **American Express, Discover, MasterCard, Visa, STAR Signature Debit**; debit cards = **Interlink, Maestro, STAR West/Southeast/Northeast, NYCE, PULSE, Accel, Shazam**; proprietary and fleet cards = **Generic Proprietary (some issuers participating), Voyager, Wright Express**.<br><br>**Transactive EBT (Illinois) EBT** is not in these lists, yet **114 TCs** (85 positive) send an **EMV Financial Transaction Request** with Segment 130 chip data (AID `A0000000041010` - the value this run uses for MasterCard credit). The TCs themselves carry the note *"EMV AID for TRANSACTIVE_EBT_ILLINOIS EBT pending SME (SME-EMV-01)"*.<br><br>**Effect:** positives expect approval of a chip read the spec does not support for this card; the result says nothing about this BR's real processing.<br><br>**Fix:** drop the EMV contact / contactless / chip-fallback scenarios for this BR (use swipe/manual per its Ch. 10 section), unless BUYPASS confirms EMV support in writing.

</td>
<td align="left" valign="top">

**Test case:** **TC-039330** (BR67_TS1_TC4)<br><br>**Name:** *"BUYPASS ATL105 Transactive EBT (Illinois) EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br><br>**Goal:** a chip-card transaction of this BR.<br><br>**File:** `TD-TC-039330.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `124`.** **Prompt Code** = `0` + `073` (POS Purchase/Capture, EBT food stamps) ✅; **Account Number** = `5533730953761456`; **Card Discretionary Block Data** = `29112013147602258710`; **Encrypted PIN Block** = `607556C0A6C3CA5E07B8921464CF83054D58`; **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `393301`; **Terminal Identifier** = `JX41894821001`.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `042`:**<br>• Table `005` POS Entry Mode = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` Terminal Capability = `12`<br>• Table `030` POS Condition Code = `0100000004`<br><br>**Step 4:** **Segment 130 (EMV chip data), Length `0204`.** Chip data length `147`, AID `A0000000041010` ❌; additional info `001`/`EMVYES`. ❌<br><br>**Step 5: What is wrong.** An EMV request with chip data is sent for Transactive EBT (Illinois) EBT, which §10.14.2.3 does not list for EMV processing; the AID `A0000000041010` is a stand-in.<br><br>**Step 6: Corrected version.** Not applicable - remove the EMV scenario (or keep it only after written BUYPASS confirmation and with the card's real AID).

</td>
</tr>
</tbody>
</table>

### BR69 - A Toda Hora Global PINless POS Debit (EMV S.No 33)

Folder `final_run\a_toda_hora_global_pinless_debit` · 279 TCs · 383 test-data files · build `atl105-full-generated-96e8cce1fc` · Real Defects S.No 290 · full-report S.No 764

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

**88 TCs**<br>TC-040063 to TC-040125 (63 TCs)<br>TC-040303 to TC-040310 (8 TCs)<br>TC-040329 to TC-040330 (2 TCs)<br>TC-040336 to TC-040339 (4 TCs)<br>TC-040345 to TC-040346 (2 TCs)<br>TC-040352 to TC-040353 (2 TCs)<br>TC-040359 to TC-040361 (3 TCs)<br>TC-040364 to TC-040365 (2 TCs)<br>TC-040367 to TC-040368 (2 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(scenario not supported for this card)

</td>
<td align="left" valign="top">

**EMV chip transactions are generated for a card the spec does not list as EMV-supported.**<br><br>§10.14.2.3 *Supported Cards* (PDF p.160-161): credit cards supported for EMV processing = **American Express, Discover, MasterCard, Visa, STAR Signature Debit**; debit cards = **Interlink, Maestro, STAR West/Southeast/Northeast, NYCE, PULSE, Accel, Shazam**; proprietary and fleet cards = **Generic Proprietary (some issuers participating), Voyager, Wright Express**.<br><br>**A Toda Hora Global PINless POS Debit** is not in these lists, yet **88 TCs** (69 positive) send an **EMV Financial Transaction Request** with Segment 130 chip data (AID `A0000000041010` - the value this run uses for MasterCard credit). The TCs themselves carry the note *"EMV AID for A_TODA_HORA_GLOBAL PINLESS_DEBIT pending SME (SME-EMV-01)"*.<br><br>**Effect:** positives expect approval of a chip read the spec does not support for this card; the result says nothing about this BR's real processing.<br><br>**Fix:** drop the EMV contact / contactless / chip-fallback scenarios for this BR (use swipe/manual per its Ch. 10 section), unless BUYPASS confirms EMV support in writing.

</td>
<td align="left" valign="top">

**Test case:** **TC-040063** (BR69_TS1_TC3)<br><br>**Name:** *"BUYPASS ATL105 A Toda Hora Global PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br><br>**Goal:** a chip-card transaction of this BR.<br><br>**File:** `TD-TC-040063.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `05` (Segments 100, 101, 102, 111, 130). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `088`.** **Prompt Code** = `0` + `001` (POS Purchase/Capture, BUYPASS fleet) ✅; **Account Number** = `5533190151226663`; **Card Discretionary Block Data** = `29032012864368190112`; **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `400631`; **Terminal Identifier** = `JX41894821001`.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `042`:**<br>• Table `005` POS Entry Mode = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` Terminal Capability = `12`<br>• Table `030` POS Condition Code = `0100000004`<br><br>**Step 4:** **Segment 130 (EMV chip data), Length `0204`.** Chip data length `147`, AID `A0000000041010` ❌; additional info `001`/`EMVYES`. ❌<br><br>**Step 5:** **Segment 102 (Product Code Data), Length `029`.** Product `400`, Unit `U`, Qty `01`, Unit Price `21500`, Product Amount `1500`.<br><br>**Step 6:** **Segment 101 (Fleet Data), Length `035`.** Odometer `0128345`, VehicleNumber `0042`.<br><br>**Step 7: What is wrong.** An EMV request with chip data is sent for A Toda Hora Global PINless POS Debit, which §10.14.2.3 does not list for EMV processing; the AID `A0000000041010` is a stand-in.<br><br>**Step 8: Corrected version.** Not applicable - remove the EMV scenario (or keep it only after written BUYPASS confirmation and with the card's real AID).

</td>
</tr>
</tbody>
</table>

### BR70 - A Toda Hora Global EBT (EMV S.No 34)

Folder `final_run\a_toda_hora_global_ebt` · 365 TCs · 589 test-data files · build `atl105-full-generated-a4a56ea75f` · Real Defects S.No 296 · full-report S.No 777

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

**114 TCs**<br>TC-040369 to TC-040403 (35 TCs)<br>TC-040405 to TC-040439 (35 TCs)<br>TC-040441<br>TC-040647 to TC-040654 (8 TCs)<br>TC-040656 to TC-040663 (8 TCs)<br>TC-040714 to TC-040716 (3 TCs)<br>TC-040718 to TC-040720 (3 TCs)<br>TC-040740 to TC-040741 (2 TCs)<br>TC-040747 to TC-040752 (6 TCs)<br>TC-040763 to TC-040764 (2 TCs)<br>TC-040770 to TC-040771 (2 TCs)<br>TC-040777 to TC-040783 (7 TCs)<br>TC-040786<br>TC-040788<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(scenario not supported for this card)

</td>
<td align="left" valign="top">

**EMV chip transactions are generated for a card the spec does not list as EMV-supported.**<br><br>§10.14.2.3 *Supported Cards* (PDF p.160-161): credit cards supported for EMV processing = **American Express, Discover, MasterCard, Visa, STAR Signature Debit**; debit cards = **Interlink, Maestro, STAR West/Southeast/Northeast, NYCE, PULSE, Accel, Shazam**; proprietary and fleet cards = **Generic Proprietary (some issuers participating), Voyager, Wright Express**.<br><br>**A Toda Hora Global EBT** is not in these lists, yet **114 TCs** (85 positive) send an **EMV Financial Transaction Request** with Segment 130 chip data (AID `A0000000041010` - the value this run uses for MasterCard credit). The TCs themselves carry the note *"EMV AID for A_TODA_HORA_GLOBAL EBT pending SME (SME-EMV-01)"*.<br><br>**Effect:** positives expect approval of a chip read the spec does not support for this card; the result says nothing about this BR's real processing.<br><br>**Fix:** drop the EMV contact / contactless / chip-fallback scenarios for this BR (use swipe/manual per its Ch. 10 section), unless BUYPASS confirms EMV support in writing.

</td>
<td align="left" valign="top">

**Test case:** **TC-040369** (BR70_TS1_TC4)<br><br>**Name:** *"BUYPASS ATL105 A Toda Hora Global EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br><br>**Goal:** a chip-card transaction of this BR.<br><br>**File:** `TD-TC-040369.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `124`.** **Prompt Code** = `0` + `073` (POS Purchase/Capture, EBT food stamps) ✅; **Account Number** = `5561169569296513`; **Card Discretionary Block Data** = `32012011480413358010`; **Encrypted PIN Block** = `5FC2D0590C3B2A8B1788CBEAD5A62F43070D`; **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `403691`; **Terminal Identifier** = `JX41894821001`.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `042`:**<br>• Table `005` POS Entry Mode = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` Terminal Capability = `12`<br>• Table `030` POS Condition Code = `0100000004`<br><br>**Step 4:** **Segment 130 (EMV chip data), Length `0204`.** Chip data length `147`, AID `A0000000041010` ❌; additional info `001`/`EMVYES`. ❌<br><br>**Step 5: What is wrong.** An EMV request with chip data is sent for A Toda Hora Global EBT, which §10.14.2.3 does not list for EMV processing; the AID `A0000000041010` is a stand-in.<br><br>**Step 6: Corrected version.** Not applicable - remove the EMV scenario (or keep it only after written BUYPASS confirmation and with the card's real AID).

</td>
</tr>
</tbody>
</table>

### BR71 - Northeast Coalition of States EBT (EMV S.No 35)

Folder `final_run\northeast_coalition_of_states_ebt` · 365 TCs · 589 test-data files · build `atl105-full-generated-caaa7e8e4c` · Real Defects S.No 301 · full-report S.No 789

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

**114 TCs**<br>TC-040789 to TC-040823 (35 TCs)<br>TC-040825 to TC-040859 (35 TCs)<br>TC-040861<br>TC-041067 to TC-041074 (8 TCs)<br>TC-041076 to TC-041083 (8 TCs)<br>TC-041134 to TC-041136 (3 TCs)<br>TC-041138 to TC-041140 (3 TCs)<br>TC-041160 to TC-041161 (2 TCs)<br>TC-041167 to TC-041172 (6 TCs)<br>TC-041183 to TC-041184 (2 TCs)<br>TC-041190 to TC-041191 (2 TCs)<br>TC-041197 to TC-041203 (7 TCs)<br>TC-041206<br>TC-041208<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(scenario not supported for this card)

</td>
<td align="left" valign="top">

**EMV chip transactions are generated for a card the spec does not list as EMV-supported.**<br><br>§10.14.2.3 *Supported Cards* (PDF p.160-161): credit cards supported for EMV processing = **American Express, Discover, MasterCard, Visa, STAR Signature Debit**; debit cards = **Interlink, Maestro, STAR West/Southeast/Northeast, NYCE, PULSE, Accel, Shazam**; proprietary and fleet cards = **Generic Proprietary (some issuers participating), Voyager, Wright Express**.<br><br>**Northeast Coalition of States EBT** is not in these lists, yet **114 TCs** (85 positive) send an **EMV Financial Transaction Request** with Segment 130 chip data (AID `A0000000041010` - the value this run uses for MasterCard credit). The TCs themselves carry the note *"EMV AID for NORTHEAST_COALITION_OF_STATES EBT pending SME (SME-EMV-01)"*.<br><br>**Effect:** positives expect approval of a chip read the spec does not support for this card; the result says nothing about this BR's real processing.<br><br>**Fix:** drop the EMV contact / contactless / chip-fallback scenarios for this BR (use swipe/manual per its Ch. 10 section), unless BUYPASS confirms EMV support in writing.

</td>
<td align="left" valign="top">

**Test case:** **TC-040789** (BR71_TS1_TC4)<br><br>**Name:** *"BUYPASS ATL105 Northeast Coalition of States EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br><br>**Goal:** a chip-card transaction of this BR.<br><br>**File:** `TD-TC-040789.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `124`.** **Prompt Code** = `0` + `073` (POS Purchase/Capture, EBT food stamps) ✅; **Account Number** = `5561516791789287`; **Card Discretionary Block Data** = `31102010647628451110`; **Encrypted PIN Block** = `30B61233CCC471CDDE29B2ABD53630E1BA51`; **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `407891`; **Terminal Identifier** = `JX41894821001`.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `042`:**<br>• Table `005` POS Entry Mode = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` Terminal Capability = `12`<br>• Table `030` POS Condition Code = `0100000004`<br><br>**Step 4:** **Segment 130 (EMV chip data), Length `0204`.** Chip data length `147`, AID `A0000000041010` ❌; additional info `001`/`EMVYES`. ❌<br><br>**Step 5: What is wrong.** An EMV request with chip data is sent for Northeast Coalition of States EBT, which §10.14.2.3 does not list for EMV processing; the AID `A0000000041010` is a stand-in.<br><br>**Step 6: Corrected version.** Not applicable - remove the EMV scenario (or keep it only after written BUYPASS confirmation and with the card's real AID).

</td>
</tr>
</tbody>
</table>

### BR72 - Western States EBT Association EBT (EMV S.No 36)

Folder `final_run\western_states_ebt_association_ebt` · 365 TCs · 589 test-data files · build `atl105-full-generated-490637b508` · Real Defects S.No 306 · full-report S.No 801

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

**114 TCs**<br>TC-041209 to TC-041243 (35 TCs)<br>TC-041245 to TC-041279 (35 TCs)<br>TC-041281<br>TC-041487 to TC-041494 (8 TCs)<br>TC-041496 to TC-041503 (8 TCs)<br>TC-041554 to TC-041556 (3 TCs)<br>TC-041558 to TC-041560 (3 TCs)<br>TC-041580 to TC-041581 (2 TCs)<br>TC-041587 to TC-041592 (6 TCs)<br>TC-041603 to TC-041604 (2 TCs)<br>TC-041610 to TC-041611 (2 TCs)<br>TC-041617 to TC-041623 (7 TCs)<br>TC-041626<br>TC-041628<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(scenario not supported for this card)

</td>
<td align="left" valign="top">

**EMV chip transactions are generated for a card the spec does not list as EMV-supported.**<br><br>§10.14.2.3 *Supported Cards* (PDF p.160-161): credit cards supported for EMV processing = **American Express, Discover, MasterCard, Visa, STAR Signature Debit**; debit cards = **Interlink, Maestro, STAR West/Southeast/Northeast, NYCE, PULSE, Accel, Shazam**; proprietary and fleet cards = **Generic Proprietary (some issuers participating), Voyager, Wright Express**.<br><br>**Western States EBT Association EBT** is not in these lists, yet **114 TCs** (85 positive) send an **EMV Financial Transaction Request** with Segment 130 chip data (AID `A0000000041010` - the value this run uses for MasterCard credit). The TCs themselves carry the note *"EMV AID for WESTERN_STATES_EBT_ASSOCIATION EBT pending SME (SME-EMV-01)"*.<br><br>**Effect:** positives expect approval of a chip read the spec does not support for this card; the result says nothing about this BR's real processing.<br><br>**Fix:** drop the EMV contact / contactless / chip-fallback scenarios for this BR (use swipe/manual per its Ch. 10 section), unless BUYPASS confirms EMV support in writing.

</td>
<td align="left" valign="top">

**Test case:** **TC-041209** (BR72_TS1_TC4)<br><br>**Name:** *"BUYPASS ATL105 Western States EBT Association EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br><br>**Goal:** a chip-card transaction of this BR.<br><br>**File:** `TD-TC-041209.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `124`.** **Prompt Code** = `0` + `073` (POS Purchase/Capture, EBT food stamps) ✅; **Account Number** = `5532566316493747`; **Card Discretionary Block Data** = `32042017654726341510`; **Encrypted PIN Block** = `71404B1D6EAEA908EFFD8EAB32A7AA498331`; **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `412091`; **Terminal Identifier** = `JX41894821001`.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `042`:**<br>• Table `005` POS Entry Mode = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` Terminal Capability = `12`<br>• Table `030` POS Condition Code = `0100000004`<br><br>**Step 4:** **Segment 130 (EMV chip data), Length `0204`.** Chip data length `147`, AID `A0000000041010` ❌; additional info `001`/`EMVYES`. ❌<br><br>**Step 5: What is wrong.** An EMV request with chip data is sent for Western States EBT Association EBT, which §10.14.2.3 does not list for EMV processing; the AID `A0000000041010` is a stand-in.<br><br>**Step 6: Corrected version.** Not applicable - remove the EMV scenario (or keep it only after written BUYPASS confirmation and with the card's real AID).

</td>
</tr>
</tbody>
</table>

### BR73 - Southern Alliance of States EBT (EMV S.No 37)

Folder `final_run\southern_alliance_of_states_ebt` · 365 TCs · 589 test-data files · build `atl105-full-generated-42c0a208d9` · Real Defects S.No 311 · full-report S.No 813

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

**114 TCs**<br>TC-041629 to TC-041663 (35 TCs)<br>TC-041665 to TC-041699 (35 TCs)<br>TC-041701<br>TC-041907 to TC-041914 (8 TCs)<br>TC-041916 to TC-041923 (8 TCs)<br>TC-041974 to TC-041976 (3 TCs)<br>TC-041978 to TC-041980 (3 TCs)<br>TC-042000 to TC-042001 (2 TCs)<br>TC-042007 to TC-042012 (6 TCs)<br>TC-042023 to TC-042024 (2 TCs)<br>TC-042030 to TC-042031 (2 TCs)<br>TC-042037 to TC-042043 (7 TCs)<br>TC-042046<br>TC-042048<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(scenario not supported for this card)

</td>
<td align="left" valign="top">

**EMV chip transactions are generated for a card the spec does not list as EMV-supported.**<br><br>§10.14.2.3 *Supported Cards* (PDF p.160-161): credit cards supported for EMV processing = **American Express, Discover, MasterCard, Visa, STAR Signature Debit**; debit cards = **Interlink, Maestro, STAR West/Southeast/Northeast, NYCE, PULSE, Accel, Shazam**; proprietary and fleet cards = **Generic Proprietary (some issuers participating), Voyager, Wright Express**.<br><br>**Southern Alliance of States EBT** is not in these lists, yet **114 TCs** (85 positive) send an **EMV Financial Transaction Request** with Segment 130 chip data (AID `A0000000041010` - the value this run uses for MasterCard credit). The TCs themselves carry the note *"EMV AID for SOUTHERN_ALLIANCE_OF_STATES EBT pending SME (SME-EMV-01)"*.<br><br>**Effect:** positives expect approval of a chip read the spec does not support for this card; the result says nothing about this BR's real processing.<br><br>**Fix:** drop the EMV contact / contactless / chip-fallback scenarios for this BR (use swipe/manual per its Ch. 10 section), unless BUYPASS confirms EMV support in writing.

</td>
<td align="left" valign="top">

**Test case:** **TC-041629** (BR73_TS1_TC4)<br><br>**Name:** *"BUYPASS ATL105 Southern Alliance of States EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br><br>**Goal:** a chip-card transaction of this BR.<br><br>**File:** `TD-TC-041629.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `124`.** **Prompt Code** = `0` + `073` (POS Purchase/Capture, EBT food stamps) ✅; **Account Number** = `5568390713625166`; **Card Discretionary Block Data** = `29082010511506858910`; **Encrypted PIN Block** = `D97325BF922DBB05CD3BFF85F8304F2ECDC0`; **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `416291`; **Terminal Identifier** = `JX41894821001`.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `042`:**<br>• Table `005` POS Entry Mode = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` Terminal Capability = `12`<br>• Table `030` POS Condition Code = `0100000004`<br><br>**Step 4:** **Segment 130 (EMV chip data), Length `0204`.** Chip data length `147`, AID `A0000000041010` ❌; additional info `001`/`EMVYES`. ❌<br><br>**Step 5: What is wrong.** An EMV request with chip data is sent for Southern Alliance of States EBT, which §10.14.2.3 does not list for EMV processing; the AID `A0000000041010` is a stand-in.<br><br>**Step 6: Corrected version.** Not applicable - remove the EMV scenario (or keep it only after written BUYPASS confirmation and with the card's real AID).

</td>
</tr>
</tbody>
</table>

### BR74 - Lockheed Martin INS EBT (EMV S.No 38)

Folder `final_run\lockheed_martin_ins_ebt` · 365 TCs · 589 test-data files · build `atl105-full-generated-365caea7c4` · Real Defects S.No 316 · full-report S.No 825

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

**114 TCs**<br>TC-042049 to TC-042083 (35 TCs)<br>TC-042085 to TC-042119 (35 TCs)<br>TC-042121<br>TC-042327 to TC-042334 (8 TCs)<br>TC-042336 to TC-042343 (8 TCs)<br>TC-042394 to TC-042396 (3 TCs)<br>TC-042398 to TC-042400 (3 TCs)<br>TC-042420 to TC-042421 (2 TCs)<br>TC-042427 to TC-042432 (6 TCs)<br>TC-042443 to TC-042444 (2 TCs)<br>TC-042450 to TC-042451 (2 TCs)<br>TC-042457 to TC-042463 (7 TCs)<br>TC-042466<br>TC-042468<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(scenario not supported for this card)

</td>
<td align="left" valign="top">

**EMV chip transactions are generated for a card the spec does not list as EMV-supported.**<br><br>§10.14.2.3 *Supported Cards* (PDF p.160-161): credit cards supported for EMV processing = **American Express, Discover, MasterCard, Visa, STAR Signature Debit**; debit cards = **Interlink, Maestro, STAR West/Southeast/Northeast, NYCE, PULSE, Accel, Shazam**; proprietary and fleet cards = **Generic Proprietary (some issuers participating), Voyager, Wright Express**.<br><br>**Lockheed Martin INS EBT** is not in these lists, yet **114 TCs** (85 positive) send an **EMV Financial Transaction Request** with Segment 130 chip data (AID `A0000000041010` - the value this run uses for MasterCard credit). The TCs themselves carry the note *"EMV AID for LOCKHEED_MARTIN_INS EBT pending SME (SME-EMV-01)"*.<br><br>**Effect:** positives expect approval of a chip read the spec does not support for this card; the result says nothing about this BR's real processing.<br><br>**Fix:** drop the EMV contact / contactless / chip-fallback scenarios for this BR (use swipe/manual per its Ch. 10 section), unless BUYPASS confirms EMV support in writing.

</td>
<td align="left" valign="top">

**Test case:** **TC-042049** (BR74_TS1_TC4)<br><br>**Name:** *"BUYPASS ATL105 Lockheed Martin INS EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br><br>**Goal:** a chip-card transaction of this BR.<br><br>**File:** `TD-TC-042049.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `124`.** **Prompt Code** = `0` + `073` (POS Purchase/Capture, EBT food stamps) ✅; **Account Number** = `5568927782968108`; **Card Discretionary Block Data** = `29102015258762275510`; **Encrypted PIN Block** = `0D407F75465D6290C927805E3B3AFD6F26F1`; **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `420491`; **Terminal Identifier** = `JX41894821001`.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `042`:**<br>• Table `005` POS Entry Mode = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` Terminal Capability = `12`<br>• Table `030` POS Condition Code = `0100000004`<br><br>**Step 4:** **Segment 130 (EMV chip data), Length `0204`.** Chip data length `147`, AID `A0000000041010` ❌; additional info `001`/`EMVYES`. ❌<br><br>**Step 5: What is wrong.** An EMV request with chip data is sent for Lockheed Martin INS EBT, which §10.14.2.3 does not list for EMV processing; the AID `A0000000041010` is a stand-in.<br><br>**Step 6: Corrected version.** Not applicable - remove the EMV scenario (or keep it only after written BUYPASS confirmation and with the card's real AID).

</td>
</tr>
</tbody>
</table>

### BR76 - Credit Union 24-FID PINless POS Debit (EMV S.No 39)

Folder `final_run\credit_union_24_fid_pinless_debit` · 279 TCs · 383 test-data files · build `atl105-full-generated-b814389a25` · Real Defects S.No 324 · full-report S.No 846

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

**88 TCs**<br>TC-042782 to TC-042844 (63 TCs)<br>TC-043022 to TC-043029 (8 TCs)<br>TC-043048 to TC-043049 (2 TCs)<br>TC-043055 to TC-043058 (4 TCs)<br>TC-043064 to TC-043065 (2 TCs)<br>TC-043071 to TC-043072 (2 TCs)<br>TC-043078 to TC-043080 (3 TCs)<br>TC-043083 to TC-043084 (2 TCs)<br>TC-043086 to TC-043087 (2 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(scenario not supported for this card)

</td>
<td align="left" valign="top">

**EMV chip transactions are generated for a card the spec does not list as EMV-supported.**<br><br>§10.14.2.3 *Supported Cards* (PDF p.160-161): credit cards supported for EMV processing = **American Express, Discover, MasterCard, Visa, STAR Signature Debit**; debit cards = **Interlink, Maestro, STAR West/Southeast/Northeast, NYCE, PULSE, Accel, Shazam**; proprietary and fleet cards = **Generic Proprietary (some issuers participating), Voyager, Wright Express**.<br><br>**Credit Union 24-FID PINless POS Debit** is not in these lists, yet **88 TCs** (69 positive) send an **EMV Financial Transaction Request** with Segment 130 chip data (AID `A0000000041010` - the value this run uses for MasterCard credit). The TCs themselves carry the note *"EMV AID for CREDIT_UNION_24_FID PINLESS_DEBIT pending SME (SME-EMV-01)"*.<br><br>**Effect:** positives expect approval of a chip read the spec does not support for this card; the result says nothing about this BR's real processing.<br><br>**Fix:** drop the EMV contact / contactless / chip-fallback scenarios for this BR (use swipe/manual per its Ch. 10 section), unless BUYPASS confirms EMV support in writing.

</td>
<td align="left" valign="top">

**Test case:** **TC-042782** (BR76_TS1_TC3)<br><br>**Name:** *"BUYPASS ATL105 Credit Union 24-FID PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br><br>**Goal:** a chip-card transaction of this BR.<br><br>**File:** `TD-TC-042782.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `05` (Segments 100, 101, 102, 111, 130). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `088`.** **Prompt Code** = `0` + `001` (POS Purchase/Capture, BUYPASS fleet) ✅; **Account Number** = `5568016757018675`; **Card Discretionary Block Data** = `28112016664722283112`; **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `427821`; **Terminal Identifier** = `JX41894821001`.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `042`:**<br>• Table `005` POS Entry Mode = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` Terminal Capability = `12`<br>• Table `030` POS Condition Code = `0100000004`<br><br>**Step 4:** **Segment 130 (EMV chip data), Length `0204`.** Chip data length `147`, AID `A0000000041010` ❌; additional info `001`/`EMVYES`. ❌<br><br>**Step 5:** **Segment 102 (Product Code Data), Length `029`.** Product `400`, Unit `U`, Qty `01`, Unit Price `21500`, Product Amount `1500`.<br><br>**Step 6:** **Segment 101 (Fleet Data), Length `035`.** Odometer `0128345`, VehicleNumber `0042`.<br><br>**Step 7: What is wrong.** An EMV request with chip data is sent for Credit Union 24-FID PINless POS Debit, which §10.14.2.3 does not list for EMV processing; the AID `A0000000041010` is a stand-in.<br><br>**Step 8: Corrected version.** Not applicable - remove the EMV scenario (or keep it only after written BUYPASS confirmation and with the card's real AID).

</td>
</tr>
</tbody>
</table>

### BR77 - Stored Value Systems Stored Value (EMV S.No 40)

Folder `final_run\stored_value_systems_stored_value` · 542 TCs · 905 test-data files · build `atl105-full-generated-43848ed3ac` · Real Defects S.No 334 · full-report S.No 863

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

**145 TCs**<br>TC-043088 to TC-043103 (16 TCs)<br>TC-043105 to TC-043120 (16 TCs)<br>TC-043219 to TC-043255 (37 TCs)<br>TC-043257 to TC-043293 (37 TCs)<br>TC-043295<br>TC-043501 to TC-043503 (3 TCs)<br>TC-043505 to TC-043507 (3 TCs)<br>TC-043527 to TC-043529 (3 TCs)<br>TC-043531 to TC-043533 (3 TCs)<br>TC-043653 to TC-043654 (2 TCs)<br>TC-043660 to TC-043661 (2 TCs)<br>TC-043667 to TC-043670 (4 TCs)<br>TC-043681 to TC-043682 (2 TCs)<br>TC-043684 to TC-043685 (2 TCs)<br>TC-043697 to TC-043698 (2 TCs)<br>TC-043704 to TC-043705 (2 TCs)<br>TC-043712<br>TC-043714 to TC-043716 (3 TCs)<br>TC-043718 to TC-043723 (6 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(scenario not supported for this card)

</td>
<td align="left" valign="top">

**EMV chip transactions are generated for a card the spec does not list as EMV-supported.**<br><br>§10.14.2.3 *Supported Cards* (PDF p.160-161): credit cards supported for EMV processing = **American Express, Discover, MasterCard, Visa, STAR Signature Debit**; debit cards = **Interlink, Maestro, STAR West/Southeast/Northeast, NYCE, PULSE, Accel, Shazam**; proprietary and fleet cards = **Generic Proprietary (some issuers participating), Voyager, Wright Express**.<br><br>**Stored Value Systems Stored Value** is not in these lists, yet **145 TCs** (109 positive) send an **EMV Financial Transaction Request** with Segment 130 chip data (AID `A0000000041010` - the value this run uses for MasterCard credit). The TCs themselves carry the note *"EMV AID for STORED_VALUE_SYSTEMS STORED_VALUE pending SME (SME-EMV-01)"*.<br><br>**Effect:** positives expect approval of a chip read the spec does not support for this card; the result says nothing about this BR's real processing.<br><br>**Fix:** drop the EMV contact / contactless / chip-fallback scenarios for this BR (use swipe/manual per its Ch. 10 section), unless BUYPASS confirms EMV support in writing.

</td>
<td align="left" valign="top">

**Test case:** **TC-043088** (BR77_TS1_TC2)<br><br>**Name:** *"BUYPASS ATL105 Stored Value Systems Stored Value MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br><br>**Goal:** a chip-card transaction of this BR.<br><br>**File:** `TD-TC-043088.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `088`.** **Prompt Code** = `0` + `078` (POS Purchase/Capture, Phone (stored value)) ✅; **Account Number** = `5532763874744112`; **Card Discretionary Block Data** = `32102011776651712010`; **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `430881`; **Terminal Identifier** = `JX41894821001`.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `042`:**<br>• Table `005` POS Entry Mode = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` Terminal Capability = `12`<br>• Table `030` POS Condition Code = `0100000004`<br><br>**Step 4:** **Segment 130 (EMV chip data), Length `0204`.** Chip data length `147`, AID `A0000000041010` ❌; additional info `001`/`EMVYES`. ❌<br><br>**Step 5: What is wrong.** An EMV request with chip data is sent for Stored Value Systems Stored Value, which §10.14.2.3 does not list for EMV processing; the AID `A0000000041010` is a stand-in.<br><br>**Step 6: Corrected version.** Not applicable - remove the EMV scenario (or keep it only after written BUYPASS confirmation and with the card's real AID).

</td>
</tr>
</tbody>
</table>

### BR80 - Nevada EBT (EMV S.No 41)

Folder `final_run\nevada_ebt` · 372 TCs · 593 test-data files · build `atl105-full-generated-bcd07554b4` · Real Defects S.No 347 · full-report S.No 898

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

**121 TCs**<br>TC-044691 to TC-044716 (26 TCs)<br>TC-044718 to TC-044743 (26 TCs)<br>TC-044745<br>TC-044898 to TC-044915 (18 TCs)<br>TC-044917 to TC-044934 (18 TCs)<br>TC-045034 to TC-045036 (3 TCs)<br>TC-045038 to TC-045040 (3 TCs)<br>TC-045060 to TC-045061 (2 TCs)<br>TC-045067 to TC-045068 (2 TCs)<br>TC-045074 to TC-045079 (6 TCs)<br>TC-045090<br>TC-045092<br>TC-045104 to TC-045105 (2 TCs)<br>TC-045111 to TC-045117 (7 TCs)<br>TC-045119 to TC-045120 (2 TCs)<br>TC-045122 to TC-045124 (3 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(scenario not supported for this card)

</td>
<td align="left" valign="top">

**EMV chip transactions are generated for a card the spec does not list as EMV-supported.**<br><br>§10.14.2.3 *Supported Cards* (PDF p.160-161): credit cards supported for EMV processing = **American Express, Discover, MasterCard, Visa, STAR Signature Debit**; debit cards = **Interlink, Maestro, STAR West/Southeast/Northeast, NYCE, PULSE, Accel, Shazam**; proprietary and fleet cards = **Generic Proprietary (some issuers participating), Voyager, Wright Express**.<br><br>**Nevada EBT** is not in these lists, yet **121 TCs** (91 positive) send an **EMV Financial Transaction Request** with Segment 130 chip data (AID `A0000000041010` - the value this run uses for MasterCard credit). The TCs themselves carry the note *"EMV AID for NEVADA EBT pending SME (SME-EMV-01)"*.<br><br>**Effect:** positives expect approval of a chip read the spec does not support for this card; the result says nothing about this BR's real processing.<br><br>**Fix:** drop the EMV contact / contactless / chip-fallback scenarios for this BR (use swipe/manual per its Ch. 10 section), unless BUYPASS confirms EMV support in writing.

</td>
<td align="left" valign="top">

**Test case:** **TC-044691** (BR80_TS1_TC4)<br><br>**Name:** *"BUYPASS ATL105 Nevada EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br><br>**Goal:** a chip-card transaction of this BR.<br><br>**File:** `TD-TC-044691.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `124`.** **Prompt Code** = `0` + `073` (POS Purchase/Capture, EBT food stamps) ✅; **Account Number** = `5569688566792804`; **Card Discretionary Block Data** = `29012019625516405610`; **Encrypted PIN Block** = `2B62F14C66B21A3A0B558877A53BBE19C556`; **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `446911`; **Terminal Identifier** = `JX41894821001`.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `042`:**<br>• Table `005` POS Entry Mode = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` Terminal Capability = `12`<br>• Table `030` POS Condition Code = `0100000004`<br><br>**Step 4:** **Segment 130 (EMV chip data), Length `0204`.** Chip data length `147`, AID `A0000000041010` ❌; additional info `001`/`EMVYES`. ❌<br><br>**Step 5: What is wrong.** An EMV request with chip data is sent for Nevada EBT, which §10.14.2.3 does not list for EMV processing; the AID `A0000000041010` is a stand-in.<br><br>**Step 6: Corrected version.** Not applicable - remove the EMV scenario (or keep it only after written BUYPASS confirmation and with the card's real AID).

</td>
</tr>
</tbody>
</table>

### BR81 - Kentucky EBT (EMV S.No 42)

Folder `final_run\kentucky_ebt` · 372 TCs · 593 test-data files · build `atl105-full-generated-8387c0b18e` · Real Defects S.No 354 · full-report S.No 911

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

**121 TCs**<br>TC-045125 to TC-045150 (26 TCs)<br>TC-045152 to TC-045177 (26 TCs)<br>TC-045179<br>TC-045332 to TC-045349 (18 TCs)<br>TC-045351 to TC-045368 (18 TCs)<br>TC-045468 to TC-045470 (3 TCs)<br>TC-045472 to TC-045474 (3 TCs)<br>TC-045494 to TC-045495 (2 TCs)<br>TC-045501 to TC-045502 (2 TCs)<br>TC-045508 to TC-045513 (6 TCs)<br>TC-045524<br>TC-045526<br>TC-045538 to TC-045539 (2 TCs)<br>TC-045545 to TC-045551 (7 TCs)<br>TC-045553 to TC-045554 (2 TCs)<br>TC-045556 to TC-045558 (3 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(scenario not supported for this card)

</td>
<td align="left" valign="top">

**EMV chip transactions are generated for a card the spec does not list as EMV-supported.**<br><br>§10.14.2.3 *Supported Cards* (PDF p.160-161): credit cards supported for EMV processing = **American Express, Discover, MasterCard, Visa, STAR Signature Debit**; debit cards = **Interlink, Maestro, STAR West/Southeast/Northeast, NYCE, PULSE, Accel, Shazam**; proprietary and fleet cards = **Generic Proprietary (some issuers participating), Voyager, Wright Express**.<br><br>**Kentucky EBT** is not in these lists, yet **121 TCs** (91 positive) send an **EMV Financial Transaction Request** with Segment 130 chip data (AID `A0000000041010` - the value this run uses for MasterCard credit). The TCs themselves carry the note *"EMV AID for KENTUCKY EBT pending SME (SME-EMV-01)"*.<br><br>**Effect:** positives expect approval of a chip read the spec does not support for this card; the result says nothing about this BR's real processing.<br><br>**Fix:** drop the EMV contact / contactless / chip-fallback scenarios for this BR (use swipe/manual per its Ch. 10 section), unless BUYPASS confirms EMV support in writing.

</td>
<td align="left" valign="top">

**Test case:** **TC-045125** (BR81_TS1_TC4)<br><br>**Name:** *"BUYPASS ATL105 Kentucky EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br><br>**Goal:** a chip-card transaction of this BR.<br><br>**File:** `TD-TC-045125.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `124`.** **Prompt Code** = `0` + `073` (POS Purchase/Capture, EBT food stamps) ✅; **Account Number** = `5560991059457599`; **Card Discretionary Block Data** = `28092013641621152710`; **Encrypted PIN Block** = `7D1D33FB40E85AAA29206348D5CAA6E91757`; **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `451251`; **Terminal Identifier** = `JX41894821001`.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `042`:**<br>• Table `005` POS Entry Mode = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` Terminal Capability = `12`<br>• Table `030` POS Condition Code = `0100000004`<br><br>**Step 4:** **Segment 130 (EMV chip data), Length `0204`.** Chip data length `147`, AID `A0000000041010` ❌; additional info `001`/`EMVYES`. ❌<br><br>**Step 5: What is wrong.** An EMV request with chip data is sent for Kentucky EBT, which §10.14.2.3 does not list for EMV processing; the AID `A0000000041010` is a stand-in.<br><br>**Step 6: Corrected version.** Not applicable - remove the EMV scenario (or keep it only after written BUYPASS confirmation and with the card's real AID).

</td>
</tr>
</tbody>
</table>

### BR83 - ACS Direct EBT (EMV S.No 43)

Folder `final_run\acs_direct_ebt` · 365 TCs · 589 test-data files · build `atl105-full-generated-0e3e864040` · Real Defects S.No 362 · full-report S.No 931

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

**114 TCs**<br>TC-046001 to TC-046035 (35 TCs)<br>TC-046037 to TC-046071 (35 TCs)<br>TC-046073<br>TC-046279 to TC-046286 (8 TCs)<br>TC-046288 to TC-046295 (8 TCs)<br>TC-046346 to TC-046348 (3 TCs)<br>TC-046350 to TC-046352 (3 TCs)<br>TC-046372 to TC-046373 (2 TCs)<br>TC-046379 to TC-046384 (6 TCs)<br>TC-046395 to TC-046396 (2 TCs)<br>TC-046402 to TC-046403 (2 TCs)<br>TC-046409 to TC-046415 (7 TCs)<br>TC-046418<br>TC-046420<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(scenario not supported for this card)

</td>
<td align="left" valign="top">

**EMV chip transactions are generated for a card the spec does not list as EMV-supported.**<br><br>§10.14.2.3 *Supported Cards* (PDF p.160-161): credit cards supported for EMV processing = **American Express, Discover, MasterCard, Visa, STAR Signature Debit**; debit cards = **Interlink, Maestro, STAR West/Southeast/Northeast, NYCE, PULSE, Accel, Shazam**; proprietary and fleet cards = **Generic Proprietary (some issuers participating), Voyager, Wright Express**.<br><br>**ACS Direct EBT** is not in these lists, yet **114 TCs** (85 positive) send an **EMV Financial Transaction Request** with Segment 130 chip data (AID `A0000000041010` - the value this run uses for MasterCard credit). The TCs themselves carry the note *"EMV AID for ACS_DIRECT EBT pending SME (SME-EMV-01)"*.<br><br>**Effect:** positives expect approval of a chip read the spec does not support for this card; the result says nothing about this BR's real processing.<br><br>**Fix:** drop the EMV contact / contactless / chip-fallback scenarios for this BR (use swipe/manual per its Ch. 10 section), unless BUYPASS confirms EMV support in writing.

</td>
<td align="left" valign="top">

**Test case:** **TC-046001** (BR83_TS1_TC4)<br><br>**Name:** *"BUYPASS ATL105 ACS Direct EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br><br>**Goal:** a chip-card transaction of this BR.<br><br>**File:** `TD-TC-046001.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `124`.** **Prompt Code** = `0` + `073` (POS Purchase/Capture, EBT food stamps) ✅; **Account Number** = `5567760741595949`; **Card Discretionary Block Data** = `29102016084177902510`; **Encrypted PIN Block** = `C95974233FB3AAD25CF38375EC7AE746068C`; **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `460011`; **Terminal Identifier** = `JX41894821001`.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `042`:**<br>• Table `005` POS Entry Mode = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` Terminal Capability = `12`<br>• Table `030` POS Condition Code = `0100000004`<br><br>**Step 4:** **Segment 130 (EMV chip data), Length `0204`.** Chip data length `147`, AID `A0000000041010` ❌; additional info `001`/`EMVYES`. ❌<br><br>**Step 5: What is wrong.** An EMV request with chip data is sent for ACS Direct EBT, which §10.14.2.3 does not list for EMV processing; the AID `A0000000041010` is a stand-in.<br><br>**Step 6: Corrected version.** Not applicable - remove the EMV scenario (or keep it only after written BUYPASS confirmation and with the card's real AID).

</td>
</tr>
</tbody>
</table>

### BR84 - BUYCheck Check (EMV S.No 44)

Folder `final_run\buycheck_check` · 177 TCs · 185 test-data files · build `atl105-full-generated-9e804af83c` · Real Defects S.No 369 · full-report S.No 945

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

**59 TCs**<br>TC-046421 to TC-046441 (21 TCs)<br>TC-046443 to TC-046463 (21 TCs)<br>TC-046465<br>TC-046598 to TC-046599 (2 TCs)<br>TC-046605 to TC-046608 (4 TCs)<br>TC-046614 to TC-046615 (2 TCs)<br>TC-046624 to TC-046626 (3 TCs)<br>TC-046630 to TC-046631 (2 TCs)<br>TC-046633 to TC-046635 (3 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(scenario not supported for this card)

</td>
<td align="left" valign="top">

**EMV chip transactions are generated for a card the spec does not list as EMV-supported.**<br><br>§10.14.2.3 *Supported Cards* (PDF p.160-161): credit cards supported for EMV processing = **American Express, Discover, MasterCard, Visa, STAR Signature Debit**; debit cards = **Interlink, Maestro, STAR West/Southeast/Northeast, NYCE, PULSE, Accel, Shazam**; proprietary and fleet cards = **Generic Proprietary (some issuers participating), Voyager, Wright Express**.<br><br>**BUYCheck Check** is not in these lists, yet **59 TCs** (51 positive) send an **EMV Financial Transaction Request** with Segment 130 chip data (AID `A0000000041010` - the value this run uses for MasterCard credit). The TCs themselves carry the note *"EMV AID for BUYCHECK CHECK pending SME (SME-EMV-01)"*.<br><br>**Effect:** positives expect approval of a chip read the spec does not support for this card; the result says nothing about this BR's real processing.<br><br>**Fix:** drop the EMV contact / contactless / chip-fallback scenarios for this BR (use swipe/manual per its Ch. 10 section), unless BUYPASS confirms EMV support in writing.

</td>
<td align="left" valign="top">

**Test case:** **TC-046421** (BR84_TS1_TC4)<br><br>**Name:** *"BUYPASS ATL105 BUYCheck Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br><br>**Goal:** a chip-card transaction of this BR.<br><br>**File:** `TD-TC-046421.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `088`.** **Prompt Code** = `0` + `041` (POS Purchase/Capture, Certegy (Formerly Telecredit) Check) ✅; **Account Number** = `5560986206216088`; **Card Discretionary Block Data** = `32062018218020770110`; **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `464211`; **Terminal Identifier** = `JX41894821001`.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `042`:**<br>• Table `005` POS Entry Mode = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` Terminal Capability = `12`<br>• Table `030` POS Condition Code = `0100000004`<br><br>**Step 4:** **Segment 130 (EMV chip data), Length `0204`.** Chip data length `147`, AID `A0000000041010` ❌; additional info `001`/`EMVYES`. ❌<br><br>**Step 5: What is wrong.** An EMV request with chip data is sent for BUYCheck Check, which §10.14.2.3 does not list for EMV processing; the AID `A0000000041010` is a stand-in.<br><br>**Step 6: Corrected version.** Not applicable - remove the EMV scenario (or keep it only after written BUYPASS confirmation and with the card's real AID).

</td>
</tr>
</tbody>
</table>

### BR86 - EDS EBT (EMV S.No 45)

Folder `final_run\eds_ebt` · 365 TCs · 589 test-data files · build `atl105-full-generated-41db3fdd12` · Real Defects S.No 376 · full-report S.No 965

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

**114 TCs**<br>TC-047026 to TC-047060 (35 TCs)<br>TC-047062 to TC-047096 (35 TCs)<br>TC-047098<br>TC-047304 to TC-047311 (8 TCs)<br>TC-047313 to TC-047320 (8 TCs)<br>TC-047371 to TC-047373 (3 TCs)<br>TC-047375 to TC-047377 (3 TCs)<br>TC-047397 to TC-047398 (2 TCs)<br>TC-047404 to TC-047409 (6 TCs)<br>TC-047420 to TC-047421 (2 TCs)<br>TC-047427 to TC-047428 (2 TCs)<br>TC-047434 to TC-047440 (7 TCs)<br>TC-047443<br>TC-047445<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(scenario not supported for this card)

</td>
<td align="left" valign="top">

**EMV chip transactions are generated for a card the spec does not list as EMV-supported.**<br><br>§10.14.2.3 *Supported Cards* (PDF p.160-161): credit cards supported for EMV processing = **American Express, Discover, MasterCard, Visa, STAR Signature Debit**; debit cards = **Interlink, Maestro, STAR West/Southeast/Northeast, NYCE, PULSE, Accel, Shazam**; proprietary and fleet cards = **Generic Proprietary (some issuers participating), Voyager, Wright Express**.<br><br>**EDS EBT** is not in these lists, yet **114 TCs** (85 positive) send an **EMV Financial Transaction Request** with Segment 130 chip data (AID `A0000000041010` - the value this run uses for MasterCard credit). The TCs themselves carry the note *"EMV AID for EDS EBT pending SME (SME-EMV-01)"*.<br><br>**Effect:** positives expect approval of a chip read the spec does not support for this card; the result says nothing about this BR's real processing.<br><br>**Fix:** drop the EMV contact / contactless / chip-fallback scenarios for this BR (use swipe/manual per its Ch. 10 section), unless BUYPASS confirms EMV support in writing.

</td>
<td align="left" valign="top">

**Test case:** **TC-047026** (BR86_TS1_TC4)<br><br>**Name:** *"BUYPASS ATL105 EDS EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br><br>**Goal:** a chip-card transaction of this BR.<br><br>**File:** `TD-TC-047026.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `124`.** **Prompt Code** = `0` + `073` (POS Purchase/Capture, EBT food stamps) ✅; **Account Number** = `5532564781143772`; **Card Discretionary Block Data** = `27032016820952294410`; **Encrypted PIN Block** = `AC95584AB0D3A6B62F2214F0B0C86099816A`; **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `470261`; **Terminal Identifier** = `JX41894821001`.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `042`:**<br>• Table `005` POS Entry Mode = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` Terminal Capability = `12`<br>• Table `030` POS Condition Code = `0100000004`<br><br>**Step 4:** **Segment 130 (EMV chip data), Length `0204`.** Chip data length `147`, AID `A0000000041010` ❌; additional info `001`/`EMVYES`. ❌<br><br>**Step 5: What is wrong.** An EMV request with chip data is sent for EDS EBT, which §10.14.2.3 does not list for EMV processing; the AID `A0000000041010` is a stand-in.<br><br>**Step 6: Corrected version.** Not applicable - remove the EMV scenario (or keep it only after written BUYPASS confirmation and with the card's real AID).

</td>
</tr>
</tbody>
</table>

### BR87 - ACS WIC EBT (EMV S.No 46)

Folder `final_run\acs_wic_ebt` · 372 TCs · 593 test-data files · build `atl105-full-generated-bcac3788ac` · Real Defects S.No 383 · full-report S.No 979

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

**121 TCs**<br>TC-047446 to TC-047471 (26 TCs)<br>TC-047473 to TC-047498 (26 TCs)<br>TC-047500<br>TC-047653 to TC-047670 (18 TCs)<br>TC-047672 to TC-047689 (18 TCs)<br>TC-047789 to TC-047791 (3 TCs)<br>TC-047793 to TC-047795 (3 TCs)<br>TC-047815 to TC-047816 (2 TCs)<br>TC-047822 to TC-047823 (2 TCs)<br>TC-047829 to TC-047834 (6 TCs)<br>TC-047845<br>TC-047847<br>TC-047859 to TC-047860 (2 TCs)<br>TC-047866 to TC-047872 (7 TCs)<br>TC-047874 to TC-047875 (2 TCs)<br>TC-047877 to TC-047879 (3 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(scenario not supported for this card)

</td>
<td align="left" valign="top">

**EMV chip transactions are generated for a card the spec does not list as EMV-supported.**<br><br>§10.14.2.3 *Supported Cards* (PDF p.160-161): credit cards supported for EMV processing = **American Express, Discover, MasterCard, Visa, STAR Signature Debit**; debit cards = **Interlink, Maestro, STAR West/Southeast/Northeast, NYCE, PULSE, Accel, Shazam**; proprietary and fleet cards = **Generic Proprietary (some issuers participating), Voyager, Wright Express**.<br><br>**ACS WIC EBT** is not in these lists, yet **121 TCs** (91 positive) send an **EMV Financial Transaction Request** with Segment 130 chip data (AID `A0000000041010` - the value this run uses for MasterCard credit). The TCs themselves carry the note *"EMV AID for ACS_WIC EBT pending SME (SME-EMV-01)"*.<br><br>**Effect:** positives expect approval of a chip read the spec does not support for this card; the result says nothing about this BR's real processing.<br><br>**Fix:** drop the EMV contact / contactless / chip-fallback scenarios for this BR (use swipe/manual per its Ch. 10 section), unless BUYPASS confirms EMV support in writing.

</td>
<td align="left" valign="top">

**Test case:** **TC-047446** (BR87_TS1_TC4)<br><br>**Name:** *"BUYPASS ATL105 ACS WIC EBT MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br><br>**Goal:** a chip-card transaction of this BR.<br><br>**File:** `TD-TC-047446.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `124`.** **Prompt Code** = `0` + `073` (POS Purchase/Capture, EBT food stamps) ✅; **Account Number** = `5533790797786598`; **Card Discretionary Block Data** = `28042010454877491510`; **Encrypted PIN Block** = `775820AC9F2A77B1764CA0A0F77376EE9ACA`; **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `474461`; **Terminal Identifier** = `JX41894821001`.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `042`:**<br>• Table `005` POS Entry Mode = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` Terminal Capability = `12`<br>• Table `030` POS Condition Code = `0100000004`<br><br>**Step 4:** **Segment 130 (EMV chip data), Length `0204`.** Chip data length `147`, AID `A0000000041010` ❌; additional info `001`/`EMVYES`. ❌<br><br>**Step 5: What is wrong.** An EMV request with chip data is sent for ACS WIC EBT, which §10.14.2.3 does not list for EMV processing; the AID `A0000000041010` is a stand-in.<br><br>**Step 6: Corrected version.** Not applicable - remove the EMV scenario (or keep it only after written BUYPASS confirmation and with the card's real AID).

</td>
</tr>
</tbody>
</table>

### BR91 - Optis (Omaha) Cycle PINless POS Debit (EMV S.No 47)

Folder `final_run\optis_omaha_cycle_pinless_debit` · 279 TCs · 383 test-data files · build `atl105-full-generated-c017f50f00` · Real Defects S.No 396 · full-report S.No 1020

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

**88 TCs**<br>TC-049107 to TC-049169 (63 TCs)<br>TC-049347 to TC-049354 (8 TCs)<br>TC-049373 to TC-049374 (2 TCs)<br>TC-049380 to TC-049383 (4 TCs)<br>TC-049389 to TC-049390 (2 TCs)<br>TC-049396 to TC-049397 (2 TCs)<br>TC-049403 to TC-049405 (3 TCs)<br>TC-049408 to TC-049409 (2 TCs)<br>TC-049411 to TC-049412 (2 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(scenario not supported for this card)

</td>
<td align="left" valign="top">

**EMV chip transactions are generated for a card the spec does not list as EMV-supported.**<br><br>§10.14.2.3 *Supported Cards* (PDF p.160-161): credit cards supported for EMV processing = **American Express, Discover, MasterCard, Visa, STAR Signature Debit**; debit cards = **Interlink, Maestro, STAR West/Southeast/Northeast, NYCE, PULSE, Accel, Shazam**; proprietary and fleet cards = **Generic Proprietary (some issuers participating), Voyager, Wright Express**.<br><br>**Optis (Omaha) Cycle PINless POS Debit** is not in these lists, yet **88 TCs** (69 positive) send an **EMV Financial Transaction Request** with Segment 130 chip data (AID `A0000000041010` - the value this run uses for MasterCard credit). The TCs themselves carry the note *"EMV AID for OPTIS_OMAHA_CYCLE PINLESS_DEBIT pending SME (SME-EMV-01)"*.<br><br>**Effect:** positives expect approval of a chip read the spec does not support for this card; the result says nothing about this BR's real processing.<br><br>**Fix:** drop the EMV contact / contactless / chip-fallback scenarios for this BR (use swipe/manual per its Ch. 10 section), unless BUYPASS confirms EMV support in writing.

</td>
<td align="left" valign="top">

**Test case:** **TC-049107** (BR91_TS1_TC3)<br><br>**Name:** *"BUYPASS ATL105 Optis (Omaha) Cycle PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br><br>**Goal:** a chip-card transaction of this BR.<br><br>**File:** `TD-TC-049107.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `05` (Segments 100, 101, 102, 111, 130). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `088`.** **Prompt Code** = `0` + `001` (POS Purchase/Capture, BUYPASS fleet) ✅; **Account Number** = `5560867827910194`; **Card Discretionary Block Data** = `27082010804797819112`; **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `491071`; **Terminal Identifier** = `JX41894821001`.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `042`:**<br>• Table `005` POS Entry Mode = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` Terminal Capability = `12`<br>• Table `030` POS Condition Code = `0100000004`<br><br>**Step 4:** **Segment 130 (EMV chip data), Length `0204`.** Chip data length `147`, AID `A0000000041010` ❌; additional info `001`/`EMVYES`. ❌<br><br>**Step 5:** **Segment 102 (Product Code Data), Length `029`.** Product `400`, Unit `U`, Qty `01`, Unit Price `21500`, Product Amount `1500`.<br><br>**Step 6:** **Segment 101 (Fleet Data), Length `035`.** Odometer `0128345`, VehicleNumber `0042`.<br><br>**Step 7: What is wrong.** An EMV request with chip data is sent for Optis (Omaha) Cycle PINless POS Debit, which §10.14.2.3 does not list for EMV processing; the AID `A0000000041010` is a stand-in.<br><br>**Step 8: Corrected version.** Not applicable - remove the EMV scenario (or keep it only after written BUYPASS confirmation and with the card's real AID).

</td>
</tr>
</tbody>
</table>

### BR92 - LML Check Service Check (EMV S.No 48)

Folder `final_run\lml_check_service_check` · 177 TCs · 185 test-data files · build `atl105-full-generated-430c222f0a` · Real Defects S.No 404 · full-report S.No 1035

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

**59 TCs**<br>TC-049413 to TC-049433 (21 TCs)<br>TC-049435 to TC-049455 (21 TCs)<br>TC-049457<br>TC-049590 to TC-049591 (2 TCs)<br>TC-049597 to TC-049600 (4 TCs)<br>TC-049606 to TC-049607 (2 TCs)<br>TC-049616 to TC-049618 (3 TCs)<br>TC-049622 to TC-049623 (2 TCs)<br>TC-049625 to TC-049627 (3 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(scenario not supported for this card)

</td>
<td align="left" valign="top">

**EMV chip transactions are generated for a card the spec does not list as EMV-supported.**<br><br>§10.14.2.3 *Supported Cards* (PDF p.160-161): credit cards supported for EMV processing = **American Express, Discover, MasterCard, Visa, STAR Signature Debit**; debit cards = **Interlink, Maestro, STAR West/Southeast/Northeast, NYCE, PULSE, Accel, Shazam**; proprietary and fleet cards = **Generic Proprietary (some issuers participating), Voyager, Wright Express**.<br><br>**LML Check Service Check** is not in these lists, yet **59 TCs** (51 positive) send an **EMV Financial Transaction Request** with Segment 130 chip data (AID `A0000000041010` - the value this run uses for MasterCard credit). The TCs themselves carry the note *"EMV AID for LML_CHECK_SERVICE CHECK pending SME (SME-EMV-01)"*.<br><br>**Effect:** positives expect approval of a chip read the spec does not support for this card; the result says nothing about this BR's real processing.<br><br>**Fix:** drop the EMV contact / contactless / chip-fallback scenarios for this BR (use swipe/manual per its Ch. 10 section), unless BUYPASS confirms EMV support in writing.

</td>
<td align="left" valign="top">

**Test case:** **TC-049413** (BR92_TS1_TC4)<br><br>**Name:** *"BUYPASS ATL105 LML Check Service Check MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br><br>**Goal:** a chip-card transaction of this BR.<br><br>**File:** `TD-TC-049413.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `088`.** **Prompt Code** = `0` + `041` (POS Purchase/Capture, Certegy (Formerly Telecredit) Check) ✅; **Account Number** = `5563652380405650`; **Card Discretionary Block Data** = `29052016266438022210`; **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `494131`; **Terminal Identifier** = `JX41894821001`.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `042`:**<br>• Table `005` POS Entry Mode = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` Terminal Capability = `12`<br>• Table `030` POS Condition Code = `0100000004`<br><br>**Step 4:** **Segment 130 (EMV chip data), Length `0204`.** Chip data length `147`, AID `A0000000041010` ❌; additional info `001`/`EMVYES`. ❌<br><br>**Step 5: What is wrong.** An EMV request with chip data is sent for LML Check Service Check, which §10.14.2.3 does not list for EMV processing; the AID `A0000000041010` is a stand-in.<br><br>**Step 6: Corrected version.** Not applicable - remove the EMV scenario (or keep it only after written BUYPASS confirmation and with the card's real AID).

</td>
</tr>
</tbody>
</table>

### BR98 - Jeanie Direct PINless POS Debit (EMV S.No 49)

Folder `final_run\jeanie_direct_pinless_debit` · 279 TCs · 383 test-data files · build `atl105-full-generated-cfb2a97796` · Real Defects S.No 424 · full-report S.No 1095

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

**88 TCs**<br>TC-051697 to TC-051759 (63 TCs)<br>TC-051937 to TC-051944 (8 TCs)<br>TC-051963 to TC-051964 (2 TCs)<br>TC-051970 to TC-051973 (4 TCs)<br>TC-051979 to TC-051980 (2 TCs)<br>TC-051986 to TC-051987 (2 TCs)<br>TC-051993 to TC-051995 (3 TCs)<br>TC-051998 to TC-051999 (2 TCs)<br>TC-052001 to TC-052002 (2 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
<td align="left" valign="top">

**Test design defect**<br>(scenario not supported for this card)

</td>
<td align="left" valign="top">

**EMV chip transactions are generated for a card the spec does not list as EMV-supported.**<br><br>§10.14.2.3 *Supported Cards* (PDF p.160-161): credit cards supported for EMV processing = **American Express, Discover, MasterCard, Visa, STAR Signature Debit**; debit cards = **Interlink, Maestro, STAR West/Southeast/Northeast, NYCE, PULSE, Accel, Shazam**; proprietary and fleet cards = **Generic Proprietary (some issuers participating), Voyager, Wright Express**.<br><br>**Jeanie Direct PINless POS Debit** is not in these lists, yet **88 TCs** (69 positive) send an **EMV Financial Transaction Request** with Segment 130 chip data (AID `A0000000041010` - the value this run uses for MasterCard credit). The TCs themselves carry the note *"EMV AID for JEANIE_DIRECT PINLESS_DEBIT pending SME (SME-EMV-01)"*.<br><br>**Effect:** positives expect approval of a chip read the spec does not support for this card; the result says nothing about this BR's real processing.<br><br>**Fix:** drop the EMV contact / contactless / chip-fallback scenarios for this BR (use swipe/manual per its Ch. 10 section), unless BUYPASS confirms EMV support in writing.

</td>
<td align="left" valign="top">

**Test case:** **TC-051697** (BR98_TS1_TC3)<br><br>**Name:** *"BUYPASS ATL105 Jeanie Direct PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture → approved"*<br><br>**Goal:** a chip-card transaction of this BR.<br><br>**File:** `TD-TC-051697.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `05` (Segments 100, 101, 102, 111, 130). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `088`.** **Prompt Code** = `0` + `001` (POS Purchase/Capture, BUYPASS fleet) ✅; **Account Number** = `5569922890700047`; **Card Discretionary Block Data** = `27032019651444444912`; **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `516971`; **Terminal Identifier** = `JX41894821001`.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `042`:**<br>• Table `005` POS Entry Mode = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` Terminal Capability = `12`<br>• Table `030` POS Condition Code = `0100000004`<br><br>**Step 4:** **Segment 130 (EMV chip data), Length `0204`.** Chip data length `147`, AID `A0000000041010` ❌; additional info `001`/`EMVYES`. ❌<br><br>**Step 5:** **Segment 102 (Product Code Data), Length `029`.** Product `400`, Unit `U`, Qty `01`, Unit Price `21500`, Product Amount `1500`.<br><br>**Step 6:** **Segment 101 (Fleet Data), Length `035`.** Odometer `0128345`, VehicleNumber `0042`.<br><br>**Step 7: What is wrong.** An EMV request with chip data is sent for Jeanie Direct PINless POS Debit, which §10.14.2.3 does not list for EMV processing; the AID `A0000000041010` is a stand-in.<br><br>**Step 8: Corrected version.** Not applicable - remove the EMV scenario (or keep it only after written BUYPASS confirmation and with the card's real AID).

</td>
</tr>
</tbody>
</table>

## Part B - Defects with an EMV chip part (EMV S.No 50-89)

These rows belong to patterns that are not EMV-only. For each pattern: the EMV part, the source description (verbatim), one example of a chip TC, and one table row per source row listing **only its chip TCs**. The other TCs of these rows are not EMV related and stay in the source row (same Real Defects S.No).

### B1. PINless chip fallback to manual entry (`79`) (EMV S.No 50-66)

**Source pattern:** *PINless keyed / fallback-to-manual entry (§10.3.1)* · **Test design defect** (entry not allowed for PINless) · 17 rows, 1,056 TCs, of which **528 chip TCs** are listed here.

**EMV part:** About half of the TCs of every row send POS Entry Mode `79x`, *"Contact and Contactless chip fallback to manual"* (Appendix J, p.638): the chip was not read and the card number was keyed. §10.3.1 (p.106) accepts a PINless card only swiped (MSR) or, for EMV, dipped or tapped, so this chip-fallback path is not allowed for PINless. The other TCs of each row (`01x`, plain keyed entry, no chip) are not listed here; they stay in the source row.

<table>
<thead>
<tr>
<th align="left" valign="top">Description (Real Defects S.No 16, BR9 - the other rows have the same text with their own counts)</th>
<th align="left" valign="top">Example test data (chip TC of Real Defects S.No 16, read from its test-data file)</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

**PINless TCs use keyed entry (`01`) or chip fallback to manual (`79`).**<br><br>**§10.3.1 Card Requirements** (p.106): *"For MSR, Card must be swiped at a POS device"*; *"For EMV, the card may be dipped or tapped"*; *"Card Track Data must be Track 2"*.<br><br>**62 TCs** use `01x`/`79x`, where no track data is read.<br><br>**Effect:** positives expect approval for an entry method PINless does not support.<br><br>**Fix:** remove the keyed / fallback-to-manual PINless scenarios (or turn them into negatives expecting a decline).

</td>
<td align="left" valign="top">

**Test case:** **TC-015423** (BR9_TS6_TC1)<br><br>**Name:** *"BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS Chip Fallback Purchase/Capture → approved"*<br><br>**Goal:** a PINless purchase after a failed chip read (chip fallback to manual entry).<br><br>**File:** `TD-TC-015423.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `Financial Transaction Request`, version `ATL105`, **Number of Segments** = `04` (Segments 100, 101, 102, 111). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `072`.** **Prompt Code** = `0` + `001` (POS Purchase/Capture, BUYPASS fleet) ✅; **Account Number** = `5560862032640249`; **Card Discretionary Block Data** = `1228`; **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `154231`; **Terminal Identifier** = `JX41894821001`.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `026`:**<br>• Table `005` POS Entry Mode = `791` → 79 = Chip fallback to manual ❌<br>• Table `031` Terminal Capability = `12`<br><br>**Step 4:** **Segment 102 (Product Code Data), Length `029`.** Product `400`, Unit `U`, Qty `01`, Unit Price `21500`, Product Amount `1500`.<br><br>**Step 5:** **Segment 101 (Fleet Data), Length `035`.** Odometer `0128345`, VehicleNumber `0042`.<br><br>**Step 6: What is wrong.** Table 005 = `791` → 79 = Contact and Contactless chip fallback to manual; PINless requires a swipe (Track 2) or EMV dip/tap.<br><br>**Step 7: Corrected version.** Not applicable - remove the scenario (or turn it into a negative expecting a decline).

</td>
</tr>
</tbody>
</table>

<table>
<thead>
<tr>
<th align="left" valign="top">EMV S.No</th>
<th align="left" valign="top">BR</th>
<th align="left" valign="top">Network / program</th>
<th align="left" valign="top">Real Defects S.No</th>
<th align="left" valign="top">Full-report S.No</th>
<th align="left" valign="top">TCs in the row</th>
<th align="left" valign="top">Chip TCs (EMV part)</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

50

</td>
<td align="left" valign="top">

**BR9**

</td>
<td align="left" valign="top">

PULSE PINless POS Debit

</td>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

81

</td>
<td align="left" valign="top">

62

</td>
<td align="left" valign="top">

**31 TCs** (`79x` chip fallback to manual)<br>TC-015423<br>TC-015425 to TC-015428 (4 TCs)<br>TC-015430 to TC-015436 (7 TCs)<br>TC-015438 to TC-015449 (12 TCs)<br>TC-015525 to TC-015527 (3 TCs)<br>TC-015539<br>TC-015548<br>TC-015555<br>TC-015562<br>(each → `TD-TC-<id>.json` or its step files)

</td>
</tr>
<tr>
<td align="left" valign="top">

51

</td>
<td align="left" valign="top">

**BR11**

</td>
<td align="left" valign="top">

STAR PINless POS Debit

</td>
<td align="left" valign="top">

25

</td>
<td align="left" valign="top">

108

</td>
<td align="left" valign="top">

62

</td>
<td align="left" valign="top">

**31 TCs** (`79x` chip fallback to manual)<br>TC-016238<br>TC-016240 to TC-016243 (4 TCs)<br>TC-016245 to TC-016251 (7 TCs)<br>TC-016253 to TC-016264 (12 TCs)<br>TC-016340 to TC-016342 (3 TCs)<br>TC-016354<br>TC-016363<br>TC-016370<br>TC-016377<br>(each → `TD-TC-<id>.json` or its step files)

</td>
</tr>
<tr>
<td align="left" valign="top">

52

</td>
<td align="left" valign="top">

**BR20**

</td>
<td align="left" valign="top">

Accel PINless POS Debit

</td>
<td align="left" valign="top">

65

</td>
<td align="left" valign="top">

211

</td>
<td align="left" valign="top">

62

</td>
<td align="left" valign="top">

**31 TCs** (`79x` chip fallback to manual)<br>TC-020131<br>TC-020133 to TC-020136 (4 TCs)<br>TC-020138 to TC-020144 (7 TCs)<br>TC-020146 to TC-020157 (12 TCs)<br>TC-020232 to TC-020234 (3 TCs)<br>TC-020246<br>TC-020255<br>TC-020262<br>TC-020269<br>(each → `TD-TC-<id>.json` or its step files)

</td>
</tr>
<tr>
<td align="left" valign="top">

53

</td>
<td align="left" valign="top">

**BR27**

</td>
<td align="left" valign="top">

NYCE PINless POS Debit

</td>
<td align="left" valign="top">

103

</td>
<td align="left" valign="top">

296

</td>
<td align="left" valign="top">

62

</td>
<td align="left" valign="top">

**31 TCs** (`79x` chip fallback to manual)<br>TC-023617<br>TC-023619 to TC-023622 (4 TCs)<br>TC-023624 to TC-023630 (7 TCs)<br>TC-023632 to TC-023643 (12 TCs)<br>TC-023719 to TC-023721 (3 TCs)<br>TC-023733<br>TC-023742<br>TC-023749<br>TC-023756<br>(each → `TD-TC-<id>.json` or its step files)

</td>
</tr>
<tr>
<td align="left" valign="top">

54

</td>
<td align="left" valign="top">

**BR37**

</td>
<td align="left" valign="top">

A Toda Hora Banco Popular PINless POS Debit

</td>
<td align="left" valign="top">

135

</td>
<td align="left" valign="top">

392

</td>
<td align="left" valign="top">

62

</td>
<td align="left" valign="top">

**31 TCs** (`79x` chip fallback to manual)<br>TC-027570<br>TC-027572 to TC-027575 (4 TCs)<br>TC-027577 to TC-027583 (7 TCs)<br>TC-027585 to TC-027596 (12 TCs)<br>TC-027671 to TC-027673 (3 TCs)<br>TC-027685<br>TC-027694<br>TC-027701<br>TC-027708<br>(each → `TD-TC-<id>.json` or its step files)

</td>
</tr>
<tr>
<td align="left" valign="top">

55

</td>
<td align="left" valign="top">

**BR41**

</td>
<td align="left" valign="top">

Maestro Direct PINless POS Debit

</td>
<td align="left" valign="top">

151

</td>
<td align="left" valign="top">

436

</td>
<td align="left" valign="top">

64

</td>
<td align="left" valign="top">

**32 TCs** (`79x` chip fallback to manual)<br>TC-029233<br>TC-029235 to TC-029238 (4 TCs)<br>TC-029240 to TC-029243 (4 TCs)<br>TC-029245 to TC-029248 (4 TCs)<br>TC-029250 to TC-029261 (12 TCs)<br>TC-029339 to TC-029341 (3 TCs)<br>TC-029353<br>TC-029362<br>TC-029369<br>TC-029376<br>(each → `TD-TC-<id>.json` or its step files)

</td>
</tr>
<tr>
<td align="left" valign="top">

56

</td>
<td align="left" valign="top">

**BR43**

</td>
<td align="left" valign="top">

Bank of America PayPoint PINless POS Debit

</td>
<td align="left" valign="top">

161

</td>
<td align="left" valign="top">

460

</td>
<td align="left" valign="top">

62

</td>
<td align="left" valign="top">

**31 TCs** (`79x` chip fallback to manual)<br>TC-029857<br>TC-029859 to TC-029862 (4 TCs)<br>TC-029864 to TC-029870 (7 TCs)<br>TC-029872 to TC-029883 (12 TCs)<br>TC-029958 to TC-029960 (3 TCs)<br>TC-029972<br>TC-029981<br>TC-029988<br>TC-029995<br>(each → `TD-TC-<id>.json` or its step files)

</td>
</tr>
<tr>
<td align="left" valign="top">

57

</td>
<td align="left" valign="top">

**BR45**

</td>
<td align="left" valign="top">

Wells Fargo PayPoint PINless POS Debit

</td>
<td align="left" valign="top">

170

</td>
<td align="left" valign="top">

482

</td>
<td align="left" valign="top">

62

</td>
<td align="left" valign="top">

**31 TCs** (`79x` chip fallback to manual)<br>TC-030476<br>TC-030478 to TC-030481 (4 TCs)<br>TC-030483 to TC-030489 (7 TCs)<br>TC-030491 to TC-030502 (12 TCs)<br>TC-030577 to TC-030579 (3 TCs)<br>TC-030591<br>TC-030600<br>TC-030607<br>TC-030614<br>(each → `TD-TC-<id>.json` or its step files)

</td>
</tr>
<tr>
<td align="left" valign="top">

58

</td>
<td align="left" valign="top">

**BR47**

</td>
<td align="left" valign="top">

Bank of America Direct PINless POS Debit

</td>
<td align="left" valign="top">

179

</td>
<td align="left" valign="top">

504

</td>
<td align="left" valign="top">

62

</td>
<td align="left" valign="top">

**31 TCs** (`79x` chip fallback to manual)<br>TC-031095<br>TC-031097 to TC-031100 (4 TCs)<br>TC-031102 to TC-031108 (7 TCs)<br>TC-031110 to TC-031121 (12 TCs)<br>TC-031196 to TC-031198 (3 TCs)<br>TC-031210<br>TC-031219<br>TC-031226<br>TC-031233<br>(each → `TD-TC-<id>.json` or its step files)

</td>
</tr>
<tr>
<td align="left" valign="top">

59

</td>
<td align="left" valign="top">

**BR49**

</td>
<td align="left" valign="top">

ConnectPay PINless POS Debit

</td>
<td align="left" valign="top">

188

</td>
<td align="left" valign="top">

526

</td>
<td align="left" valign="top">

62

</td>
<td align="left" valign="top">

**31 TCs** (`79x` chip fallback to manual)<br>TC-031714<br>TC-031716 to TC-031719 (4 TCs)<br>TC-031721 to TC-031727 (7 TCs)<br>TC-031729 to TC-031740 (12 TCs)<br>TC-031815 to TC-031817 (3 TCs)<br>TC-031829<br>TC-031838<br>TC-031845<br>TC-031852<br>(each → `TD-TC-<id>.json` or its step files)

</td>
</tr>
<tr>
<td align="left" valign="top">

60

</td>
<td align="left" valign="top">

**BR51**

</td>
<td align="left" valign="top">

Wells Fargo Direct PINless POS Debit

</td>
<td align="left" valign="top">

197

</td>
<td align="left" valign="top">

548

</td>
<td align="left" valign="top">

62

</td>
<td align="left" valign="top">

**31 TCs** (`79x` chip fallback to manual)<br>TC-032333<br>TC-032335 to TC-032338 (4 TCs)<br>TC-032340 to TC-032346 (7 TCs)<br>TC-032348 to TC-032359 (12 TCs)<br>TC-032434 to TC-032436 (3 TCs)<br>TC-032448<br>TC-032457<br>TC-032464<br>TC-032471<br>(each → `TD-TC-<id>.json` or its step files)

</td>
</tr>
<tr>
<td align="left" valign="top">

61

</td>
<td align="left" valign="top">

**BR55**

</td>
<td align="left" valign="top">

Interlink PINless POS Debit

</td>
<td align="left" valign="top">

219

</td>
<td align="left" valign="top">

596

</td>
<td align="left" valign="top">

62

</td>
<td align="left" valign="top">

**31 TCs** (`79x` chip fallback to manual)<br>TC-033960<br>TC-033962 to TC-033965 (4 TCs)<br>TC-033967 to TC-033973 (7 TCs)<br>TC-033975 to TC-033986 (12 TCs)<br>TC-034061 to TC-034063 (3 TCs)<br>TC-034075<br>TC-034084<br>TC-034091<br>TC-034098<br>(each → `TD-TC-<id>.json` or its step files)

</td>
</tr>
<tr>
<td align="left" valign="top">

62

</td>
<td align="left" valign="top">

**BR65**

</td>
<td align="left" valign="top">

Shazam PINless POS Debit

</td>
<td align="left" valign="top">

273

</td>
<td align="left" valign="top">

719

</td>
<td align="left" valign="top">

62

</td>
<td align="left" valign="top">

**31 TCs** (`79x` chip fallback to manual)<br>TC-038760<br>TC-038762 to TC-038765 (4 TCs)<br>TC-038767 to TC-038773 (7 TCs)<br>TC-038775 to TC-038786 (12 TCs)<br>TC-038861 to TC-038863 (3 TCs)<br>TC-038875<br>TC-038884<br>TC-038891<br>TC-038898<br>(each → `TD-TC-<id>.json` or its step files)

</td>
</tr>
<tr>
<td align="left" valign="top">

63

</td>
<td align="left" valign="top">

**BR69**

</td>
<td align="left" valign="top">

A Toda Hora Global PINless POS Debit

</td>
<td align="left" valign="top">

293

</td>
<td align="left" valign="top">

767

</td>
<td align="left" valign="top">

62

</td>
<td align="left" valign="top">

**31 TCs** (`79x` chip fallback to manual)<br>TC-040219<br>TC-040221 to TC-040224 (4 TCs)<br>TC-040226 to TC-040232 (7 TCs)<br>TC-040234 to TC-040245 (12 TCs)<br>TC-040320 to TC-040322 (3 TCs)<br>TC-040334<br>TC-040343<br>TC-040350<br>TC-040357<br>(each → `TD-TC-<id>.json` or its step files)

</td>
</tr>
<tr>
<td align="left" valign="top">

64

</td>
<td align="left" valign="top">

**BR76**

</td>
<td align="left" valign="top">

Credit Union 24-FID PINless POS Debit

</td>
<td align="left" valign="top">

327

</td>
<td align="left" valign="top">

849

</td>
<td align="left" valign="top">

62

</td>
<td align="left" valign="top">

**31 TCs** (`79x` chip fallback to manual)<br>TC-042938<br>TC-042940 to TC-042943 (4 TCs)<br>TC-042945 to TC-042951 (7 TCs)<br>TC-042953 to TC-042964 (12 TCs)<br>TC-043039 to TC-043041 (3 TCs)<br>TC-043053<br>TC-043062<br>TC-043069<br>TC-043076<br>(each → `TD-TC-<id>.json` or its step files)

</td>
</tr>
<tr>
<td align="left" valign="top">

65

</td>
<td align="left" valign="top">

**BR91**

</td>
<td align="left" valign="top">

Optis (Omaha) Cycle PINless POS Debit

</td>
<td align="left" valign="top">

399

</td>
<td align="left" valign="top">

1023

</td>
<td align="left" valign="top">

62

</td>
<td align="left" valign="top">

**31 TCs** (`79x` chip fallback to manual)<br>TC-049263<br>TC-049265 to TC-049268 (4 TCs)<br>TC-049270 to TC-049276 (7 TCs)<br>TC-049278 to TC-049289 (12 TCs)<br>TC-049364 to TC-049366 (3 TCs)<br>TC-049378<br>TC-049387<br>TC-049394<br>TC-049401<br>(each → `TD-TC-<id>.json` or its step files)

</td>
</tr>
<tr>
<td align="left" valign="top">

66

</td>
<td align="left" valign="top">

**BR98**

</td>
<td align="left" valign="top">

Jeanie Direct PINless POS Debit

</td>
<td align="left" valign="top">

427

</td>
<td align="left" valign="top">

1098

</td>
<td align="left" valign="top">

62

</td>
<td align="left" valign="top">

**31 TCs** (`79x` chip fallback to manual)<br>TC-051853<br>TC-051855 to TC-051858 (4 TCs)<br>TC-051860 to TC-051866 (7 TCs)<br>TC-051868 to TC-051879 (12 TCs)<br>TC-051954 to TC-051956 (3 TCs)<br>TC-051968<br>TC-051977<br>TC-051984<br>TC-051991<br>(each → `TD-TC-<id>.json` or its step files)

</td>
</tr>
</tbody>
</table>

### B2. PINless chip TCs that send a PIN block (EMV S.No 67-83)

**Source pattern:** *PINless tests send an Encrypted PIN Block (§10.3.1)* · **Test data defect** (PIN block in a PINless test) · 17 rows, 119 TCs, of which **51 chip TCs** are listed here.

**EMV part:** Each row has 7 TCs; 3 are chip-card TCs: an EMV dip (`05`) and an EMV tap (`07`), both `EMV Financial Transaction Request`s with Segment 130, and a chip fallback to manual (`79`). For the two EMV TCs the PIN block breaks the EMV note of §10.3.1 (p.106): *"POS PINless transactions are ONLY eligible with the US Common Debit AID as ‘No CVM’ and ‘No PIN Block’."* The `79` TC sends a PIN in a PINless request. The other 4 TCs (`90`, `91`, `01`, `82`) are plain `Financial Transaction Request`s without Segment 130 and are not listed.

<table>
<thead>
<tr>
<th align="left" valign="top">Description (Real Defects S.No 13, BR9 - the other rows have the same text with their own counts)</th>
<th align="left" valign="top">Example test data (verbatim from Real Defects S.No 13)</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

**PINless TCs send an Encrypted PIN Block.**<br><br>**§10.3.1** (p.106): *"PINless POS Debit cards allow certain POS Debit transactions to be processed without a PIN"*; for EMV: *"POS PINless transactions are ONLY eligible with the US Common Debit AID as ‘No CVM’ and ‘No PIN Block’."*<br><br>**7 TCs** (pairwise / decision-table *"... with online pin"* variants) include a PIN block.<br><br>**Effect:** a request with a PIN is a PIN-debit request; the test does not exercise PINless.<br><br>**Fix:** remove the PIN block (send the Field Separator only), or move the variant to the PIN-debit BR.

</td>
<td align="left" valign="top">

**Test case:** **TC-015291** (BR9_TS1_TC27)<br><br>**Name:** *"BUYPASS ATL105 PULSE PINless POS Debit MERCHANT 01 POS EMV Contact Chip Purchase/Capture on a POS terminal with online pin → approved"*<br><br>**Goal:** a PINless purchase variant.<br><br>**File:** `TD-TC-015291.json`, status `pending_sme`<br><br>**Step 1:** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `05` (Segments 100, 101, 102, 111, 130). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `124`.** **Prompt Code** = `0` + `001` (POS Purchase/Capture, BUYPASS fleet) ✅; **Account Number** = `5562714365202345`; **Card Discretionary Block Data** = `28102019059385889512`; **Encrypted PIN Block** = `66D707B72CB2170C72A6307185E9DA2A0650` ❌; **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `152911`; **Terminal Identifier** = `JX41894821001`.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `042`:**<br>• Table `005` POS Entry Mode = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` Terminal Capability = `12`<br>• Table `030` POS Condition Code = `0100000004`<br><br>**Step 4:** **Segment 130 (EMV chip data), Length `0204`.** Chip data length `147`, AID `A0000000041010` ; additional info `001`/`EMVYES`.<br><br>**Step 5:** **Segment 102 (Product Code Data), Length `029`.** Product `400`, Unit `U`, Qty `01`, Unit Price `21500`, Product Amount `1500`.<br><br>**Step 6:** **Segment 101 (Fleet Data), Length `035`.** Odometer `0128345`, VehicleNumber `0042`.<br><br>**Step 7: What is wrong.** Encrypted PIN Block **present** in a PINless request.<br><br>**Step 8: Corrected version.** Encrypted PIN Block empty (Field Separator only); Segment 100 Length reduced accordingly.

</td>
</tr>
</tbody>
</table>

<table>
<thead>
<tr>
<th align="left" valign="top">EMV S.No</th>
<th align="left" valign="top">BR</th>
<th align="left" valign="top">Network / program</th>
<th align="left" valign="top">Real Defects S.No</th>
<th align="left" valign="top">Full-report S.No</th>
<th align="left" valign="top">TCs in the row</th>
<th align="left" valign="top">Chip TCs (EMV part)</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

67

</td>
<td align="left" valign="top">

**BR9**

</td>
<td align="left" valign="top">

PULSE PINless POS Debit

</td>
<td align="left" valign="top">

13

</td>
<td align="left" valign="top">

78

</td>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**3 TCs** (chip TCs with a PIN block)<br>TC-015291 → TD-TC-015291.json - `05x` EMV contact chip<br>TC-015315 → TD-TC-015315.json - `07x` EMV contactless chip<br>TC-015446 → TD-TC-015446.json - `79x` chip fallback to manual

</td>
</tr>
<tr>
<td align="left" valign="top">

68

</td>
<td align="left" valign="top">

**BR11**

</td>
<td align="left" valign="top">

STAR PINless POS Debit

</td>
<td align="left" valign="top">

22

</td>
<td align="left" valign="top">

105

</td>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**3 TCs** (chip TCs with a PIN block)<br>TC-016106 → TD-TC-016106.json - `05x` EMV contact chip<br>TC-016130 → TD-TC-016130.json - `07x` EMV contactless chip<br>TC-016261 → TD-TC-016261.json - `79x` chip fallback to manual

</td>
</tr>
<tr>
<td align="left" valign="top">

69

</td>
<td align="left" valign="top">

**BR20**

</td>
<td align="left" valign="top">

Accel PINless POS Debit

</td>
<td align="left" valign="top">

62

</td>
<td align="left" valign="top">

208

</td>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**3 TCs** (chip TCs with a PIN block)<br>TC-019999 → TD-TC-019999.json - `05x` EMV contact chip<br>TC-020023 → TD-TC-020023.json - `07x` EMV contactless chip<br>TC-020154 → TD-TC-020154.json - `79x` chip fallback to manual

</td>
</tr>
<tr>
<td align="left" valign="top">

70

</td>
<td align="left" valign="top">

**BR27**

</td>
<td align="left" valign="top">

NYCE PINless POS Debit

</td>
<td align="left" valign="top">

100

</td>
<td align="left" valign="top">

293

</td>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**3 TCs** (chip TCs with a PIN block)<br>TC-023485 → TD-TC-023485.json - `05x` EMV contact chip<br>TC-023509 → TD-TC-023509.json - `07x` EMV contactless chip<br>TC-023640 → TD-TC-023640.json - `79x` chip fallback to manual

</td>
</tr>
<tr>
<td align="left" valign="top">

71

</td>
<td align="left" valign="top">

**BR37**

</td>
<td align="left" valign="top">

A Toda Hora Banco Popular PINless POS Debit

</td>
<td align="left" valign="top">

131

</td>
<td align="left" valign="top">

388

</td>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**3 TCs** (chip TCs with a PIN block)<br>TC-027438 → TD-TC-027438.json - `05x` EMV contact chip<br>TC-027462 → TD-TC-027462.json - `07x` EMV contactless chip<br>TC-027593 → TD-TC-027593.json - `79x` chip fallback to manual

</td>
</tr>
<tr>
<td align="left" valign="top">

72

</td>
<td align="left" valign="top">

**BR41**

</td>
<td align="left" valign="top">

Maestro Direct PINless POS Debit

</td>
<td align="left" valign="top">

148

</td>
<td align="left" valign="top">

433

</td>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**3 TCs** (chip TCs with a PIN block)<br>TC-029093 → TD-TC-029093.json - `05x` EMV contact chip<br>TC-029119 → TD-TC-029119.json - `07x` EMV contactless chip<br>TC-029258 → TD-TC-029258.json - `79x` chip fallback to manual

</td>
</tr>
<tr>
<td align="left" valign="top">

73

</td>
<td align="left" valign="top">

**BR43**

</td>
<td align="left" valign="top">

Bank of America PayPoint PINless POS Debit

</td>
<td align="left" valign="top">

157

</td>
<td align="left" valign="top">

456

</td>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**3 TCs** (chip TCs with a PIN block)<br>TC-029725 → TD-TC-029725.json - `05x` EMV contact chip<br>TC-029749 → TD-TC-029749.json - `07x` EMV contactless chip<br>TC-029880 → TD-TC-029880.json - `79x` chip fallback to manual

</td>
</tr>
<tr>
<td align="left" valign="top">

74

</td>
<td align="left" valign="top">

**BR45**

</td>
<td align="left" valign="top">

Wells Fargo PayPoint PINless POS Debit

</td>
<td align="left" valign="top">

166

</td>
<td align="left" valign="top">

478

</td>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**3 TCs** (chip TCs with a PIN block)<br>TC-030344 → TD-TC-030344.json - `05x` EMV contact chip<br>TC-030368 → TD-TC-030368.json - `07x` EMV contactless chip<br>TC-030499 → TD-TC-030499.json - `79x` chip fallback to manual

</td>
</tr>
<tr>
<td align="left" valign="top">

75

</td>
<td align="left" valign="top">

**BR47**

</td>
<td align="left" valign="top">

Bank of America Direct PINless POS Debit

</td>
<td align="left" valign="top">

175

</td>
<td align="left" valign="top">

500

</td>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**3 TCs** (chip TCs with a PIN block)<br>TC-030963 → TD-TC-030963.json - `05x` EMV contact chip<br>TC-030987 → TD-TC-030987.json - `07x` EMV contactless chip<br>TC-031118 → TD-TC-031118.json - `79x` chip fallback to manual

</td>
</tr>
<tr>
<td align="left" valign="top">

76

</td>
<td align="left" valign="top">

**BR49**

</td>
<td align="left" valign="top">

ConnectPay PINless POS Debit

</td>
<td align="left" valign="top">

184

</td>
<td align="left" valign="top">

522

</td>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**3 TCs** (chip TCs with a PIN block)<br>TC-031582 → TD-TC-031582.json - `05x` EMV contact chip<br>TC-031606 → TD-TC-031606.json - `07x` EMV contactless chip<br>TC-031737 → TD-TC-031737.json - `79x` chip fallback to manual

</td>
</tr>
<tr>
<td align="left" valign="top">

77

</td>
<td align="left" valign="top">

**BR51**

</td>
<td align="left" valign="top">

Wells Fargo Direct PINless POS Debit

</td>
<td align="left" valign="top">

193

</td>
<td align="left" valign="top">

544

</td>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**3 TCs** (chip TCs with a PIN block)<br>TC-032201 → TD-TC-032201.json - `05x` EMV contact chip<br>TC-032225 → TD-TC-032225.json - `07x` EMV contactless chip<br>TC-032356 → TD-TC-032356.json - `79x` chip fallback to manual

</td>
</tr>
<tr>
<td align="left" valign="top">

78

</td>
<td align="left" valign="top">

**BR55**

</td>
<td align="left" valign="top">

Interlink PINless POS Debit

</td>
<td align="left" valign="top">

216

</td>
<td align="left" valign="top">

593

</td>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**3 TCs** (chip TCs with a PIN block)<br>TC-033828 → TD-TC-033828.json - `05x` EMV contact chip<br>TC-033852 → TD-TC-033852.json - `07x` EMV contactless chip<br>TC-033983 → TD-TC-033983.json - `79x` chip fallback to manual

</td>
</tr>
<tr>
<td align="left" valign="top">

79

</td>
<td align="left" valign="top">

**BR65**

</td>
<td align="left" valign="top">

Shazam PINless POS Debit

</td>
<td align="left" valign="top">

270

</td>
<td align="left" valign="top">

716

</td>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**3 TCs** (chip TCs with a PIN block)<br>TC-038628 → TD-TC-038628.json - `05x` EMV contact chip<br>TC-038652 → TD-TC-038652.json - `07x` EMV contactless chip<br>TC-038783 → TD-TC-038783.json - `79x` chip fallback to manual

</td>
</tr>
<tr>
<td align="left" valign="top">

80

</td>
<td align="left" valign="top">

**BR69**

</td>
<td align="left" valign="top">

A Toda Hora Global PINless POS Debit

</td>
<td align="left" valign="top">

289

</td>
<td align="left" valign="top">

763

</td>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**3 TCs** (chip TCs with a PIN block)<br>TC-040087 → TD-TC-040087.json - `05x` EMV contact chip<br>TC-040111 → TD-TC-040111.json - `07x` EMV contactless chip<br>TC-040242 → TD-TC-040242.json - `79x` chip fallback to manual

</td>
</tr>
<tr>
<td align="left" valign="top">

81

</td>
<td align="left" valign="top">

**BR76**

</td>
<td align="left" valign="top">

Credit Union 24-FID PINless POS Debit

</td>
<td align="left" valign="top">

323

</td>
<td align="left" valign="top">

845

</td>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**3 TCs** (chip TCs with a PIN block)<br>TC-042806 → TD-TC-042806.json - `05x` EMV contact chip<br>TC-042830 → TD-TC-042830.json - `07x` EMV contactless chip<br>TC-042961 → TD-TC-042961.json - `79x` chip fallback to manual

</td>
</tr>
<tr>
<td align="left" valign="top">

82

</td>
<td align="left" valign="top">

**BR91**

</td>
<td align="left" valign="top">

Optis (Omaha) Cycle PINless POS Debit

</td>
<td align="left" valign="top">

395

</td>
<td align="left" valign="top">

1019

</td>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**3 TCs** (chip TCs with a PIN block)<br>TC-049131 → TD-TC-049131.json - `05x` EMV contact chip<br>TC-049155 → TD-TC-049155.json - `07x` EMV contactless chip<br>TC-049286 → TD-TC-049286.json - `79x` chip fallback to manual

</td>
</tr>
<tr>
<td align="left" valign="top">

83

</td>
<td align="left" valign="top">

**BR98**

</td>
<td align="left" valign="top">

Jeanie Direct PINless POS Debit

</td>
<td align="left" valign="top">

423

</td>
<td align="left" valign="top">

1094

</td>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

**3 TCs** (chip TCs with a PIN block)<br>TC-051721 → TD-TC-051721.json - `05x` EMV contact chip<br>TC-051745 → TD-TC-051745.json - `07x` EMV contactless chip<br>TC-051876 → TD-TC-051876.json - `79x` chip fallback to manual

</td>
</tr>
</tbody>
</table>

### B3. CA Public Key File Load: Segment 132 length (EMV S.No 84-85)

**Source pattern:** *CA Public Key File Segment 132 length counts an FS after every field, above its 77 maximum (§12.22)* · **Test data defect** (wrong Segment Length) · 2 rows, 51 TCs, of which **51 chip TCs** are listed here.

**EMV part:** The CA Public Key File Load (§11.9, p.212; Data Segment No. 132, §12.22, p.274-275) delivers the card-scheme CA public keys a terminal needs for EMV offline data authentication - §10.14.1 (p.159): *"In order to perform offline data authentication, a terminal must be configured with the necessary card scheme public keys."* Every EMV request reports the checksum of the loaded file (Segment 130 Field 3, Element 187, p.270). All TCs of these 2 rows are CA Public Key File Load requests.

<table>
<thead>
<tr>
<th align="left" valign="top">Description (Real Defects S.No 437, BRDE - the BROP row (Real Defects S.No 445) has the same text with its own counts)</th>
<th align="left" valign="top">Example test data (verbatim from Real Defects S.No 437)</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

**Segment 132 Segment Length counts a Field Separator after every field; the layout has them after Fields 1-3 only.**<br><br>**§12.22 CA Public Key File Segment** (p.274-275): `<FS>` follows Field 1 Segment Type, Field 2 Segment Length and Field 3 Sequence Number; Fields 4-10 (Terminal Identifier 13, Load Type 1, Hardware Version 4, Software Version 8, Firmware Version 8, CA Public Key File Checksum 25, Block Number 3) follow without separators. *"It has a maximum length of 77 alphanumeric characters"*: 3+3+6+13+1+4+8+8+25+3 = 74 characters + 3 FS = **77**, which confirms the layout. **Element 84** (p.406-407): Segment Length includes the Segment Type and the Field Separators.<br><br>The test data counts 10 FS (e.g. `088` = 78 characters with an 8-byte Hardware Version + 10 FS). Found (1 positive, 9 boundary, 39 negative); 45 of them declare a length above the 77 maximum. In the negative TCs listed (none of them targets Segment Length) this is a second, unintended fault.<br><br>**Effect:** the positive and boundary tests expect acceptance of a segment that is longer than the spec allows.<br><br>**Fix:** count FS after Fields 1-3 only and send a 4-byte Hardware Version (see the Hardware Version row): Segment Length = `077` for a full segment.

</td>
<td align="left" valign="top">

**Test case:** **TC-010514** (BRDE_TS39_TC1)<br><br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS CA Public Key File Load Request – Message structure: Minimal field-inclusion profile request is accepted"*<br><br>**Goal:** a CA Public Key File (EMV key) load.<br><br>**File:** `TD-TC-010514.json`, polarity `Positive`, status `needs_client_input`<br><br>**Step 1:** **Message** `CA Public Key File Load Request`:<br>• `MessageFormatVersionIdentifier` = `ATL105`<br>• `NumberofSegments` = `01`<br>• **CA Public Key File Data Segment:** `SegmentType` = `132`; `SegmentLength` = `088` ❌; `SequenceNumber` = `000001` (6 chars); `TerminalIdentifier` = `+*41894821001` (13 chars); `LoadType` = `K`; `HardwareVersion` = `PCNO2UX2` (8 chars) ❌; `SoftwareVersion` = `IL17GNIP` (8 chars); `FirmwareVersion` = `QK5XG96C` (8 chars); `CAPublicKeyFileChecksum` = `2012091700000100000102171` (25 chars); `BlockNumber` = `000`<br><br>**Step 2: What is wrong.** Segment Length `088` = 78 characters + 10 FS. Per §12.22 it is 78 + 3 FS = `081` with these values, above the 77 maximum because Hardware Version `PCNO2UX2` has 8 characters instead of 4.<br><br>**Step 3: Corrected version.** Hardware Version 4 characters; Segment Length `077` (74 characters + 3 FS).

</td>
</tr>
</tbody>
</table>

<table>
<thead>
<tr>
<th align="left" valign="top">EMV S.No</th>
<th align="left" valign="top">BR</th>
<th align="left" valign="top">Network / program</th>
<th align="left" valign="top">Real Defects S.No</th>
<th align="left" valign="top">Full-report S.No</th>
<th align="left" valign="top">TCs in the row</th>
<th align="left" valign="top">Chip TCs (EMV part)</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

84

</td>
<td align="left" valign="top">

**BRDE**

</td>
<td align="left" valign="top">

Data Element Validation (shared part)

</td>
<td align="left" valign="top">

437

</td>
<td align="left" valign="top">

1121

</td>
<td align="left" valign="top">

49

</td>
<td align="left" valign="top">

**49 TCs** (CA Public Key File Load requests)<br>TC-010238 to TC-010276 (39 TCs)<br>TC-010507 to TC-010514 (8 TCs)<br>TC-010517 to TC-010518 (2 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
</tr>
<tr>
<td align="left" valign="top">

85

</td>
<td align="left" valign="top">

**BROP**

</td>
<td align="left" valign="top">

Terminal & Host Operations (shared part)

</td>
<td align="left" valign="top">

445

</td>
<td align="left" valign="top">

1135

</td>
<td align="left" valign="top">

2

</td>
<td align="left" valign="top">

**2 TCs** (CA Public Key File Load requests)<br>TC-053030 → TD-TC-053030.json<br>TC-053031 → TD-TC-053031.json

</td>
</tr>
</tbody>
</table>

### B4. CA Public Key File Load: Hardware Version length (EMV S.No 86-87)

**Source pattern:** *Hardware Version 8 characters where the layout gives 4 (Table / Software Load §11.7; CA Public Key File §12.22)* · **Test data defect** (field longer than its layout) · 2 rows, 96 TCs, of which **50 chip TCs** are listed here.

**EMV part:** The row covers three download requests. Only the CA Public Key File Load requests (Segment 132 Field 6 Hardware Version, max. length 4, §12.22 p.275) are EMV related - see B3 for why the CA Public Key File is part of EMV. The Table Load and Software Load TCs (§11.7) are not listed.

<table>
<thead>
<tr>
<th align="left" valign="top">Description (Real Defects S.No 436, BRDE - the BROP row (Real Defects S.No 444) has the same text with its own counts)</th>
<th align="left" valign="top">Example test data (verbatim from Real Defects S.No 436)</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

**Hardware Version is sent as 8 characters in messages whose layout gives it 4.**<br><br>**§11.7.1.1 Table Load Request** (p.190) and **§11.7.4 Software Load** request (p.197) (*"There is no Field Separator between fields in this message"*): Field 4 Hardware Version **pos. 16, len. 4**; Field 5 Software Version pos. 20, len. 8; Field 6 Firmware Version pos. 28, len. 8. **§12.22 CA Public Key File Segment** (p.275): Field 6 Hardware Version **max. len. 4**. **Element 43** (p.386): *"Fixed length of four or eight alphanumeric characters … For Total Requests, some devices send 8 bytes of length."* - the 8-byte form is documented for Totals Requests only.<br><br>Found (3 positive, 17 boundary, 70 negative): CA Public Key File Load Request 48; Software Load Request 21; Table Load Request 21. The boundary TCs `TC-010253`, `TC-010321`, `TC-010341` even test *"Hardware Version exactly at its documented maximum length (8 bytes) is accepted"*. In the 70 negative TCs listed, the 8-byte value is a second, unintended fault next to the condition under test.<br><br>**Effect:** in the fixed-position download requests every later field moves 4 positions (Software Version would start at 24, not 20); in Segment 132 the field is over its maximum.<br><br>**Fix:** send a 4-character Hardware Version in Table Load, Software Load and CA Public Key File Load requests; keep 8-byte values for the Totals messages, where Element 43 allows them.

</td>
<td align="left" valign="top">

**Test case:** **TC-010253** (BRDE_TS18_TC4)<br><br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – CA Public Key File Data Segment: Hardware Version exactly at its documented maximum length (8 bytes) is accepted"*<br><br>**Goal:** Hardware Version exactly at its documented maximum length (8 bytes) is accepted<br><br>**File:** `TD-TC-010253.json`, polarity `Boundary`, status `needs_client_input`<br><br>**Step 1:** **Message** `CA Public Key File Load Request`:<br>• `MessageFormatVersionIdentifier` = `ATL105`<br>• `NumberofSegments` = `01`<br>• **CA Public Key File Data Segment:** `SegmentType` = `132`; `SegmentLength` = `088`; `SequenceNumber` = `000001` (6 chars); `TerminalIdentifier` = `+*41894821001` (13 chars); `LoadType` = `K`; `HardwareVersion` = `AAAAAAAA` (8 chars) ❌; `SoftwareVersion` = `IL17GNIP` (8 chars); `FirmwareVersion` = `QK5XG96C` (8 chars); `CAPublicKeyFileChecksum` = `2012091700000100000102171` (25 chars); `BlockNumber` = `000`<br><br>**Step 2: What is wrong.** Hardware Version `AAAAAAAA` has 8 characters; the CA Public Key File Load Request layout gives 4.<br><br>**Step 3: Corrected version.** Hardware Version of 4 characters (e.g. `AAAA`); Segment Length recalculated.

</td>
</tr>
</tbody>
</table>

<table>
<thead>
<tr>
<th align="left" valign="top">EMV S.No</th>
<th align="left" valign="top">BR</th>
<th align="left" valign="top">Network / program</th>
<th align="left" valign="top">Real Defects S.No</th>
<th align="left" valign="top">Full-report S.No</th>
<th align="left" valign="top">TCs in the row</th>
<th align="left" valign="top">Chip TCs (EMV part)</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

86

</td>
<td align="left" valign="top">

**BRDE**

</td>
<td align="left" valign="top">

Data Element Validation (shared part)

</td>
<td align="left" valign="top">

436

</td>
<td align="left" valign="top">

1120

</td>
<td align="left" valign="top">

90

</td>
<td align="left" valign="top">

**48 TCs** (CA Public Key File Load requests)<br>TC-010238 to TC-010251 (14 TCs)<br>TC-010253<br>TC-010256 to TC-010278 (23 TCs)<br>TC-010507 to TC-010508 (2 TCs)<br>TC-010510 to TC-010514 (5 TCs)<br>TC-010517 to TC-010519 (3 TCs)<br>(each → `TD-TC-<id>.json` or its step files)

</td>
</tr>
<tr>
<td align="left" valign="top">

87

</td>
<td align="left" valign="top">

**BROP**

</td>
<td align="left" valign="top">

Terminal & Host Operations (shared part)

</td>
<td align="left" valign="top">

444

</td>
<td align="left" valign="top">

1134

</td>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

**2 TCs** (CA Public Key File Load requests)<br>TC-053030 → TD-TC-053030.json<br>TC-053031 → TD-TC-053031.json

</td>
</tr>
</tbody>
</table>

### B5. EMV Additional Information Indicator (Element 191) in a boundary test (EMV S.No 88)

**Source pattern:** *Boundary tests that expect approval but send invalid values (Elements 12/41/44/49/58/79/99/191)* · **Test data defect** (invalid value in positive / boundary test) · 1 row, 9 TCs, of which **1 chip TC** is listed here.

**EMV part:** The row lists 9 positive / boundary TCs that send invalid values. One of them is an `EMV Financial Transaction Request` whose Segment 130 sends EMV Additional Information Indicator `000` (finding `E191-VALUE`). Element 191 (p.479) is *"Fixed length of 3 digits"* and its only valid value is `001` *EMV table data*. The other 8 TCs are ECA/TeleCheck requests and are not listed.

<table>
<thead>
<tr>
<th align="left" valign="top">Description (Real Defects S.No 434, BRDE)</th>
<th align="left" valign="top">Example test data (chip TC of Real Defects S.No 434, read from its test-data file)</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

**9 positive/boundary TCs send values that break the spec (they expect approval).**<br><br>Of these, 9 are **boundary** tests (BD1/BD2: *at limit*, *range minimum/maximum*) - a boundary value must still be valid. Findings:<br>• `E41-LENGTH`: Fuel Purchase Amount has 8 digits (2x)<br>• `E79-MISSING`: Fuel Purchase Amount sent without Pump/Lane Number (required on all fuel transactions) (2x)<br>• `E99-LENGTH`: Tax Amount has 8 digits (2x)<br>• `E44-VALUE`: Information Byte not one of ?, 0, 1 (1x)<br>• `E12-TRACK2-MAX`: Track 2 read: Account Number + '=' + Card Discretionary Block Data = 68 characters (max 37) (1x)<br>• `E58-LENGTH`: Nonfuel Amount has 8 digits (1x)<br>• `E49-FORMAT`: Local Date and Local Time not MMDDYYHHMM (1x)<br>• `E191-VALUE`: EMV Additional Information Indicator must be 001 (1x)<br><br>Spec basis per finding: Element 41/58/99 (8 digits for American Express only, 7 for all other cards, p.385/393/415); Element 44 (`?`/`0`/`1`, p.386); Element 49 (MMDDYYHHMM, p.388); Element 79 (*"Required on all fuel transactions"*, p.401-402); Element 12 (Track 2 combined ≤37, p.371); Element 84 (Segment Length, p.406-407); Elements 189-192 (p.477-480).<br><br>**Effect:** an approval cannot be expected for an invalid message; the boundary is tested outside the allowed range.<br><br>**Fix:** use the true limit of the element for this card (e.g. 7-digit amounts for non-Amex), keep companion fields consistent (Pump with Fuel Amount, lengths recalculated).

</td>
<td align="left" valign="top">

**Test case:** **TC-052670** (BRDE_TS17_TC3)<br><br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – EMV Request Data Segment: EMV Additional Information Indicator exactly at its documented maximum length (3 bytes) is accepted"*<br><br>**Goal:** EMV Additional Information Indicator exactly at its documented maximum length (3 bytes) is accepted<br><br>**File:** `TD-TC-052670.json`, status `needs_client_input`<br><br>**Step 1:** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `082`.** **Prompt Code** = `0` + `020` (POS Purchase/Capture, Credit) ✅; **Account Number** = `344852522183051`; **Card Discretionary Block Data** = `280320102398834`; **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `526701`; **Terminal Identifier** = `JX41894821001`.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `042`:**<br>• Table `005` POS Entry Mode = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` Terminal Capability = `12`<br>• Table `030` POS Condition Code = `0100000004`<br><br>**Step 4:** **Segment 130 (EMV chip data), Length `1180`.** Chip data length `145`, AID `A00000002501` ; additional info `000`/`UUZPL4ZEX557C41THEQ0SGE09OXHWQBHWVN46H5L…` (984 characters). ❌<br><br>**Step 5: What is wrong.** **EMV Additional Information Indicator** (Element 191) = `000` - EMV Additional Information Indicator must be 001.<br><br>**Step 6: Corrected version.** A value within the spec: `001` (Element 191, p.479: *001 EMV table data*).

</td>
</tr>
</tbody>
</table>

<table>
<thead>
<tr>
<th align="left" valign="top">EMV S.No</th>
<th align="left" valign="top">BR</th>
<th align="left" valign="top">Network / program</th>
<th align="left" valign="top">Real Defects S.No</th>
<th align="left" valign="top">Full-report S.No</th>
<th align="left" valign="top">TCs in the row</th>
<th align="left" valign="top">Chip TCs (EMV part)</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

88

</td>
<td align="left" valign="top">

**BRDE**

</td>
<td align="left" valign="top">

Data Element Validation (shared part)

</td>
<td align="left" valign="top">

434

</td>
<td align="left" valign="top">

1118

</td>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

**1 TC** (EMV request with an invalid Element 191)<br>TC-052670 → TD-TC-052670.json

</td>
</tr>
</tbody>
</table>

### B6. Negative tests of EMV structures that do not record the violated element (EMV S.No 89)

**Source pattern:** *Negative tests that do not record the violated element (`violated_element_name` empty)* · **Test case labelling defect** (violated element not recorded) · 1 row, 55 TCs, of which **8 chip TCs** are listed here.

**EMV part:** The row lists 55 negative TCs whose `violated_element_name` is empty. 8 of them target an EMV structure: Segment 130 Segment Length one more / one less and EMV Chip Data Length one more than the chip data (`EMV Financial Transaction Request`), and 5 CA Public Key File Load negatives (Segment 132 Segment Length, Segment Type, Number of Segments). The other 47 TCs - including 5 EMV requests whose target is Segment 100, Number of Segments or Segment 102 - target non-EMV fields and are not listed.

<table>
<thead>
<tr>
<th align="left" valign="top">Description (Real Defects S.No 442, BRDE)</th>
<th align="left" valign="top">Example test data (chip TC of Real Defects S.No 442, read from its test-data file)</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

**Negative TCs do not record what they break.**<br><br>Every negative TC should name its target in `violated_element_name` (and mark the mutated value in its request) so a decline can be routed. In **55 TCs** both are empty, although the TC name states the violation (e.g. *segment length over/under*, *segment count mismatch*).<br><br>**Effect:** results cannot be traced to the rule under test; reviewers cannot tell intended from accidental faults.<br><br>**Fix:** fill `violated_element_name` (e.g. "Segment Length", "Number of Segments") and the deliberate-violation marker.

</td>
<td align="left" valign="top">

**Test case:** **TC-052687** (BRDE_TS17_TC54)<br><br>**Name:** *"BUYPASS ATL105 Data Element Validation MERCHANT 01 POS – EMV Request Data Segment: Segment Length one more than its rendered bytes"*<br><br>**Goal:** Segment 130 Segment Length one more than its rendered bytes<br><br>**File:** `TD-TC-052687.json`, status `needs_client_input`<br><br>**Step 1:** **Message.** `EMV Financial Transaction Request`, version `ATL105`, **Number of Segments** = `03` (Segments 100, 111, 130). ✅<br><br>**Step 2:** **Segment 100 (Standard Message), Length `082`.** **Prompt Code** = `0` + `020` (POS Purchase/Capture, Credit) ✅; **Account Number** = `348632195076683`; **Card Discretionary Block Data** = `280820136098417`; **Encrypted PIN Block** = (not sent); **Nonfuel Amount** = `1500` ($15.00); **Sequence Number** = `526871`; **Terminal Identifier** = `JX41894821001`.<br><br>**Step 3:** **Segment 111 (Variable Information), Length `042`:**<br>• Table `005` POS Entry Mode = `051` → 05 = ICC read - CVV data reliable (EMV chip)<br>• Table `031` Terminal Capability = `12`<br>• Table `030` POS Condition Code = `0100000004`<br><br>**Step 4:** **Segment 130 (EMV chip data), Length `0203`.** Chip data length `145`, AID `A00000002501` ; additional info `001`/`EMVYES`.<br><br>**Step 5: What is wrong.** The TC breaks the EMV request on purpose (*EMV Request Data Segment: Segment Length one more than its rendered bytes*), but its `violated_element_name` is empty and the mutated value is not marked, so a decline cannot be traced to the rule under test.<br><br>**Step 6: Corrected version.** Fill `violated_element_name` (here "Segment Length") and the deliberate-violation marker.

</td>
</tr>
</tbody>
</table>

<table>
<thead>
<tr>
<th align="left" valign="top">EMV S.No</th>
<th align="left" valign="top">BR</th>
<th align="left" valign="top">Network / program</th>
<th align="left" valign="top">Real Defects S.No</th>
<th align="left" valign="top">Full-report S.No</th>
<th align="left" valign="top">TCs in the row</th>
<th align="left" valign="top">Chip TCs (EMV part)</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

89

</td>
<td align="left" valign="top">

**BRDE**

</td>
<td align="left" valign="top">

Data Element Validation (shared part)

</td>
<td align="left" valign="top">

442

</td>
<td align="left" valign="top">

1126

</td>
<td align="left" valign="top">

55

</td>
<td align="left" valign="top">

**8 TCs** (negatives whose target is an EMV structure)<br>TC-010277 → TD-TC-010277.json<br>TC-010278 → TD-TC-010278.json<br>TC-010517 → TD-TC-010517.json<br>TC-010518 → TD-TC-010518.json<br>TC-010519 → TD-TC-010519.json<br>TC-052687 → TD-TC-052687.json<br>TC-052688 → TD-TC-052688.json<br>TC-052689 → TD-TC-052689.json

</td>
</tr>
</tbody>
</table>

## Filter check - chip TCs inside non-EMV defects (not included)

These rows also name chip TCs, but the rule they break is not an EMV rule - the same fault is in every TC of the row whatever the entry mode. They are **not** EMV defects and are not listed above; the table shows how many chip TCs they touch and how many of those are already in Part A / B.

<table>
<thead>
<tr>
<th align="left" valign="top">Pattern (source)</th>
<th align="left" valign="top">Defect group</th>
<th align="left" valign="top">Rows</th>
<th align="left" valign="top">TCs in the rows</th>
<th align="left" valign="top">Chip TCs</th>
<th align="left" valign="top">Chip TCs also in Part A / B</th>
<th align="left" valign="top">Why it is not an EMV defect</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

Wrong Prompt Code Card Type for the network (Appendix E; Element 78)

</td>
<td align="left" valign="top">

Test data defect

</td>
<td align="left" valign="top">

46

</td>
<td align="left" valign="top">

11,898

</td>
<td align="left" valign="top">

3,929

</td>
<td align="left" valign="top">

2,487

</td>
<td align="left" valign="top">

The Prompt Code Card Type (Appendix E) is wrong for the network in every request of the BR, chip or not; the fix does not touch EMV data.

</td>
</tr>
<tr>
<td align="left" valign="top">

PINless tests never send Table 021, so nothing is processed as PINless (Element 113; App. I-14)

</td>
<td align="left" valign="top">

Test design / labelling defect

</td>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

4,636

</td>
<td align="left" valign="top">

1,977

</td>
<td align="left" valign="top">

1,970

</td>
<td align="left" valign="top">

Table 021 is missing from every PINless request, whatever the entry mode.

</td>
</tr>
<tr>
<td align="left" valign="top">

Debit follow-on rule (§10.2.5.2, p.105) cited for EBT / stored value / proprietary / check / loyalty

</td>
<td align="left" valign="top">

Test design / labelling defect

</td>
<td align="left" valign="top">

45

</td>
<td align="left" valign="top">

7,314

</td>
<td align="left" valign="top">

1,867

</td>
<td align="left" valign="top">

1,062

</td>
<td align="left" valign="top">

Wrong spec rule cited on follow-on TCs - a labelling fault, independent of the entry mode.

</td>
</tr>
<tr>
<td align="left" valign="top">

eWIC authorizers sent as food-stamp EBT instead of eWIC prompt codes (§10.5.5.2)

</td>
<td align="left" valign="top">

Test data defect

</td>
<td align="left" valign="top">

3

</td>
<td align="left" valign="top">

1,107

</td>
<td align="left" valign="top">

477

</td>
<td align="left" valign="top">

354

</td>
<td align="left" valign="top">

eWIC authorizers are sent with food-stamp EBT prompt codes in every request, chip or not.

</td>
</tr>
<tr>
<td align="left" valign="top">

Stored-value activation/deactivation/recharge without the amount (§10.7.2.3; Element 58)

</td>
<td align="left" valign="top">

Test data defect

</td>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

429

</td>
<td align="left" valign="top">

120

</td>
<td align="left" valign="top">

0

</td>
<td align="left" valign="top">

Stored-value activation / deactivation / recharge without the amount, whatever the entry mode.

</td>
</tr>
<tr>
<td align="left" valign="top">

Discover follow-ons without Table 015 (Element 113)

</td>
<td align="left" valign="top">

Test data defect

</td>
<td align="left" valign="top">

1

</td>
<td align="left" valign="top">

297

</td>
<td align="left" valign="top">

103

</td>
<td align="left" valign="top">

0

</td>
<td align="left" valign="top">

Discover follow-ons without Table 015, whatever the entry mode.

</td>
</tr>
<tr>
<td align="left" valign="top">

Check MICR data is random letters (§12.9)

</td>
<td align="left" valign="top">

Test data defect

</td>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

753

</td>
<td align="left" valign="top">

90

</td>
<td align="left" valign="top">

0

</td>
<td align="left" valign="top">

Check MICR data is random letters, whatever the entry mode.

</td>
</tr>
<tr>
<td align="left" valign="top">

Stored-value balance merge / replace without Table 008 (Element 111; App. I-7)

</td>
<td align="left" valign="top">

Test data defect

</td>
<td align="left" valign="top">

10

</td>
<td align="left" valign="top">

289

</td>
<td align="left" valign="top">

80

</td>
<td align="left" valign="top">

0

</td>
<td align="left" valign="top">

Stored-value balance merge / replace without Table 008, whatever the entry mode.

</td>
</tr>
<tr>
<td align="left" valign="top">

Certegy Card Discretionary Block Data not State Code + DOB (Element 12)

</td>
<td align="left" valign="top">

Test data defect

</td>
<td align="left" valign="top">

1

</td>
<td align="left" valign="top">

176

</td>
<td align="left" valign="top">

76

</td>
<td align="left" valign="top">

58

</td>
<td align="left" valign="top">

Certegy Card Discretionary Block Data is not State Code + DOB, whatever the entry mode.

</td>
</tr>
<tr>
<td align="left" valign="top">

Product Code Segment 102 sent for Comdata (§12.3)

</td>
<td align="left" valign="top">

Test data defect

</td>
<td align="left" valign="top">

1

</td>
<td align="left" valign="top">

367

</td>
<td align="left" valign="top">

60

</td>
<td align="left" valign="top">

0

</td>
<td align="left" valign="top">

Product Code Segment 102 must not be sent for Comdata, chip or not.

</td>
</tr>
<tr>
<td align="left" valign="top">

PINless purchases at automated fuel dispensers (MCC 5542), which PINless excludes (§10.3.2)

</td>
<td align="left" valign="top">

Test design / labelling defect

</td>
<td align="left" valign="top">

17

</td>
<td align="left" valign="top">

119

</td>
<td align="left" valign="top">

51

</td>
<td align="left" valign="top">

51

</td>
<td align="left" valign="top">

PINless is excluded at automated fuel dispensers (MCC 5542), whatever the entry mode.

</td>
</tr>
<tr>
<td align="left" valign="top">

Positive "(support to confirm) → approved" TCs for transactions the program does not support (Ch. 10 lists)

</td>
<td align="left" valign="top">

Test design / labelling defect

</td>
<td align="left" valign="top">

67

</td>
<td align="left" valign="top">

311

</td>
<td align="left" valign="top">

21

</td>
<td align="left" valign="top">

0

</td>
<td align="left" valign="top">

Transaction type not supported by the program (Ch. 10 lists), whatever the entry mode. The chip TCs are *EMV Contact Chip* Mail/Phone Purchase, Mail/Phone Authorization Only and Account Verification positives of BR8, BR10, BR19, BR26, BR40, BR54, BR64.

</td>
</tr>
<tr>
<td align="left" valign="top">

Negative tests that break more than one rule (extra, unintended violation)

</td>
<td align="left" valign="top">

Test design / labelling defect

</td>
<td align="left" valign="top">

6

</td>
<td align="left" valign="top">

36

</td>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

1

</td>
<td align="left" valign="top">

Negatives built on an EMV request; the extra, unintended violation is in Segment 111 / Table 005 / Number of Segments / Pump, never in Segment 130.

</td>
</tr>
<tr>
<td align="left" valign="top">

Negative "omit Segment 103 / 104 / 145 where required" tests where the segment is not required, so nothing is violated (§11.1.1; §12.2)

</td>
<td align="left" valign="top">

Test design / labelling defect

</td>
<td align="left" valign="top">

32

</td>
<td align="left" valign="top">

45

</td>
<td align="left" valign="top">

18

</td>
<td align="left" valign="top">

16

</td>
<td align="left" valign="top">

Negatives "omit Segment 103 / 145" built on chip requests; the omitted segment is not an EMV segment.

</td>
</tr>
</tbody>
</table>

The other 6 patterns have no chip TC. *Amex automated-fuel-dispenser swipes/taps without Track 1* (Real Defects S.No 1) mentions *contactless*, which there means contactless magnetic-stripe data (MSD), not chip.

## Reference - EMV items in the full report that are not defects

Coverage gaps and open items are not faults in the generated test data or test design, so they are not counted above. They are listed here so the EMV picture is complete; the full rows are in the full report and the BA sheets.

<table>
<thead>
<tr>
<th align="left" valign="top">Item</th>
<th align="left" valign="top">Group (full report)</th>
<th align="left" valign="top">Rows</th>
<th align="left" valign="top">Full-report S.No (BR)</th>
</tr>
</thead>
<tbody>
<tr>
<td align="left" valign="top">

Chip entry modes `80` (contact EMV fallback to swiped), `86` (dual interface contactless to contact chip) and `95` (ICC read - CVV data unreliable) are never used by a positive TC of an EMV-capable card (Appendix J p.638; §10.14.4 p.162)

</td>
<td align="left" valign="top">

Coverage gap

</td>
<td align="left" valign="top">

15

</td>
<td align="left" valign="top">

3 (BR1), 11 (BR2), 20 (BR3), 31 (BR4), 43 (BR5), 86 (BR9), 113 (BR11), 216 (BR20), 301 (BR27), 441 (BR41), 601 (BR55), 724 (BR65), 878 (BR78), 993 (BR88), 1059 (BR94)

</td>
</tr>
<tr>
<td align="left" valign="top">

Chip entry modes `86` and `95` are never used by a positive TC of an EMV-capable card (Appendix J p.638)

</td>
<td align="left" valign="top">

Coverage gap

</td>
<td align="left" valign="top">

7

</td>
<td align="left" valign="top">

70 (BR8), 95 (BR10), 198 (BR19), 285 (BR26), 425 (BR40), 586 (BR54), 708 (BR64)

</td>
</tr>
<tr>
<td align="left" valign="top">

EMV chip data uses the MasterCard AID as a stand-in for the card's own AID (EMV AID pending)

</td>
<td align="left" valign="top">

Open item: needs SME / client

</td>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

47 (BR5), 74 (BR8), 99 (BR10), 202 (BR19), 289 (BR26), 712 (BR64), 882 (BR78), 997 (BR88), 1063 (BR94)

</td>
</tr>
<tr>
<td align="left" valign="top">

Follow-on expiry format after a keyed / chip-fallback-to-manual (`79`) / COF original is a spec conflict (only the chip-fallback part is EMV related)

</td>
<td align="left" valign="top">

Open item: needs SME confirmation

</td>
<td align="left" valign="top">

9

</td>
<td align="left" valign="top">

7 (BR1), 15 (BR2), 25 (BR3), 36 (BR4), 48 (BR5), 100 (BR10), 149 (BR14), 203 (BR19), 998 (BR88)

</td>
</tr>
<tr>
<td align="left" valign="top">

EMV tag-level (TLV) faults inside EMV Chip Data are one of the data-element check classes that are not generated

</td>
<td align="left" valign="top">

Coverage gap

</td>
<td align="left" valign="top">

1

</td>
<td align="left" valign="top">

1127 (BRDE)

</td>
</tr>
<tr>
<td align="left" valign="top">

**Total**

</td>
<td align="left" valign="top">



</td>
<td align="left" valign="top">

**41**

</td>
<td align="left" valign="top">



</td>
</tr>
</tbody>
</table>
