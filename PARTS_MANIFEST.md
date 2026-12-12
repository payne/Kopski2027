# Parts Manifest: Kopski Hobby Spectrum Analyzer (one unit)

Transcribed from the parts lists in **Part 1, *Electronics Now*, Sept 1996, pp. 30–34 and 38**
(https://www.worldradiohistory.com/Archive-Radio-Electronics/90s/1996/EN-1996-09.pdf).
**Check every value against the original scan before ordering.** OCR and transcription errors are possible.
Reference designators start over on each board, so every board has its own R1, C1, and so on.

Unless noted, resistors are ¼ W 5% carbon film and capacitors are ceramic disc. "Trimmer" means a single-turn PC-mount trimmer pot.

## Notes on obsolete parts and substitutes (1996 → 2027)

| Original | Status | Substitute / note |
|---|---|---|
| Signetics **NE602A** (8-pin DIP) | Discontinued | **SA602AN / SA612AN / NE602AN** (DIP-8). Jameco, eBay, QRP suppliers; club group buy. Buy spares. |
| **74C04** CMOS hex inverter | Mostly discontinued | **CD4069UBE** (must be the *unbuffered* "UB" type). **Not** 74HC04. |
| **74C14** CMOS hex Schmitt inverter | Mostly discontinued | **CD40106BE** (the same function as a CD4000-series part). 74HC14 *probably* works here but hasn't been tested in this design. |
| **MV209** varactor | Obsolete, but NOS is easy to find | NOS MV209 (eBay, surplus). Its surface-mount sibling is MMBV109. Check the capacitance curve (~26–32 pF at 3 V) if you substitute. |
| Panasonic **EXC-L351390** ferrite bead | Hard to find | Any small through-hole ferrite bead for VHF (e.g. Fair-Rite 2743001112 class). Check with the group. |
| Digi-Key **CTX114** 10 MHz CMOS oscillator | Obsolete part number | Any 5 V CMOS/TTL 10.000 MHz full- or half-size DIP oscillator can. |
| Digi-Key **SW336 / SW335** slide switches | Obsolete part numbers | 3P3T and 2P2T PC/panel slide switches. 3P3T is uncommon, so shop around. |
| RadioShack **276-168** perfboard | RadioShack is gone | The layout drawings (Figs. 6–8, 10, 11) assume this particular strip pattern ("IC-style" multipurpose board, 0.1" pitch). Find a close equivalent and redraw the strip cuts if the pattern differs. |
| RadioShack **270-253** cabinet (3×5×5⅞ in.) | Gone | Any aluminum project box of about the same size (Bud, Hammond). Check the board stack fits before drilling. |
| RadioShack 270-387 (8×AA holder), 270-324 (snap) | Gone | Generic 8×AA holder with a 9 V-style snap. |

---

## Board 1: DC/DC converter & regulators (Part 1 Fig. 3 · Part 2 Fig. 6)

| Ref | Qty | Part |
|---|---|---|
| D1–D6 | 6 | 1N4148 diode |
| LED1, LED2 | 2 | Red LED |
| Q1, Q2 | 2 | 2N3904 NPN |
| IC1 | 1 | 74C14 hex Schmitt inverter (→ CD40106) + 14-pin socket |
| IC2, IC3 | 2 | 78L05 +5 V regulator (TO-92) |
| R1 | 1 | 100 kΩ |
| R2 | 1 | 470 Ω |
| R3 | 1 | 120 kΩ |
| R4 | 1 | 10 kΩ trimmer (33 V adjust) |
| R5 | 1 | 4.7 kΩ |
| R6 | 1 | 33 kΩ |
| R7 | 1 | 1 kΩ trimmer (V+ adjust) |
| R8 | 1 | 2.7 kΩ |
| R9 | 1 | 1 kΩ |
| C1 | 1 | 0.001 µF Mylar (polyester film) |
| C2–C8 | 7 | 4.7 µF 35 V aluminum electrolytic |
| C9 | 1 | 22 µF 16 V tantalum |
| C10 | 1 | 1.0 µF 16 V tantalum |
| C11, C12 | 2 | 4.7 µF 10 V tantalum |
| S1 | 1 | SPST toggle (POWER, front panel) |
| B1 | 1 | 8×AA holder + snap + 8 alkaline AA cells (12 V) |
| misc | | Perfboard, phono jack (battery test point), copper foil, thin aluminum sheet for the shield cover |

## Board 2: Sweep circuit (Part 1 Fig. 4 · Part 2 Fig. 8)

| Ref | Qty | Part |
|---|---|---|
| IC1 | 1 | 74C04 / CD4069UB hex inverter + 14-pin socket |
| Q1, Q2, Q4–Q7 | 6 | 2N3904 NPN |
| Q3 | 1 | 2N3906 PNP |
| D1, D2 | 2 | 1N4148 |
| LED1 | 1 | Red LED |
| R1 | 1 | 500 kΩ trimmer (sweep rate) |
| R2, R4, R34 | 3 | 220 kΩ |
| R3 | 1 | 22 kΩ |
| R5 | 1 | 470 kΩ |
| R6, R8, R9, R13, R31, R36, R37 | 7 | 10 kΩ |
| R7, R23–R27 | 6 | 10 kΩ trimmer |
| R10, R33 | 2 | 200 kΩ trimmer |
| R11 | 1 | 330 kΩ |
| R12, R15 | 2 | 47 kΩ |
| R14, R16, R32, R38 | 4 | 100 kΩ |
| R17 | 1 | 100 kΩ trimmer |
| R18 | 1 | 33 kΩ |
| R19, R30, R35 | 3 | 50 kΩ trimmer |
| R20 | 1 | 15 kΩ |
| R21 | 1 | 20 kΩ trimmer |
| R22 | 1 | 4.7 kΩ |
| R28 | 1 | 1.5 kΩ |
| R29 | 1 | 3.9 kΩ |
| C1 | 1 | 0.022 µF Mylar |
| C2 | 1 | 1.0 µF 35 V tantalum |
| C3 | 1 | 10 µF 10 V tantalum |
| C4 | 1 | 0.001 µF ceramic disc |
| misc | | Perfboard; 2 phono jacks (trigger out, sweep out); 5-pin 0.1" right-angle male header; 6-pin 0.1" female connector |

*Board 2 trimmer totals: 1×500k, 6×10k, 2×200k, 1×100k, 3×50k, 1×20k = 14 trimmers.*

## Board 3: RF circuit module (Part 1 Fig. 2 · Part 2 Fig. 9)

| Ref | Qty | Part |
|---|---|---|
| D1 | 1 | MV209 varactor diode |
| IC1, IC2 | 2 | NE602A / SA602AN / SA612AN mixer-oscillator (DIP-8). **Soldered directly to the chassis, no socket** |
| R1, R3 | 2 | 60.4 Ω 1% metal film |
| R2 | 1 | 249 Ω 1% metal film |
| R4 | 1 | 49.9 Ω 1% metal film |
| R5 | 1 | 100 Ω |
| R6 | 1 | 22 kΩ |
| R7 | 1 | 10 kΩ |
| R8 | 1 | 1.3 kΩ |
| R9 | 1 | 150 Ω |
| C1, C2, C4, C5, C8–C11, C20, C21, C25, C28 | 12 | 0.001 µF ceramic disc |
| C3, C22 | 2 | 0.1 µF |
| C6, C13, C17, C18, C27 | 5 | 2.5–7.5 pF trimmer capacitor, 6 mm |
| C7 | 1 | 4 pF |
| C12 | 1 | 15 pF |
| C14, C16 | 2 | 7 pF |
| C15 | 1 | 1 pF |
| C19 | 1 | 100 pF |
| C23 | 1 | 5 pF |
| C24 | 1 | 2 pF |
| C26 | 1 | 12 pF |
| L1, L5 | 2 | Ferrite bead |
| L2, L6 | 2 | Wound by hand: 5 turns #30 enameled wire, 3/32" i.d., air core |
| L3, L4 | 2 | Wound by hand: 5 turns #20 solid tinned wire, ¼" i.d., air core (L4 tapped 1 turn up) |
| S1 | 1 | 3P3T slide switch (INPUT: Hi-Z / 50 Ω / −20 dB) |
| S2 | 1 | 2P2T slide switch (IF ATTN) |
| misc | | Unetched double-sided copper-clad board (chassis 1⅞" × 5" plus four 0.5" shield walls); flange-mount BNC; 6-pin 0.1" straight male header; spacers, screws, copper foil; #30 and #20 wire |

### Board 3a: Preamplifier subassembly (Part 2 Fig. 10)

| Ref | Qty | Part |
|---|---|---|
| Q1, Q2 | 2 | 2N3906 PNP |
| R1, R3 | 2 | 330 Ω |
| R2, R4, R7 | 3 | 100 Ω |
| R5, R6 | 2 | 6.8 kΩ |
| R8, R9 | 2 | 1 kΩ |
| C1 | 1 | 1.0 µF 16 V tantalum |
| C2, C3 | 2 | 470 pF ceramic disc |
| L1, L2 | 2 | Ferrite bead |
| misc | | Scrap of perfboard |

### Board 3b: Comb generator subassembly (Part 2 Fig. 11)

| Ref | Qty | Part |
|---|---|---|
| — | 1 | 10.000 MHz 5 V CMOS crystal oscillator can |
| C1 | 1 | 0.1 µF ceramic |
| R1 | 1 | 2.2 kΩ |
| R2 | 1 | 12 kΩ |
| S1 | 1 | SPST toggle (COMB, front panel) |
| misc | | Scrap of perfboard |

## Board 4: Log amplifier (Part 1 Fig. 5 · Part 2 Fig. 7)

| Ref | Qty | Part |
|---|---|---|
| IC1, IC2 | 2 | 74C04 / **CD4069UB** hex inverter + 2× 14-pin sockets |
| Q1, Q2 | 2 | 2N3904 NPN |
| R1 | 1 | 10 kΩ |
| R2 | 1 | 20 kΩ trimmer (input gain) |
| R3 | 1 | 27 kΩ |
| R4 | 1 | 68 kΩ |
| R5, R8, R11, R14, R17, R20 | 6 | 39 kΩ |
| R6, R9, R12, R15, R18, R22 | 6 | 150 kΩ |
| R7, R10, R13, R16, R19, R23 | 6 | 100 kΩ |
| R21, R25 | 2 | 5.1 kΩ |
| R24, R31 | 2 | 2.2 kΩ |
| R26 | 1 | 10 kΩ trimmer (baseline clipper) |
| R27 | 1 | 3.9 kΩ |
| R28 | 1 | 5 kΩ trimmer (slope) |
| R29 | 1 | 2.7 kΩ |
| R30 | 1 | 1 kΩ |
| C1 | 1 | 4.7 µF 10 V non-polarized electrolytic |
| C2 | 1 | 18 pF |
| C3 | 1 | 2.2 µF 10 V non-polarized electrolytic |
| C4 | 1 | 100 pF |
| C5 | 1 | 0.01 µF Mylar |
| C6 | 1 | 10 µF 10 V tantalum |
| misc | | Perfboard; 3-pin 0.1" right-angle male header; phono jack (signal out) |

## Case and hardware (Part 1 p. 38, "Materials list for the HSA case assembly")

| Qty | Item |
|---|---|
| 1 | Metal cabinet, ~3 × 5 × 5⅞ in. |
| 4 | 6-32 × 2 in. machine screws (board "stack screws") |
| 23 | 6-32 hex nuts |
| 4 | Plastic or metal spacers |
| 4 | #6 outside star washers |
| 4 | ¼ × ¼ in. 4-40 standoffs, plus 4-40 × ¼ in. cap screws |
| 2 + 2 | 6-32 × ¼ in. and 6-32 × ⅝(?) in. machine screws (slide-switch mounting) |
| 2 | 4-40 × ⅜ in. threaded spacers |
| 1 | Sheet of 0.010–0.020 in. aluminum (formed shield cover) |
| 1 | Sheet of 36-gauge copper tooling foil (craft store) |
| — | 1/16 in. brass rod, 1/16 in. wheel collars with set screws (hobby shop), decorative beads (pull knobs for the slide switches) |
| 1 | ¼ × ¾ × 2¼ in. wood or foam spacer block |
| 1 | ¾ × 2½ in. double-stick Velcro (battery holder) |
| 4 | RCA phono jacks, rear panel (trigger out, sweep out, signal out, battery test) |
| 1 | Rubber feet (set of 4) |

## Interconnect

Twisted-pair hookup wire (22–26 AWG, several colors); 0.1" female housings and crimp pins (or pre-made Dupont jumpers) for the 2-, 3-, 5- and 6-pin board cables; heat-shrink tubing.

## Suggested "buy extra" list for a group order (per builder)

- NE602/SA612 ×3 (2 needed), CD4069UB ×4 (3 needed), CD40106 ×2 (1 needed), 78L05 ×3 (2 needed)
- 2N3904 ×15 (10 needed), 2N3906 ×5 (3 needed), 1N4148 ×15 (8 needed), red LEDs ×5 (3 needed)
- Trimmer pots: a mixed assortment covering 1k, 5k, 10k (×8), 20k (×2), 50k (×3), 100k, 200k (×2), 500k
- Trimmer caps 2.5–7.5 pF (or similar 2–10 pF) ×7 (5 needed)
- A ¼ W resistor kit and a ceramic capacitor kit (1 pF–0.1 µF) cover most of the passives cheaply.
