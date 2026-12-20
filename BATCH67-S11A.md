# What a Solar Driveway Alarm Demands from a NiMH Pack: PIR Sleep, Detection Wake, 433/868 MHz Transmit, Vehicle Events and Cold-Night Margin

**Series:** Solar Driveway Alarm NiMH Power · S11A · A · Load profile and principles  
**Canonical:** https://weijiangpower.com/news/solar-driveway-alarm-nimh-load-profile-pir-sleep-detection-wake-433-868-mhz-transmit-vehicle-events-cold-night-margin  
**Publisher:** Weijiang Power (Huizhou Shenzhou Super Power Technology)  
**Scope:** NiMH cells and packs. Lithium is mentioned only as a boundary, not as a product claim.

A driveway alarm is the simplest product in the solar perimeter cluster, and the one where the battery is decided by what happens when nothing happens. A PIR sensor on a post watches the drive, wakes for a tenth of a second when a car or a person crosses its pattern, sends a short burst at 433 or 868 MHz to the chime inside the house, and goes back to sleep at under twenty microamps.

This is the load-profile paper of the solar driveway alarm series. It separates the PIR sleep current, the detection wake, the transmit burst, the number of events a real driveway generates, and the self-discharge of the cell, and gives each one a current, a duration and a charge in milliampere-hours at 3.6 V. The next two papers cover pack selection and the test and certification route.


## Key facts at a glance

Design values for an outdoor solar-powered PIR transmitter with a 3.6 V 3S NiMH pack, a 0.3-1 W solar panel and a 433 or 868 MHz link to a mains-powered indoor chime. They are typical figures for the class, not catalogue maxima; confirm them against the actual PIR lens, radio and firmware.

- Sleep is 8-20 µA: the PIR front end, the comparator and the MCU sleep timer draw under twenty microamps at 3.6 V, which is 0.19-0.48 mAh over a day.
- One event costs 0.002-0.003 mAh: a 50-200 ms controller wake at 2-8 mA, then 2-3 transmit bursts of 30-100 ms at 25-40 mA on 433 MHz or 40-80 mA on 868 MHz.
- A vehicle is two events: a car approaching and leaving the PIR pattern gives a wake on entry and another on exit; a busy household driveway logs 20-40 events a day and a quiet walkway 5-15.
- The radio peak is the design driver: 25-80 mA for 100-300 ms is small in energy and large enough to sag a 250 mΩ pack by 0.02-0.05 V, which is the number that matters at -20 C.
- Self-discharge dominates the day: a 2.0 Ah LSD pack loses 10-15% a month, 6.7-10 mAh a day, against 0.3-1.0 mAh for all the electronics and events together.
- The daily budget is 8-12 mAh/day at 3.6 V: 0.03-0.04 Wh a day. A 3S 2.0 Ah pack covers 140-180 sunless days at 70% depth of discharge, and a 0.5 W panel returns 30-55 mAh/day in December.
- Cold is a voltage event: at -20 C a 3S AA pack at 20% state of charge sags to about 3.1-3.2 V on a 50 mA burst, which is the margin to a 3.0 V brown-out that the design has to keep.
- NiMH boundary: a post that is in deep shade all winter, or a site that needs a camera or a 4G uplink on the transmitter, is a Li-ion design; sealed NiMH fits the PIR-only, daylight-assisted post.


## A driveway alarm is a PIR sensor that calls the house

The product has two halves. Outdoors, a weatherproof transmitter holds a PIR sensor with a Fresnel lens, a small controller, a radio and a battery behind a solar panel. Indoors, a plug-in chime holds a receiver, a speaker and, in some models, a second radio or a Wi-Fi bridge. The outdoor half is the one that has to survive five to ten years on a post with no mains cable, and the one whose battery is the subject of this paper.

The transmitter is almost always asleep. Its PIR front end is an analogue amplifier and a window comparator that watch the output of a pyroelectric element; when the voltage crosses a threshold the comparator wakes the controller, the controller confirms the event with a second sample and a short firmware filter, encodes a message and fires the radio. The sequence takes 50-300 ms and ends with the controller back in deep sleep.

The block list in the table is what the pack sees, with a typical value and the failure each block contributes to the design.


| Block | Typical value at 3.6 V | When it draws | What it sets |
| --- | --- | --- | --- |
| PIR front end and comparator | 5-15 µA | always | standby floor |
| MCU sleep timer | 2-5 µA | always | supervision and wake-up |
| Detection wake | 2-8 mA | 50-200 ms per event | event overhead |
| Radio transmit, 433 MHz | 25-40 mA | 30-100 ms, 2-3 bursts | event energy |
| Radio transmit, 868 MHz | 40-80 mA | 30-100 ms, 2-3 bursts | peak current |
| Status LED | 1-3 mA | 1 ms per event | user feedback |
| Charger quiescent | 8-20 µA | dark hours | standby floor |
| Temperature sensor | 100-200 µA | 200 ms per event | cold-night compensation |



## Sleep current and the PIR front end

The PIR front end never sleeps. A pyroelectric element is a capacitor that produces a charge when its temperature changes, and the amplifier and window comparator that read it draw 5-15 µA continuously. That is the price of a sensor that can wake the system at all. The MCU sleep timer adds 2-5 µA and the dark-panel charger quiescent current another 8-20 µA, so the standby floor of a well-designed post is 25-50 µA, 0.6-1.1 mAh a day.

Firmware can reduce the floor without touching the analogue part. A 433 or 868 MHz receiver is not needed on the transmitter, so there is no listening window; the only timer is the periodic PIR self-test and the firmware housekeeping every few hours. If a receiver is added for bidirectional pairing, its sleep current of 3-8 µA has to be counted, and a listening window every 300 s costs another 0.01-0.02 mAh a day.

A common mistake is to leave the PIR amplifier running at a higher gain at night when the false-alarm rate is low, or to leave the LED enabled on every event. A 2 mA LED for 50 ms on 40 events a day is 0.04 mAh, negligible; a 2 mA LED that blinks every second through the night is 6-8 mAh, which would double the daily budget. The LED is a firmware decision, not a hardware one.


| Standby contributor | Typical value | mAh per day | Note |
| --- | --- | --- | --- |
| PIR front end and comparator | 5-15 µA | 0.12-0.36 | always on |
| MCU sleep timer | 2-5 µA | 0.05-0.12 | wake every 0.5-4 s |
| Charger quiescent, dark | 8-20 µA | 0.19-0.48 | at night |
| Leakage and dividers | 2-4 µA | 0.05-0.10 | board design |
| Status LED | 1-3 mA for 1 ms | 0.01-0.04 | per event |
| Standby total | 25-50 µA | 0.6-1.1 | design aim |



## The detection wake: from PIR edge to transmit

When the comparator fires the controller boots from deep sleep in 2-10 ms, reads the PIR output through an ADC, applies a simple filter to reject a one-sample spike and checks the temperature sensor for compensation. It then encodes a message with an address and a counter, fires the radio, waits for the transmit to finish and goes back to sleep. The whole sequence is 50-300 ms, and the current during it is 2-8 mA plus the radio burst.

The event energy is small but the peak is not. A 433 MHz transmitter at 25-40 mA for 30-100 ms, repeated two or three times for reliability, is 0.0006-0.003 mAh per event; an 868 MHz transmitter at 40-80 mA doubles that. On a busy day of 100 events the total is still 0.1-0.3 mAh. The reason to care about the peak is voltage sag, not energy: a 50 mA step on a cold, partially charged pack is 0.03-0.1 V, and the controller browns out at about 2.8-3.0 V.

The repeat count is also a battery decision. Two repeats instead of three save a third of the radio energy, which is negligible, and cut the transmit time; what they cost is one lost message in a noisy band. The right place to pay is a receiver that acknowledges nothing and a transmitter that repeats until the message is sent, with a fixed cap of three attempts.


| Phase | Current | Duration | Charge per event |
| --- | --- | --- | --- |
| MCU boot and PIR confirm | 2-8 mA | 10-50 ms | 0.0002-0.0006 mAh |
| Temperature sample | 0.1-0.2 mA | 200 ms | 0.00001 mAh |
| Radio burst, 433 MHz | 25-40 mA | 30-100 ms | 0.0002-0.0011 mAh per burst |
| Radio burst, 868 MHz | 40-80 mA | 30-100 ms | 0.0003-0.0022 mAh per burst |
| 2-3 repeats | as above | x2-3 | 0.0006-0.0066 mAh |
| Status LED | 1-3 mA | 1 ms | 0.000001 mAh |



## A vehicle is two events, not one

A person walking across a PIR pattern gives one event. A car drives into the pattern, stays for seconds and leaves, so it gives an entry event and an exit event, and a long vehicle or a trailer can give three. The PIR also sees the warm engine and the exhaust plume after the car has stopped, which is why a driveway transmitter is often set to a shorter pulse count or a longer inhibit window after the first trigger.

The event count decides the daily budget far more than the event energy. A quiet path might see five events a day, a family driveway twenty to forty, and a house on a through road with a gate sixty to a hundred. At the top end the events still contribute under 0.5 mAh a day; what they contribute is wake-ups, and wake-ups are what wear the firmware and the radio, not the cell. The design target is therefore a sub-1 mAh/day event budget, not an event counter.

Pet immunity and vehicle detection pull in opposite directions. A dual-element or quad-element PIR with a curtain lens can reject a 20 kg dog walking across the beam while still catching a car at 8-12 m; the cost is a lower signal and a longer confirmation window, which adds 50-100 ms to each wake. The extra time is 0.0005 mAh per event, still negligible against self-discharge.


| Site | Events per day | Event energy | Share of daily budget |
| --- | --- | --- | --- |
| Quiet walkway | 5-15 | 0.02-0.09 mAh | 1% |
| Family driveway | 20-40 | 0.08-0.24 mAh | 2-3% |
| Busy gate on a road | 60-100 | 0.24-0.60 mAh | 4-6% |
| Stormy night, false triggers | up to 60 | 0.2-0.4 mAh | 3-5% |
| Weekly range test | 2 | 0.01 mAh | under 1% |



## 433 or 868 MHz: the transmit count decides the peak

A driveway link is a one-way message from the post to the house, and its radio budget is set by the band. At 433 MHz a 10 mW transmitter draws 25-40 mA for 30-100 ms and reaches 100-300 m through two walls; at 868 MHz a 25 mW transmitter draws 40-80 mA for the same time and reaches 200-400 m with better duty-cycle rules. Both are short bursts, and both send two or three repeats so that a burst lost to an interfering garage door opener does not lose the message.

The energy is tiny: one 433 MHz burst is 0.0002-0.0011 mAh, one 868 MHz burst 0.0003-0.0022 mAh. The peak is what the pack sees: 40-80 mA on top of the controller current for 300 ms, while the pack may be at -20 C and 20% state of charge. At that point the pack voltage is 3.2-3.3 V and the sag on a 250 mΩ pack is 0.02-0.05 V; a holder instead of welded tabs adds another 0.03-0.08 V, which is the difference between a message sent and a brown-out.

The receiver in the house is mains powered and not part of the pack budget. If the receiver has a battery backup, a 3S AA pack of its own covers 1-2 days of 20-40 events, or 100 mAh per 40 events, and a 2.0 Ah pack covers a month of standby and a week of events. The transmitter is the part that lives on the sun.


| Radio item | 433 MHz | 868 MHz | Note |
| --- | --- | --- | --- |
| Transmit current | 25-40 mA | 40-80 mA | at 3.6 V |
| Burst length | 30-100 ms | 30-100 ms | short message |
| Repeats | 2-3 | 2-3 | lost-burst protection |
| Charge per event | 0.0006-0.003 mAh | 0.001-0.006 mAh | negligible |
| Sag on 250 mΩ, 50 mA | 0.013 V | 0.02-0.03 V | at 20 C |
| Sag at -20 C, 20% SOC | 0.03-0.05 V | 0.04-0.07 V | the design case |



## Self-discharge, not the radio, empties the pack

The transmitter is asleep ninety-nine point nine percent of the time, and the cell is never asleep. A standard NiMH cell loses 15-20% of its capacity a month, 10-13 mAh a day on a 2.0 Ah pack; a low-self-discharge cell loses 10-15%, 6.7-10 mAh a day. The electronics and the events together are under 1 mAh a day. In a driveway alarm the cell is the load, and the product lives or dies on the choice of cell.

Self-discharge doubles roughly every 10 C. A black post in direct summer sun can reach 60 C inside, where an LSD cell loses 2.2-2.6 times its 20 C rate; a post at -10 C loses half. A north-facing post in a cold climate is kinder to the cell than a south-facing one in a hot one, and a white or shaded housing is worth more to the battery than a larger cell.

The panel changes the meaning of the number. It replaces 8-10 mAh a day while the sun shines, so the pack only has to carry the dark spell. A 2.0 Ah LSD pack at 70% depth of discharge carries 1,400 mAh, which is 140 days at 10 mAh a day: the whole winter, with the panel covering the day-to-day and the pack covering the cloudy weeks.


| Cell type | Self-discharge per month at 20 C | mAh/day on 2.0 Ah | Note |
| --- | --- | --- | --- |
| Standard NiMH | 15-20% | 10-13 | needs daily top-up |
| Low self-discharge, LSD | 10-15% | 6.7-10 | design choice |
| Premium LSD | under 10% | under 6.7 | longest dark spell |
| LSD at 55 C, summer post | x2.2-2.6 | 15-26 | shade the post |
| LSD at -10 C | x0.5-0.6 | 3.3-6 | cold is kind to retention |



## The daily mAh budget and the 0.3-1 W panel

Adding the lines for a family driveway: self-discharge 8.0, standby 0.8, forty events 0.2, supervision 0.02 gives about 9 mAh a day, 0.032 Wh at 3.6 V, with a range of 8-12 mAh depending on the cell and the site. Over a year that is 3.3 Ah, and over five years 16.4 Ah, which on a 2.0 Ah pack is eight full cycles: the cycle life is not the limit, the calendar life of the cell in the post is.

The panel has to deliver that in December. A 0.5 W panel at 5.5-6 V on a post that sees sun returns 30-55 mAh a day in December at 3.6 V after harvesting losses; a 1 W panel returns 60-110 mAh. A 0.3 W panel in a shaded garden returns 8-20 mAh and is marginal in a dark December, which is why the panel size is set by the worst month and the shading, not by the average.

The pack and the panel are a matched pair. A 2.0 Ah pack behind a 0.5 W panel reaches full charge from 50% state of charge in about 10 sunny days, and a 1 W panel in five; a 3.0 Ah pack behind the same panel takes 15 days and gains nothing in the dark months. Oversizing the pack slows the recharge and adds cost without adding reserve.


| Site and panel | December yield at 3.6 V | Daily load | Net per day |
| --- | --- | --- | --- |
| 0.3 W, shaded post | 8-20 mAh | 9 mAh | -1 to +11 mAh |
| 0.5 W, open post | 30-55 mAh | 9 mAh | +21 to +46 mAh |
| 1 W, open post | 60-110 mAh | 9 mAh | +51 to +101 mAh |
| 1 W, June, open post | 180-300 mAh | 9 mAh | +171 to +291 mAh |
| 0.5 W, under trees, December | 5-15 mAh | 9 mAh | -4 to +6 mAh |



## Cold night, false triggers and the chemistry boundary

The outdoor post runs from -20 C to +60 C in the sun. At -20 C a NiMH cell delivers 70-75% of its room-temperature capacity and its internal resistance rises by 2.5-3 times; a 3S AA pack of 240 mΩ at 20 C becomes 600-720 mΩ, and a 50 mA burst sags 0.03-0.04 V. At 20% state of charge the open-circuit voltage is 3.25 V or lower, so the terminal is 3.2-3.3 V, 0.2 V above a 3.0 V brown-out. That margin is the real cold design.

False triggers are a winter load. A cold front moving over the lens, a cat, a branch, a car's headlights warming the housing: each one is an event, and a stormy night can produce sixty. Sixty events cost 0.2-0.4 mAh, which is nothing, but a firmware that sends a low-battery message every event in a cold week can cost a hundred times more; the message rate has to be rate-limited.

Sealed NiMH fits the PIR-only post because the load is tiny, the panel is small and the pack has to be cheap enough to replace if the product outlives it. Li-ion would need a heater or a low-temperature charger for the same weather, and LiSO2 would be a one-way primary cell that the panel cannot recharge. The boundary table sets out the three cases.


| Scenario | NiMH pack | Li-ion pack | LiSO2 primary |
| --- | --- | --- | --- |
| PIR-only post, daylight | fits: 5-10 year calendar life | possible, 5-7 years | no: not rechargeable |
| Post in deep shade all winter | no: self-discharge wins | no unless larger pack | fits: 3-5 year primary |
| Camera or 4G on the post | no: average current too high | fits | no |
| Smallest housing | possible: 3S AA | fits: 18650 | fits: ER battery |
| Coldest week at -20 C | fits with derating | charge lockout | fits to -40 C |

## Syndication and live links

- Canonical Ueeshop article: https://weijiangpower.com/news/solar-driveway-alarm-nimh-load-profile-pir-sleep-detection-wake-433-868-mhz-transmit-vehicle-events-cold-night-margin
- GitHub note: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH67-S11A.md
- Series index: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH67-INDEX.md
- LinkedIn company page: https://www.linkedin.com/company/weijiang-power
- Facebook brand page: https://www.facebook.com/profile.php?id=61593945272969
- WhatsApp channel: https://whatsapp.com/channel/0029Vb9GVbiADTO7kZ926F3e

All currents, energies and runtimes are design values. Verify the actual PIR sleep current, transmit burst length, event rate and local winter solar yield before production.

