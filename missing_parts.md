# Parts not available from Jameco: Kopski Hobby Spectrum Analyzer

These are the parts from [PARTS_MANIFEST.md](PARTS_MANIFEST.md) that Jameco's site search did **not** turn up on
**2026-12-12**, or that Jameco sells only in useless quantities. Everything else is in [jameco_parts.md](jameco_parts.md).
Suggested sources are general suggestions, not checked stock. Digi-Key, Mouser and eBay carry almost all of these.

## Electronic parts

| Qty | Part | Used on | Why it's missing | Where to look / substitute |
|---|---|---|---|---|
| 1 | **MV209 varactor diode** | Board 3 D1 (sweeps the 1st LO) | Obsolete. Jameco has no varactors at all. | NOS MV209 on eBay or from surplus dealers. Ask the club: Ray may have a source. A substitute needs about 26–32 pF at 3 V and a similar tuning curve. |
| 2 | **60.4 Ω 1% metal film** | Board 3 R1, R3 (input attenuator) | Jameco has no 1% metal-film resistors in these values | Digi-Key or Mouser (e.g. Vishay/Dale CMF55 or Yageo MFR-25 series). |
| 1 | **249 Ω 1% metal film** | Board 3 R2 | Same | Same |
| 1 | **49.9 Ω 1% metal film** | Board 3 R4 (50 Ω input termination) | Same | Same. A 51 Ω 5% part works in a pinch but is less accurate. |
| 6 | **Ferrite beads, through-hole** | Board 3 L1, L5; preamp L1, L2 (plus spares) | Jameco has leaded beads (Fastron) but only in minimum orders of **2,500–3,500 pieces** | Fair-Rite 2743001112 (or similar) from Digi-Key or Mouser. Small bags on eBay. |
| 1 | **4 pF capacitor** | Board 3 C7 | Not found (Jameco has 1, 2, 5, 12, 15, 18 pF but not 4) | NP0/C0G ceramic or silver mica, Digi-Key or Mouser. 3.9 pF is the standard value. |
| 2 | **7 pF capacitor** | Board 3 C14, C16 | Not found | NP0/C0G ceramic, Digi-Key or Mouser. 6.8 pF is the standard value. |
| 1 | **3P3T slide switch** (INPUT: Hi-Z / 50 Ω / −20 dB) | Board 3 S1 | Jameco has no 3-position, 3-pole slide switches | Uncommon. Look at Digi-Key or Mouser for 3P3T or 4P3T slide switches (e.g. E-Switch, C&K), or a surplus one. A small 3-position rotary switch would also work but changes the front panel. |
| 1 + 2 | **1.3 kΩ and 5.1 kΩ** ¼ W (if not in your resistor kit) | Board 3 R8; Board 4 R21, R25 | I didn't check them one by one. E24 values aren't in E12 kits. | Check the kit's value list; otherwise Digi-Key or Mouser. |

## Board material and case

| Qty | Part | Why it's missing | Where to look |
|---|---|---|---|
| 1 | **Double-sided unetched copper-clad board** (RF chassis 1⅞" × 5" + four ½" shield walls) | Jameco only has **single-sided** bare board (#2722751, 4×6", $4.95) | Double-sided FR-4 from Digi-Key, Mouser, Amazon or eBay. Ham radio "Manhattan-style" suppliers carry it too. Single-sided *might* work for the walls. Ask Ray. |
| 1 | **Metal cabinet, about 3 × 5 × 5⅞ in.** (stands in for RadioShack 270-253) | Jameco has no aluminum box of this size (it has Hammond die-cast 1590BB at 4.7 × 3.7 × 1.2 in., too thin, and larger ones) | Bud or Hammond aluminum boxes from Digi-Key, Mouser or Amazon (e.g. a Bud CU-series minibox around 3 × 5 × 6 in.). Check the board stack fits before you order. |
| 1 | **Perfboard with the RadioShack 276-168 strip pattern** | RadioShack is gone. Jameco's BusBoard boards use a different pattern (listed in jameco_parts.md). | Search for "IC-style" or "276-168 equivalent" multipurpose PC board. Otherwise use a BusBoard board and redraw the layouts. |
| 1 | **Thin aluminum sheet, 0.010–0.020 in.** (formed shield cover) | Not an electronics part | Hardware store, hobby shop (K&S Metals), Amazon |
| 1 | **36-gauge copper tooling foil** | Not an electronics part | Craft store (Michaels, Hobby Lobby), Amazon |

## Mechanical hardware

| Qty | Part | Why it's missing | Where to look |
|---|---|---|---|
| 4 | **6-32 × 2 in. machine screws** (board "stack screws") | Jameco's longest 6-32 screw listed was ¾" | Hardware store, McMaster-Carr, Bolt Depot |
| 2 + 2 | 6-32 × ¼ in. and 6-32 × ⅝ in. screws (slide-switch mounting) | The ½" and ¾" sizes are listed, but these lengths weren't found | Hardware store. Jameco's grab bag #171571 might have some. |
| 4 | **#6 outside star (lock) washers** | Search found none | Hardware store |
| 4 | 4-40 × ¼ in. cap screws | Not searched one by one | Hardware store, or the Jameco grab bag |
| 2 | 4-40 × ⅜ in. threaded spacers | Only ¼", ½" and longer standoffs turned up | Digi-Key, Mouser, McMaster-Carr |
| 4 | Plastic or metal spacers (for the stack screws) | Not listed separately | Hardware store, or the Jameco grab bag #171571 |
| — | **1/16 in. brass rod, 1/16 in. wheel collars with set screws, decorative beads** (pull knobs for the slide switches) | Hobby parts | Hobby or R/C shop (K&S brass rod; Du-Bro wheel collars), craft store for beads |
| 1 | ¼ × ¾ × 2¼ in. wood or foam spacer block | Scrap | Scrap bin, craft foam |
| 1 | ¾ × 2½ in. double-stick Velcro (holds the battery holder) | Not stocked | Hardware or office supply store |

## Interconnect

| Part | Why it's missing | Where to look |
|---|---|---|
| **0.1" female crimp housings and crimp pins, or pre-made female Dupont jumper wires** (2-, 3-, 5- and 6-pin board cables) | Search for female-to-female jumpers found nothing at Jameco (not searched by housing part number) | Amazon or eBay "Dupont jumper wire kit" or "Dupont crimp kit". Pololu and Adafruit sell them too. |
