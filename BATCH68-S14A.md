# Solar Door and Window Contact Sensor Load Profile: A Sensor That Lives in Sleep and a Battery Sized by Its Own Self-Discharge

**Series:** Solar Door and Window Contact Sensor NiMH Power · S14A · A · Load profile and principles  
**Canonical:** https://weijiangpower.com/news/solar-door-window-contact-sensor-load-profile-standby  
**Publisher:** Weijiang Power (Huizhou Shenzhou Super Power Technology)  
**Scope:** NiMH cells and packs. Lithium is mentioned only as a boundary, not as a product claim.

The most efficient security sensor is the one that draws nothing until a door moves. A magnetic window contact has no heater, no sensor chamber and no display. It has a switch that is either open or closed, a microcontroller that is asleep, and a radio that wakes for thirty milliseconds when the contact changes state. The whole event might cost one microampere-hour. What drains the battery, day after day, is the cell quietly discharging into its own separator.

This is the load-profile paper of the solar door and window contact sensor series. It puts a current on every part of the product, the reed sampling, the Hall-switch alternative, the microcontroller sleep, the event burst, the supervision heartbeat and self-discharge, and shows why the magnetic gap and the cell chemistry, not the radio, decide how long the product lasts. The next two papers cover pack selection and the test and certification route.


## Key facts at a glance

The values below are representative for a 3.6 V, 868 MHz wireless opening contact with one or two reed switches, a tamper switch, a microcontroller in sleep and a 3S AAA NiMH pack. They are illustrative of a product class rather than measurements of one model.

- Reed sampling: 30 µs excitation pulses at 10 Hz draw under 0.01 µA average; the pull-up during sleep is zero.
- Nano-power Hall switch: 1.5-5 µA continuous, which is 15-50 times the average current of a sampled reed.
- MCU sleep: 1-2 µA with the RTC running; a wake and read costs 0.1-0.3 µAh.
- 868 MHz event burst: 40 mA for 30 ms, repeated three times, is about 1 µAh per event.
- Supervision heartbeat every 30 minutes is 0.03 mAh a day; 200 events a day is 0.2 mAh a day.
- Self-discharge at 3% a month on a 1.0 Ah pack: 30 mAh a month, about 1 mAh a day, 10-20 times the entire event load.
- Magnet gap: 15-25 mm on plastic and aluminium frames, 8-12 mm on a steel frame or a steel door, because steel shunts the flux.
- EN 50131-2-6 covers magnetic opening contacts, EN 50131-1:2020 sets the system grades, and EN 50130-5 Class IV covers outdoor -25 °C to 70 °C.


## The sensor that lives in standby

A door or window contact is the most numerous device in any alarm system: a house has ten to thirty of them, a warehouse has hundreds. It is also the least demanding. Its only job is to report that a magnet has moved away from or back to a switch, with an identity code that the panel trusts, quickly enough to catch a door being forced and rarely enough to look supervised. A battery-powered contact with a ten-year life and a coin cell is the classic design; a rechargeable solar version exists for the cases where replacement is expensive or impossible: a roof skylight, a container door, a field gate, a pier door, a cold-store door that is opened two hundred times a day.

What makes the contact different from every other sensor in this series is that its standby load is so small that the battery's own shelf behaviour is the largest term in the budget. There is no heater to duty-cycle, no sensor film to settle, no amplifier to keep biased. The design question is not how much energy an event costs, but how little can be consumed between events, and whether that amount is smaller than the pack's self-discharge.

The standards treat the product as part of an intrusion and hold-up system. EN 50131-1:2020 sets the system performance grades and the environmental classes, and EN 50131-2-6 is the product standard for magnetic opening contacts: it fixes how the gap is measured, how many operations the contact shall survive and how it shall respond to tampering. For a solar product the battery has to hold up through the same tests, and the standards do not care that the pack is rechargeable, only that the contact reports when it should.


| Property | Door and window contact | Implication |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| S | t | a | n | d | b | y |  | l | o | a | d |
| 3 | - | 8 |  | µ | A |  | t | o | t | a | l |
| d | o | m | i | n | a | t | e | d |  | b | y |  | s | e | l | f | - | d | i | s | c | h | a | r | g | e | , |  | n | o | t |  | b | y |  | e | v | e | n | t | s |



## Two ways to sense a magnet without drawing current

The reed switch is a glass capsule containing two ferromagnetic blades separated by a small gap. An external magnetic field makes the blades cling and closes the circuit; there is no contact potential, no bias current and no wear in the silicon sense, only a mechanical flexure rated for millions of operations. In a battery contact the reed is not biased continuously. The microcontroller drives a 30 µs excitation pulse through it at 10 Hz, samples the pin with a comparator and goes back to sleep. The average current of that scheme is 20 µA times a duty cycle of 0.0003, which is under 0.01 µA, indistinguishable from zero.

The alternative is a solid-state sensor: a Hall switch with a 1.5-5 µA average current, or an anisotropic magnetoresistive bridge that needs a few hundred microamps pulsed. The Hall part costs 15-50 times the average current of the sampled reed, which converts to 0.003-0.01 mAh a day, still tiny, but it offers something the reed cannot: a continuous, bounce-free output, orientation independence, and no glass. It is the correct choice where the contact must detect the field from any direction or where vibration would flex a reed, and the wrong choice where the gap has to be 20 mm on a steel frame.

There is a third option some designs use: a reed that is read only on wake, with an accelerometer or a piezo element as the wake-up trigger. That adds cost and a new failure mode. For a solar contact the simplest architecture wins because every additional microamp has to be paid for by a larger panel or a shorter reserve, and the reed's zero-bias behaviour is hard to beat.


| Sensing element | Average current | Charge per day | Gap on steel | Best use |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R | e | e | d | , |  | s | a | m | p | l | e | d |  | 3 | 0 |  | µ | s |  | a | t |  | 1 | 0 |  | H | z |
| u | n | d | e | r |  | 0 | . | 0 | 1 |  | µ | A |
| 0 | . | 0 | 0 | 0 | 0 | 2 |  | m | A | h |
| 8 | - | 1 | 2 |  | m | m |
| l | o | w | e | s | t |  | p | o | w | e | r | , |  | s | t | a | n | d | a | r | d |



## The event: wake, debounce, encrypt and transmit

An event begins when the sampled reed no longer matches the stored state. The microcontroller wakes fully, waits out a debounce window of 20-100 ms to reject vibration and contact bounce, reads both the contact and the tamper switch, builds an encrypted frame and keys the transmitter. The radio draws 35-45 mA at +10 dBm for 25-40 ms, and a reliable contact sends the frame three times spaced by random backoff to beat collisions. One event is therefore 40 mA for about 90 ms of radio time, roughly 1 µAh, or 0.001 mAh.

The numbers stay small even at warehouse rates. A loading-bay door that opens 200 times a day costs 0.2 mAh a day; a house window that opens twice a day costs 0.002 mAh. The reason a contact still needs careful current budgeting is the rest of the time: the MCU sleep current, the leakage of the excitation circuit when the reed is open, the tamper loop bias and the supervision heartbeat add up to 1-8 µA, and that becomes the 0.02-0.2 mAh a day that competes with self-discharge.

The event also has a duration requirement that is electrical rather than statistical. EN 50131-2-6 checks that the contact reports the opening within its specified time and that a closed contact reports a restoral, which is why the firmware must not be allowed to coalesce two events into one. A low-power radio that sleeps for 5 seconds to save current would be cheap on the budget and fail the latency test; the design keeps the receiver off and the transmitter instant.


| Event phase | Current | Duration | Charge |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| W | a | k | e |  | a | n | d |  | r | e | a | d |
| 1 | . | 5 |  | m | A |
| 5 |  | m | s |
| 0 | . | 0 | 0 | 2 |  | µ | A | h |



## The standby budget: microamps against self-discharge

Add up the standby terms for a well-designed contact and the total is 5-8 µA: 1.5 µA for the MCU with its RTC, 0.5 µA for the reed excitation average, 1-2 µA for the tamper loop and the comparator reference, 1 µA for the radio's sleep and 0.5 µA for board leakage. That is 0.04-0.06 mAh a day. Now add the self-discharge of a 3S AAA pack at 1.0 Ah: 3% a month is 30 mAh a month, 1 mAh a day. The self-discharge is twenty times the standby electronics and five times a heavy event day.

This inversion decides the whole design. It means that the pack should be the lowest-self-discharge cell available rather than the highest-capacity one, that a smaller pack with better retention can beat a larger pack with worse retention, and that the panel only has to replace about 1 mAh a day plus the events. It also means the charger is far more important than its small power suggests: a 1 mA parasitic trickle during full charge is a 50% increase in the daily load.

The second consequence is that the battery's voltage does not tell the truth. NiMH holds 1.2-1.25 V per cell across most of its range, so a fuel gauge based on voltage is blind through the whole plateau. For a contact the right gauge is a coulomb counter with a low-current sense, or a learned model that counts events and time since the last full charge, and it must warn at a state of charge high enough to leave thirty days of events and heartbeats.


| Standby item | Current | Charge per day |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| M | C | U |  | s | l | e | e | p |  | w | i | t | h |  | R | T | C |
| 1 | . | 5 |  | µ | A |
| 0 | . | 0 | 3 | 6 |  | m | A | h |



## The gap is an electrical specification: magnet, frame and alignment

EN 50131-2-6 measures the operate and release gap, and the gap depends on the magnet, the reed and what the frame is made of. A 10 mm NdFeB cylinder magnet paired with a 15 mm reed gives 18-25 mm on a plastic or aluminium window frame, 12-18 mm on uPVC with a steel reinforcement, and only 8-12 mm on an unshielded steel door, because steel with a high permeability shunts the field away from the reed. Every catalogue gap is quoted on a steel-cancelling fixture; the installer's gap on the actual door is what has to be certified.

Temperature moves the magnet too. NdFeB loses about 0.12% of its remanence per K, so a magnet at -25 °C is roughly 5% stronger and at 70 °C about 6% weaker than at 20 °C. Ferrite magnets lose far more and are the wrong choice for an outdoor contact. The release gap, where the contact reports restored, is always smaller than the operate gap, typically by 30-40%, so the mechanical mounting has to keep the closing alignment inside a window that covers both thresholds across temperature.

The installer also brings two failure modes that are not in the magnet datasheet. Aluminium and uPVC do not hold flush screws the way wood does, and a contact that stands 1 mm off the frame loses 2-3 mm of gap. A second magnet nearby, such as a second window contact on a paired sash, can bias the reed and shift both thresholds. The design answer is a mounting plate with a thickness gauge, an alignment mark on both halves, and firmware that can report a marginal gap as a maintenance warning rather than a tamper alarm.


| Frame material | Operate gap | Release gap | Risk |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P | l | a | s | t | i | c |  | o | r |  | u | P | V | C | , |  | n | o |  | s | t | e | e | l |
| 1 | 8 | - | 2 | 5 |  | m | m |
| 1 | 2 | - | 1 | 8 |  | m | m |
| l | o | w | , |  | s | t | a | n | d | a | r | d |



## What a contact's day looks like in three installations

Three installations cover the range. A bedroom window in a temperate house: two openings a day, a heartbeat every 30 minutes, an average of 4.5 µA and 1.1 mAh a day including self-discharge, and a 1.0 Ah pack that would self-discharge in three years without a panel. A warehouse loading-bay door at 200 openings a day: 0.2 mAh of events on top of the same 1.1 mAh, still less than 20% of the total. A field gate in a national-park management area at -20 °C in winter: events are few, but the pack loses capacity and the panel loses yield in the same month.

The solar panel that fits these numbers is small: 0.2-0.5 W at 6 V, enough to deliver 30-100 mAh a day in December at 50 °N and 150-400 mAh a day in June. The panel is not there to run the events; it is there to replace self-discharge and keep the pack above 60% state of charge through the winter. Where the contact is indoors and never sees daylight, an indoor amorphous-silicon cell under a 200 lux room light delivers 5-30 µAh a day, which covers the events in a home but not the self-discharge, and the pack then becomes a five-to-seven-year component.

The third installation is the reason the next paper exists. A container yard gate contact on a steel door at 70 °C in summer and -20 °C in winter, opened 200 times a day, is the case where the 3S AAA pack, the gap derating and the panel sizing all have to be designed together rather than in sequence.


| Installation | Events per day | Total mAh/day | Panel | Reserve |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| B | e | d | r | o | o | m |  | w | i | n | d | o | w |
| 2 |
| 1 | . | 1 | 3 |
| 0 | . | 2 |  | W |  | i | n | d | o | o | r |  | o | r |  | 0 | . | 3 |  | W |  | o | u | t | d | o | o | r |
| 3 | + |  | y | e | a | r | s | , |  | o | r |  | i | n | d | e | f | i | n | i | t | e |  | w | i | t | h |  | p | a | n | e | l |



## What the load profile forces on the pack and the panel

The load profile produces four requirements. The pack must be low self-discharge, because self-discharge is the load. It must tolerate a small continuous trickle without venting, because the panel is always connected. It must give a stable voltage at -25 °C for a 40 mA burst that lasts 90 ms, which any AAA cell does. And it must have a low enough profile to fit a 25-30 mm deep housing beside the reed and the magnet.

The panel must be able to deliver its 0.2-0.5 W into a 4.2 V charge rail through a buck that stops charging when the pack is full, since a float voltage on NiMH is a slow death. The charge controller's quiescent current matters as much as its efficiency: a controller that draws 100 µA from the panel at night consumes 2.4 mAh a day from the pack, twice the entire standby budget, so the controller must be a nanowatt part or be switched off between daily top-ups.

The last requirement is the one that is easy to forget: the panel itself is a leak. A solar panel in the dark is a diode in reverse, and a buck converter's input capacitance can pull microamps from the pack unless the controller disconnects the panel or the cell at night. The next paper compares the pack formats and writes the charger specification that makes these four requirements testable.


| Output of the profile | Number | Fixes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| D | a | i | l | y |  | l | o | a | d |
| 1 | . | 1 | - | 1 | . | 4 |  | m | A | h | / | d | a | y |
| 0 | . | 1 | 5 | - | 0 | . | 5 |  | W |  | p | a | n | e | l | , |  | L | S | D |  | c | e | l | l |  | b | l | e | n | d |



## Three things to remember about this load profile

The contact's event is almost free and its standby is almost nothing; the cell's own self-discharge is the load. A 1.0 Ah low-self-discharge pack loses 1 mAh a day to its separator and 0.04-0.06 mAh to its electronics. Any design decision that does not address self-discharge is optimising the wrong term.

The magnetic gap is an electrical specification. Steel frames shunt the field, temperature derates the magnet by about 0.12% per K for NdFeB, and the release gap is 30-40% short of the operate gap. A product certified on a 25 mm plastic gap and installed on a steel door with a 7 mm gap at 70 °C is a product that reports tamper instead of opening.

The panel is tiny but the controller has to be honest: nanowatt quiescent current, no float voltage, no reverse leak at night. Those three details are worth more than the panel's wattage, and they are the first thing the next paper tests.


| Takeaway | Number | Consequence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| S | e | l | f | - | d | i | s | c | h | a | r | g | e |  | d | o | m | i | n | a | t | e | s |
| 1 |  | m | A | h | / | d | a | y |  | o | f |  | 1 | . | 1 | 3 |
| l | o | w | - | s | e | l | f | - | d | i | s | c | h | a | r | g | e |  | c | h | e | m | i | s | t | r | y |  | b | u | y | s |  | m | o | r | e |  | l | i | f | e |  | t | h | a | n |  | c | a | p | a | c | i | t | y |

## Syndication and live links

- Canonical Ueeshop article: https://weijiangpower.com/news/solar-door-window-contact-sensor-load-profile-standby
- GitHub note: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH68-S14A.md
- Series index: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH68-INDEX.md
- LinkedIn company page: https://www.linkedin.com/company/weijiang-power
- Telegram channel: https://t.me/weijiangpower
- WhatsApp channel: https://whatsapp.com/channel/0029Vb9GVbiADTO7kZ926F3e

All currents, energies and runtimes are design values. Verify the actual sleep current, reed sampling average, event rate, magnet gap on the target frame material and local winter solar yield before production.

