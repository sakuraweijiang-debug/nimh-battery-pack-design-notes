# Solar LPG and CO Gas Alarm Test and Certification Route: EN 50291-1, EN 50194-1, EN 50270 and the Battery Evidence They Ask For

**Series:** Solar LPG and CO Gas Alarm NiMH Power · S13C · C · Test and certification  
**Canonical:** https://weijiangpower.com/news/solar-lpg-co-gas-alarm-testing-certification-en-50291-en-50194  
**Publisher:** Weijiang Power (Huizhou Shenzhou Super Power Technology)  
**Scope:** NiMH cells and packs. Lithium is mentioned only as a boundary, not as a product claim.

Nobody certifies a gas alarm by testing the battery. They certify the alarm, and the battery only appears in the clauses where the power source changes the answer: alarm timing at the end of life, the low-battery warning, behaviour on a battery fault, and the sensor response with the heater duty-cycled rather than continuously hot. The battery witness tests come from a different standards family and a different test house, and the two chains of evidence have to point at the same pack.

This is the test and certification paper of the solar LPG and CO gas alarm series. It maps the standards, extracts the clauses that touch the power source, and sets out a test matrix that proves the same 3S NiMH pack at cell, pack and product level. The first two papers cover the load profile and the pack selection.


## Key facts at a glance

The table entries below are the standards and clauses commonly cited for domestic gas alarms and for NiMH packs, with typical test conditions. Exact editions and clause numbers should be confirmed against the latest published version when a submittal is prepared; the numbers here are illustrative of the test scope.

- Product standards: EN 50291-1:2018 for domestic CO alarms, EN 50194-1 for domestic combustible gas alarms, EN 50270 for EMC of gas detection apparatus and EN 50271 for software-controlled gas detection.
- EN 50291-1 timing: no alarm before 120 min at 30 ppm, alarm in 60-90 min at 50 ppm, in 10-40 min at 100 ppm, within 3 min at 300 ppm.
- EN 50194-1 works in percentages of LEL; propane and butane LEL is 1.8-2.1% by volume in air, so the alarm threshold is in the low tenths of a percent.
- Battery standards: IEC 62133-1:2026 for the safety of NiMH cells and packs, IEC 61951-2:2017+A1:2022 for performance of NiMH cells.
- Typical IEC 62133-1 NiMH sequence: charging at 0 °C and 45 °C, overcharge, forced discharge, external short circuit, crush, drop, thermal abuse and incorrect installation.
- Transport: nickel-metal hydride is UN 3496, packaged under IATA A199; UN 38.3 does not apply and quoting it for NiMH is a red flag.
- Environmental: EN 60068-2-1 cold, -2-2 dry heat, -2-14 temperature change, -2-30 damp heat cycling and -2-78 steady-state damp heat; IP65 for caravans and boats.
- A full submittal for one model of combination alarm runs 8-12 weeks of test time across two test houses, plus a 21-day soak on the final software build.


## The standards map: four families in one enclosure

A solar combination alarm is four products in one housing. It is a CO alarm, a combustible-gas alarm, a radio node and a battery system. Each has its own family of standards and, in Europe, its own test house: the gas performance goes to a notified body for EN 50291-1 and EN 50194-1, the EMC and radio to either the same body or a separate lab for EN 50270 and the EN 300 220 series, and the battery to a battery lab for IEC 62133-1 and IEC 61951-2.

The practical consequence is that the battery test plan has to be written before the enclosure is frozen. The pack's NTC is the sensor the charger reads in the EN 50291-1 low-battery clause and the same NTC that the IEC 62133-1 chamber tests will soak at 45 °C. The pack tabs that carry the 550 mA siren for ten minutes are the tabs the IEC 62133-1 short-circuit test will weld, and the fuse that trips at 2.2 A for two seconds is the same PTC that has to survive a 60 °C hold test.

The table is the high-level map: the standard, what it covers, and what it asks of the pack. Read it as the index to the sections that follow.


| Standard | Covers | What it asks of the pack |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E | N |  | 5 | 0 | 2 | 9 | 1 | - | 1 | : | 2 | 0 | 1 | 8 |
| C | O |  | a | l | a | r | m |  | p | e | r | f | o | r | m | a | n | c | e |
| s | u | s | t | a | i | n | e | d |  | s | i | r | e | n |  | a | t |  | e | n | d | - | o | f | - | l | i | f | e |  | c | a | p | a | c | i | t | y | , |  | l | o | w | - | b | a | t | t | e | r | y |  | w | a | r | n | i | n | g | , |  | f | a | u | l | t |  | b | e | h | a | v | i | o | u | r |



## EN 50291-1: what the CO standard asks of the power source

EN 50291-1 is written around the toxicology of CO, so its core test is a timing matrix: the alarm must not sound before 120 minutes at 30 ppm, must sound in 60-90 minutes at 50 ppm, in 10-40 minutes at 100 ppm and within 3 minutes at 300 ppm. The chambers are gassed to those concentrations and the product is run at the extremes of its declared supply voltage, which means the test house will run the timing matrix both at the nominal 3.6 V and at the lower limit the low-battery threshold allows.

The pack consequence is straightforward: the siren, the heater and the radio must all operate while the pack is at its lowest allowed voltage, and the low-battery warning must arrive before the timing matrix can no longer be met. A 3S NiMH string at 3.0 V under a 550 mA siren load is a different product from the same string at 4.0 V on the bench; the timing test must be run at the bottom, and the low-battery threshold must be set above that bottom.

The second clause that matters is the fault behaviour. EN 50291-1 requires the product to indicate a fault, not silently continue, when the sensor or the power source fails. For a rechargeable pack the natural fault modes are an open NTC, a charger that cannot reach full charge, and a cell that has gone high-resistance after a valve pulse. The firmware must see all three, and the fault flag must persist long enough to be read on the host's 868 MHz link or to show on the LED.


| EN 50291-1 aspect | Typical requirement | Pack implication | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T | i | m | i | n | g |  | a | t |  | 5 | 0 |  | p | p | m |
| a | l | a | r | m |  | i | n |  | 6 | 0 | - | 9 | 0 |  | m | i | n |
| s | i | r | e | n |  | a | n | d |  | h | e | a | t | e | r |  | a | t |  | 3 | . | 0 |  | V |  | e | n | d | - | o | f | - | d | i | s | c | h | a | r | g | e |
| g | a | s |  | c | h | a | m | b | e | r |  | r | u | n |  | a | t |  | l | o | w |  | v | o | l | t | a | g | e |



## EN 50194-1: proving a sensor that is only hot part of the time

EN 50194-1 picks the combustible channel out of the same enclosure. Its tests introduce a gas and air mixture at a stated concentration, record the time until the alarm, then remove the gas and record recovery. Because the standard works in percentages of the lower explosive limit, the calibration gas for propane or butane mixtures is set relative to an LEL of 1.8-2.1% by volume, which puts the alarm threshold in the low tenths of a percent.

For a continuously heated sensor the response test is a formality. For a pulsed sensor it is the whole design. A product that heats for 4 s out of every 30 s has a worst-case latency of 34 s before the film has even settled, and at the alarm threshold the film's resistance is still moving when the ADC reads it. The test plan has to sample the alarm times over several pulse phases, not one, and the firmware has to declare the measurement valid only after the heater-on settling time that the sensor datasheet actually specifies at the test temperature.

The clause that catches teams out is the cooling effect: when the heater is off, the film cools and its baseline changes, and the first pulse after a cold gap reads differently from a steady train of pulses. Standards tests are run at 20 °C and at the declared low temperature, so the pulse length that passes at 20 °C may be 25% too short at -10 °C. The honest answer is to let the heater pulse be temperature-compensated, and to show that in the test report with data at both ends of the range.


| EN 50194-1 step | Test condition | Pulsed-sensor risk | Evidence to keep |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| G | a | s |  | r | e | s | p | o | n | s | e |
| t | e | s | t |  | g | a | s |  | a | t |  | a |  | p | e | r | c | e | n | t | a | g | e |  | o | f |  | L | E | L |
| l | a | t | e | n | c | y |  | u | p |  | t | o |  | o | n | e |  | p | e | r | i | o | d |  | p | l | u | s |  | s | e | t | t | l | e |
| a | l | a | r | m |  | t | i | m | e |  | a | c | r | o | s | s |  | p | u | l | s | e |  | p | h | a | s | e | s |



## EMC and radio: the tests a switch-mode charger has to survive

EN 50270 is the EMC standard for gas detection apparatus and it is stricter than a generic industrial EMC standard because a false alarm or a missed alarm is a safety event. The test house applies ESD at ±8 kV contact and ±15 kV air to the enclosure, radiated RF immunity at 10 V/m from 80 MHz to 2.7 GHz, fast transients at ±2 kV on any external wiring and surge at ±1 kV. Through every burst the alarm must not change state spuriously, must not reset, and must not lose the sensor baseline.

A switch-mode buck charger is the usual culprit. Its 200-500 kHz switching node is a small antenna inside the same plastic disc as the 30 mA heater driver and the 868 MHz radio. The fixes are ordinary: keep the buck loop area small, use a shielded inductor or a ferrite on the cell leads, place the antenna at the far end of the board from the buck, and make the MCU debounce the alarm decision over at least two consecutive sensor readings so a single corrupted ADC sample cannot trigger or cancel the siren.

The radio adds its own tests. A 868 MHz transmitter under EN 300 220 with an antenna has to meet the band's power and duty-cycle limits, and the receiver has to keep its sensitivity with the buck running. If the design uses 2.4 GHz instead, EN 300 328 applies with its own duty-cycle or adaptive-frequency rules. In both cases the test is run on the finished product, with the pack at nominal and low voltage, because the transmitter's output power falls with the rail.


| Test | Level | What can fail | Design answer |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E | S | D |  | c | o | n | t | a | c | t |
| ± | 8 |  | k | V |
| M | C | U |  | r | e | s | e | t |  | o | n |  | t | h | e |  | s | i | r | e | n |  | s | w | i | t | c | h |
| T | V | S |  | o | n |  | t | h | e |  | s | w | i | t | c | h |  | g | a | t | e | , |  | 1 | 0 | 0 |  | n | F |  | o | n |  | t | h | e |  | r | a | i | l |



## Battery safety: IEC 62133-1 and IEC 61951-2 on the same pack

IEC 62133-1:2026 is the safety standard for nickel-metal hydride cells and packs in portable applications. Its sequence is designed to break the cell: charging at 45 °C and at 0 °C, overcharge at a defined C-rate, forced discharge, external short circuit, crush, drop, thermal abuse in an oven and incorrect installation. A pack that passes has a separator and a seal that hold under abuse and a vent that releases without flame. The design detail that most often fails is the tab weld: a cold weld raises the pack resistance and turns the short-circuit test into a hot spot.

IEC 61951-2:2017+A1:2022 is the performance standard, and it is where the numbers on the datasheet come from: rated capacity at 0.2 C to 1.0 V per cell, charge retention after 28 days, and cycle life. For a solar gas alarm the relevant line is charge retention, because the product is charged intermittently and floats at partial state of charge for weeks. A cell that meets 80% retention after 28 days at 20 °C is the minimum; low-self-discharge blends are specified at 70-85% after a year.

The two standards are separate submittals, but the pack should be sampled from the same production lot for both and the same NTC and PTC should be fitted, because the gas alarm's EN 50291-1 evidence points at the pack that was safety-tested. Test houses have started asking for the IEC 62133-1 report as a precondition for the product test, and a pack whose safety report is for a different cell than the one in the alarm is a common reason for a hold.


| IEC 62133-1 test | Typical condition | Failure mode it exposes | Design prevention |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| C | h | a | r | g | i | n | g |  | a | t |  | 4 | 5 |  | ° | C |
| 4 | 5 |  | ° | C |  | c | h | a | m | b | e | r | , |  | s | t | a | n | d | a | r | d |  | c | h | a | r | g | e |
| v | e | n | t |  | o | p | e | n | i | n | g | , |  | e | l | e | c | t | r | o | l | y | t | e |  | l | e | a | k |
| c | h | a | r | g | e |  | i | n | h | i | b | i | t |  | a | b | o | v | e |  | 4 | 5 |  | ° | C |



## Environment, ingress and the caravan and boat case

The environmental sequence is the one that takes the longest calendar time. EN 60068-2-1 cold at the declared minimum, -2-2 dry heat at the declared maximum, -2-14 temperature change at a few K per minute, -2-30 damp heat cycling and -2-78 steady-state damp heat at 40 °C and 93% RH are the standard set. The product is run between the chambers and, in the usual test plan, the alarm timing is repeated at the end of the sequence to show that the sensor and the pack survived together.

For caravans and leisure boats the ingress rating is IP65 and the salt or condensation environment is real. The pack sits behind a gasket; if the enclosure breathes with temperature, moisture condenses on the cold metal tabs and the cell tops, and the first symptom is a rising self-discharge rather than a hard failure. The fix is a Gore-type vent, conformal coating on the BMS and a pack holder that keeps the cells off the floor of the enclosure.

The 21-day soak is the last test in this block. The finished product is left running from the solar panel, with the heater pulsing and the radio supervised, for three weeks while the pack voltage, the charge current and the sensor baseline are logged. It is the only test that actually reproduces the load profile of the first paper, and it is the most reliable predictor of what the product will do in a caravan over a winter.


| Environmental test | Condition | What it proves | Pass criterion |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| C | o | l | d |
| d | e | c | l | a | r | e | d |  | m | i | n | i | m | u | m | , |  | - | 2 | 0 |  | ° | C |  | o | p | t | i | o | n |
| s | e | n | s | o | r |  | t | i | m | i | n | g |  | a | n | d |  | p | a | c | k |  | s | a | g |
| a | l | a | r | m |  | t | i | m | i | n | g |  | s | t | i | l | l |  | i | n | s | i | d | e |  | w | i | n | d | o | w |



## Transport, labelling and the documents a buyer will ask for

Nickel-metal hydride is UN 3496, and the IATA A199 special provision covers it as a non-restricted shipment when the cells are prepared and packaged to prevent short circuit. UN 38.3 is the lithium test and does not apply to nickel-metal hydride. Every pack and every cell in the bill of materials should carry the UN 3496 entry, a material safety data sheet and an IEC 62133-1 report; a supplier that sends a UN 38.3 certificate for a NiMH cell has sent the wrong document and should be asked for the right one.

The product label carries the alarm standards, the temperature range, the battery type and the replacement instruction. For a solar product the label should also state the panel class and the charge window, because the EN 50291-1 declaration is for the product as installed and a householder who connects a 20 W automotive panel to a 2.0 Ah pack is outside the certified configuration.

The last document is the evidence chain itself: a test matrix that maps each requirement to a clause, a sample and a report page. It is what a notified body reads first and what a B2B customer's quality team asks for second. The next table is that matrix for the 3S NiMH pack in this product class, and it is the single page this series would put in front of a reviewer.


| Requirement | Clause or standard | Sample | Report page |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| A | l | a | r | m |  | t | i | m | i | n | g |  | a | t |  | l | o | w |  | v | o | l | t | a | g | e |
| E | N |  | 5 | 0 | 2 | 9 | 1 | - | 1 |  | t | i | m | i | n | g |  | t | a | b | l | e |
| 3 |  | a | l | a | r | m | s | , |  | 1 |  | p | a | c | k |  | l | o | t |
| g | a | s |  | c | h | a | m | b | e | r |  | l | o | g |



## The sequence that keeps the two test houses pointing at the same pack

Run the battery safety tests first, on the exact cells and tabs that will go into the product. Then freeze the pack and the charger, and run the gas performance tests with the pack at end-of-life capacity and at the extremes of voltage and temperature. Then run the EMC and radio tests with the finished board and the buck running. Finish with the environmental sequence and the 21-day soak on the software build that will ship, because a marginal firmware change can move the alarm timing by more than any cell can.

The cost of skipping a step is the re-test, and the cost of a re-test on a gas alarm is measured in months of chamber time rather than dollars. The teams that get through the route fastest are the ones that ran the load profile, the pack selection and the test matrix as one document, which is what this series has done.

The series ends here. The first paper gave the daily and event loads, the second gave the pack and the charger, and this paper gives the evidence a notified body will accept. The next product in the series moves from a gas alarm to a different sort of security sensor: a door and window contact that spends its life asleep.


| Stage | Weeks | Gate to pass | Evidence produced |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P | a | c | k |  | s | a | f | e | t | y |  | a | n | d |  | c | e | l | l |  | p | e | r | f | o | r | m | a | n | c | e |
| 4 | - | 6 |
| I | E | C |  | 6 | 2 | 1 | 3 | 3 | - | 1 |  | a | n | d |  | I | E | C |  | 6 | 1 | 9 | 5 | 1 | - | 2 |  | r | e | p | o | r | t | s |
| b | a | t | t | e | r | y |  | l | a | b |  | r | e | p | o | r | t | s |

## Syndication and live links

- Canonical Ueeshop article: https://weijiangpower.com/news/solar-lpg-co-gas-alarm-testing-certification-en-50291-en-50194
- GitHub note: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH68-S13C.md
- Series index: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH68-INDEX.md
- LinkedIn company page: https://www.linkedin.com/company/weijiang-power
- Telegram channel: https://t.me/weijiangpower
- WhatsApp channel: https://whatsapp.com/channel/0029Vb9GVbiADTO7kZ926F3e

All currents, energies and runtimes are design values. Verify the actual heater duty ratio, siren current, valve inrush and local winter solar yield on the production sample before release.

