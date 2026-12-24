# Solar Emergency Call Box Test and Certification Route: EN 50136, EN 50518, EN 50130-5, IP66 and IK10 With a 10S NiMH Pack on the Other End of the Call

**Series:** Solar Emergency Call Box NiMH Power · S15C · C · Test and certification  
**Canonical:** https://weijiangpower.com/news/solar-emergency-call-box-testing-certification-en-50136-en-50518  
**Publisher:** Weijiang Power (Huizhou Shenzhou Super Power Technology)  
**Scope:** NiMH cells and packs. Lithium is mentioned only as a boundary, not as a product claim.

A help point fails in one of two ways: it does not answer, or it answers and nobody can hear it. Certification is built around those two failures. The alarm transmission standards measure how quickly the call reaches the receiving centre and how long the device survives a fault; the climate and ingress tests confirm that it still does so after a winter at -25 °C, a jet of water and a hammer blow to the beacon; and the battery evidence, which no standard names directly, has to show that the pack can sustain a 1.2 A voice call at the end of its reserve.

This is the test and certification paper of the solar emergency call box series. It maps the transmission, EMC, safety, environmental and battery standards, sets out what each one asks of the 10S pack, and closes with a test matrix. The first two papers cover the load profile and the pack selection.


## Key facts at a glance

The standards and typical conditions below are those commonly cited for fixed alarm transmission equipment and outdoor electronic assemblies. Exact editions and clause numbers should be confirmed against the current published standard when a submittal is prepared; the values are illustrative of the test scope.

- EN 50136-1 and EN 50136-2 cover alarm transmission systems and equipment: transmission time, supervision, fault reporting and the availability of the transmission path.
- EN 50518 sets the requirements for alarm receiving centres, including how they receive and handle voice and data alarms.
- EN 50130-4 is EMC immunity for alarm systems; EN 61000-6-2 and -6-4 are the industrial immunity and emission standards.
- ETSI EN 301 908-1 and -2 cover LTE radio; EN 301 489-1 and -26 cover EMC of cellular equipment; RED 2014/53/EU applies to the radio.
- IEC 62368-1 is the product safety standard for the box; IEC 60529 gives IP66 and IEC 62262 gives IK10.
- EN 50130-5 Class IV climate: -25 °C to 55-70 °C with rain, snow and icing, depending on the declared class.
- Battery: IEC 62133-1:2026 cell and pack safety, IEC 61951-2:2017+A1:2022 performance, UN 3496 with IATA A199 for transport.
- Field evidence: a 21-day soak with calls, a cold call test at -20 °C, 200 button presses and a 30-day no-sun reserve test.


## The standards map: a transmission system with a voice path

A solar help point is certified as an alarm transmission system that happens to carry voice. EN 50136-1 and EN 50136-2 are the core documents: they define the transmission categories, the time to transmit an alarm, the supervision of the path and the reporting of faults. EN 50518 describes what the receiving centre has to do with the call. Around them sit the EMC standards (EN 50130-4, EN 61000-6-2 and -6-4), the radio standards (ETSI EN 301 908-1 and -2, EN 301 489-1 and -26, under RED 2014/53/EU), the safety standard (IEC 62368-1) and the environmental and ingress standards (EN 50130-5, IEC 60529, IEC 62262).

The battery arrives through IEC 62133-1:2026 and IEC 61951-2:2017+A1:2022 and leaves through UN 3496. The product standard never says NiMH, but the transmission-time clause, the supervision clause and the standby clause are all written in terms of a power source that has to be present at the worst moment. That is where the 10S pack lives in the submittal.

The map is also the order of testing. Transmission and radio first, because a firmware change to the call sequence would invalidate them; then EMC and environment, because those tests are run on the finished hardware; then the battery evidence, which is generated once for the pack and reused; and the field soak at the end on the shipping build.


| Standard | Covers | What it asks of the pack |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E | N |  | 5 | 0 | 1 | 3 | 6 | - | 1 |  | a | n | d |  | - | 2 |
| a | l | a | r | m |  | t | r | a | n | s | m | i | s | s | i | o | n |  | s | y | s | t | e | m | s |  | a | n | d |  | e | q | u | i | p | m | e | n | t |
| t | r | a | n | s | m | i | s | s | i | o | n |  | t | i | m | e |  | a | n | d |  | a | v | a | i | l | a | b | i | l | i | t | y |  | a | t |  | t | h | e |  | e | n | d |  | o | f |  | s | t | a | n | d | b | y |



## EN 50136: transmission time, supervision and the end-of-reserve call

EN 50136-1 classifies alarm transmission systems by the time they take to deliver an alarm and by how they supervise the path. The test is a stopwatch on a real call: the button is pressed and the clock runs until the receiving centre has the alarm and, for a voice path, until the operator answers. A well-designed LTE box reaches the centre in 5-10 seconds and the operator answers within 20 seconds; a box that has to wake from a deep power-save mode and attach to the network can take 15-30 seconds, which may still pass depending on the category but must be declared.

Supervision is the clause that shapes the standby design. The transmission path has to be supervised so that a failure is reported within a defined time; for a cellular box that means a periodic keepalive or a registration check every few minutes to half an hour, plus a local watchdog that reports a modem fault. That keepalive is exactly the standby load that the first paper counted, and the standard is the reason it cannot be optimised away.

The clause that matters most to the pack is the availability requirement: the equipment has to be able to transmit at the end of its declared standby period. In the test that means discharging the pack to its low-battery threshold and then making a call. A 10S 4.5 Ah pack that has been discharged to 11.3 V must still deliver 1.2 A for three minutes with the beacon on, and the box must complete the call. A design that passes at 12.6 V and fails at 11.3 V has not met the standard, whatever its datasheet says.


| EN 50136 aspect | Typical requirement | Pack implication | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T | i | m | e |  | t | o |  | t | r | a | n | s | m | i | t |
| s | e | c | o | n | d | s | , |  | b | y |  | c | a | t | e | g | o | r | y |
| m | o | d | u | l | e |  | s | t | a | y | s |  | c | o | n | n | e | c | t | e | d |  | o | r |  | w | a | k | e | s |  | f | a | s | t |
| t | i | m | e | s | t | a | m | p | e | d |  | c | a | l | l |  | l | o | g |



## Voice quality and the acoustic test

The voice path is tested as an acoustic system, not as a radio. The receiving end has to hear the caller at a usable level in wind and traffic noise, and the caller has to hear the operator from a loudspeaker that is just as exposed. The usual field test is a set of calls at the site with a sound level meter and a speech intelligibility assessment; the laboratory test is a mouth simulator and an artificial ear, with the loudspeaker driven at its rated level and the microphone's noise floor measured with the LTE transmitter running.

The pack affects the acoustic test through the rail. A speaker amplifier that clips at 11 V produces distorted speech, which sounds louder but scores worse on intelligibility, and a module that resets during a 2 A subframe takes the call down. That is why the acoustic test is run at the low-battery threshold and at -20 °C, not at nominal: it is the same test as the end-of-standby call, heard rather than timed.

The beacon is tested separately for luminous intensity and for the impact rating. IK10 is a 20 J impact from a 5 kg hammer dropped from 400 mm, and the beacon lens is the most exposed part of the box. A polycarbonate lens with a 4 mm wall and a rubber gasket survives IK10; a thin acrylic lens does not. The beacon's flash pattern should also be declared, because a 1 Hz flash at 50% duty draws half the current of a steady lamp and is easier to see from a distance.


| Test | Condition | What fails | Design answer |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| S | p | e | a | k | e | r |  | l | e | v | e | l |
| a | t |  | 1 |  | m | , |  | 1 |  | W |  | i | n | p | u | t |
| u | n | d | e | r |  | 7 | 5 | - | 8 | 5 |  | d | B | ( | A | ) |  | i | n |  | w | i | n | d |
| 3 |  | W |  | h | o | r | n | , |  | s | e | a | l | e | d |  | g | a | s | k | e | t |



## Radio, EMC and the ground that the pole is standing on

The LTE radio tests are ETSI tests: EN 301 908-1 and -2 for the transmitter's power, frequency error and spectrum and for the receiver's sensitivity, and EN 301 489-1 and -26 for the EMC of the cellular equipment. They are run with the module's own antenna at the top of the box, in the housing, with the pack at nominal and at low voltage. The transmit power falls as the rail falls, so the measurements at 11 V can be 1-2 dB below those at 12.6 V, and the margin should be sized for the low rail.

The EMC tests for the system are EN 50130-4 and EN 61000-6-2 (immunity) and EN 61000-6-4 (emissions). The box is a fixed installation on a pole, so it sees ESD to the button and the housing (±8 kV contact, ±15 kV air), radiated immunity at 10 V/m, fast transients on the power input and surge on the panel wiring. The typical failures are a reset of the modem on an ESD event at the button and a false button press from a burst, both fixed by a series resistor, a TVS and a debounce of 50-100 ms.

The pole also imposes an RF exposure assessment: the module's antenna transmits at 23 dBm, and the enclosure's radiation pattern is distorted by the metal pole and the panel. A fixed installation is assessed for general public exposure under EN 62232 or the applicable EMF standard, and keeping the antenna at least 30 cm from where a person stands is usually enough to clear it by a wide margin. The assessment is a paragraph in the report and a line in the installation instructions.


| Test | Condition | Risk | Design answer |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L | T | E |  | t | r | a | n | s | m | i | t |  | p | o | w | e | r |
| 1 | 2 | . | 6 |  | V |  | a | n | d |  | 1 | 1 |  | V |  | r | a | i | l |
| f | a | l | l | s |  | b | e | l | o | w |  | s | p | e | c |  | a | t |  | l | o | w |  | r | a | i | l |
| t | e | s | t |  | a | t |  | l | o | w |  | r | a | i | l | , |  | k | e | e | p |  | 2 |  | d | B |  | m | a | r | g | i | n |



## IEC 62368-1, IP66, IK10 and the environmental sequence

IEC 62368-1 is the electrical safety standard now used in place of IEC 60950-1 for the box. It covers the mains or extra-low-voltage supply, the battery enclosure, fusing, insulation and the possibility of a cell venting inside the housing. The 10S pack is an energy source; the box's protection against a short circuit is the pack's fuse plus a flame-retardant housing, and the battery compartment should be vented so that a vented cell releases its gas outside rather than into the electronics cavity.

IP66 is the ingress rating a help point should carry: dust-tight and protected against water jets from any direction. The test is a 12.5 mm nozzle at 100 L/min for three minutes, and the failure points are the gasket around the door, the button seal and the antenna connector. A gasketed polycarbonate or die-cast housing with a Gore vent, a sealed button with a silicone membrane and a bulkhead antenna connector passes; a silicone bead around a poorly fitting door does not.

The environmental sequence follows EN 50130-5 Class IV: cold at -25 °C, dry heat at the declared maximum, damp heat cycling, rain, icing and a 21-day soak at 40 °C and 93% RH. The box is run between the chambers and the cold call test is repeated at the end, because that is where a seal that has hardened and a pack that has aged show up together. The sequence is long, and it is the part of the programme that a late change to the housing always destroys.


| Test | Condition | What fails | Design answer |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| I | E | C |  | 6 | 2 | 3 | 6 | 8 | - | 1 |
| s | h | o | r | t | , |  | o | v | e | r | l | o | a | d | , |  | c | e | l | l |  | v | e | n | t | i | n | g |
| m | i | s | s | i | n | g |  | f | u | s | e | , |  | u | n | v | e | n | t | e | d |  | b | a | t | t | e | r | y |  | c | a | v | i | t | y |
| f | u | s | e |  | a | t |  | t | h | e |  | p | a | c | k | , |  | v | e | n | t | e | d |  | c | o | m | p | a | r | t | m | e | n | t |



## Battery evidence for a 10S pack: safety, performance and the balance test

IEC 62133-1:2026 is run on twelve cells and four packs: charge at 0 °C and 45 °C, overcharge, forced discharge, external short circuit, crush, drop, thermal abuse and incorrect installation. For a 10S pack the additional interest is the pack's own wiring: the balance leads, the shunts, the NTC and the fuse all sit on the pack, and a short circuit test on the pack assembly is where a badly routed balance lead shows up as smoke. Build the pack with the balance harness inside the shrink sleeve and the fuse at the positive terminal, and the test is routine.

IEC 61951-2:2017+A1:2022 supplies the capacity, retention and cycle-life numbers. The 4.5 Ah cell is rated at 0.2 C down to 1.0 V per cell, and its charge retention after 28 days is the number that justifies the low self-discharge claim. The submittal should also include a pack-level balance test: charge and discharge the 10S string fifty times, log each cell, and show that the spread stays under 100 mV. That test is not in the standard but it is the one a serious buyer will ask for.

Transport is UN 3496 with the IATA A199 special provision, and the pack is shipped at 30-50% state of charge. A 10S pack at 12 V and 4.5 Ah is not a small cell and the shipper needs the UN 3496 entry, the SDS and the IEC 62133-1 report in the document pack; there is no UN 38.3 involvement because nickel-metal hydride is not lithium.


| Battery test | Standard | Sample | What it proves |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| C | e | l | l |  | a | n | d |  | p | a | c | k |  | s | a | f | e | t | y |
| I | E | C |  | 6 | 2 | 1 | 3 | 3 | - | 1 | : | 2 | 0 | 2 | 6 |
| 1 | 2 |  | c | e | l | l | s | , |  | 4 |  | p | a | c | k | s |
| a | b | u | s | e |  | t | o | l | e | r | a | n | c | e | , |  | 1 | 0 | S |  | h | a | r | n | e | s | s |  | s | a | f | e | t | y |



## Field tests that cannot be done in a chamber

Four field tests stand in for the years of service that no project can wait for. The first is a 21-day soak with four calls a day, logging cell voltages, the panel current and the call success rate. The second is a cold call test at -20 °C, after a night in the chamber, with a real call to the receiving centre and a recording of the audio. The third is 200 button presses, mechanical and electrical, to check the button seal and the debounce. The fourth is a reserve test: disconnect the panel, run at four calls a day, and confirm the box still completes a call after 20 days at -10 °C.

The results go into one page: the call success rate, the minimum cell voltage at the end of a call, the state of charge at the low-battery warning and the reserve achieved. That page is what the customer's maintenance team will pin in the cabinet, and it is worth more than any single certificate.


| Field test | Duration | Pass criterion | Logged |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| S | o | a | k |  | w | i | t | h |  | 4 |  | c | a | l | l | s | / | d | a | y |
| 2 | 1 |  | d | a | y | s |
| 1 | 0 | 0 | % |  | c | a | l | l |  | s | u | c | c | e | s | s |
| c | e | l | l |  | v | o | l | t | a | g | e | , |  | p | a | n | e | l |  | c | u | r | r | e | n | t |



## The test matrix and the calendar

The matrix is short because the product has few novel parts: transmission and radio (3-4 weeks), EMC (1-2 weeks), safety and ingress (2-3 weeks), environmental (4-6 weeks), battery evidence (4-6 weeks, run in parallel) and the field tests (4 weeks, overlapping the environmental). The critical path is the environmental sequence plus the final soak, and the most common cause of a second round is a firmware change to the call sequence made after the transmission tests.

The battery is the quiet partner in every row. Its voltage appears in the transmission test's end-of-reserve call, its resistance in the cold call, its retention in the reserve, and its safety report in the submittal. A 10S NiMH pack that has been designed against these numbers, rather than bought off a shelf, makes the rest of the matrix uneventful.

That closes the emergency call box series and the solar security cluster's four new products. The first paper of the batch counted the microamps and the amperes, the second chose the pack, and this paper proved the choice to the standards. The last product in the cluster is the smallest: a repeater that does nothing but listen.


| Stage | Weeks | Gate | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| T | r | a | n | s | m | i | s | s | i | o | n |  | a | n | d |  | r | a | d | i | o |
| 3 | - | 4 |
| E | N |  | 5 | 0 | 1 | 3 | 6 | , |  | E | N |  | 3 | 0 | 1 |  | 9 | 0 | 8 | , |  | E | N |  | 3 | 0 | 1 |  | 4 | 8 | 9 |
| c | a | l | l |  | l | o | g |  | a | n | d |  | r | a | d | i | o |  | r | e | p | o | r | t |

## Syndication and live links

- Canonical Ueeshop article: https://weijiangpower.com/news/solar-emergency-call-box-testing-certification-en-50136-en-50518
- GitHub note: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH68-S15C.md
- Series index: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH68-INDEX.md
- LinkedIn company page: https://www.linkedin.com/company/weijiang-power
- Telegram channel: https://t.me/weijiangpower
- WhatsApp channel: https://whatsapp.com/channel/0029Vb9GVbiADTO7kZ926F3e

All currents, energies and runtimes are design values. Verify the actual cellular standby current, transmit peak, speaker and beacon load, and local winter solar yield before production.

