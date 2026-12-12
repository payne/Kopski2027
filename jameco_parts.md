# Jameco parts list: Kopski Hobby Spectrum Analyzer (one builder)

Parts from [PARTS_MANIFEST.md](PARTS_MANIFEST.md) that Jameco Electronics (jameco.com) sells.
Parts Jameco doesn't sell are in [missing_parts.md](missing_parts.md).

* **Source:** Jameco's own site search, run on **2026-12-12**. Prices and stock change often, and items marked
  CLOSEOUT or CLEARANCE may disappear. Check before you order.
* **How to order:** type the **Jameco #** into Jameco's *Quick Order* page.
* **Prices** are the lowest-quantity price Jameco listed (for example "10 @ $0.15" means a minimum of 10, at $0.15 each).
* **"Sub"** marks a modern substitute for the 1996 part. The notes say why it should work. Ask Ray if you're unsure.
* **Qty** is for one analyzer, with no spares. See "Group-buy spares" at the end.

## Integrated circuits and semiconductors

| Qty | Part (manifest) | Jameco # | Description / Mfr # | Price | Stock (12/12/26) | Notes |
|---|---|---|---|---|---|---|
| 2 | NE602A mixer-oscillator (Board 3 IC1, IC2) | **1367795** | SA602AN, DIP-8 (NXP) | $4.75 | 306 | **Sub.** The SA602AN is the current version of the NE602. Jameco has no SA612 or NE612. |
| 3 | 74C04 hex inverter (Board 2 IC1, Board 4 IC1–2) | **894761** | CD4069UBE (TI) | $0.79 | 803 | **Sub.** Recommended: the unbuffered "UB" version. Jameco also has a real 74C04 (#44231, $2.49, 56 in stock). |
| 1 | 74C14 hex Schmitt inverter (Board 1 IC1) | **893179** | CD40106BE | $0.79 | 269 | **Sub.** Jameco also has the original MM74C14N (#44257, $4.25, 36 in stock). |
| 2 | 78L05 regulator, TO-92 (Board 1 IC2–3) | **51182** | L78L05ACZ (ST) | $0.23 | 3,233 | |
| 10 | 2N3904 NPN | **38359** | 2N3904 (bulk) | 10 @ $0.15 | 40,122 | Board 1 ×2, Board 2 ×6, Board 4 ×2 |
| 3 | 2N3906 PNP | **178618** | 2N3906 (bulk) | 10 @ $0.12 | 7,461 | Board 2 ×1, preamp ×2 |
| 8 | 1N4148 diode | **36038** | 1N4148 (bulk) | 10 @ $0.06 | 15,369 | Board 1 ×6, Board 2 ×2 |
| 3 | Red LED | **333973** | 5 mm red, diffused | 10 @ $0.15 | 27,364 | Board 1 ×2, Board 2 ×1 |
| 1 | 10.000 MHz CMOS oscillator can (comb generator) | **27887** | 10 MHz full-can oscillator, MXO45-3C-10M0000 | $1.95 | 32 | Low stock for a group buy. |
| 4 | 14-pin DIP socket | **112214** | Dual-wipe, low profile | 10 @ $0.24 | 8,782 | Board 1 ×1, Board 2 ×1, Board 4 ×2. **No socket for the NE602s** (they solder to the chassis). |

## Trimmer potentiometers (single-turn, ¼" square, Bourns 3362P style)

| Qty | Value | Jameco # | Mfr # | Price | Stock | Used on |
|---|---|---|---|---|---|---|
| 1 | 1 kΩ | **253982** | 3362P-1-102LF-JVP | $0.79 | 907 | Board 1 R7 |
| 1 | 5 kΩ | **182829** | 3362P-1-502LF-JVP | $0.89 | 280 | Board 4 R28 |
| 8 | 10 kΩ | **182837** | 3362P-1-103 | $0.95 | 977 | Board 1 R4; Board 2 R7, R23–R27; Board 4 R26 |
| 2 | 20 kΩ | **254002** | 3362P-1-203LF-JVP | $0.79 | **15** | Board 2 R21; Board 4 R2. Only 15 left: order early. |
| 3 | 50 kΩ | **254028** | 3362P-1-503LF-JVP | $0.95 | 122 | Board 2 R19, R30, R35 |
| 1 | 100 kΩ | **254036** | 3362P-1-104LF-JVP | $0.95 | 1,000+ | Board 2 R17 |
| 2 | 200 kΩ | **254570** | BI 62MR200K (¼" round, 1-turn) | $0.39 | 1,584 | Board 2 R10, R33. CLOSEOUT. Round rather than square, so check the hole spacing. |
| 1 | 500 kΩ | **254044** | 3362P-1-504LF-JVP | $0.95 | 1,983 | Board 2 R1 |

## Fixed resistors (¼ W, 5%)

| Qty | Item | Jameco # | Description | Price | Stock | Notes |
|---|---|---|---|---|---|---|
| 1 | Resistor assortment | **103166** | ¼ W 5%, 540 pieces (ASST30-R) | $19.95 | 94 | Covers most of the ~65 fixed resistors. |
| — | *or* smaller assortment | **10720** | E12 pack, ¼ W 5%, 350 pieces, 70 values, 10 Ω–5.6 MΩ | $9.95 | 405 | Only ~5 of each value. This build needs **9× 10 kΩ, 11× 100 kΩ, 6× 39 kΩ, 6× 150 kΩ**, so buy extras of those. |

**Check before relying on a kit:** **1.3 kΩ** (Board 3 R8) and **5.1 kΩ** (Board 4 R21, R25) are E24 values. E12 kits don't include them.
The three **1% metal-film** RF resistors (60.4, 249 and 49.9 Ω) are not at Jameco. See [missing_parts.md](missing_parts.md).

## Capacitors

### Ceramic and mica (small values)

| Qty | Value | Jameco # | Description | Price | Stock | Used on |
|---|---|---|---|---|---|---|
| 13 | 0.001 µF | **15190** | Ceramic disc, 50 V | 10 @ $0.19 | 405 | Board 2 C4; Board 3 ×12 |
| 3 | 0.1 µF | **15270** | Ceramic disc, 50 V | 10 @ $0.19 | 16,803 | Board 3 C3, C22; comb C1 |
| 1 | 1 pF | **2301407** | Ceramic disc NP0, 50 V | 10 @ $0.09 | — | Board 3 C15. CLOSEOUT |
| 1 | 2 pF | **2331671** | Ceramic disc NP0, ±0.25 pF | 10 @ $0.06 | 1,863 | Board 3 C24. CLOSEOUT (#2301423 is the same) |
| 1 | 5 pF | **2396127** | Silver mica, 500 V (CDE CM04CD050) | $3.95 | 263 | Board 3 C23. Mica is fine (better, in fact) for RF. |
| 1 | 12 pF | **2395959** | Silver mica, 500 V (CM04CD120) | $2.95 | 263 | Board 3 C26 |
| 1 | 15 pF | **2301159** | Ceramic disc NP0, 50 V | 10 @ $0.06 | — | Board 3 C12. CLOSEOUT |
| 1 | 18 pF | **2301511** | Ceramic disc, 50 V 5% | 10 @ $0.06 | 472 | Board 4 C2. CLOSEOUT |
| 2 | 100 pF | **2300855** | Ceramic disc, 50 V 5% | 10 @ $0.06 | 5,000+ | Board 3 C19; Board 4 C4. CLOSEOUT |
| 2 | 470 pF | **15528** | Ceramic disc, 50 V | 10 @ $0.19 | 5,578 | Preamp C2, C3 |

### Film ("Mylar")

| Qty | Value | Jameco # | Description | Price | Stock | Used on |
|---|---|---|---|---|---|---|
| 1 | 0.001 µF | **26833** | Mylar, 100 V | 10 @ $0.19 | 14,209 | Board 1 C1 |
| 1 | 0.01 µF | **26884** | Mylar, 100 V | $0.49 | 9,322 | Board 4 C5 |
| 1 | 0.022 µF | **2280015** | Polyester film, 250 V | $0.39 | — | Board 2 C1 |

### Trimmer capacitors

| Qty | Value | Jameco # | Description | Price | Stock | Notes |
|---|---|---|---|---|---|---|
| 5 | 2.5–7.5 pF in the article | **134818** | Ceramic trimmer, **3.5–13 pF** | $0.79 | 35,272 | **Sub.** Board 3 C6, C13, C17, C18, C27. The range is shifted up a little. Ask Ray whether that's OK. Jameco also has 2.5–5 pF (#2178822, $1.25, CLOSEOUT), but its top end is too low. |

### Tantalum and electrolytic

| Qty | Value | Jameco # | Description | Price | Stock | Used on |
|---|---|---|---|---|---|---|
| 7 | 4.7 µF 35 V aluminum electrolytic | **31000** | 4.7 µF **50 V** radial | 10 @ $0.11 | 6,415 | Board 1 C2–C8. A higher voltage rating is fine. |
| 1 | 22 µF 16 V tantalum | **2321351** | 22 µF **25 V** tantalum (AVX) | $0.69 | — | Board 1 C9. CLOSEOUT |
| 3 | 1.0 µF tantalum (16 V/35 V) | **33662** | 1 µF 35 V tantalum (AVX) | $0.59 | 541 | Board 1 C10; Board 2 C2; preamp C1 |
| 2 | 4.7 µF 10 V tantalum | **33806** | 4.7 µF **35 V** tantalum | $0.69 | 540 | Board 1 C11, C12 |
| 2 | 10 µF 10 V tantalum | **545641** | 10 µF **25 V** tantalum (AVX) | $0.85 | 495 | Board 2 C3; Board 4 C6 |
| 1 | 4.7 µF **non-polarized** (Board 4 C1) | **2915543** | 4.7 µF 100 V polypropylene film (Panasonic ECQ-E1475KF) | $0.99 | 475 | **Sub.** Jameco has no non-polarized electrolytics. Film is a better capacitor here, but it's physically larger, so check the fit on the perfboard. CLOSEOUT |
| 1 | 2.2 µF **non-polarized** (Board 4 C3) | **2313103** | 2.2 µF 100 V polyester film (Vishay BFC246805225) | $1.95 | — | **Sub.**, same as above. CLOSEOUT |

## Switches and connectors

| Qty | Part | Jameco # | Description | Price | Stock | Notes |
|---|---|---|---|---|---|---|
| 2 | SPST toggle (POWER, COMB) | **76523** | Mini toggle SPST ON-OFF | $1.95 | 1,807 | |
| 1 | 2P2T (DPDT) slide switch, IF ATTN (Board 3 S2) | **2313967** | E-Switch EG2201 DPDT ON-ON, through-hole | $0.39 | 479 | CLOSEOUT. Check that the pin layout fits the RF chassis. |
| 1 | BNC flange/panel jack (RF input) | **71590** | BNC female, 50 Ω, panel mount | $1.95 | 611 | Not a 4-hole flange type. A single-hole nut mount should work through the chassis wall. |
| 4 | RCA phono jack, rear panel | **159485** | RCA jack, panel mount, black | $1.25 | 120 | Trigger out, sweep out, signal out, battery test. Red version: #172340. |
| 1 | 0.1" straight male header (40-pin strip, cut to length) | **2168211** | 40-pin single-row header | $0.79 | — | Board 3 6-pin header. CLEARANCE (#2318095 is the same) |
| 1 | 0.1" right-angle male header | **2505775** | Adafruit 1540, 36-pin right-angle, 10-pack | 2 @ $7.85 | ships 12/28 | Board 2 5-pin and Board 4 3-pin. One pack covers the whole group. |
| 1 | 0.1" female socket strip (cut to length) | **104054** | 30-pin machine-tooled SIP strip socket | — | — | Board 2 6-pin female. Wire-wrap tails, so trim them. |

## Power

| Qty | Part | Jameco # | Description | Price | Stock |
|---|---|---|---|---|---|
| 1 | 8×AA battery holder | **216240** | 8×AA holder with 6" wires | $0.65 | 1,000+ (CLOSEOUT) |
| — | *or* snap-terminal version | **216267** | 8×AA pack with 9 V-style snap terminals | $1.09 | 6 (CLOSEOUT) |
| 1 | 9 V-style battery snap (if you use the snap holder) | **109154** | 9 V snap, 6" 26 AWG leads | $0.69 | 5,573 |
| 8 | AA alkaline cells | **198707** | Energizer EN91 | 4 @ $0.89 | 6,613 |

## Boards, wire, hardware

| Qty | Part | Jameco # | Description | Price | Stock | Notes |
|---|---|---|---|---|---|---|
| 1–2 | Perfboard | **2191429** | BusBoard SB1660 solderable breadboard (2,528 holes) | $12.95 | — | **Different strip pattern** from RadioShack 276-168. You'll have to redraw the layouts. Smaller: SB400 #2125051 ($5.29). Plain pad-less phenolic: #616690 ($16.95). |
| 1 | #20 solid tinned wire (L3, L4) | **2098494** | 20 AWG tinned-copper bus wire, 100 ft | $13.95 | 216 | Plenty for the whole group |
| 1 | #30 enameled wire (L2, L6) | **2119363** | 30 AWG magnet wire, 825 ft (¼ lb) | $14.95 | 21 | Plenty for the whole group |
| 1 | Hookup wire, 22 AWG solid | **2295023** | 6-color bundle | $2.49 | 789 | |
| 1 | Heat-shrink assortment | **2095963** | 154 pieces, black | $18.95 | — | Optional, and sharable |
| 23 | 6-32 hex nuts | **42420** | Zinc-plated steel | 10 @ $0.07 | 8,793 | |
| 4 | ¼" 4-40 standoffs | **139193** | ¼" hex female standoff, 4-40, ¼" long, aluminum | 10 @ $0.16 | — | 4-40 × ¼" screws aren't listed here. See the grab bag below. |
| 1 | Hardware grab bag (screws, nuts, washers, spacers) | **171571** | GB149LB | $5.95 | 36 | Useful for spacers and odd screws. The contents are random. |
| 4 | Rubber feet | **142682** | Square adhesive feet, 100-pack | $10.95 | 59 | Split among the group. Smaller pack: Hammond 1421T2 24-pack #2388255 ($6.25) |

## Group-buy spares (6 builders)

The manifest suggests spares. For a 6-person order, watch the stock on these:

* **20 kΩ trimmer #254002:** only 15 in stock, and 12 are needed without spares. Order first, or pick a second 20 kΩ trimmer.
* **10 MHz oscillator #27887:** 32 in stock. That's enough for 6 builders, but don't wait.
* **8×AA snap holder #216267:** only 6 left. The wired version #216240 has plenty.
* Most CLOSEOUT and CLEARANCE items will not be restocked.
