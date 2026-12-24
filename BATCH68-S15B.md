# Solar Emergency Call Box Pack Selection: 10S NiMH Against 12.8 V LiFePO4, String Balance, Sag at 1.2 A and a 20 W Panel

**Series:** Solar Emergency Call Box NiMH Power · S15B · B · Selection and design  
**Canonical:** https://weijiangpower.com/news/solar-emergency-call-box-nimh-10s-vs-lifepo4-pack-design  
**Publisher:** Weijiang Power (Huizhou Shenzhou Super Power Technology)  
**Scope:** NiMH cells and packs. Lithium is mentioned only as a boundary, not as a product claim.

The help point is the first product in this series where 12 V is the default and NiMH has to compete on merit. A 12 V rail is what the LTE module's buck, the speaker amplifier, the beacon and the siren all want, and a 12 V rail can be built from ten NiMH cells, four LiFePO4 cells or one lead-acid block. Each choice has a different resistance, a different cold behaviour, a different charging rule and a different honesty about how long it lasts.

This is the selection and design paper of the solar emergency call box series. It puts the three 12 V options on the same load, works through the 10S string's balance and termination, sizes the bulk capacitor for the LTE subframes and walks a 4-call-a-day car park help point through a 20 W panel. The third paper covers the test and certification route.


## Key facts at a glance

The values below are design targets for a 12 V voice-only help point with 30-70 mAh a day of load at 12 V, a 1.2 A three-minute call peak and a 30-90 day reserve. They are illustrative and should be re-measured on the actual module and pack.

- 10S NiMH 4/3A LSD 4.5 Ah: 12.0 V, 54 Wh, 0.35-0.5 Ω, sag 0.42-0.60 V at 1.2 A.
- 10S NiMH D 10 Ah: 12.0 V, 120 Wh, 0.2-0.3 Ω, sag 0.24-0.36 V at 1.2 A.
- 10S AA 2.0 Ah: 24 Wh, 0.6-0.8 Ω, sag 0.72-0.96 V at 1.2 A, marginal for LTE peaks.
- LiFePO4 4S 8 Ah: 12.8 V, 102 Wh, 50-80 mΩ, sag 0.06-0.10 V at 1.2 A, but needs a different charger and a BMS.
- AGM lead-acid 7 Ah: 12 V, 84 Wh but only 42 Wh usable at 50% depth, 3-5 year life, 20-30 mΩ.
- Bulk capacitor: 4,700 µF holds a 0.7 A, 1 ms subframe pulse to 0.15 V of ripple; 2,200 µF gives 0.32 V.
- Charge from a 20 W panel (18 V Vmp) through a buck at 0.1 C = 450 mA, terminated on -dV of 5-10 mV per cell or a timer after dT/dt.
- Charge window 0-45 °C, discharge -20 to 60 °C; 10S string end voltage 10.0 V, low-battery warning at 11.3-11.5 V.


## What the pack inherits from the load profile

The load profile gives the pack five requirements: a 12 V nominal rail, 30-70 mAh a day with a call-heavy day near 155 mAh, a 1.2 A peak lasting three minutes, 0.72 A subframe pulses at 1 kHz during the call, and 30-90 days of reserve. Around them sit the standards' expectations: the box must be able to transmit an alarm and sustain a voice call at the end of its declared standby period, and it must survive -25 °C to 55 °C in the open.

The 12 V requirement is what makes this product different from the 3.6 V sensors earlier in the series. It forces ten NiMH cells in series, and a ten-cell string brings two problems the three-cell products never had: cell-to-cell imbalance that grows with every cycle, and a pack resistance that is ten times a single cell's. Both are manageable, but they have to be designed, not inherited.

The table turns the profile into requirements. The interesting rows are the ones where the pack and the charger are coupled: the 1.2 A sag sets the minimum cell size, and the 0-45 °C charge window sets the panel's usefulness in winter, because a lead-acid or LiFePO4 pack can be charged below 0 °C (LiFePO4 only at reduced current, and never below 0 °C in most BMS designs) while NiMH must simply stop.


| Requirement | Target | Drives | If missed |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R | a | i | l |
| 1 | 2 |  | V |  | n | o | m | i | n | a | l | , |  | 1 | 0 | . | 0 | - | 1 | 4 | . | 6 |  | V |
| 1 | 0 | S |  | N | i | M | H |  | o | r |  | 4 | S |  | L | i | F | e | P | O | 4 |
| b | u | c | k |  | o | r |  | b | o | o | s | t |  | l | o | s | s | e | s | , |  | m | o | d | u | l | e |  | r | e | s | e | t |



## Three ways to make 12 V on the same load

The 10S NiMH string at 4.5 Ah is 54 Wh, 0.35-0.5 Ω, and sags 0.42-0.60 V at the 1.2 A call peak, which puts the 12.0 V rail at 11.4-11.6 V for the duration of the call. The module's buck accepts 9-16 V so it rides through; the speaker amplifier loses a little headroom; the beacon is unaffected. The string is ten 4/3A cells, about 340 g, and it uses the same low-self-discharge chemistry as the rest of this series, which matters for the reserve because 3% a month on 4.5 Ah is 4 mAh a day, a sixth of the standby load.

The 4S LiFePO4 pack at 8 Ah is 102 Wh, 50-80 mΩ, and sags 0.06-0.10 V at the same peak. It costs more, it needs a BMS that will disconnect at 0 °C charge and at 2.5 V per cell, and its flat 13.2 V plateau does not match the 12 V nominal of the load as neatly as it looks. But it is the right answer when the box grows a camera, a 24-hour beacon or a heater, because its energy per kilogram and per litre is three times the NiMH string's.

The AGM lead-acid block at 7 Ah is the incumbent. It has the lowest resistance, the simplest charger and the lowest price, and it has to be replaced every three to five years and cannot be taken below 50% depth of discharge, which cuts its usable 84 Wh to 42 Wh. On a life-cycle cost basis a NiMH or LiFePO4 pack that lasts eight to ten years beats it; on first cost the AGM wins. The table compares all three on the same 155 mAh day and the same 1.2 A call.


| Pack | Nominal, capacity | Usable energy | Resistance | Sag at 1.2 A | Reserve at 155 mAh/day | Life |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 1 | 0 | S |  | N | i | M | H |  | 4 | / | 3 | A |
| 1 | 2 | . | 0 |  | V | , |  | 4 | . | 5 |  | A | h |
| 4 | 8 | . | 6 |  | W | h |  | a | t |  | 9 | 0 | % |
| 0 | . | 3 | 5 | - | 0 | . | 5 |  | Ω |
| 0 | . | 4 | 2 | - | 0 | . | 6 | 0 |  | V |
| 2 | 6 |  | d | a | y | s |
| 8 | - | 1 | 0 |  | y | e | a | r | s |



## The 10S string: balance, matching and the end-of-charge problem

Ten NiMH cells in series all carry the same current, so the weakest cell is the one that reaches 1.0 V first on discharge and the one that reaches 1.45 V first on charge. In a 3S pack the imbalance is a few tens of millivolts; in a 10S pack it compounds, and after a year of partial charging a mismatched cell can be 100-150 mV out of line, which is 1 V across the string and a permanent capacity loss. The design answers are cell matching from one production lot, a pack-level voltage measurement plus a mid-point or per-cell tap for the charger, and a periodic full charge that lets the charger terminate on the whole string.

A simple and effective balance scheme for a solar NiMH string is a low-current shunt on each cell or group: a 1.45 V zener or a TL431 plus a transistor that bypasses 20-50 mA once a cell reaches 1.45 V. During the daily top-up the full cells bypass and the laggards catch up. The shunt costs a few milliamps only when the pack is near full, which is exactly when the panel can afford it, and it turns a 10S string from a liability into a set of ten independent 1.2 V cells.

The end-of-charge problem is that -dV termination on a 10S string is shallower than on a single cell, because one cell's voltage dip can be masked by another's rise. The robust scheme is dT/dt or a timer: charge at 0.1 C until the pack voltage stops rising or the temperature rises 1 °C/min, then top off at 0.02 C for 2 h and stop. For a solar charger that sees the pack only when the sun shines, the timer version is simpler and just as safe if the 0.1 C limit is respected.


| String issue | Effect | Design answer |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| C | e | l | l |  | i | m | b | a | l | a | n | c | e |
| e | a | r | l | y |  | l | o | w |  | c | e | l | l | , |  | 1 |  | V |  | l | o | s | s |  | o | v | e | r |  | 1 | 0 | S |
| l | o | t |  | m | a | t | c | h | i | n | g | , |  | p | e | r | - | c | e | l | l |  | s | h | u | n | t | s |  | a | t |  | 1 | . | 4 | 5 |  | V |



## Sag, bulk capacitance and the 1 ms LTE subframe

The 1.2 A figure is an average over a call; the instantaneous load is worse. An LTE transmitter fires a 1 ms subframe every millisecond while it is transmitting, drawing 2 A at 3.8 V, which the buck reflects as a 0.72 A square wave at 1 kHz on the 12 V rail. The pack's own impedance does not respond badly to a 1 kHz square wave because the cells' double-layer capacitance and the wiring inductance filter it, but the buck's input capacitor and the wiring between pack and board do. A 0.72 A step into 30 mΩ of wiring and 150 mΩ of cell gives 130 mV of ripple, which the buck's control loop has to reject.

The bulk capacitor handles the edge. The rule of thumb is ΔV equals I times t divided by C: a 0.72 A pulse for 1 ms is 0.72 mC, and a 4,700 µF capacitor gives 0.15 V of droop, while 2,200 µF gives 0.33 V. Add the capacitor's ESR, 20-40 mΩ for an aluminium electrolytic, and the two terms are comparable. The right answer is 4,700 µF low-ESR at the buck input, a 1,000 µF at the speaker amplifier and a 100 nF at the module's own supply pin, all as close to the load as the layout allows.

Wiring matters as much as capacitance. A 2.5 mm² cable of 1 m length has 14 mΩ of round-trip resistance and 1 µH of inductance, which at 1 kHz is negligible but at the module's switching harmonics is not. Twisted pair, short runs, a star point at the pack and a fuse on the positive lead are the whole of the wiring specification; the mistake that shows up in the field is a pack in the base of the pole and a 3 m cable to the head.


| Element | Value | Ripple or droop | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| B | u | l | k |  | a | t |  | b | u | c | k |  | i | n | p | u | t |
| 4 | , | 7 | 0 | 0 |  | µ | F |  | l | o | w |  | E | S | R |
| 0 | . | 1 | 5 |  | V |  | f | r | o | m |  | 0 | . | 7 | 2 |  | A | , |  | 1 | 2 |  | m | Ω |
| p | l | u | s |  | a | b | o | u | t |  | 2 | 0 |  | m | V |  | o | f |  | E | S | R |



## Charging from a 20 W panel with a terminated buck

A 20 W panel at 18 V Vmp delivers 1.1 A, which at 14.5 V is 16 W and at a 10S 4.5 Ah pack is 0.24 C, more than the 0.1 C the cells want. The charger is therefore a current-limited buck from 18-36 V down to 14.5 V, set to 450 mA for the 4.5 Ah pack and 900 mA for the 10 Ah D pack, with a temperature input from a 10 kΩ NTC on the middle of the string. Its quiescent current matters less than in the 3.6 V sensors because the pack is 54 Wh rather than 7 Wh, but it should still be under 1 mA.

The charge profile is a bulk phase at 0.1 C until the pack reaches 14.4-14.5 V, then a top-off at 0.02 C for 2 h, then the panel is disconnected. A shunt or a small bleed keeps each cell at 1.45 V during the top-off. There is no float phase: a 10S NiMH pack held at 14.5 V with even 0.01 C will vent and dry out, and in a sealed pole housing that is a two-year failure. The charger should reconnect the panel only when the pack falls to 13.2-13.4 V (1.32-1.34 V per cell).

The panel itself is 15-30 W at 18 V Vmp, mounted on the pole or on a south-facing bracket with a 15-30° tilt. A 20 W panel at 50 °N yields about 11 Wh a day in December and 60-70 Wh a day in June, against a 0.74-1.9 Wh a day load, so the energy margin is large; what the panel is really fighting is shade, dirt and the angle of a pole that was installed facing the wrong way. An MPPT controller is worth its cost on a 20 W panel because it recovers 10-20% in low light and cold, where a PWM controller drags the panel toward the battery voltage.


| Charger item | Value for 10S 4.5 Ah | Value for 10S 10 Ah | Reason |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P | a | n | e | l |
| 2 | 0 |  | W | , |  | 1 | 8 |  | V |  | V | m | p |
| 2 | 5 | - | 3 | 0 |  | W |
| w | o | r | s | t | - | m | o | n | t | h |  | y | i | e | l | d |  | 1 | 1 | - | 1 | 6 |  | W | h | / | d | a | y |



## Temperature and the reserve arithmetic

At -10 °C the 10S 4.5 Ah pack gives 70-80% of its 20 °C capacity, which is 38-43 Wh, and its 0.45 Ω resistance becomes 0.8-0.9 Ω, which turns the 1.2 A sag into 1.0-1.1 V. The box still works because the buck accepts 10-14 V, but the module sees about 10.9 V at the bottom of a call; a design with a 10S AA 2.0 Ah pack would see 9.4 V and reset. That is the clearest argument in this series for sizing the 12 V pack on the cold sag and not on the 20 °C capacity.

The charge side is stricter: below 0 °C the charger must stop. In a northern winter that means the panel is idle from November to March whenever the box is below freezing, and the pack runs on its reserve. The reserve arithmetic should therefore be done for the winter load (higher because of the beacon and any heater) and the winter panel yield (lower because of the angle and the clouds), not for the annual average. A 4.5 Ah pack at 155 mAh a day gives 26 days at 20 °C and 18-20 days at -10 °C; a 10 Ah D pack gives 58 days and 40-45 days.

For a car park in a temperate climate, 26 days of reserve is comfortable. For a mountain pass or a northern greenway, the 10 Ah D pack or a LiFePO4 pack is the honest choice, and the panel should be 30 W or more. The chemistry boundary is not about the brand of cell; it is about whether the reserve calculation survives the coldest, darkest month the customer actually has.


| Condition | Usable capacity | Sag at 1.2 A | Reserve at 155 mAh/day |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2 | 0 |  | ° | C | , |  | 1 | 0 | S |  | 4 | . | 5 |  | A | h |
| 4 | 8 | . | 6 |  | W | h |  | a | t |  | 9 | 0 | % |
| 0 | . | 4 | 2 | - | 0 | . | 6 | 0 |  | V |
| 2 | 6 |  | d | a | y | s |



## Sizing example: a car park help point with 4 calls a day

Take a car park help point with an LTE Cat-1 module, a 3 W speaker, a 2 W beacon, four calls a day and a 20 W panel. Daily load: 43 mAh standby plus 4 times 28 mAh of call equals 155 mAh at 12 V, or 1.86 Wh. A 10S 4.5 Ah pack gives 26 days of reserve at 20 °C and 18-20 days at -10 °C; a 20 W panel at 50 °N gives 11 Wh a day in December, about six times the load, and 60-70 Wh in June.

The pack and panel choices are therefore governed by the reserve and the cold, not by the energy. If the site has shade in winter, double the panel to 40 W or move to the 10 Ah D pack. If the customer adds a camera or a heater, stop and resize the whole product around LiFePO4. The 10S NiMH option is the simplest, safest and lowest-cost answer for the voice-only help point in a temperate climate, and the LiFePO4 option is the right answer for anything that grows beyond that envelope.

The next paper is about proving it: EN 50136 alarm transmission, EN 50518 receiving centre, EN 50130-4 and -5, IEC 62368-1, IP66 and IK10, and the battery evidence that ties the 10S string to the submittal.


| Sizing step | Value | Comment |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| D | a | i | l | y |  | l | o | a | d |
| 1 | 5 | 5 |  | m | A | h |  | a | t |  | 1 | 2 |  | V |
| 4 | 3 |  | s | t | a | n | d | b | y |  | p | l | u | s |  | 4 |  | c | a | l | l | s |  | o | f |  | 2 | 8 |  | m | A | h |



## Where LiFePO4 takes over from NiMH in a help point

The boundary is set by three growth paths. A camera adds 2-5 W of continuous load, which is 1.5-4 Ah a day at 12 V and pushes the pack past 100 Wh. A 24-hour beacon adds 1-4 Ah a day. A heater adds 5-10 Ah a day in winter. Any one of those turns the pack into a 20-50 Ah LiFePO4 pack with a 100-200 W panel, and NiMH would need 40-100 kg of cells to match.

Below that boundary the 10S NiMH string wins on three honest grounds: it needs no BMS, its charging rules are the same across the temperature range it is used in, and its failure mode is a capacity fade rather than a sudden disconnect. The last point matters for a life-safety product: a LiFePO4 BMS that opens the pack at -2 °C takes the box offline, whereas a NiMH string simply accepts less charge when the charger is inhibited and keeps running on its reserve.

The series continues with the test route for the help point, where both chemistries meet the same standards and the battery only appears through the reserve and cold-climate evidence.


| Configuration | Pack | Panel | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| V | o | i | c | e |  | o | n | l | y | , |  | C | a | t | - | 1 | , |  | 4 |  | c | a | l | l | s | / | d | a | y |
| 1 | 0 | S |  | 4 | / | 3 | A |  | 4 | . | 5 |  | A | h |
| 2 | 0 |  | W |
| N | i | M | H | , |  | r | e | c | o | m | m | e | n | d | e | d |

## Syndication and live links

- Canonical Ueeshop article: https://weijiangpower.com/news/solar-emergency-call-box-nimh-10s-vs-lifepo4-pack-design
- GitHub note: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH68-S15B.md
- Series index: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH68-INDEX.md
- LinkedIn company page: https://www.linkedin.com/company/weijiang-power
- Telegram channel: https://t.me/weijiangpower
- WhatsApp channel: https://whatsapp.com/channel/0029Vb9GVbiADTO7kZ926F3e

All currents, energies and runtimes are design values. Verify the actual cellular standby current, transmit peak, speaker and beacon load, and local winter solar yield before production.

