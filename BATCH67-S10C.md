# Testing and Certifying NiMH Packs for Solar Wireless Smoke Alarms: EN 14604, EN 54-7, EN 54-25, EN 300 220, IEC 62133-1 and IEC 61951-2

**Series:** Solar Wireless Smoke Alarm NiMH Power · S10C · C · Test and certification  
**Canonical:** https://weijiangpower.com/news/testing-certifying-nimh-packs-solar-wireless-smoke-alarms-en-14604-en-54-7-en-54-25-en-300-220-iec-62133-1-iec-61951-2  
**Publisher:** Weijiang Power (Huizhou Shenzhou Super Power Technology)  
**Scope:** NiMH cells and packs. Lithium is mentioned only as a boundary, not as a product claim.

The smoke alarm is the most regulated object on the ceiling. Before it can be sold it has to satisfy an alarm product standard, a smoke detector standard, a radio standard for its 868 MHz interconnect, an EMC standard for alarm systems and a battery safety standard; and none of those test houses will accept the battery as a detail.

This is the test and certification paper of the solar wireless smoke alarm series. It maps the four standards families, shows what each one asks of the power source and the pack, lists the battery tests under IEC 62133-1 and IEC 61951-2, and closes with the evidence chain a design team should build before requesting quotes.


## Key facts at a glance

The standards below are the ones a smoke alarm with an 868 MHz interconnect and a rechargeable NiMH pack is normally tested against in the EEA and the UK, with the US route noted where it differs. Clauses and editions change; confirm the current edition with the test house before a test programme is booked.

- Four families: EN 14604 for the alarm, EN 54-7 for the smoke detector, EN 54-25 with EN 300 220 for the 868 MHz interconnect, EN 50130-4 for alarm-system EMC, and IEC 62133-1 with IEC 61951-2 for the pack.
- The alarm standard is written around the power source: EN 14604 sets the alarm sound, the low-battery warning and the battery-fault behaviour that a rechargeable pack and its charger have to meet.
- The sounder is a detector test: EN 54-7 fire tests are run with the sounder and the radio active, so the pack must hold the alarm voltage through 10-30 minutes of sounder load.
- 868 MHz is two tests: EN 54-25 governs the radio interconnect behaviour and supervision, EN 300 220 governs the transmitter at 868 MHz; both are measured on the battery.
- The pack is tested as a cell and as a pack: IEC 62133-1:2026 covers the cell and battery abuse tests, IEC 61951-2 covers capacity, charge acceptance and charge retention.
- EMC is an alarm-system standard: EN 50130-4 applies, with ESD, burst, surge and radiated RF immunity tested while the alarm is in standby and in alarm.
- Temperature and damp heat: EN 14604 operates from -10 to +55 C; the pack must be tested for charge lockout at 0 C and for capacity at -10 C, and the panel for UV and hail if it is external.
- Evidence chain: cell safety, pack safety, alarm product, radio and EMC, environmental, then a 90-day soak; a pack that passes the first two and fails the third is a pack that cannot be sold.


## Four standards families meet in a ceiling disc

A solar wireless smoke alarm is three products in one housing: a life-safety alarm, a radio node and a battery system. Each has its own standards family and its own test house, and the battery is the component that all three of them load. The alarm standard tests the product as a whole, the detector standard tests smoke response, the radio standards test the transmitter and the interconnect, and the battery standards test the cell and pack in isolation.

The practical consequence is that the battery test plan has to be written before the enclosure is frozen. The pack temperature sensor seen by the charger is the same NTC that the IEC 62133-1 abuse tests will heat; the pack tabs seen by the EN 14604 low-battery test are the tabs that the IEC 61951-2 charge-retention test will cycle. A test matrix that lists the standard, the sample and the evidence is the only way to avoid running the same test three times.

The table is the high-level map: standard, what it covers, what it asks of the pack.


| Standard | Covers | What it asks of the pack |
| --- | --- | --- |
| EN 14604 | smoke alarm product | alarm sound and duration, low-battery warning, battery fault behaviour |
| EN 54-7 | smoke detector | fire tests with the sounder and radio active |
| EN 54-25 | radio interconnect | alarm message, supervision, battery-low signalling |
| EN 300 220 | 868 MHz transmitter | power, duty cycle, frequency error at battery extremes |
| EN 50130-4 | alarm system EMC | immunity in standby and alarm |
| IEC 62133-1 | cell and pack safety | abuse, overcharge, short circuit, thermal |
| IEC 61951-2 | NiMH cell performance | capacity, charge acceptance, retention |



## EN 14604: what the alarm standard asks of the power source

EN 14604 is the product standard for smoke alarms. It sets the sound level and pattern of the alarm signal, the conditions under which the alarm must operate, the low-battery warning and the behaviour of the product when the battery is removed or exhausted. For a primary cell design the standard assumes a battery of a defined type and capacity; for a rechargeable design the pack and its charger are treated as the power source and have to be shown to deliver the same performance over the life of the product.

Three clauses matter most to the pack. The alarm signal must be sustained for the minimum time at the specified level, which turns into a sounder load of 400-450 mA for 10-30 minutes. The low-battery warning must be given before the alarm can no longer sound, and must persist long enough for the occupant to act, typically 30 days. And a battery that is removed, inserted or exhausted must not leave the product in a state that looks normal.

The test house will run these with the pack at end-of-life capacity and at the extremes of the operating temperature, not with a fresh laboratory cell. The pack specification therefore has to state the end-of-life capacity, the temperature window and the charger behaviour that the alarm will be tested at.


| EN 14604 aspect | Typical demand | Pack implication | Evidence |
| --- | --- | --- | --- |
| Alarm sound level | 85 dB at 3 m | 400-700 mA sounder | alarm duration test |
| Alarm duration | 10-30 min | 67-225 mAh | capacity at -10 C |
| Low-battery warning | 30 days | 30 mAh reserve | chirp reserve test |
| Battery removed | visible fault | connector and sense | fault injection |
| End of life | alarm disabled after warning | charger state machine | life test |
| Temperature | -10 to +55 C | capacity and lockout | climate chamber |



## EN 54-7: sensitivity, fire tests and the alarm load

EN 54-7 is the detector standard for smoke detectors using scattered light, transmitted light or ionisation. It defines the response thresholds, the fire tests with test aerosols and smoke, the angular and airflow response and the environmental tests that the detector must pass. For a smoke alarm that is also a system component, the detector is tested in its final housing with its radio and its battery.

The part that concerns the pack is that the fire tests and the alarm-state tests run the sounder and the interconnect transmitter together. The current step is 500-700 mA on a 3.6 V pack that may be at -10 C or at 20% state of charge, and the detector must not reset or lose its smoke reading during the step. A pack with a high internal resistance will cause a brown-out at exactly the moment the detector is trying to report a fire.

The test plan therefore includes a brown-out margin measurement: the pack is conditioned to 20% state of charge and -10 C, the sounder and radio are fired, and the ASIC supply is checked against its reset threshold. This is not a substitute for the standard test, but it is the measurement that predicts failure in the standard test.


| EN 54-7 aspect | Typical demand | Pack implication |
| --- | --- | --- |
| Smoke response thresholds | defined alarm and non-alarm levels | none directly |
| Fire test, open fire | response within limits | sounder and radio active |
| Fire test, smouldering | response within limits | chamber clean-air baseline |
| Airflow and angle | response within limits | mechanical, not the pack |
| Supply voltage extremes | operate at the declared range | sag budget at 500 mA |
| Alarm reset | no reset during sounder step | brown-out margin |



## EN 54-25 and EN 300 220: the 868 MHz interconnect

EN 54-25 is the standard for smoke detectors and alarm devices that use radio links; it defines how the alarm message is transmitted, how the link is supervised, and how a fault or a low battery in one device is signalled to the others. EN 300 220 is the radio spectrum standard for the 868 MHz short-range band; it sets the transmitter power, the channel width, the duty cycle and the frequency tolerance that the radio must meet. Together they test the radio twice: once for the behaviour of the network, once for the compliance of the transmitter.

The pack enters through the transmitter. A 40-80 mA burst at 868 MHz has to stay within the frequency tolerance when the pack is at 3.0 V and at -10 C, and the radio has to complete its retransmissions after the sounder has been running for half an hour. The supervision interval, typically 300 s, also sets a receive-and-reply load that continues for the life of the alarm, so the radio sleep current is part of the battery test too.

The table lists the radio tests and the battery condition each one is run at.


| Test | Condition | Battery state | Pass criterion |
| --- | --- | --- | --- |
| EN 300 220 transmitter power | conducted or radiated | 3.0 V, 3.6 V, 4.2 V | within declared power |
| EN 300 220 frequency error | cold and hot | -10 C and +55 C | within tolerance |
| Duty cycle | transmit bursts | alarm and supervision | within the band limit |
| EN 54-25 alarm message | alarm event, 3 repeats | 20% SOC | received by all paired alarms |
| EN 54-25 supervision | every 300 s | end of life | missing alarm signalled |
| Battery-low signalling | end of life | 20% SOC | message to paired alarms |



## IEC 62133-1:2026: the pack abuse tests

IEC 62133-1 is the safety standard for sealed nickel-metal hydride cells and batteries containing alkaline electrolytes. The 2026 edition continues the cell tests, overcharge, forced discharge, external short circuit, impact, drop, thermal abuse and mechanical tests, and the battery tests that a pack has to pass in its final enclosure, including overcharge with the charger, external short circuit and, where applicable, temperature cycling of the protection.

A smoke alarm pack has a gentle service life and a high safety duty. The overcharge test is the one to plan for: the charger is a small solar source, so the overcharge test uses the charger as supplied, at the highest input voltage the panel can produce, with the clamp failed open. The pack must not vent, leak, rupture or ignite. The external short-circuit test is run on the pack terminals with the PTC in place, and the PTC has to trip within the time the cell can tolerate.

The cell-level tests are usually covered by the cell manufacturer certificate; the pack-level tests are the pack maker responsibility. A pack datasheet that quotes IEC 62133-1 at cell level and not at pack level is incomplete for a product that goes to an alarm test house.


| IEC 62133-1 test | Level | Condition | What it means for the alarm pack |
| --- | --- | --- | --- |
| Overcharge | cell and pack | charger as supplied, clamp failed | no vent, leak, rupture or fire |
| Forced discharge | cell | forced current through a discharged cell | cell selection |
| External short circuit | cell and pack | pack terminals, PTC in circuit | PTC trip time |
| Impact and drop | cell | mechanical shock | welded tabs, not a holder |
| Thermal abuse | cell | high temperature | separator and seal |
| Temperature cycling | pack | -10 C to +55 C | protection and welds |



## IEC 61951-2: capacity, retention and charge acceptance

IEC 61951-2 is the performance standard for sealed nickel-metal hydride cells. It defines the discharge capacity at a rated current, the high-rate discharge capability, the charge acceptance at different rates and temperatures, the charge retention after storage and the endurance cycling test. For a solar alarm the relevant tests are the low-rate discharge that matches the 9.4 mAh a day load, the charge acceptance at trickle currents, and the retention that stands in for a dark spell.

The charge acceptance test is the one that separates a good LSD cell from a bad one at 5-50 mA. The cell is fully discharged, charged at 0.1C for a defined time at 20 C and at 40 C, and the recovered capacity is measured. A cell that accepts less than its rated capacity at 40 C is a cell that will sit at partial charge through a hot summer and lose alarm reserve. The retention test stores a fully charged cell at 20 C for a defined period and measures what is left; it is the closest laboratory stand-in for a 100-day dark spell.

The classification of the cell under the standard, the format code, the rated capacity and the test conditions must appear on the pack datasheet so that the alarm maker can map the IEC 61951-2 figures onto the 8-12 mAh a day budget.


| IEC 61951-2 test | Condition | Typical result for LSD AA | Use in sizing |
| --- | --- | --- | --- |
| Rated capacity | 0.2C discharge at 20 C | 1.9-2.2 Ah | rated energy |
| Low-rate discharge | 0.02C at 20 C | 98-102% of rated | alarm standby load |
| High-rate discharge | 1C to 3C | 85-95% of rated | sounder peak |
| Charge acceptance | 0.1C at 20 C and 40 C | 95-100% / 85-95% | hot-weather reserve |
| Charge retention | stored at 20 C | 70-85% after 1 year | dark spell |
| Endurance | cycles to 60% capacity | 500-1,000 | 17 cycles in ten years |



## EMC, ESD, climate and the outdoor panel

EN 50130-4 is the EMC immunity standard for alarm systems. It requires the product to keep working under electrostatic discharge of 8 kV contact and 15 kV air, electrical fast transients, surges on external wiring, conducted and radiated RF fields, and voltage dips. The solar panel and its wiring are external wiring: a 1 m cable from a window panel to a ceiling alarm is an antenna for radiated RF and a path for ESD from a hand that touches the panel frame.

The pack is not passive in these tests. A burst on the panel cable couples into the charger and from there to the pack; a transient on the pack terminals can trigger the PTC or the ASIC reset. The design rules are a TVS diode across the panel input, a series impedance in the charger, a ground plane under the ASIC and a pack that is not the return path for the ESD current. The test is run in standby and in alarm, with the alarm sounding while the RF field is applied.

Climate is the slow half of the same test plan. EN 14604 declares an operating range of typically -10 C to +55 C. The pack is tested at -10 C for capacity and for the sounder load, at +55 C for storage and charge lockout, and through damp heat for the charger and the connector; a ceiling over ten years sees humidity cycling every day, and the contact resistance of a bare copper contact rises until the sounder sag crosses the brown-out line. The panel itself sees -20 C to +80 C cell temperature and is tested for UV and hail even though the pack is indoors.


| Test | Standard or level | Condition | Pack check |
| --- | --- | --- | --- |
| ESD contact and air | EN 50130-4: 8 kV / 15 kV | panel frame, housing, ceiling plate | standby and alarm |
| Fast transient and surge | 1-2 kV on the panel cable | charger input, dark panel | no reset, no PTC trip |
| Radiated RF immunity | 80 MHz-1 GHz, 10 V/m | alarm sounding | no false alarm, no reset |
| Cold and dry heat | EN 14604: -10 C and +55 C | capacity, lockout | sounder load at -10 C |
| Damp heat and cycling | EN 60068-2-78: 40 C, 93% RH | -10 to +55 C cycling | charger, welds, connector |
| Panel UV and hail | ISO 4892-2 and IEC 61215 | 1,000 h and 25 mm hail | cable and junction |



## The evidence chain and the 90-day soak

The certification route is a chain of evidence, not a single certificate. It starts at cell level with the IEC 62133-1 cell certificate and the IEC 61951-2 performance data; moves to pack level with the pack IEC 62133-1 test and the pack datasheet; then to the alarm product with EN 14604 and EN 54-7; then to the radio with EN 54-25 and EN 300 220; and ends with the environmental and EMC tests on the complete product. Each stage is run with the pack at the condition that stage asks for.

The last link is the field soak: 90 days on a window or a roof edge with the alarm in normal service, logging pack voltage, charge current, alarm test events and low-battery warnings. The soak does not replace any standard test; it catches the failures that a laboratory cannot, such as a charger that never wakes on a cloudy morning, a panel that is shaded by a curtain at noon, or a connector that rises 50 mΩ in humid weather.

The table is the evidence chain, with the test house and the pack evidence each stage produces.


| Stage | Standard | Test house | Pack evidence |
| --- | --- | --- | --- |
| Cell safety | IEC 62133-1 cell | cell maker | cell certificate |
| Cell performance | IEC 61951-2 | cell maker | capacity, retention, charge acceptance |
| Pack safety | IEC 62133-1 pack | pack maker or lab | pack test report |
| Alarm product | EN 14604 | alarm test house | alarm duration, low battery |
| Detector | EN 54-7 | alarm test house | brown-out margin |
| Radio | EN 54-25, EN 300 220 | radio test house | power, frequency at extremes |
| EMC and environment | EN 50130-4, EN 14604 | EMC test house | ESD and climate with the pack |
| Field soak | internal | site | 90 days, log every event |

## Syndication and live links

- Canonical Ueeshop article: https://weijiangpower.com/news/testing-certifying-nimh-packs-solar-wireless-smoke-alarms-en-14604-en-54-7-en-54-25-en-300-220-iec-62133-1-iec-61951-2
- GitHub note: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH67-S10C.md
- Series index: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH67-INDEX.md
- LinkedIn company page: https://www.linkedin.com/company/weijiang-power
- Facebook brand page: https://www.facebook.com/profile.php?id=61593945272969
- WhatsApp channel: https://whatsapp.com/channel/0029Vb9GVbiADTO7kZ926F3e

All currents, energies and runtimes are design values. Verify the actual standby current, chamber pulse, siren and strobe currents and local winter solar yield before production.

