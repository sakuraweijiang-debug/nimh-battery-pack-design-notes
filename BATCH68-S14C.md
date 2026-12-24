# Solar Door and Window Contact Sensor Test and Certification Route: EN 50131-2-6, EN 50131-1, EN 300 220 and a Battery That Has to Prove Ten Years in the Cold

**Series:** Solar Door and Window Contact Sensor NiMH Power · S14C · C · Test and certification  
**Canonical:** https://weijiangpower.com/news/solar-door-window-contact-sensor-testing-certification-en-50131-2-6  
**Publisher:** Weijiang Power (Huizhou Shenzhou Super Power Technology)  
**Scope:** NiMH cells and packs. Lithium is mentioned only as a boundary, not as a product claim.

The test house does not read the battery datasheet; it opens and closes the door. An opening contact is certified as part of an intrusion system, so the questions are whether the gap is reported at the stated distance, whether the restoral is reported within the specified time, whether a tamper is recognised, whether the radio stays inside its band at -25 °C, and whether the product survives a hundred thousand operations with the pack it will ship with.

This is the test and certification paper of the solar door and window contact sensor series. It maps the EN 50131 family, extracts what the opening contact standard and the system standard ask of the power source, and sets out the battery, radio, environmental and transport evidence the submittal needs. The first two papers cover the load profile and the pack selection.


## Key facts at a glance

The standards, editions and typical conditions below are those commonly cited for wireless magnetic contacts. Exact editions and clause numbers should be confirmed against the current published standard when a submittal is prepared; the values are illustrative of the test scope.

- EN 50131-2-6 is the intrusion standard for magnetic opening contacts: operate and release gap, repeated operation, tamper and restoral time.
- EN 50131-1:2020 sets the system grades 1-4, environmental classes and the requirement for supervision of each detector.
- EN 50130-5 sets environmental classes; Class IV outdoor equipment is tested from -25 °C to 70 °C with rain, snow and icing.
- EN 300 220-2 covers the 868 MHz SRD band with power and duty-cycle limits; EN 301 489-1 and -3 cover EMC of the radio.
- IEC 62133-1:2026 is the NiMH cell and pack safety standard; IEC 61951-2:2017+A1:2022 is the performance standard.
- Reed life is rated in millions of operations; typical EN 50131-2-6 operation testing runs 10,000-100,000 cycles, which is not the limiting item.
- Tamper testing includes opening the cover and removing the housing from its mount; the tamper switch must report with the pack at end-of-life voltage.
- Transport is UN 3496 with IATA A199; UN 38.3 is a lithium test and does not apply to nickel-metal hydride.


## The standards map: a contact is certified as part of a system

A wireless opening contact sits at the end of a chain: it reports to a control panel, the panel grades and reports to an alarm receiving centre, and the whole chain is what EN 50131 describes. EN 50131-1:2020 is the system standard and sets the equipment grades (Grade 1 for low-risk to Grade 4 for high-risk) and the environmental classes. EN 50131-2-6 is the product standard for magnetic opening contacts and is where the gap and operation tests live.

Around them sit the horizontal standards: EN 50130-4 for EMC immunity of alarm systems, EN 50130-5 for environment, EN 300 220-2 for the 868 MHz radio and EN 301 489-1 and -3 for its EMC. The battery arrives through IEC 62133-1:2026 for safety and IEC 61951-2:2017+A1:2022 for performance, and a rechargeable pack adds a charger that the product standard treats as part of the power source.

The map matters because one product can be tested to one standard and fail the declaration of another. A contact that passes EN 50131-2-6 at 20 °C but whose radio goes out of its power mask at -25 °C has an EN 300 220 problem, not an EN 50131 problem, and the two reports will be read side by side by the buyer's compliance team.


| Standard | Covers | What it asks of the pack |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E | N |  | 5 | 0 | 1 | 3 | 1 | - | 2 | - | 6 |
| m | a | g | n | e | t | i | c |  | o | p | e | n | i | n | g |  | c | o | n | t | a | c | t | s |
| o | p | e | r | a | t | e |  | a | n | d |  | r | e | l | e | a | s | e |  | g | a | p | , |  | r | e | s | t | o | r | a | l |  | t | i | m | e | , |  | t | a | m | p | e | r |  | a | t |  | e | n | d | - | o | f | - | l | i | f | e |  | v | o | l | t | a | g | e |



## EN 50131-2-6: the gap test is the product test

EN 50131-2-6 is written around a magnet moving toward and away from a contact, and its central measurements are the operate gap and the release gap: the distance at which the contact reports the door closed, and the distance at which it reports the door open. The standard fixes the fixture, the approach direction, the speed and the number of repetitions, because a reed's operate point depends on all of them and a magnet's field on the fixture's steel content. A product certified at 25 mm on the laboratory fixture has to be installed with a 25 mm gap on the real door, which is why the installer instructions become part of the certification.

The repeated-operation test is where the reed and the pack meet. A contact is cycled tens of thousands of times with the magnet moving past the reed, and the report has to show that every cycle was reported and every restoral came back within the specified time. The pack is at its nominal voltage for the electrical cycles but the standard's cold and end-of-life conditions are where the 40 mA transmit burst can brown out the radio if the format was 2S instead of 3S.

The tamper test is the third clause that touches the power source. Opening the housing, or removing it from its mounting surface, must generate a tamper report. The tamper switch is a second contact that is read in the same wake-up window as the reed, so its current is part of the standby budget, and its report must reach the panel at the same end-of-life voltage as the opening report. In firmware the tamper must latch until cleared, because EN 50131-2-6 does not accept a tamper that disappears when the cover is replaced.


| EN 50131-2-6 test | Typical condition | Pack implication | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| O | p | e | r | a | t | e |  | g | a | p |
| m | a | g | n | e | t |  | a | p | p | r | o | a | c | h | i | n | g |  | o | n |  | a |  | f | i | x | t | u | r | e |
| r | a | d | i | o |  | b | u | r | s | t |  | a | t |  | n | o | m | i | n | a | l |  | a | n | d |  | l | o | w |  | v | o | l | t | a | g | e |
| g | a | p |  | m | e | a | s | u | r | e | m | e | n | t |  | l | o | g |



## EN 50131-1 supervision: the heartbeat the panel expects

EN 50131-1 requires that detectors be supervised: the panel has to know that a contact is alive and not merely silent. A wireless contact meets that requirement with a periodic heartbeat, typically every 10-60 minutes, plus a tamper message and a low-battery message. The heartbeat is a 40 mA burst of 30 ms, and at one every 30 minutes it costs 0.03 mAh a day, which is three percent of the total and entirely affordable. What is not affordable is a panel that polls the contact every few seconds, because then the contact must listen, and listening costs milliamps.

This is why the architecture of the contact matters for the standard: an EN 50131-1 Grade 2 system normally uses one-way, supervised devices with a heartbeat, not polled two-way devices, precisely because the battery budget of a contact cannot support a listener. A design that adds a receiver for remote configuration doubles the standby current and should be a separate product class.

EN 50131-1 also sets the standby expectation: the system has to remain operational for a defined period on its standby battery after a supply failure. For a solar contact, that requirement is met every day, since the pack's 800-day reserve is far longer than any mains-backed standby window; the test is simply to demonstrate the reserve calculation and the low-battery warning before the window is exhausted.


| Supervision item | Typical value | Charge | Requirement |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H | e | a | r | t | b | e | a | t |
| 4 | 0 |  | m | A | , |  | 3 | 0 |  | m | s | , |  | e | v | e | r | y |  | 3 | 0 |  | m | i | n |
| 0 | . | 0 | 3 |  | m | A | h | / | d | a | y |
| p | a | n | e | l |  | m | u | s | t |  | s | e | e |  | i | t |  | i | n | s | i | d | e |  | t | h | e |  | s | u | p | e | r | v | i | s | i | o | n |  | w | i | n | d | o | w |



## EN 50130-5 Class IV: the cold test that decides 2S or 3S

EN 50130-5 environmental classes range from Class I indoor to Class IV outdoor, and Class IV is tested from -25 °C to 70 °C with rain, snow and icing. The cold extreme is where the 2S pack fails: at -25 °C under a 40 mA burst the cell drops to 1.05-1.10 V, the 2S pack to 2.1-2.2 V, and the transmitter's output power falls below the EN 300 220 mask while the MCU browns out. The 3S pack at 3.2-3.3 V passes the same test without drama.

The heat extreme is a battery-life issue rather than a functional one. At 70 °C, NiMH self-discharge rises sharply and the charge controller must be inhibited above 45 °C, so a panel on a hot steel door is effectively not charging in the afternoon and the pack must carry the load until evening. With a 1.25 mAh a day load and a 1.0 Ah pack this is a non-event, but the charger's temperature inhibit has to be tested because a charger that keeps charging a 70 °C pack will vent it within a summer.

The damp heat and icing tests are where the enclosure and the reed meet. A reed capsule is glass and its leads are welded; the weak points are the lead exit, the solder joints and the gasket. Condensation inside the housing on a cold morning is the most common cause of a rising standby current, and the fix, a breather vent and conformal coating, has to be in the sample that goes into the chamber.


| EN 50130-5 Class IV test | Condition | What fails first | Design answer |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| C | o | l | d | , |  | o | p | e | r | a | t | i | n | g |
| - | 2 | 5 |  | ° | C | , |  | b | u | r | s | t |  | a | t |  | 4 | 0 |  | m | A |
| 2 | S |  | r | a | d | i | o |  | b | r | o | w | n | - | o | u | t |
| 3 | S |  | p | a | c | k | , |  | 1 | 0 |  | µ | F |  | b | u | l | k |



## Radio and EMC: proving the link at -25 °C

EN 300 220-2 covers the 868 MHz band's transmitter power, occupied bandwidth and duty cycle; EN 301 489-1 and -3 cover the EMC of the radio including receiver blocking and spurious emissions. The test is run on the finished product, with the antenna in its final position behind the plate, because a contact's antenna is 20 mm from a reed and often 5 mm from a steel door, and the detuning in the real housing is worth several dB.

The cold rail is the test that surprises teams. Transmit power falls as the supply voltage falls, so the 868 MHz output at 3.6 V and at 3.0 V differs by 1-3 dB, and the EN 300 220 measurement must be made at the lowest declared supply. A 2S pack at -25 °C sits at the bottom of the range and can fail; a 3S pack at 3.2 V passes with margin. The same test repeats the receiver sensitivity with the buck converter running, because a 0.5 W charger switching at 300 kHz can raise the noise floor by 6-10 dB if the layout is careless.

EN 50130-4 EMC immunity applies at the system level: ESD ±8 kV contact and ±15 kV air, radiated immunity 10 V/m, fast transients ±2 kV and surge ±1 kV. The contact must not report a false opening during the bursts, because the panel will act on it; a two-sample debounce and a sanity check that the reed state actually changed are enough to pass, and a firmware that reports on a single comparator edge is the usual reason a contact fails immunity testing.


| Test | Condition | Risk | Design answer |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E | N |  | 3 | 0 | 0 |  | 2 | 2 | 0 |  | p | o | w | e | r |
| 8 | 6 | 8 |  | M | H | z | , |  | a | t |  | 3 | . | 0 |  | V |  | r | a | i | l |
| o | u | t | p | u | t |  | d | r | o | p | s |  | b | e | l | o | w |  | t | h | e |  | l | i | m | i | t |
| 3 | S |  | p | a | c | k | , |  | t | e | s | t |  | a | t |  | l | o | w |  | r | a | i | l |



## Battery evidence: IEC 62133-1 and the ten-year arithmetic

IEC 62133-1:2026 is the safety standard that the battery lab will run on twelve cells and four packs: charging at 0 °C and 45 °C, overcharge at a defined C-rate, forced discharge, external short circuit, crush, drop and thermal abuse. The design details that decide the outcome are the same ones the product needs anyway: a PTC or electronic short-circuit protection on the pack, a vent path, good tab welds and a cell holder that prevents inversion. A pack built with cold-welded tabs passes the capacity test and fails the short-circuit test.

IEC 61951-2:2017+A1:2022 provides the performance numbers: rated capacity at 0.2 C to 1.0 V per cell, charge retention after storage, and cycle life. For the solar contact the retention figure is the one the design is built on. A low-self-discharge cell is specified at roughly 70-85% retention after a year at 20 °C, which is 2.5-4% a month and matches the 3% the load profile assumed. A standard cell at 15-20% a month would double the daily load and invalidate the panel sizing.

The ten-year claim is not a test that can be run in a project. It is an evidence chain: the cell's cycle life and retention data, the charger's cycle profile measured over a seven-day window, the 21-day soak in the chamber, and a worst-month energy balance. The submittal should present the chain as a single table, because a buyer's compliance team will ask for exactly that and nothing more.


| IEC 62133-1 test | Typical condition | Failure mode | Prevention |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| C | h | a | r | g | e |  | a | t |  | 4 | 5 |  | ° | C |
| 4 | 5 |  | ° | C |  | c | h | a | m | b | e | r |
| v | e | n | t |  | o | p | e | n | i | n | g |
| c | h | a | r | g | e |  | i | n | h | i | b | i | t |  | a | b | o | v | e |  | 4 | 5 |  | ° | C |



## Transport and labelling: UN 3496, IATA A199 and the documents

A nickel-metal hydride pack is UN 3496. The IATA A199 special provision treats nickel-metal hydride cells and packs as not restricted when they are prepared to prevent short circuit, and the shipper's declaration is a one-page statement rather than a DGR entry. UN 38.3 is a lithium test and does not apply to NiMH; a supplier that sends a UN 38.3 certificate for a NiMH cell has sent the wrong document and should be asked for the UN 3496 entry, the SDS and an IEC 62133-1 report.

The pack label should carry the cell type, the nominal voltage and capacity, the charge conditions and the pack's own part number. For the product label, the declaration of conformity references EN 50131-2-6 and EN 50131-1 with the grade and the environmental class, plus EN 300 220 and EN 50130-4. The installation instructions should state the maximum certified gap for each frame material and the panel class, because the certified configuration includes the panel.

The documentation set for a B2B buyer is short and should be assembled once: the DoC, the EN 50131-2-6 test report, the EN 300 220 and EN 50130-4 reports, the IEC 62133-1 report, the IEC 61951-2 data sheet, the SDS and the UN 3496 declaration. The next table is the evidence matrix that ties those documents to the design decisions in this series.


| Requirement | Document | Sample | Ties to |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| G | a | p |  | a | n | d |  | o | p | e | r | a | t | i | o | n |
| E | N |  | 5 | 0 | 1 | 3 | 1 | - | 2 | - | 6 |  | r | e | p | o | r | t |
| 3 |  | c | o | n | t | a | c | t | s |
| m | a | g | n | e | t |  | a | n | d |  | s | p | a | c | e | r |  | d | e | s | i | g | n |



## The sequence, and what it costs in calendar time

Battery safety first, on the exact cells and tabs; then the radio and EMC tests at the cold and low-voltage rails; then the EN 50131-2-6 gap and endurance tests with the final firmware; then the environmental sequence; then a 21-day soak at the end to confirm that the charger, the reed and the radio still agree. The order matters because the pack voltage and the firmware debounce change the radio result, and a contact that is re-tested after a firmware change costs more weeks than it saved.

The total is eight to twelve weeks of test time for one model, spread across a battery lab, an EMC and radio lab and an alarm test house. The most common cause of a second round is not the cell, the reed or the radio: it is a firmware change made after the EN 50131-2-6 endurance run without re-running it.

That closes the opening contact series. The first paper counted the microamps, the second chose the 3S pack and the nanowatt charger, and this paper turned both into a submittal. The next product in this solar security cluster leaves the quiet world of the reed switch for something that must speak, at volume, to a whole neighbourhood: the solar emergency call box.


| Stage | Weeks | Gate | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| C | e | l | l |  | s | a | f | e | t | y |  | a | n | d |  | p | e | r | f | o | r | m | a | n | c | e |
| 4 | - | 6 |
| I | E | C |  | 6 | 2 | 1 | 3 | 3 | - | 1 | , |  | I | E | C |  | 6 | 1 | 9 | 5 | 1 | - | 2 |
| b | a | t | t | e | r | y |  | l | a | b |  | r | e | p | o | r | t | s |

## Syndication and live links

- Canonical Ueeshop article: https://weijiangpower.com/news/solar-door-window-contact-sensor-testing-certification-en-50131-2-6
- GitHub note: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH68-S14C.md
- Series index: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH68-INDEX.md
- LinkedIn company page: https://www.linkedin.com/company/weijiang-power
- Telegram channel: https://t.me/weijiangpower
- WhatsApp channel: https://whatsapp.com/channel/0029Vb9GVbiADTO7kZ926F3e

All currents, energies and runtimes are design values. Verify the actual sleep current, reed sampling average, event rate, magnet gap on the target frame material and local winter solar yield before production.

