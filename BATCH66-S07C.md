# Testing and Certifying NiMH Packs for Solar Wireless Video Doorbells: IEC 62133-1, IEC 61951-2, EN 62368-1, RED, EN 300 328, IP65 and Cycle Life

**Series:** Solar Wireless Video Doorbell NiMH Power · S07C · C · Test and certification  
**Canonical:** https://weijiangpower.com/news/testing-certifying-nimh-packs-solar-wireless-video-doorbells-iec-62133-1-iec-61951-2-en-62368-1-red-en-300-328-ip65-cycle-life  
**Publisher:** Weijiang Power (Huizhou Shenzhou Super Power Technology)  
**Scope:** NiMH cells and packs. Lithium is mentioned only as a boundary, not as a product claim.

A wireless video doorbell lives at the intersection of three regulations: the radio directive, the product safety directive and the battery regulation. It transmits on 2.4 GHz, it has a camera and a battery in a sealed enclosure on an exterior wall, and it is shipped with a solar panel and a chime. A certificate pack that covers only the battery will not get it through customs or onto a retailer's shelf.

This is the testing and certification paper of the solar wireless video doorbell series. It lays out the document map, then the battery tests under IEC 62133-1:2026 and IEC 61951-2:2017+A1:2022, the product safety route through EN 62368-1, the radio route through the RED with EN 300 328, the IP65 and RF exposure evidence, and a cycle and field-soak plan that supports the claims in the datasheet.


## Key facts at a glance

The standards and test items that apply to a 2.4 GHz Wi-Fi video doorbell with a 3S or 4S NiMH pack, sold in the EU and the UK. Editions are those current at the end of 2026; confirm with the notified body before a submission.

- Radio: RED 2014/53/EU is the route to CE for a Wi-Fi doorbell, with EN 300 328 for the 2.4 GHz wideband transmitter, EN 301 489-1 and -17 for EMC, EN 62311 for RF exposure and EN 62479 where the power is below 20 mW.
- Product safety: EN 62368-1:2020+A11:2020 covers the audio-visual and information equipment, the charger input and the battery as a component under fault conditions, including a single fault on the battery circuit.
- Battery safety: IEC 62133-1:2026 is the nickel system standard for cells and packs: overcharge, forced discharge, external short, impact, vibration, thermal abuse and incorrect installation for cells, plus protection and marking checks for packs.
- Battery performance: IEC 61951-2:2017 with A1:2022 sets the 0.2C capacity, 28-day charge retention, cycle life and high-rate discharge tests that a doorbell pack datasheet must quote.
- Ingress: IEC 60529 IP65 for the doorbell body, IP44 or better for the chime, and an IK08 impact test to IEC 62262 if the unit is mounted at hand height on a public wall.
- Chemical and battery compliance: RoHS 2011/65/EU, REACH SVHC, the EU Battery Regulation 2023/1542 and the PPWR 2025/40 packaging file; the carbon and labelling duties of 2023/1542 are phased and should be checked against the shipment date.
- The pack test report is not a system test report: IEC 62133-1 covers the pack as a component; the doorbell's fault analysis under EN 62368-1 has to show that the pack, the charger and the enclosure together meet the single-fault rule.
- NiMH boundary: a doorbell with a Li-ion cell needs IEC 62133-2 and UN 38.3 plus Class 9 air shipping documentation; sealed NiMH is Class 9 for sea under UN 3496 and not restricted by air under IATA A199, which is why the NiMH route ships more simply.


## The document map for a Wi-Fi doorbell

There are four evidence streams: radio, product safety, battery, and environment and substance compliance. The radio stream proves that the Wi-Fi and chime transmitters meet the spectrum and EMC rules. The safety stream proves that the mains-powered chime and the doorbell enclosure are safe in normal use and in a fault. The battery stream proves the pack is safe and performs as stated. The compliance stream proves the materials and the packaging are legal in Europe and the UK.

The documents come from different issuers: a notified body or an accredited test house for EN 300 328 and EN 62311, a safety laboratory for EN 62368-1, a battery laboratory for IEC 62133-1 and IEC 61951-2, and the manufacturer for the declarations, the technical file, the MSDS and the transport statement. A doorbell OEM usually owns the system file and buys the pack report from the battery maker; the OEM needs to check that the pack report names the exact cell, the exact construction and the exact protection devices it is buying.

The timelines are not the same. Radio and EMC tests take three to six weeks; EN 62368-1 with a battery assessment, four to eight weeks; IEC 62133-1, six to ten weeks for a new pack; IP65, one week. Batch testing of the production pack for capacity and visual inspection is a separate routine and should be specified in the purchase contract, not assumed from the type test.


| Stream | Standard | Issuer | What it covers |
| --- | --- | --- | --- |
| Radio spectrum | EN 300 328 V2.2.2 | test laboratory | 2.4 GHz power, bandwidth, duty |
| Radio EMC | EN 301 489-1, EN 301 489-17 | test laboratory | emission, immunity, ESD |
| RF exposure | EN 62311, EN 62479 | test laboratory | 20 cm separation, low power |
| Product safety | EN 62368-1:2020+A11:2020 | safety laboratory | enclosure, charger, battery fault |
| Battery safety | IEC 62133-1:2026 | battery laboratory | cell and pack abuse |
| Battery performance | IEC 61951-2:2017+A1:2022 | battery laboratory | capacity, retention, cycle life |
| Ingress and impact | IEC 60529, IEC 62262 | test laboratory | IP65, IK08 |
| Substances | RoHS, REACH, Battery Reg 2023/1542 | supplier declarations | materials, labels, EPR |



## Battery safety under IEC 62133-1:2026

IEC 62133-1 is the safety standard for nickel cells and packs. For cells it requires overcharge at a defined current and time, forced discharge with a reversed cell, external short circuit at low resistance, impact, vibration, thermal abuse in a ramp oven, and a test of the cell's behaviour when installed with the wrong polarity. For packs it adds checks that the cells are matched, that the protection is present and rated for the pack, and that the marking and instructions are correct.

The test items are the same for a doorbell pack as for an industrial pack, but the questions the laboratory asks are doorbell-specific: the pack is small, it is charged from a 2-4 W panel through a charger on the same board, and it has a PTC and an NTC. The laboratory will want the charger's maximum current and voltage, the PTC hold and trip current, the thermal fuse rating, the cell and pack drawings and the construction photos. A pack with an unmatched cell grading or a missing thermal fuse will be returned for redesign.

The 2026 edition aligns the nickel standard with the safety philosophy of IEC 62133-2: risk from reasonably foreseeable misuse, defined pass criteria (no fire, no explosion, no leakage beyond a limit), and more attention to the behaviour of small packs in portable equipment. It does not replace IEC 61951-2, which is the performance standard; a pack report should quote both: safety to IEC 62133-1 and performance to IEC 61951-2.


| Test | Standard | Condition | Pass criterion |
| --- | --- | --- | --- |
| Overcharge | IEC 62133-1:2026 | defined current, 7 h | no fire, no venting, no leakage |
| Forced discharge | IEC 62133-1:2026 | reversed cell in a string | no fire, no rupture |
| External short | IEC 62133-1:2026 | low resistance, 1 h | no fire, case below limit |
| Impact | IEC 62133-1:2026 | drop of a 9 kg mass | no fire, no explosion |
| Vibration | IEC 62133-1:2026 | 10-55 Hz, 3 axes | no leakage, no loss of function |
| Thermal abuse | IEC 62133-1:2026 | ramp to 130 C | no fire, no explosion |
| Pack protection | IEC 62133-1:2026 | PTC and cutout verified | rated for cell and charger |
| Marking | IEC 62133-1:2026 | polarity, date, caution | legible and durable |



## Performance under IEC 61951-2: standby is the test that matters

IEC 61951-2:2017 with amendment A1:2022 defines how a nickel-metal hydride cell is measured. The capacity test discharges at 0.2C to 1.0 V per cell at 20 C; the charge retention test charges fully, stores for 28 days at 20 C and measures the remaining capacity; the cycle life test cycles at defined rates and depth and reports the cycle number at 80% of rated capacity; and the high-rate discharge test measures the capacity at 1C, 2C and 5C.

A doorbell pack is a standby product: the same discharge is mostly self-discharge and a burst, so the 28-day retention figure and the low-rate capacity are the ones that describe field behaviour. A pack whose cell datasheet claims 2500 mAh at 0.2C and retains 85% after 28 days is worth more to a doorbell than a 2700 mAh cell that retains 70%. The laboratory report should state which cell and which charge procedure was used; the numbers do not transfer between cells.

The high-rate discharge test matters for the burst. A 5C discharge of a 2.5 Ah pack is 12.5 A, far beyond the 0.6 A Wi-Fi peak, so the cell passes easily; what the test does not capture is the behaviour at 0 C and at 20% state of charge, which is where the brown-out risk lives. That is why the field validation in the last sections includes a cold, low-battery burst test in addition to the standard report.


| Test | IEC 61951-2 condition | Typical LSD cell result | What it means for a doorbell |
| --- | --- | --- | --- |
| Capacity at 0.2C | 20 C, 1.0 V cut-off per cell | 1900-2500 mAh | baseline runtime |
| Charge retention | 28 days at 20 C | 80-90 % | standby shelf life |
| Cycle life | 100% depth, 0.2C-0.5C | 500-1000 cycles | 5-8 years of daily shallow cycling |
| High-rate discharge | 1C-5C to 1.0 V per cell | 90-95 % of rated | supports 0.6 A bursts |
| Internal resistance | AC 1 kHz | 20-35 mOhm per cell | pulse sag budget |
| Charge retention at 45 C | 28 days at elevated | 65-80 % | door in direct sun |



## Product safety under EN 62368-1

EN 62368-1 is the safety standard for audio-visual, information and communication technology equipment. The doorbell itself is a battery-powered device with a limited energy source, so the main work is the enclosure, the battery circuit fault analysis and the interface with the mains-powered chime. The chime has a mains adapter, so it carries the mains-side tests: electric strength, creepage and clearance, and limited power source on the output.

The battery assessment is where the pack and the product meet. The standard asks what happens under a single fault - a shorted PTC, a failed charge switch, a reversed cell in service, a missing thermistor - and whether the enclosure contains the result. A sealed doorbell with a plastic housing rated to the glow-wire test and a fire-retardant pack sleeve passes comfortably; a design that relies on the charger's firmware alone to prevent overcharge does not, because firmware is not a protective device under the standard.

The charger also has to be treated as a limited power source. A 3 W solar panel is by nature a limited source, with a short-circuit current of a few hundred milliamps; the panel cables and connector into the doorbell must be rated for it and the maximum voltage must be below the 5 V class. If the doorbell can also be charged from a 5 V USB port, that port adds the USB-IF inrush and backfeed tests and the ESD requirement on the exposed connector.


| Clause area | What is checked | Evidence | Typical finding |
| --- | --- | --- | --- |
| Enclosure | flame rating, glow-wire, openings | material certificate, test | sleeve and housing to V-0 or V-1 |
| Battery circuit | single fault, short, reverse | fault analysis, test | PTC plus thermal fuse |
| Limited power source | panel and USB output | measurement | panel current limit documented |
| Mains chime | electric strength, creepage | test report | adapter must be a certified LPS |
| Temperature | housing and pack rise | thermal test | pack below 45 C in charge |
| Marking | rating, polarity, warnings | label drawing | date code and cell chemistry |



## Radio and exposure: RED, EN 300 328 and EN 62311

The Radio Equipment Directive 2014/53/EU applies to the Wi-Fi transmitter in the doorbell and the 433 or 868 MHz transmitter in the chime. For 2.4 GHz Wi-Fi the harmonised standard is EN 300 328; it covers transmitter power and power density, occupied bandwidth, duty cycle and adaptive frequency use, and the EMC standard is EN 301 489-1 with EN 301 489-17 for wideband data equipment. The chime, if it transmits on 868 MHz, is tested to EN 300 220.

The antenna is inside a metal doorbell housing and next to a battery, an image sensor and a solar panel lead. That is not an RF-friendly layout: the battery pack and the panel cable can detune the antenna and raise the spurious emission levels, so the radio test should be run on the final assembly, with the pack installed and the panel connected, not on an evaluation board. Retuning the antenna after the mould is opened is expensive; a pre-scan of the complete unit before the mould is cheap.

RF exposure is light for a doorbell because the user is more than 20 cm away in normal use, so EN 62311 evaluation or the EN 62479 low-power route is enough; a portable assessment is not needed. The ESD test on the doorbell button and the panel connector is the one that usually fails first: an 8 kV contact discharge to the button must not reset the SoC or corrupt the pack gauge. TVS diodes on the exposed lines and a care with the connector ground are the usual remedies.


| Regulation | Standard | Test | Typical requirement |
| --- | --- | --- | --- |
| RED Article 3.2 | EN 300 328 | 2.4 GHz transmitter | 100 mW EIRP, adaptive frequency |
| RED Article 3.1(b) | EN 301 489-1, -17 | EMC of wideband equipment | immunity 3-10 V/m, ESD 8 kV contact |
| RED Article 3.1(a) | EN 62311 or EN 62479 | RF exposure | 20 cm separation, low power |
| Chime transmitter | EN 300 220 | 868 MHz SRD | 25 mW ERP, duty cycle 1 % |
| FCC (US) | FCC Part 15.247 / 15.231 | 2.4 GHz, chime | if sold in the US |
| Safety of the adapter | EN 61558-2-16 or EN 62368-1 | mains chime | certified LPS adapter |



## Environmental evidence: IP65, condensation and cold

IP65 is the first test a doorbell datasheet claims and the first one a buyer will re-test. IEC 60529 test 6 for dust is dust-tight - a vacuum test after a dust chamber; test 5 for water is a 6.3 mm nozzle delivering 12.5 litres a minute at 30 kPa for at least three minutes at about 3 m. A doorbell with a gasket on the battery door, a sealed lens and a potted or conformally coated PCB can pass; a doorbell with a screw boss that pierces the gasket does not. IK08, the 5 J impact test, is worth adding if the unit is at hand height.

Condensation is the test that IP65 does not cover. A sealed unit that cools overnight inside a cold wall cavity draws moisture in through the panel connector and the button seal, and the moisture condenses on the camera lens and the pack terminals. The evidence for a buyer is a 10-cycle damp-heat or a thermal-shock sequence followed by a function test and a visual inspection of the pack, plus an optional breather vent. A 20-cycle temperature test from -20 C to +60 C at 95% humidity followed by 10 minutes of cold soak and a burst test is the standard validation for this class.

The cold test also validates the discharge claim. A pack is soaked at -20 C for 16 hours, then the doorbell is woken by a PIR trigger and must stream for 10 s and send the chime packet on the first attempt. The battery voltage is logged during the burst. This test finds the brown-out setting errors, weak welds and the wrong NTC placement long before a customer does.


| Test | Standard | Condition | Pass criterion |
| --- | --- | --- | --- |
| Dust | IEC 60529 IP6X | talc chamber, vacuum | no ingress |
| Water jets | IEC 60529 IPX5 | 6.3 mm nozzle, 12.5 L/min, 3 min | no harmful ingress |
| Impact | IEC 62262 IK08 | 5 J hammer, 5 positions | no safety or function failure |
| Damp heat cyclic | IEC 60068-2-30 | 10 cycles, 25-55 C, 95 % RH | function and lens clear |
| Thermal shock | IEC 60068-2-14 | -20 to +60 C, 20 cycles | no cracking, no leaks |
| Cold burst | internal | -20 C soak, 10 s stream | no reset, sag logged |
| Salt mist, optional | IEC 60068-2-52 | coastal sites | no corrosion on contacts |



## Cycle life, calendar ageing and the field-soak plan

A doorbell pack cycles shallowly: at 45 mAh a day on a 2.5 Ah pack, a full equivalent cycle takes 55 days, and even a heavy user completes fewer than ten full cycles a year, or the solar charger completes more, since it tops the pack up almost every sunny day. Shallow cycling at 10-30% depth is gentle to NiMH; what limits the calendar life is corrosion of the alloy, which roughly doubles every 10 C, and the overcharge the panel delivers after the pack is full.

The laboratory evidence should therefore include three lines: a cycle-life test at the depth the product will see - say 10% depth, 10,000 cycles - a calendar test at 45 C and 50% state of charge to show capacity after 3, 6 and 12 months, and a charge-acceptance test that mimics the panel: 10-40 mA pulses into a full pack at 45 C for 30 days to show the overcharge does not dry the cell. The last one is the one that catches a charger with no termination at all.

The field-soak plan that a buyer will ask for is 60-90 days on a real door in the target climate, with logging of the pack voltage, the state of charge, the number of events and the daily solar harvest. A soak in summer proves the overcharge design; a soak that starts in late autumn proves the winter sizing. After the soak, the pack is discharged at 0.2C and its capacity compared with the beginning of the test; a loss of more than 5% in 90 days indicates either overcharge or high temperature.


| Test | Method | Duration | Criterion |
| --- | --- | --- | --- |
| Shallow cycling | 10 % depth, 0.2C, 20 C | 10,000 cycles | 80 % of initial capacity |
| Calendar ageing | 45 C, 50 % SOC | 3, 6, 12 months | capacity and resistance trend |
| Overcharge soak | panel profile, 45 C | 30 days | no swelling, capacity within 5 % |
| Cold capacity | -20 C, 0.2C | one discharge | 65-75 % of 20 C capacity |
| Burst at -20 C, 15 % SOC | 600 mA, 10 s | one event | no reset, sag under limit |
| Field soak | real door, logged | 60-90 days | capacity loss under 5 %, no resets |
| Retention after soak | 28 days at 20 C | one test | 80 % or better |



## What a type test does not prove

A type test proves that one pack, in one laboratory, on one day, met a clause. It does not prove that the production pack has the same cell, the same weld schedule, the same PTC or the same NTC bond. That is why the purchase specification needs a routine test: capacity and open-circuit voltage on every pack, internal resistance on a sample per batch, and a visual check of the welds, the thermistor bond and the sleeve. A supplier who cannot show routine data is selling a type test, not a product.

The other gap is the installation. A doorbell on a north-facing door, a panel shaded by an awning, a user who opens live view ten times a day, or a pack left at 0% for three months - none of that is in a test report. The manual, the app's battery advice, and a panel orientation guide are part of the compliance story because they set the use that the standard assumes. A product that silently dies in December is not unsafe, but it is non-conforming in the buyer's eyes.

The honest claim is narrow: the doorbell has a RED declaration with EN 300 328 and EN 301 489 reports, an EN 62368-1 report covering the battery fault analysis, a pack tested to IEC 62133-1:2026 with performance to IEC 61951-2, an IP65 report and a 90-day field soak. Sealed NiMH is Class 9 for sea under UN 3496 and not restricted by air under IATA A199, so the pack ships with a transport statement rather than a UN 38.3 report. A supplier who puts those documents in the technical file before the purchase order is the one who survives the first audit.


| Gap | What the test covers | What it does not | Mitigation |
| --- | --- | --- | --- |
| Production | one sample | batch-to-batch variation | routine capacity and IR test |
| Charger in service | bench charger | panel profile over a year | overcharge soak |
| Installation | indoor bench | north-facing door, shade | sizing guide and app advice |
| User behaviour | typical use | live-view heavy user | app usage tips |
| Storage | fresh pack | three months at 0 % | storage instruction |
| Transport | UN 3496, IATA A199 | mislabelled cartons | transport statement and labels |

## Syndication and live links

- Canonical Ueeshop article: https://weijiangpower.com/news/testing-certifying-nimh-packs-solar-wireless-video-doorbells-iec-62133-1-iec-61951-2-en-62368-1-red-en-300-328-ip65-cycle-life
- GitHub note: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH66-S07C.md
- Series index: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH66-INDEX.md
- LinkedIn company page: https://www.linkedin.com/company/weijiang-power
- Facebook brand page: https://www.facebook.com/profile.php?id=61593945272969
- WhatsApp channel: https://whatsapp.com/channel/0029Vb9GVbiADTO7kZ926F3e

All currents, energies and runtimes are design values. Verify the actual wake duration, night IR duty, ring/chime relay current and local winter solar yield before production.

