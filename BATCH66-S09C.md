# Testing and Certifying NiMH Packs for Solar Wireless PIR Alarms: EN 50131-2-2, EN 300 220, RED, IEC 62133-1 and the Long-Standby Life Test

**Series:** Solar Wireless PIR Alarm NiMH Power · S09C · C · Test and certification  
**Canonical:** https://weijiangpower.com/news/testing-certifying-nimh-packs-solar-wireless-pir-alarms-en-50131-2-2-en-300-220-red-iec-62133-1-long-standby-life-test  
**Publisher:** Weijiang Power (Huizhou Shenzhou Super Power Technology)  
**Scope:** NiMH cells and packs. Lithium is mentioned only as a boundary, not as a product claim.

A wireless PIR alarm is a security detector first, a radio second and a battery third - and the three sets of rules do not overlap. If the product is sold as an intrusion detector it is tested to EN 50131-2-2 for the PIR performance and to EN 50131-1 for the system; the 868 MHz link is tested to EN 300 220 under the RED; and the pack is tested to IEC 62133-1 with performance to IEC 61951-2. A driveway alarm sold as a convenience product may skip the intrusion standards, but the radio and battery rules still apply.

This is the testing and certification paper of the solar wireless PIR alarm series. It lays out the document map, the EN 50131-2-2 detector tests and what they mean for the power budget, the 868 MHz and RED route, the battery safety and performance tests that matter for a standby-dominated pack, the outdoor environment tests, and the 90-day long-standby soak that proves the product's central claim.


## Key facts at a glance

The standards and test items that apply to a 868 MHz battery PIR detector or driveway alarm node with a 3.6 V 3S NiMH pack, sold in the EU and the UK. Editions are those current at the end of 2026; confirm with the notified body before a submission.

- Detector performance: EN 50131-2-2 is the PIR detector standard: detection range and walk test, masking and tamper, immunity to false alarm sources, and the environmental classes of EN 50130-5, in grades 1-4.
- System and environment: EN 50131-1 for the system grade, EN 50130-4 for EMC immunity of alarm systems and EN 50130-5 for environmental classes I-IV (class III outdoor sheltered, class IV outdoor general).
- Radio: RED 2014/53/EU with EN 300 220 for the 868 MHz sub-GHz link, EN 301 489-1 and -3 for EMC, and EN 62479 or EN 62311 for RF exposure at 25 mW ERP.
- Duty cycle: 868.0-868.6 MHz is limited to 25 mW ERP and 1% duty cycle; 868.7-869.2 MHz to 0.1%; the alarm's three 40 ms packets per event are well inside the limit at normal trigger rates.
- Battery safety: IEC 62133-1:2026 for the 3S pack: overcharge, external short, forced discharge, impact, vibration, thermal abuse, and pack protection and marking checks.
- Battery performance: IEC 61951-2:2017+A1:2022 for capacity, 28-day retention, high-rate discharge and cycle life; the self-discharge screen is the key number for a standby load.
- Ingress and environment: IP65 to IEC 60529 for the outdoor detector, EN 50130-5 class IV, and damp-heat and thermal-shock tests for the pack in the enclosure.
- NiMH boundary: the pack is a component; the EN 50131-1 file has to cover the battery and its charger. Sealed NiMH is Class 9 for sea under UN 3496 and not restricted by air under IATA A199; a Li-ion alternative would add IEC 62133-2 and UN 38.3.


## The document map for a wireless PIR alarm

There are three streams and they come from different places. The detection stream - EN 50131-2-2, EN 50131-1, EN 50130-4, EN 50130-5 - belongs to the detector OEM and a security test laboratory; it covers how far the detector sees, how it behaves with a masking object, how it resists false alarms from sunlight, heaters and radio, and how it survives the environment. The radio stream - EN 300 220, EN 301 489-1/-3, EN 62479 - belongs to the radio laboratory. The battery stream - IEC 62133-1, IEC 61951-2, UN 3496 - belongs to the pack or cell maker.

A warning about scope: EN 50131-2-2 applies when the product is marketed as an intrusion detector for a security system. A driveway alarm or a garden chime is a convenience product and can be sold with CE for the RED alone; but many distributors in Europe will not list a battery PIR product without an EN 50131-2-2 report, and many tender specs require grade 2. The decision is commercial, but the test plan should be written for the stricter path.

The battery documents are needed on either path. The pack report names the cell, the construction, the PTC, the thermal cutout and the NTC; the cell datasheet gives the IEC 61951-2 numbers; the transport statement gives UN 3496 for sea and IATA A199 for air. A pack supplier can deliver all three, and the OEM combines them with the detector and radio reports in the technical file.


| Stream | Standard | Issuer | Covers |
| --- | --- | --- | --- |
| Detection | EN 50131-2-2 | security test laboratory | range, walk test, masking, false alarm |
| System | EN 50131-1 | certification body | grade and system functions |
| EMC immunity | EN 50130-4 | test laboratory | alarm system immunity |
| Environment | EN 50130-5 | test laboratory | class III or IV |
| Radio | EN 300 220, EN 301 489-3 | radio laboratory | 868 MHz SRD and EMC |
| Exposure | EN 62479 or EN 62311 | test laboratory | 25 mW ERP, low power |
| Battery safety | IEC 62133-1:2026 | battery laboratory | pack abuse and protection |
| Battery performance | IEC 61951-2:2017+A1:2022 | cell datasheet, pack check | capacity, retention, cycles |
| Transport | UN 3496, IATA A199 | manufacturer statement | sea Class 9, air not restricted |



## Intrusion detection: EN 50131-2-2 and the PIR tests

EN 50131-2-2 is the PIR detector standard. It defines the detection range and the walk test: a person-sized target moving across the zones at a defined speed must be detected at the maximum range, at the edges, and at the near range. It defines the masking test: a cover or a spray on the window must produce a tamper or a supervision signal. It defines the immunity tests: sunlight, a heater switching, fluorescent light, radio interference and the discharge of an ESD gun must not cause a persistent alarm state. And it defines the environmental classes by reference to EN 50130-5.

The detector tests interact with the power budget because they are run on the battery or at the extremes of its voltage. A detector that passes the walk test at 4.2 V and fails at 3.3 V has a PIR bias that depends on the supply; the design must have a stable reference so that the sensitivity is the same at 4.2 V, 3.6 V and 3.3 V. The grading also matters: grade 2 allows a lower sensitivity than grade 3; a grade 2 detector with a 10-15 m range uses less PIR current than a grade 3 long-range one, and that is the grade most driveway and perimeter products are tested to.

The tamper and masking functions are where the battery is affected again. A cover tamper is a switch on the housing; a masking detector is an infrared proximity or a signal-processing check on the PIR window. A detector that checks the window constantly draws milliamps and would defeat the whole low-power design; the standard practice is to check on a wake-up, on an event or at a heartbeat. The test report should say when the masking check runs, because the buyer will ask how a masked detector reports if it never wakes.


| Test | EN 50131-2-2 area | Condition | Pass criterion |
| --- | --- | --- | --- |
| Walk test, max range | detection range | human target across zones | detect at declared range |
| Walk test, edges | zone coverage | low and high paths | detect at the edges |
| Masking test | tamper | cover or spray on window | tamper or supervision signal |
| Sunlight immunity | false alarm | simulated sun, 5,000-12,000 lx | no persistent alarm |
| Radio interference | immunity | 10 V/m field | no persistent alarm |
| ESD | immunity | 8 kV contact on housing | no persistent alarm, no damage |
| Temperature | EN 50130-5 | class III or IV | no false alarm at extremes |



## Radio: EN 300 220, the RED and the duty cycle

The 868 MHz transmitter is a short-range device under the RED. EN 300 220-2 sets the transmitter parameters and the sub-band duty cycle: 868.0-868.6 MHz, 25 mW ERP, 1%; 868.7-869.2 MHz, 25 mW ERP, 0.1%; 869.4-869.65 MHz, 500 mW ERP, 10%. A PIR node transmits three 40 ms packets per event; the 1% rule allows 864 ms per minute, so a quiet node is far below the limit, and a busy node with a 1-minute heartbeat is still only 57.6 s a day, 0.07%. The duty-cycle compliance is monitored by the transmitter's firmware, not by the antenna.

EN 301 489-1 and EN 301 489-3 cover EMC for the 868 MHz equipment: radiated emission, immunity to ESD and RF fields. A 25 mW transmitter in a plastic box on a fence post has an easy emission test; the immunity test at 10 V/m 80 MHz-1 GHz is the one that can make the PIR front end false-alarm. The fix is a comparator window with a time constant that rejects the 1 kHz modulation of the test field, and a clean ground separation between the PIR input and the radio.

Exposure is simple. 25 mW ERP at 20 cm gives a power density far below the limit; EN 62479 or EN 62311 is a short report. The receiver's sensitivity is not regulated but is the energy story from the load-profile paper: a receiver that hears the hub's acknowledgement on the first try avoids retries and saves energy. An antenna that is vertical, clear of the battery and at least 3-5 cm from the ground plane is worth 3-6 dB and is the cheapest upgrade in the product.


| Regulation | Standard | Limit or level | Typical result |
| --- | --- | --- | --- |
| 868 MHz, 868.0-868.6 | EN 300 220-2 | 25 mW ERP, 1 % duty | pass with firmware monitor |
| 868 MHz, 868.7-869.2 | EN 300 220-2 | 25 mW ERP, 0.1 % duty | used for low-duty sensors |
| Radiated emission | EN 301 489-1 | Class B / general | pass |
| ESD and RF immunity | EN 301 489-3 | 8 kV, 10 V/m | pass with PIR filter |
| RF exposure | EN 62479 | 25 mW ERP at 20 cm | low power route |
| Antenna | internal | vertical, 3-5 cm clear | 3-6 dB link margin |



## Battery safety: IEC 62133-1:2026

IEC 62133-1 applies to a 3S AA or 18650 pack as it does to any nickel pack, with the simplicity that a small, low-rate pack brings. The cell tests - overcharge, forced discharge, external short, impact, vibration, thermal abuse - are run on the cell; the pack tests confirm that the PTC, the thermal cutout, the NTC and the connector are present and rated for the string and that the marking is correct. For a 2 Ah 3S pack the external short current is limited by the 110-150 mOhm string and the PTC, and the energy available is small; the tests pass comfortably for a matched pack.

The one doorbell-like issue is the charged state. A PIR pack sits at full charge for months in the sun, at 40-50 C in a hot enclosure; that is the worst case for the thermal-abuse margin and the cell's calendar life. The pack's overcharge test at the charger's maximum current is the case that matters, because the charger is a 0.5-1 W panel with a clamp and a timer. The report should state the charger's maximum current and voltage, and the pack's thermal cutout rating must be below the cell's vent temperature with margin.

The pack marking carries the charge window. The label reads the chemistry, voltage, capacity, date code, the 0-45 C charge limit and the cell orientation. A pack with only 3.6 V 2000 mAh printed on it is not compliant; a buyer's incoming inspection will look for the charge window because it is the failure mode that ends a solar PIR product's life in the second winter.


| Test | Level | Condition | Pass criterion |
| --- | --- | --- | --- |
| Overcharge | pack | 145 % of rated capacity at charger max current | no fire, no venting, no leakage |
| External short | pack | low resistance at terminals | PTC limits, no fire |
| Forced discharge | cell | reversed cell in the 3S string | no fire, no rupture |
| Vibration | cell and pack | 10-55 Hz, 3 axes | no leakage, no loss of contact |
| Thermal abuse | cell | ramp to 130 C | no fire, no explosion |
| Impact | cell | 9 kg mass drop | no fire, no explosion |
| Protection check | pack | PTC, cutout, NTC, connector | rated and present |
| Marking | pack | chemistry, voltage, capacity, date, 0-45 C | legible and durable |



## Performance: IEC 61951-2 and the self-discharge screen

IEC 61951-2:2017+A1:2022 is the performance standard: 0.2C capacity to 1.0 V per cell at 20 C, 28-day charge retention at 20 C, high-rate discharge at 1C, 2C and 5C, cycle life at defined rates, and internal resistance at 1 kHz. For a PIR node the relevant numbers are the 28-day retention and the low-rate capacity: the load is 10 microamps and a few tens of milliamps for 40 ms, so the cell never sees a high rate, and what it does for months is sit at full charge and leak.

The self-discharge screen is therefore the test that a careful buyer will ask for beyond the standard datasheet: charge the pack, store it at 20 C and at 45 C, measure the open-circuit voltage and the 0.2C capacity after 28 days, 3 months and 6 months. A good LSD cell holds 85-90% at 28 days, 75-80% at 3 months and 65-75% at 6 months at 20 C; at 45 C the numbers are 10-15 points lower. A standard cell will be 80-85% at 28 days and 50-60% at 6 months; if the datasheet does not distinguish the two, the buyer should ask.

The pack verification adds the string-level checks: the three cells matched within 3% capacity, the pack capacity at 0.2C within 3-5% of three times the cell minimum, the open-circuit voltage spread under 10 mV after a full charge and 2 h rest, and the internal resistance from the 1 kHz measurement and the 1C pulse. These are the numbers printed on the pack datasheet and compared with the incoming inspection of the first production lot.


| Test | IEC 61951-2 condition | LSD AA typical | Standard AA typical | PIR meaning |
| --- | --- | --- | --- | --- |
| Capacity, 0.2C | 20 C, 1.0 V per cell | 1900-2000 mAh | 2400-2500 mAh | baseline, secondary |
| Retention, 28 days | 20 C | 85-90 % | 80-85 % | primary |
| Retention, 6 months | 20 C | 65-75 % | 50-60 % | field life |
| Retention, 28 days, 45 C | elevated | 70-75 % | 55-65 % | hot enclosure |
| High-rate, 1C | to 1.0 V per cell | 90-95 % | 90-95 % | transmit pulse |
| Internal resistance | 1 kHz AC | 25-35 mOhm | 25-35 mOhm | pulse sag |
| Cycle life | 0.5C, 100 % depth | 500-1000 | 500-1000 | shallow cycling life |



## Environment: EN 50130-5 class IV and IP65

EN 50130-5 defines the environmental classes for alarm equipment: class I indoor, class II indoor general, class III outdoor sheltered, class IV outdoor general. A PIR node on a fence post or a driveway pillar is class IV: -25 C to +60 C or wider, rain, snow, dust, solar radiation. The test is a sequence of cold, dry heat, damp heat, low-temperature soak, temperature change and water tests, followed by functional checks of the detector. The class is quoted in the datasheet as class IV, and the buyer will compare it with the installation instruction that says outdoor.

IP65 to IEC 60529 is the ingress claim: dust-tight and protected against water jets from a 6.3 mm nozzle at 12.5 litres a minute for at least three minutes. A PIR window is the weak point - it is an infrared-transparent plastic that is thinner and softer than the housing - so the seal around the window, not only the lid gasket, is what passes the test. A Fresnel lens that is clipped, glued or ultrasonically welded with a gasket behind it is the normal construction; a lens that simply snaps in without a seal will fail.

Condensation is again the hidden problem. An outdoor detector cycles through dew point every night; a sealed box without a breather tends to accumulate water on the inside of the lens and on the pack terminals. The 10-cycle damp heat test to IEC 60068-2-30 plus a breather membrane and a desiccant pack is the combination that passes. The pack is checked visually for corrosion on the welds and the connector; a thermistor bond that has peeled off gives wrong charge temperature and is a common finding.


| Test | Standard | Condition | Pass criterion |
| --- | --- | --- | --- |
| Cold | EN 50130-5 class IV | -25 C or lower | detect and transmit |
| Dry heat | EN 50130-5 class IV | +60 C or higher | no false alarm |
| Temperature change | EN 50130-5 | -25 to +60 C | no condensation damage |
| Damp heat cyclic | IEC 60068-2-30 | 10 cycles, 25-55 C, 95 % RH | function, lens clear |
| Water jets | IEC 60529 IPX5 | 6.3 mm, 12.5 L/min, 3 min | no harmful ingress |
| Dust | IEC 60529 IP6X | talc chamber | dust-tight |
| Thermal shock, pack | IEC 60068-2-14 | -20 to +60 C, 20 cycles | no cracking, no weld failure |



## Long-standby validation: the 90-day soak and cold start

The central claim of a solar PIR alarm is that it runs for years on a small pack. The test that supports it is a 90-day soak: the node on a bench or a roof, its 0.5 W panel connected, its pack at 2.0 Ah LSD, logging the open-circuit voltage, the pack temperature, the solar harvest, the number of triggers and the state of charge, once an hour. The soak is run in the worst season available - starting in late autumn is best - because the question is not whether it balances in June but whether the pack recovers from December.

The pass criteria are: the pack does not fall below 30% state of charge on a normal run of cloudy days; the daily harvest in December at the mounting position exceeds the daily loss; and after 90 days the 0.2C capacity is within 5% of the beginning of the test. A fail on capacity points to overcharge, a hot enclosure or a charger with no termination; a fail on state of charge points to a panel too small or a self-discharge too high for the mounting. Both are design findings, not test noise.

The cold-start test closes the plan. The pack is soaked at -20 C for 16 hours at 20% state of charge, and the node is triggered ten times in an hour; every event must transmit and the pack voltage must be logged during the pulse. Then the pack is returned to 25 C and its voltage recovery is checked for a low-battery false alarm. A node that fails this test will fail in its first January, and no amount of capacity in the datasheet will hide it.


| Test | Method | Duration | Criterion |
| --- | --- | --- | --- |
| 90-day soak | roof or bench, panel connected, logged hourly | 90 days from autumn | SOC above 30 %, recovers |
| December harvest | panel at mounting, logged | the soak period | daily harvest above daily loss |
| Post-soak capacity | 0.2C discharge | one test | within 5 % of initial |
| Cold start | -20 C, 16 h, 20 % SOC, 10 triggers | one hour | all transmit, sag logged |
| Cold recovery | return to 25 C, rest 2 h | 2 h | no low-battery false alarm |
| Retention check | 28 days at 20 C after soak | 28 days | 80 % or better |



## What a type test does not prove

A type test proves that one node, in one laboratory, on one day, met a clause. It does not prove that the production pack has the same LSD cell, the same weld schedule and the same thermistor bond. For a PIR node the production risk is quietly different: the self-discharge of the cell is not measured on the line, and a batch of standard cells delivered in place of LSD cells looks identical and works for a month. The purchase specification should require the cell part number on the pack label, a retention sample per lot, and an incoming check of open-circuit voltage after storage.

The second gap is the site. A fence post under a tree, a panel facing north, a dark winter, a 1-minute heartbeat, a Wi-Fi camera node - none of that is in the type test, and all of it is in the load-profile paper. The installation instructions, the panel mounting guide and the app's battery advice are part of the compliance story because they define the use the standard assumes. A detector that is installed on the shaded side of a fence and dies in February is not unsafe, but it is a returned product.

The honest claim is: an 868 MHz PIR node with a 3S LSD NiMH pack, tested to IEC 62133-1:2026 and supported by an IEC 61951-2 datasheet with a retention screen, an EN 300 220 radio report and - where sold as an intrusion detector - an EN 50131-2-2 report at grade 2, class IV, IP65, with a 90-day autumn soak and a -20 C cold-start test. Sealed NiMH is Class 9 for sea under UN 3496 and not restricted by air under IATA A199. A supplier who can put those documents and a 5-8 year cell supply commitment in front of the OEM is the one who gets the design-in.


| Gap | What the test covers | What it does not | Mitigation |
| --- | --- | --- | --- |
| Production | one LSD pack | standard cells in an LSD order | cell part number on label, retention sample |
| Site | roof or bench | shaded fence, north-facing panel | installation guide |
| Heartbeat | 6 h in the soak | 1-minute user setting | app energy advice |
| Temperature | -25 to +60 C chamber | 45-50 C sunlit box for months | white enclosure, breather |
| Storage | new pack | a pack on a shelf for a year | charge before install |
| Transport | UN 3496, IATA A199 | mislabelled cartons | transport statement and labels |

## Syndication and live links

- Canonical Ueeshop article: https://weijiangpower.com/news/testing-certifying-nimh-packs-solar-wireless-pir-alarms-en-50131-2-2-en-300-220-red-iec-62133-1-long-standby-life-test
- GitHub note: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH66-S09C.md
- Series index: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH66-INDEX.md
- LinkedIn company page: https://www.linkedin.com/company/weijiang-power
- Facebook brand page: https://www.facebook.com/profile.php?id=61593945272969
- WhatsApp channel: https://whatsapp.com/channel/0029Vb9GVbiADTO7kZ926F3e

All currents, energies and runtimes are design values. Verify the actual sleep current, transmit burst length, supervision interval and local winter solar yield before production.

