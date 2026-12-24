# Solar Wireless Alarm Repeater Load Profile: Listening for 3% of the Time and Talking for 0.01%

**Series:** Solar Wireless Alarm Repeater NiMH Power · S16A · A · Load profile and principles  
**Canonical:** https://weijiangpower.com/news/solar-wireless-alarm-repeater-load-profile-listening-duty  
**Publisher:** Weijiang Power (Huizhou Shenzhou Super Power Technology)  
**Scope:** NiMH cells and packs. Lithium is mentioned only as a boundary, not as a product claim.

A repeater is the only security device that spends its life listening. A sensor sleeps until a door opens; a repeater has to be awake when a sensor's frame arrives, or the frame is lost. That requirement collides with a receiver that draws 10-15 mA and a solar panel the size of a paperback. The resolution is a listening schedule: the repeater samples the channel for a few tens of milliseconds every second, the sensors that rely on it send a longer wake-up preamble, and the average current drops from 12 mA to 360 µA.

This is the load-profile paper of the solar wireless alarm repeater series. It compares the listening strategies, counts what a relayed frame and a supervision heartbeat cost, places the self-discharge of a 3S pack next to the radio budget, and shows what the EN 300 220 duty-cycle limits mean for the transmit side. The next two papers cover pack selection and the test and certification route.


## Key facts at a glance

The values below are representative of a 3.6 V, 868 MHz FSK repeater with a low-power receiver, a microcontroller in sleep and a 3S AA NiMH pack. They are illustrative of a product class, to be re-measured on the actual hardware and protocol.

- Continuous reception at 12 mA is 288 mAh a day at 3.6 V, which needs a 2-3 W panel and a 2.0-2.5 Ah pack.
- Preamble sampling: 30 ms on, 1 s period, at 12 mA is 0.36 mA average, 8.6 mAh a day.
- A relayed frame: 40 mA at +10 dBm for 40 ms is 0.44 µAh; 100 frames a day is 0.044 mAh.
- Receiver sensitivity at 868 MHz is typically -105 to -110 dBm at 50 kbps; a single hop doubles the link margin in dB terms only if the repeater hears both ends above -95 dBm.
- EN 300 220 duty cycle in 868.0-868.6 MHz is 1%; 40 ms frames mean 900 frames an hour could be sent before the band limit is reached.
- MCU sleep with RTC is 1.5-2.5 µA; the buck or LDO quiescent at 50 µA would add 1.2 mAh a day, so a low-Iq regulator is mandatory.
- Self-discharge at 3% a month on a 2.0 Ah pack is 2 mAh a day, about a sixth of the listening budget and twice the frame budget.
- Standards: EN 50131-1:2020 for the system, EN 300 220-2 for 868 MHz, EN 300 328 for 2.4 GHz, EN 50130-4/-5 for EMC and climate, IEC 62133-1 for the cells.


## What a repeater is asked to do

A wireless alarm repeater sits between a sensor and a control panel when the direct path is too long, too obstructed or too reflective for a reliable link. It receives the sensor's frame, checks it, waits a random backoff and retransmits it, usually with a hop count so that loops and duplicate relays are suppressed. In a house it is a mains-powered box on a landing; on a farm, a container yard, a self-storage site, a marina or a solar-powered gate it has to run from a battery and a small panel.

The requirement that makes the repeater's energy budget different from every sensor in this series is availability. A sensor can afford to be deaf for 90% of the time because it is the source of the event. A repeater is in the path of somebody else's event, so every millisecond it is not listening is a millisecond in which a sensor's frame can be missed. The whole design is a negotiation between the listening duty cycle and the sensor's willingness to send a longer preamble or repeat the frame.

The system standard treats the repeater as part of an intrusion alarm system: EN 50131-1:2020 sets the grade and environmental class, EN 50130-4 and -5 the immunity and climate, EN 300 220 the radio duty cycle, and EN 50130-4 the EMC. There is no product standard for repeaters, which means the system test is the only test, and the repeater's latency and reliability show up as the panel's alarm time.


| Function | What good looks like | Load consequence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L | i | s | t | e | n | i | n | g |
| f | r | a | m | e |  | h | e | a | r | d |  | o | n |  | t | h | e |  | f | i | r | s | t |  | p | a | s | s | , |  | 9 | 9 | % | + |
| r | e | c | e | i | v | e | r |  | d | u | t | y |  | c | y | c | l | e |



## Three listening strategies and their currents

Continuous reception is the baseline: a 868 MHz FSK receiver at 50 kbps draws 10-14 mA, so 12 mA average is 288 mAh a day and 1.04 Wh at 3.6 V. A 2 W panel and a 2.5 Ah pack would cover it, but the product would be a big box on a pole and the panel would be the dominant cost. It is the honest choice only where the repeater is mains-powered or where the site is a large commercial installation with a 12 V system.

Preamble sampling is the standard low-power answer. The receiver sleeps for most of a period and wakes for a window of 20-50 ms to check the channel; a sensor that needs the repeater sends a wake-up preamble longer than the period, and the repeater hears at least the tail of it and stays awake to receive the frame. At 30 ms on, 1 s period and 12 mA, the average is 0.36 mA, 8.6 mAh a day, a 33-fold saving. The price is paid by the sensor: its preamble grows from 5 ms to 1 s, which costs the sensor 40 mA for an extra second, or 11 µAh per event, still trivial.

A synchronised schedule is the third option. The panel, the sensors and the repeater share a clock and wake in fixed windows, so the repeater listens for 40-100 ms every 1-5 seconds. It saves another factor of two to five, but it ties every sensor to the repeater's schedule and makes the system a single vendor's ecosystem. For a product sold as an add-on to existing 868 MHz sensors, preamble sampling is the only strategy that works with what is already installed.


| Listening strategy | Average current at 3.6 V | Charge per day | Cost paid by the sensor | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| C | o | n | t | i | n | u | o | u | s |  | R | X |
| 1 | 2 |  | m | A |
| 2 | 8 | 8 |  | m | A | h |
| n | o | n | e |
| m | a | i | n | s |  | o | r |  | 1 | 2 |  | V |  | s | y | s | t | e | m | s |



## What a relayed frame and a heartbeat cost

A relayed frame is 30-60 ms of air time at 50 kbps including preamble, header, payload, CRC and the acknowledgment if the protocol uses one. The transmitter draws 35-45 mA at +10 dBm, so a frame is 0.4-0.6 µAh. A busy system might relay 100 frames a day, which is 0.05 mAh, less than one percent of the listening budget. Even 1,000 frames a day is 0.5 mAh, and that is where the EN 300 220 duty-cycle limits start to matter rather than the battery.

The supervision heartbeat is the repeater's own transmission to the panel: every 30-60 minutes it sends a short frame so the panel knows the repeater is alive. At 40 mA for 30 ms every 30 minutes that is 0.03 mAh a day, negligible. The repeater also has to hear the panel's acknowledgment if the protocol is two-way; that receive window is a few milliseconds after each transmission and is included in the frame cost.

The number that surprises designers is the idle chain: the microcontroller's sleep current, the receiver's sleep current, the regulator's quiescent current and the leakage of the antenna switch. A 50 µA LDO quiescent is 1.2 mAh a day, which is 14% of the listening budget; a 5 µA regulator is 0.12 mAh. The difference between a good and a bad repeater is a part chosen in the power supply rather than the radio.


| Item | Current or pulse | Per day | Share of 12 mAh |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R | e | l | a | y | e | d |  | f | r | a | m | e | s | , |  | 1 | 0 | 0 |  | p | e | r |  | d | a | y |
| 4 | 0 |  | m | A | , |  | 4 | 0 |  | m | s |  | e | a | c | h |
| 0 | . | 0 | 4 | 4 |  | m | A | h |
| 0 | . | 4 | % |



## The 868 MHz duty cycle and what it means for the repeater

EN 300 220-2 limits both power and duty cycle in the 868 MHz band. In the 868.0-868.6 MHz sub-band a transmitter may use 25 mW ERP with a 1% duty cycle; in 868.7-869.2 MHz the limit is 0.1%; in 869.4-869.65 MHz it is 500 mW at 10%; and in 869.7-870 MHz it is 25 mW at 1%. For a repeater the relevant question is not the average but the peak hour: at 40 ms per frame, 1% duty allows 900 frames per hour, which is far above any credible alarm system's traffic.

The duty-cycle limit is therefore not a battery constraint at all; it is a channel-sharing rule that keeps the repeater from blocking the sensors it serves. The real radio constraint is the receiver's own performance: sensitivity, blocking and the ability to hear a weak sensor frame 10-20 dB below the panel's transmissions. A repeater that amplifies everything equally adds noise; a repeater that receives, checks the CRC and retransmits a clean frame regenerates the signal and is the only kind that doubles range honestly.

If the product uses 2.4 GHz instead of 868 MHz, EN 300 328 applies with its duty-cycle or adaptive-frequency-agility rules, and the receiver current is the same order. The choice is usually made by the panel ecosystem, not by the repeater: a repeater has to speak the protocol its sensors speak, and the energy budget only follows.


| Sub-band | Power limit | Duty limit | Frames per hour at 40 ms |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 8 | 6 | 8 | . | 0 | - | 8 | 6 | 8 | . | 6 |  | M | H | z |
| 2 | 5 |  | m | W |  | E | R | P |
| 1 | % |
| 9 | 0 | 0 |



## Range, placement and the receive current nobody budgets for

A repeater doubles the range of a link only if it is placed where it hears both the sensor and the panel at least as well as they hear each other. The usual rule is -95 dBm at both ends, which is 10-15 dB above the receiver's sensitivity of -105 to -110 dBm. The installer's tool is an RSSI reading from the repeater's own radio, and the product should expose it: a repeater that reports its RSSI to the panel on each heartbeat turns commissioning from guesswork into a number.

The receive current nobody budgets for is the one during an event. When the repeater hears a preamble it stays awake through the frame, then transmits, then may stay awake for an acknowledgment. For a 200 ms event at 12 mA that is 0.67 µAh per event, thirty times the transmit charge but still irrelevant beside the 8.6 mAh a day of listening. What is not irrelevant is the firmware that leaves the receiver on after the event for a timeout of two seconds: at 100 events a day that is 0.67 mAh a day, 8% of the budget, and it is a bug rather than a design choice.

The last placement factor is the enclosure. A 868 MHz antenna inside a die-cast box loses 10-20 dB to the metal; a plastic radome with the antenna on the outside loses none. The repeater's housing is therefore a radio component, and the antenna should be a quarter-wave or a printed inverted-F on the edge of the board farthest from the pack and the regulator.


| Placement factor | Typical effect | Design or install answer |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R | S | S | I |  | a | t |  | b | o | t | h |  | e | n | d | s |
| - | 9 | 5 |  | d | B | m |  | t | a | r | g | e | t |
| R | S | S | I |  | r | e | p | o | r | t | i | n | g |  | o | n |  | h | e | a | r | t | b | e | a | t |



## The daily budget and the reserve it implies

Adding the rows gives a budget of about 12 mAh a day at 3.6 V for a preamble-sampling repeater: 8.6 mAh listening, 0.05 mAh frames, 0.03 mAh heartbeat, 0.05 mAh MCU, 1.2 mAh regulator quiescent and 2.0 mAh self-discharge. The single biggest line after listening is self-discharge, which is why a low-self-discharge 2.0 Ah pack is the right choice and a cheap 2.5 Ah cell is not.

At 12 mAh a day, a 2.0 Ah pack at 90% depth of discharge carries 150 days with no sun. A 0.5 W panel at 50 °N delivers about 0.30 Wh a day in December, 83 mAh at 3.6 V, seven times the load; a 1 W panel gives a factor of fourteen. The panel is small because the listening duty cycle is small; the 30 ms per second schedule is worth more than any other decision in the product.

The reserve also has to cover an event storm: a site where every door opens at once, 500 frames in a minute. That is 500 times 0.44 µAh of transmit plus the receive windows, about 0.3 mAh, which is 2.5% of one day's budget. A repeater never fails because of too many events; it fails because of a leaky regulator or a cell that self-discharges faster than the panel replaces.


| Budget item | mAh/day | Share |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L | i | s | t | e | n | i | n | g | , |  | 3 | 0 |  | m | s |  | p | e | r |  | 1 |  | s |
| 8 | . | 6 |
| 7 | 2 | % |



## What the load profile forces on the pack and the panel

Four requirements come out of the profile: a 3.6 V pack of 2.0 Ah low-self-discharge cells, a regulator with a quiescent current under 5 µA, a panel of 0.5-1 W at 6 V, and a charger that does not float the pack. The peak is 40-60 mA for 40 ms, which any AA cell delivers with 20 mV of sag, so the pack resistance is not a constraint; what is a constraint is the sleep current of every part on the board.

The charger has to be as careful as the rest. A 0.5 W panel delivers 80-90 mA at 6 V, which is 0.04-0.05 C on a 2.0 Ah pack, so a simple current-limited buck with a voltage hysteresis and a temperature inhibit is enough. Its quiescent current must be under 2 µA or it becomes the second-largest load in the product, and the panel must be blocked from leaking back at night.

The next paper compares the 3S AA format with 3S 18650 and with a 2S arrangement, and writes the charger and mechanical specification that makes these requirements testable.


| Output | Number | Fixes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| D | a | i | l | y |  | l | o | a | d |
| 1 | 2 |  | m | A | h | / | d | a | y |
| 2 | . | 0 |  | A | h |  | p | a | c | k | , |  | 0 | . | 5 | - | 1 |  | W |  | p | a | n | e | l |



## Three things to remember about this load profile

Listening is the load. Continuous reception at 12 mA costs 288 mAh a day; preamble sampling at 3% costs 8.6 mAh, and the sensor pays for it with a longer preamble that costs it 11 µAh per event. The trade is thirty times in the repeater's favour.

Self-discharge and the regulator's quiescent current are the two quiet lines that decide whether the product meets its reserve. A 50 µA regulator is 1.2 mAh a day and a 2.0 Ah LSD pack is 2.0 mAh a day; neither shows up on the radio datasheet.

The duty-cycle limits of EN 300 220 are not a battery constraint: 1% at 40 ms per frame allows 900 frames an hour. The radio constraint that matters is sensitivity and placement, which is why the next paper spends its time on the pack, the regulator and the antenna.


| Takeaway | Number | Consequence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L | i | s | t | e | n | i | n | g |  | d | o | m | i | n | a | t | e | s |
| 8 | . | 6 |  | o | f |  | 1 | 2 |  | m | A | h | / | d | a | y |
| d | u | t | y | - | c | y | c | l | e |  | t | h | e |  | r | e | c | e | i | v | e | r | , |  | l | e | n | g | t | h | e | n |  | s | e | n | s | o | r |  | p | r | e | a | m | b | l | e |

## Syndication and live links

- Canonical Ueeshop article: https://weijiangpower.com/news/solar-wireless-alarm-repeater-load-profile-listening-duty
- GitHub note: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH68-S16A.md
- Series index: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH68-INDEX.md
- LinkedIn company page: https://www.linkedin.com/company/weijiang-power
- Telegram channel: https://t.me/weijiangpower
- WhatsApp channel: https://whatsapp.com/channel/0029Vb9GVbiADTO7kZ926F3e

All currents, energies and runtimes are design values. Verify the actual listening duty, preamble-sampling average, regulator quiescent current, relayed frame rate and local winter solar yield before production.

