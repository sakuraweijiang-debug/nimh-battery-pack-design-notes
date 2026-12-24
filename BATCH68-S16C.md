# Solar Wireless Alarm Repeater Test and Certification Route: EN 300 220 Duty Cycle, EN 50131-1 Latency, IP65 and a Quiescent Current That Has to Be Measured Twice

**Series:** Solar Wireless Alarm Repeater NiMH Power · S16C · C · Test and certification  
**Canonical:** https://weijiangpower.com/news/solar-wireless-alarm-repeater-testing-certification-en-300-220-en-50131  
**Publisher:** Weijiang Power (Huizhou Shenzhou Super Power Technology)  
**Scope:** NiMH cells and packs. Lithium is mentioned only as a boundary, not as a product claim.

A repeater is certified by the company it keeps. It has no product standard of its own: the radio is tested under EN 300 220, the EMC under EN 301 489 and EN 50130-4, the system behaviour under EN 50131-1, the climate under EN 50130-5, the enclosure under IEC 60529, and the pack under IEC 62133-1. What ties them together is a single number the buyer cares about: the percentage of sensor frames that arrive at the panel.

This is the test and certification paper of the solar wireless alarm repeater series. It maps the standards, sets out the radio tests that measure duty cycle, power and sensitivity, the system tests for latency and supervision, and the field trial that measures frame loss on a real hop. The first two papers cover the load profile and the pack selection.


## Key facts at a glance

The standards and conditions below are those commonly cited for 868 MHz short-range alarm equipment and intrusion systems. Exact editions and clause numbers should be confirmed against the current published standard when a submittal is prepared; the values are illustrative of the test scope.

- EN 300 220-2 is the radio standard for 868 MHz short-range devices: power, bandwidth, spurious emissions and duty cycle (1% in 868.0-868.6 MHz, 0.1% in 868.7-869.2 MHz, 10% in 869.4-869.65 MHz).
- EN 300 328 applies instead if the repeater uses 2.4 GHz, with a 10% duty cycle or adaptive frequency agility.
- EN 301 489-1 and -3 cover EMC of the radio; EN 50130-4 covers immunity of the alarm system.
- EN 50131-1:2020 sets the system grade and supervision; there is no separate repeater product standard, so system latency and supervision are the evidence.
- EN 50130-5 Class IV tests -25 °C to 70 °C with rain, snow and icing; IP65 is tested to IEC 60529 with a 12.5 mm jet at 100 L/min for 3 minutes.
- Receiver sensitivity target is -105 dBm at 50 kbps; the link should be commissioned at -95 dBm or better at both ends.
- Quiescent current has to be measured at 20 °C and at 70 °C, in series with the pack; the budget is under 5 µA total.
- Battery evidence: IEC 62133-1:2026 safety, IEC 61951-2:2017+A1:2022 performance, UN 3496 with IATA A199 transport.


## The standards map: radio first, system second, battery third

The repeater's conformity route is three layers. The radio layer is EN 300 220-2 for an 868 MHz product (or EN 300 328 for 2.4 GHz), tested with the antenna in the radome and the pack at nominal and low voltage. The EMC layer is EN 301 489-1 and -3 for the radio equipment, and EN 50130-4 for the alarm system into which the repeater is sold. The system layer is EN 50131-1:2020, which sets the grade, the supervision and the environmental class and is where latency and frame loss are judged.

Around those sit IEC 60529 for IP65, IEC 62262 if an impact rating is claimed, and the battery family: IEC 62133-1:2026 for safety, IEC 61951-2:2017+A1:2022 for performance and UN 3496 for transport. The battery is the only component with no clause of its own in the radio or system standards, and yet it is the one the field trial will judge after a week of cloud.

The order of testing matters more than in a simple sensor. Radio and EMC go first on the final antenna geometry, because moving the pack or the panel cable changes the pattern. Then the system tests with the assembly that passed the radio tests. Then the environmental sequence and the field trial with the same assembly. A change to the housing after the radio report means the radio report is void.


| Standard | Covers | What it asks of the repeater |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E | N |  | 3 | 0 | 0 |  | 2 | 2 | 0 | - | 2 |
| 8 | 6 | 8 |  | M | H | z |  | S | R | D |  | r | a | d | i | o |
| p | o | w | e | r | , |  | b | a | n | d | w | i | d | t | h | , |  | s | p | u | r | i | o | u | s | , |  | d | u | t | y |  | c | y | c | l | e |  | a | t |  | n | o | m | i | n | a | l |  | a | n | d |  | l | o | w |  | r | a | i | l |



## EN 300 220: duty cycle, power and the receiver that is not tested

The transmitter tests are conventional: output power, frequency error, occupied bandwidth and spurious emissions in and out of band, at 3.6 V and at the low-voltage rail. The duty-cycle measurement is the one specific to a repeater. EN 300 220-2 allows 1% in 868.0-868.6 MHz, 0.1% in 868.7-869.2 MHz and 10% in 869.4-869.65 MHz, and the test house will record the observed duty cycle over a defined observation period with the repeater under a representative frame load. A repeater that relays a frame every 40 ms at 40 ms per frame sits at 100% and fails; at 100 frames a day it is at 0.005% and passes with room.

The receiver is not covered by the transmitter's duty rules, which is why the listening schedule is an energy decision rather than a regulatory one. Sensitivity, blocking and adjacent-channel rejection are measured under EN 300 220's receiver recommendations or under the system standard, and the number that matters is the sensitivity at the data rate the protocol uses: -105 to -110 dBm at 50 kbps, -100 dBm at 100 kbps. The blocking test is the one that catches a repeater placed next to a cellular router: a strong out-of-band signal 10-30 MHz away desensitises the front end by 10-20 dB unless there is a SAW filter.

The duty-cycle measurement also has an antenna implication: the radome, the pack and the panel cable change the radiated power, so the 1% is measured on the assembled product, not on the bare module. A product that passes on a module and fails in the radome is a common and avoidable surprise.


| EN 300 220 test | Condition | Pass criterion | Design note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| O | u | t | p | u | t |  | p | o | w | e | r |
| 8 | 6 | 8 | . | 0 | - | 8 | 6 | 8 | . | 6 |  | M | H | z | , |  | 3 | . | 6 |  | V |  | a | n | d |  | 3 | . | 0 |  | V |
| 2 | 5 |  | m | W |  | E | R | P |  | m | a | x | i | m | u | m |
| t | e | s | t |  | a | t |  | t | h | e |  | l | o | w |  | r | a | i | l |  | t | o | o |



## EMC: the tests that decide whether a frame survives

EN 301 489-1 and -3 are the radio EMC standards; EN 50130-4 is the alarm system immunity standard with ESD at ±8 kV contact and ±15 kV air, radiated immunity at 10 V/m, fast transients at ±2 kV and surge at ±1 kV. For a repeater the pass criterion is not just no damage: it is no lost frame and no spurious relay. A burst that makes the repeater transmit a frame it did not receive will look like a sensor alarm to the panel and is a failure even if the radio survives.

The mechanism that causes spurious relays is a corrupted CRC being accepted or a CRC check being skipped in the wake window. The firmware must verify the CRC and the frame's address and sequence number before relaying, and must drop anything that fails. The EMC test then becomes a matter of the firmware's error handling rather than the hardware's immunity, and the hardware only has to keep the MCU alive through the burst.

The emissions side is the charger. A 0.5 W panel's buck or series-pass charger switching at a few hundred kilohertz is the only noise source on the board, and it can lift the receiver's noise floor by 6-10 dB if the layout is careless. The fixes are a small loop, a shielded inductor, a ferrite on the pack leads and a 100 nF at the receiver's supply pin; the measurement is the sensitivity with the charger running, which should be within 1-2 dB of the charger-disabled figure.


| Test | Level | Failure mode | Design answer |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E | S | D |
| ± | 8 |  | k | V |  | c | o | n | t | a | c | t | , |  | ± | 1 | 5 |  | k | V |  | a | i | r |
| s | p | u | r | i | o | u | s |  | r | e | l | a | y | , |  | r | e | s | e | t |
| T | V | S | , |  | C | R | C |  | a | n | d |  | a | d | d | r | e | s | s |  | c | h | e | c | k |



## EN 50131-1: latency, hop count and supervision

EN 50131-1:2020 governs the system, and a repeater's contribution is latency and reliability. The end-to-end time from a sensor's contact opening to the panel's alarm is made of the sensor's own repeat interval, the repeater's listening period, the backoff and the retransmission. With a 1 s listening period, a 1 s sensor preamble, a 200-500 ms random backoff and three retries, the worst-case latency is about 2.5-3 s, which sits comfortably inside the 10-30 s alarm time that a Grade 2 system allows.

Hop count is the second system question. A repeater should add exactly one hop, and the protocol's hop counter must drop frames that have already been relayed through it, or a loop between two repeaters will fill the channel with duplicates. The test is simple and should be in the report: two repeaters in range of each other, one sensor, one panel, and a check that each frame is relayed once and that the channel is quiet afterwards.

Supervision is the third: the panel expects a heartbeat from the repeater every 30-60 minutes, and a missing heartbeat must be reported by the panel as a fault within its supervision window. The repeater's heartbeat also carries its RSSI to the panel, which is the commissioning datum. A repeater whose heartbeat is lost because its antenna is inside a metal box will fail the supervision test before it fails the range test.


| System test | Condition | Pass criterion | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L | a | t | e | n | c | y |
| s | e | n | s | o | r |  | t | o |  | p | a | n | e | l | , |  | w | o | r | s | t |  | c | a | s | e |
| u | n | d | e | r |  | 3 |  | s |  | w | i | t | h |  | 1 |  | s |  | l | i | s | t | e | n | i | n | g |
| t | i | m | e | s | t | a | m | p | e | d |  | f | r | a | m | e | s |



## Climate, IP65 and the radome on a pole

EN 50130-5 Class IV is the environmental class for an outdoor repeater: -25 °C, dry heat at the declared maximum up to 70 °C, damp heat cycling, rain, icing and a steady damp-heat soak at 40 °C and 93% RH. The pack is the slowest element in the chamber because its capacity and self-discharge change over days; the receiver and the MCU stabilise in hours. The test plan should log the pack voltage through the soak and confirm the reserve at the end.

IP65 is tested to IEC 60529 with a 12.5 mm nozzle at 100 L/min for three minutes from each direction. The failure points are the gasket, the cable gland, the antenna connector and the breather. A Gore vent equalises pressure so the gasket does not breathe water in on a cold night, and a cable gland with a compression seal is the difference between a dry radome and a fish tank. The antenna, if external, needs a bulkhead connector with its own O-ring.

The mechanical tests for a pole-mounted repeater are the ones a lift or a ladder implies: a 1 m drop onto concrete in its packaging, a vibration sweep, and a 20 J impact if IK is claimed. The pack carrier must retain three AA cells under the drop; a rattle in the radome after a fall is the first sign that the pack is about to disconnect.


| Environmental test | Condition | What fails | Design answer |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| C | o | l | d | , |  | - | 2 | 5 |  | ° | C |
| o | p | e | r | a | t | i | n | g |  | a | n | d |  | s | t | o | r | a | g | e |
| p | a | c | k |  | v | o | l | t | a | g | e | , |  | M | C | U |
| 3 | S |  | A | A |  | L | S | D | , |  | 3 | . | 2 |  | V |  | a | t |  | - | 2 | 5 |  | ° | C |



## Battery evidence and the quiescent-current measurement

IEC 62133-1:2026 on twelve cells and four packs covers the familiar sequence: charge at 0 °C and 45 °C, overcharge, forced discharge, external short circuit, crush, drop and thermal abuse. The repeater's pack is small and benign, and the test is routine if the pack is a welded 3S string with a PTC and a NTC. IEC 61951-2:2017+A1:2022 supplies capacity, retention and cycle life; the retention figure is what justifies the choice of a low-self-discharge cell, because at 12 mAh a day the self-discharge is 17% of the load.

The measurement that decides whether the product meets its own specification is not in any standard: the quiescent current of the complete board, from the pack, with the radio asleep, the MCU in its deepest mode and the charger idle. It has to be measured at 20 °C and at 70 °C, with a µA meter in series, because a low-dropout regulator's quiescent current can rise tenfold at the top of the temperature range. A board that measures 3 µA at 20 °C and 12 µA at 70 °C will miss its reserve by a third in a hot climate, and no certificate will say so.

Transport is UN 3496 with the IATA A199 provision; the pack ships at 30-50% state of charge with the UN 3496 entry, the SDS and the IEC 62133-1 report. The pack label carries the chemistry, the nominal voltage and capacity, and the charge conditions.


| Battery or current test | Standard or method | Sample | Pass criterion |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| C | e | l | l |  | a | n | d |  | p | a | c | k |  | s | a | f | e | t | y |
| I | E | C |  | 6 | 2 | 1 | 3 | 3 | - | 1 | : | 2 | 0 | 2 | 6 |
| 1 | 2 |  | c | e | l | l | s | , |  | 4 |  | p | a | c | k | s |
| n | o |  | v | e | n | t | , |  | n | o |  | f | i | r | e | , |  | n | o |  | r | u | p | t | u | r | e |



## The field trial: frame loss on a real hop

The field trial is the test that a repeater lives or dies by, and it measures frame loss, not voltage. Set the repeater at the proposed mounting point, put a sensor at the far end of the link and a panel at the near end, close the relay path and send 1,000 frames at the protocol's normal rate. Count the frames that arrive, the duplicate relays and the worst-case latency. A good installation loses fewer than one frame in a thousand and relays no duplicates.

Run the trial twice: once with the site empty and once with the site in its normal state, because stock, vehicles and stock in a warehouse change the link by 10-30 dB. Log the RSSI at both ends and the pack voltage at the start and end; then repeat the trial at the coldest hour available and, if the site is accessible, after a night in a freezer if the product is declared for -25 °C.

The 21-day soak is the last item: the repeater running on its panel with the normal frame load, logging pack voltage, internal temperature and the count of relayed frames. At the end, disconnect the panel and confirm the reserve by running until the low-battery warning. That number, 100-150 days, is the one that goes on the datasheet and the one the customer's maintenance planner will use.


| Field test | Method | Pass criterion | Logged |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| F | r | a | m | e |  | l | o | s | s |
| 1 | , | 0 | 0 | 0 |  | f | r | a | m | e | s | , |  | n | o | r | m | a | l |  | r | a | t | e |
| u | n | d | e | r |  | 0 | . | 1 | % |  | l | o | s | t |
| f | r | a | m | e |  | l | o | g | , |  | l | a | t | e | n | c | y |



## The test matrix and the calendar

The matrix is the shortest in this batch because the product has few functions. Radio (2-3 weeks), EMC (1-2 weeks), system latency and supervision (1 week on the bench), climate and IP65 (3-4 weeks, with the battery evidence in parallel), the battery (4-6 weeks) and the field trial (4 weeks, overlapping). The critical path is the environmental sequence plus the field trial, and the most common reason for a second round is a change to the antenna position or the pack after the radio report.

The battery's role is quiet and decisive. Its quiescent current, self-discharge and cold capacity appear in the reserve, the soak and the frame-loss trial, and its safety report appears in the submittal. A 3S 2.0 Ah low-self-discharge pack with a 5 µA board is the whole design; everything else is the radio.


| Stage | Weeks | Gate | Evidence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R | a | d | i | o |
| 2 | - | 3 |
| E | N |  | 3 | 0 | 0 |  | 2 | 2 | 0 |  | p | o | w | e | r | , |  | d | u | t | y | , |  | s | e | n | s | i | t | i | v | i | t | y |
| r | a | d | i | o |  | r | e | p | o | r | t |

## Syndication and live links

- Canonical Ueeshop article: https://weijiangpower.com/news/solar-wireless-alarm-repeater-testing-certification-en-300-220-en-50131
- GitHub note: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH68-S16C.md
- Series index: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH68-INDEX.md
- LinkedIn company page: https://www.linkedin.com/company/weijiang-power
- Telegram channel: https://t.me/weijiangpower
- WhatsApp channel: https://whatsapp.com/channel/0029Vb9GVbiADTO7kZ926F3e

All currents, energies and runtimes are design values. Verify the actual listening duty, preamble-sampling average, regulator quiescent current, relayed frame rate and local winter solar yield before production.

