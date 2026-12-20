# Testing and Certifying NiMH Packs for Solar Barrier Gates: EN 60335-2-103, EN 12453, EN 61000-6-2, IEC 62133-1, IEC 61951-2 and Cycle Durability

**Series:** Solar Barrier Gate NiMH Power · S08C · C · Test and certification  
**Canonical:** https://weijiangpower.com/news/testing-certifying-nimh-packs-solar-barrier-gates-en-60335-2-103-en-12453-en-61000-6-2-iec-62133-1-iec-61951-2-cycle-durability  
**Publisher:** Weijiang Power (Huizhou Shenzhou Super Power Technology)  
**Scope:** NiMH cells and packs. Lithium is mentioned only as a boundary, not as a product claim.

A barrier gate is a machine with a battery inside, and it is certified as a machine first. The drive that lifts a 6 m arm has to meet the entrapment and force limits of EN 12453 and the drive safety of EN 60335-2-103, the controller has to survive the industrial EMC environment of EN 61000-6-2, and the pack has to meet IEC 62133-1 with performance to IEC 61951-2. On top of that, the site wants a durability test that shows the gate lifts its arm 20,000 times without a battery fault.

This is the testing and certification paper of the solar barrier gate series. It lays out the four evidence streams, walks through the drive safety and EMC requirements, the battery safety and performance tests that apply to a 20S D or F string, the environmental tests for a cabinet-mounted pack, and a durability and field-soak plan that supports the datasheet claims.


## Key facts at a glance

The standards and test items that apply to a DC-motor vehicle barrier gate with a 12 V 10S or 24 V 20S NiMH pack, sold in the EU and the UK. Editions are those current at the end of 2026; confirm with the notified body before a submission.

- Drive safety: EN 60335-2-103 covers the safety of drives for gates, doors and windows, including the motor, the controller, the entrapment protection and the instructions for use.
- Safety in use: EN 12453:2017 and EN 12604:2017 set the force limits and the mechanical requirements for power-operated gates, with the safety distances and the closing-edge protection that the photocells and radar must provide.
- Industrial EMC: EN 61000-6-2 for immunity and EN 61000-6-4 for industrial emission apply to the gate in its installation, over and above the EN 55032 emission limits of the wireless modules.
- Battery safety: IEC 62133-1:2026 for the 20S pack: overcharge of the string as a pack, external short circuit, vibration and impact, thermal abuse, and the pack protection and marking checks.
- Battery performance: IEC 61951-2:2017+A1:2022 for the D or F cell: 0.2C capacity, 28-day retention, 1C-5C high-rate discharge, and cycle life; the 10 A inrush is a 1C event that the 5C test covers.
- Environment: IP54 to IP65 for the cabinet and controller, IEC 60068-2-30 damp heat and IEC 60068-2-14 thermal shock for the pack, and a cold inrush test at -20 C that no standard mandates but every buyer wants.
- Durability: a 20,000-cycle endurance test at the site duty, with a bus-voltage log and an end-of-test capacity measurement, is the evidence that the pack survives 5-8 years of gate service.
- NiMH boundary: the pack is a component under EN 60335-2-103; the gate's file must show that the battery fault analysis and the charger are covered. A LiFePO4 alternative would add IEC 62133-2, UN 38.3 and Class 9 air shipping, which is why many solar gate buyers stay with NiMH.


## The document map for a solar gate drive

Four streams: the machine safety of the gate drive, the industrial EMC, the battery, and the substance and transport compliance. The machine safety stream is owned by the gate OEM and covers the motor, the controller, the entrapment protection and the instructions; the EMC stream is shared between the drive and the radio module; the battery stream is the cell and pack laboratory; and compliance is declarations and transport documents. A pack supplier can deliver three of the four battery-related items - safety, performance, transport - and the OEM assembles the machine file.

The documents a European distributor will ask for are: the EN 60335-2-103 test report or an assessment based on the existing certification; the EN 12453 safety-in-use assessment including the force measurement at the closing edge; the EN 61000-6-2/-6-4 report; the IEC 62133-1 report naming the exact D or F cell and the pack construction; the IEC 61951-2 datasheet; the IP report; the UN 3496 transport statement; and the RoHS, REACH and Battery Regulation declarations. A file missing the force measurement or the battery fault analysis is the one that stalls at the importer.

Timelines: EN 60335-2-103 and EN 12453 assessments take four to eight weeks including the force tests; EMC, two to four weeks; a new 20S pack to IEC 62133-1, six to ten weeks; IEC 61951-2 on the cell is on the cell datasheet and a pack verification adds two to three weeks; IP one week. Durability testing is the long pole: 20,000 cycles at 30 s per cycle, run two shifts a day, is six to eight weeks of rig time.


| Stream | Standard | Issued by | Covers |
| --- | --- | --- | --- |
| Drive safety | EN 60335-2-103 | safety laboratory | motor, controller, entrapment, instructions |
| Safety in use | EN 12453:2017, EN 12604:2017 | test laboratory | force limits, closing edge, mechanics |
| EMC | EN 61000-6-2, EN 61000-6-4 | EMC laboratory | immunity and emission, industrial |
| Radio module | EN 300 220, EN 301 489-3 | module certificate | receiver and remote |
| Battery safety | IEC 62133-1:2026 | battery laboratory | pack abuse and protection |
| Battery performance | IEC 61951-2:2017+A1:2022 | cell datasheet and pack check | capacity, retention, high-rate, cycles |
| Ingress | IEC 60529 IP54/IP65 | test laboratory | cabinet and controller |
| Transport | UN 3496, IATA A199 | manufacturer statement | sea Class 9, air not restricted |



## Drive safety: EN 60335-2-103 and EN 12453

EN 60335-2-103 is the particular safety standard for drives for gates, doors and windows. It treats the drive as an appliance: the motor and its thermal protection, the controller and its enclosure, the supply connection and the instructions for installation, use and maintenance. The key clause for a battery gate is the behaviour under a stalled motor: the drive must limit the force or the time so that a person trapped by the arm is not injured, and the motor winding must not overheat and ignite the enclosure.

EN 12453:2017 is the safety-in-use standard for power-operated gates. It sets the maximum closing force at the edge - typically 140 N for a gate without a contact edge, lower with a contact edge or a presence sensor - and the test method for measuring it. A barrier arm closing on a vehicle or a person is exactly the case that EN 12453 covers: the arm must stop or reverse within a defined time when the photocell beam breaks or the radar detects presence, and the force must be limited if the safety device fails. EN 12604 covers the mechanical requirements: the balance of the arm, the manual release, the stops and the guard.

For a solar gate the battery is part of the force argument. The drive's force limit depends on the bus voltage: at 29 V the motor can deliver more torque than at 22 V, so the controller's current limit has to be set for the high end and checked at the low end. The test report should show the closing force measured at full charge, at 50%, and at the end-of-discharge voltage, and the response time of the photocell and radar at each. A gate that passes the force test only on a full pack is not certified in any meaningful sense.


| Requirement | Standard | Test | Typical limit |
| --- | --- | --- | --- |
| Closing force, no contact edge | EN 12453 | force gauge at edge | 140 N maximum |
| Closing force, with presence sensor | EN 12453 | force gauge | lower limits, defined |
| Stall protection | EN 60335-2-103 | stalled motor | no fire, winding below limit |
| Photocell response | EN 12453 | beam break during close | stop or reverse within 0.3-0.5 s |
| Manual release | EN 12604 | hand operation | operable with a defined force |
| Force at 3 pack states | EN 12453 | full, 50 %, EoD | same limit at all three |
| Instructions | EN 60335-2-103 | document review | installation, use, maintenance |



## Battery safety: IEC 62133-1:2026 for a 20S pack

IEC 62133-1 applies the same safety tests to a 20S gate pack as to a three-cell doorbell pack, with scale. The laboratory asks for the pack construction - 20 D or F cells, nickel strip, fuse, contactor, thermal cutout, NTC - the charger's maximum voltage and current, the panel's short-circuit current, and the controller's over-discharge behaviour. The cell level tests - overcharge, forced discharge, external short, impact, vibration, thermal abuse - are run on the cell, and the pack level tests cover the pack as delivered.

The overcharge test is the one that a gate pack has to be prepared for: a 20S string charged at the controller's full current to 145% of capacity. In a matched string the cells take the overcharge together and heat is spread; in an unmatched string the first cell to fill gets all the current, rises in temperature and vents. That is why the standard requires the pack to be built from matched cells and why the thermal cutout and pack NTC are part of the safety of the pack, not only of its performance. The external short circuit test at the pack terminals has to show that the 30 A fuse or the string's internal resistance limits the current before anything ignites.

The pack's marking and instructions are part of the test. The pack must carry the polarity, the voltage and capacity, the date code, the cell chemistry, the fuse rating and the caution about charging temperature. The instructions must state the 0-45 C charge window and the 72-77 C thermal cutout. A gate pack with a label that says only 24 V 10 Ah NiMH will be returned by a battery laboratory before any test begins.


| Test | Level | Condition | Pass criterion |
| --- | --- | --- | --- |
| Overcharge | pack | 145 % of rated capacity, defined current | no fire, no venting, no leakage |
| External short | pack | low resistance at terminals | fuse opens, no fire |
| Forced discharge | cell | reversed cell in the string | no fire, no rupture |
| Vibration | cell and pack | 10-55 Hz, 3 axes, 2 h | no leakage, no loss of function |
| Thermal abuse | cell | ramp to 130 C | no fire, no explosion |
| Impact | cell | 9 kg mass drop | no fire, no explosion |
| Protection check | pack | fuse, cutout, NTC | rated for the string and charger |
| Marking | pack | voltage, capacity, date, caution | legible and durable |



## Performance: IEC 61951-2 at the rates the gate actually sees

IEC 61951-2:2017+A1:2022 defines the capacity test at 0.2C to 1.0 V per cell, the 28-day charge retention, the high-rate discharge at 1C, 2C and 5C, the cycle life at defined rates, and the internal resistance at 1 kHz. A 10 Ah D cell at 0.2C is a 2 A discharge; the gate's 10 A inrush is a 1C event that the 5C test brackets, and the 2-3 A run is 0.2-0.3C, the capacity test itself. The cell datasheet numbers transfer to the gate as long as the string is matched and the temperature is at 20 C.

The tests the gate designer should add are the ones the standard does not cover: the inrush test at 1C on a cold, half-empty string, the 28-day retention at 45 C (a cabinet in a desert summer), and the sub-string voltage spread under charge and discharge. Those three define whether the 20S string will behave as the cell datasheet promises. A pack that passes IEC 61951-2 on a single cell but has 60 mV spread between sub-strings at the end of discharge is a pack that will reverse a cell in the second winter.

For the datasheet, the honest lines for a 20S D 10 Ah pack are: 24 V, 10 Ah, 240 Wh nominal, 0.2C capacity 9.5-10 Ah, 28-day retention 80-85%, 1C discharge to 20.0 V delivering at least 90% of rated capacity, 500-1000 cycles at 50-80% depth, internal resistance 195-290 mOhm at 20 C. Those are the figures a gate buyer can use in a sizing calculation, and they are the figures a good supplier can support with a report.


| Test | IEC 61951-2 condition | D cell typical | Gate meaning |
| --- | --- | --- | --- |
| Capacity, 0.2C | 20 C, 1.0 V per cell | 9500-10000 mAh | baseline runtime |
| Charge retention | 28 days at 20 C | 80-85 % | shelf and dark-period loss |
| High-rate, 1C | 10 A to 1.0 V per cell | 90-95 % of rated | inrush and run |
| High-rate, 5C | 50 A to 0.9 V per cell | 70-80 % of rated | margin for locked rotor |
| Cycle life | 0.2C-0.5C, 100 % depth | 500-1000 cycles | 5-8 years shallow gate cycling |
| Internal resistance | 1 kHz AC | 8-12 mOhm per cell | sag budget |
| Retention at 45 C | 28 days | 70-80 % | hot cabinet |



## EMC: motor noise, ESD and surge

A brushless gate motor with a PWM drive is an EMC source: the switching edges on the motor cables radiate and conduct, and the long cables from the cabinet to the column act as an antenna. Under EN 61000-6-4 the gate is tested for conducted and radiated emission; under EN 61000-6-2 for immunity to ESD, radiated RF, burst, surge and conducted disturbance. The radio receiver for the remote control is part of the same unit and must keep working in the burst test and the ESD test on the push button.

The failure modes are familiar: the controller resets when the motor starts (conducted noise on the 24 V bus), the loop detector drifts when the drive switches (ground bounce), the radio misses the remote command during a gate move (coupling into the antenna), and the pack voltage monitors false-trip on the burst. The fixes are at the design level: twisted motor cables or screened cable, an X and Y capacitor at the drive output, a common-mode choke on the DC input, a separate analogue ground for the loop detector, and a ferrite on the radio antenna lead. None of these are optional on a gate that has to pass EN 61000-6-2.

Surge and ESD are the tests a solar gate fails most. A lightning strike on the panel or the mains adapter couples a 1-2 kV surge onto the DC bus; the panel leads should have a surge protective device at the cabinet entry, and the controller input a TVS clamp. The push button and the loop cables are long external wires and catch ESD; 8 kV contact on the button must not reset the controller or corrupt the pack monitor. A gate in a coastal installation adds salt mist and a higher leakage path, so conformal coating on the controller is part of the build.


| Test | Standard | Level | Typical weak point |
| --- | --- | --- | --- |
| Radiated emission | EN 61000-6-4 | Class A industrial | motor cables, PWM edges |
| Conducted emission | EN 61000-6-4 | DC power port | drive input filter |
| ESD | EN 61000-6-2 | 8 kV contact, 15 kV air | push button and loop cable |
| Burst | EN 61000-6-2 | 2 kV power, 1 kV signal | controller ground |
| Surge | EN 61000-6-2 | 1-2 kV DC port | panel lead entry, TVS |
| Radiated RF immunity | EN 61000-6-2 | 10 V/m, 80 MHz-1 GHz | radio receiver and loop detector |
| Voltage dips | EN 61000-6-2 | not applicable, battery powered | inrush sag on the bus |



## Environmental: IP, condensation and thermal cycling

The gate cabinet is outdoors and the pack sits inside it. IP54 is the minimum for a cabinet with a vented door; IP65 is what a customer expects for the controller housing and the motor junction box. The test is IEC 60529: dust protection to IP5X or IP6X, water jets to IPX5 from a 6.3 mm nozzle at 12.5 litres per minute for at least three minutes. A cabinet with a bottom vent and a top vent behind a rain baffle passes IP54 but not IP65; if the datasheet claims IP65 the vents must be replaced by a louvred membrane or a filter that the test accepts.

Condensation inside the cabinet is more damaging than rain outside. The cabinet heats in the day and cools at night, and the pack, the steel tray and the controller are at dew point in the early morning. Ten cycles of IEC 60068-2-30, 25-55 C at 95% humidity, followed by a visual inspection of the pack, the welds and the terminals, is the test to run. A cabinet with a breather membrane, a desiccant pack, and the pack mounted above the floor passes; a sealed cabinet without a breather fails on the first cold morning.

Thermal shock and the cold inrush test close the environmental plan. IEC 60068-2-14, -20 C to +60 C, twenty cycles, with a function check after each, covers the pack and the controller. The cold inrush is the internal test that finds the design errors: soak the pack at -20 C for 16 hours at 20% state of charge, command an opening, log the bus minimum, and repeat at 50% and 100%. If the bus drops below the controller lockout at 20% SOC, the pack is undersized for the site whatever the datasheet says.


| Test | Standard | Condition | Pass criterion |
| --- | --- | --- | --- |
| Dust and water jets | IEC 60529 IP65 | IP6X, IPX5, 3 min | no harmful ingress |
| Dust, vented cabinet | IEC 60529 IP54 | IP5X, IPX4 | no harmful ingress |
| Damp heat cyclic | IEC 60068-2-30 | 10 cycles, 25-55 C, 95 % RH | no condensation damage |
| Thermal shock | IEC 60068-2-14 | -20 to +60 C, 20 cycles | function, no cracking |
| Cold inrush | internal | -20 C, 20 % SOC, 10 A | bus above lockout |
| Hot soak | internal | 60 C cabinet, 8 h | charge and function OK |
| Salt mist, coastal | IEC 60068-2-52 | optional | no terminal corrosion |



## Durability: the 20,000-cycle test plan

A gate that runs 100 cycles a day, 300 days a year, runs 30,000 cycles a year and 150,000 in five years. A 20,000-cycle endurance test is therefore not a lifetime test, it is a design validation at about eight months of heavy service. The test runs on a rig at the site duty: 100 cycles a day equivalent, a 30 s cycle period, ambient 20 C for the first 10,000 and then a -10 C cold chamber for 5,000 and a 45 C chamber for 5,000 to cover the seasons. The bus voltage, the pack current and the pack temperature are logged for every cycle.

The pass criteria are: no failed cell, no weld fracture, no fuse operation, a bus minimum during the inrush that stays above the controller lockout throughout, an end-of-test 0.2C capacity of at least 85% of the initial value, and a pack resistance increase under 20%. If the test runs with a full charge every morning and a partial charge through the day, as the panel does, it also validates the overcharge and the shallow-cycling life at once. The capacity check is done after a full charge and a 2 h rest to avoid the surface-charge artefact of NiMH.

The field soak follows the rig. A 90-day log on a real gate in the target climate, with the same channels, confirms the panel and the load model: the pack should not fall below 30% SOC on a normal day, and should recover to full on the next sunny day. After 90 days the pack is removed and tested at 0.2C; a capacity loss over 5% indicates overcharge, excessive temperature, or a cell that is not matched. That data, alongside the IEC 62133-1 report and the IEC 61951-2 datasheet, is the evidence a buyer needs to approve a solar barrier gate.


| Test | Method | Duration | Criterion |
| --- | --- | --- | --- |
| Endurance, 20 C | 100 cycles/day equivalent, 30 s period | 10,000 cycles | no weld failure, bus OK |
| Endurance, -10 C | cold chamber, 50 cycles/day equivalent | 5,000 cycles | cold inrush above lockout |
| Endurance, 45 C | hot chamber, 50 cycles/day equivalent | 5,000 cycles | no overcharge damage |
| End of test capacity | 0.2C discharge to 1.0 V per cell | one test | at least 85 % of initial |
| End of test resistance | 1 kHz AC | one test | less than +20 % |
| Field soak | real gate, logged | 90 days | SOC above 30 %, recovers next sun |
| Post-soak capacity | 0.2C, after 90 days | one test | loss under 5 % |



## What a type test does not prove

A type test proves that one pack, on one rig, in one laboratory, met a clause. It does not prove that the production 20S string has the same matched cells, the same weld schedule, the same fuse and the same thermistor bond. In a 20-cell string that gap is a real risk, because one unmatched cell can reverse and vent in the field. The purchase specification should therefore require a routine test on every pack - open-circuit voltage, capacity on a sample per lot, and a visual inspection of every weld - plus an IEC 62133-1 report that names the exact cell and construction.

The second gap is installation and site. A cabinet in the shade, a panel of 100 W instead of 200 W, a controller with a 60 mA standby, a beacon left on all night, and a site with 300 cycles a day are all outside the type test. The manual, the sizing table and the commissioning sheet are part of the compliance story because they define the use the standard assumes. A gate that dies in its second winter is not unsafe, but it is a failed product in the buyer's eyes, and the solar system design is where the failure started.

The honest claim is: a 24 V 20S D or F string, capacity-matched within 2-3%, with a 30 A fuse, thermal cutout, NTC and sub-string monitoring, tested to IEC 62133-1:2026 and supported by an IEC 61951-2 cell datasheet, with 20,000 cycles of endurance data and a 90-day field soak. Sealed NiMH is Class 9 for sea under UN 3496 and not restricted by air under IATA A199, so the pack travels with a transport statement rather than a UN 38.3 report. A supplier who can put those documents in front of a gate OEM before the first order is the one who gets the design-in.


| Gap | What the test covers | What it does not | Mitigation |
| --- | --- | --- | --- |
| Production | one matched string | cell-to-cell spread in a lot | 100 % OCV, sample capacity per lot |
| Site design | rig at 20 C | 100 W panel, 300 cycles a day | sizing table and commissioning |
| Cold start | -10 C chamber | a real January morning at 20 % SOC | cold inrush test and SOC policy |
| Hot cabinet | 45 C chamber | 60 C in a steel box in the sun | ventilation and white door |
| Service | new pack | a replaced cell in year 4 | service instructions and cell supply |
| Transport | UN 3496, IATA A199 | mislabelled cartons | transport statement and labels |

## Syndication and live links

- Canonical Ueeshop article: https://weijiangpower.com/news/testing-certifying-nimh-packs-solar-barrier-gates-en-60335-2-103-en-12453-en-61000-6-2-iec-62133-1-iec-61951-2-cycle-durability
- GitHub note: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH66-S08C.md
- Series index: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH66-INDEX.md
- LinkedIn company page: https://www.linkedin.com/company/weijiang-power
- Facebook brand page: https://www.facebook.com/profile.php?id=61593945272969
- WhatsApp channel: https://whatsapp.com/channel/0029Vb9GVbiADTO7kZ926F3e

All currents, energies and runtimes are design values. Verify the actual motor inrush, gate travel time, loop-detector current and local winter solar yield before production.

