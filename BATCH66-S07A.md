# What a Solar Wireless Video Doorbell Demands from a NiMH Pack: Standby, Wake, Video Stream, Night IR, Two-Way Talk and Chime Relay

**Series:** Solar Wireless Video Doorbell NiMH Power · S07A · A · Load profile and principles  
**Canonical:** https://weijiangpower.com/news/solar-wireless-video-doorbell-nimh-load-profile-standby-wake-video-stream-night-ir-two-way-talk-chime-relay  
**Publisher:** Weijiang Power (Huizhou Shenzhou Super Power Technology)  
**Scope:** NiMH cells and packs. Lithium is mentioned only as a boundary, not as a product claim.

A wireless video doorbell is a camera that spends 99.9% of its life asleep and the rest of it shouting. Between visitors it sits in a PIR-armed sleep drawing a few hundred microamps; when someone walks up, the image sensor, the system-on-chip, the Wi-Fi radio and the infrared LEDs all switch on within a second and pull 250-500 mA from the pack. The average current is small and the peak current is not, and both matter to a solar-powered unit.

This is the load-profile paper of the solar wireless video doorbell series. It breaks the day into six loads - standby, wake and association, the video event, the night IR array, live view and two-way talk, and the chime relay - and gives each one a current, a duration and a charge in milliampere-hours at 3.6 V. The next two papers cover pack selection and the test and certification route.


## Key facts at a glance

Design values for a 2K-class battery doorbell with PIR wake-up, a 2.4 GHz Wi-Fi link, a 3.6 V 3S NiMH pack and a 2-4 W solar panel. They are typical figures for the class, not catalogue maxima; confirm them against the actual SoC, radio and firmware.

- Standby is a fraction of a milliamp: a PIR-armed sleep state draws about 0.15-0.35 mA at 3.6 V, which is 3.6-8.4 mAh over a day - small, but it never stops.
- The wake is a staircase: PIR logic and MCU boot (about 0.4 s at 60-120 mA), then sensor and Wi-Fi initialisation, then the association and DHCP exchange, then the stream.
- A 10 s daytime event costs about 0.7-1.0 mAh: an average of 250-360 mA at 3.6 V for 10 s. The peak, during Wi-Fi transmit bursts, is 400-600 mA.
- Night vision roughly doubles the event: two to four 850 nm LEDs add 120-250 mA for the duration of the stream, lifting a 10 s event to 1.2-1.8 mAh.
- Live view and two-way talk are the large events: 300-450 mA for 30-60 s is 2.5-7.5 mAh in a single session - more than ten visitor events.
- The chime relay is negligible in energy and relevant in peak: 25-40 mA for 50 ms per transmission at 433 or 868 MHz, 0.0005 mAh, but it fires at the same moment as the video stream.
- A quiet porch adds up to 25-45 mAh/day: 20 events, two live views, standby and night events come to 0.09-0.16 Wh/day at 3.6 V, which a 3S 2.5 Ah pack covers for 35-50 sunless days at 70% depth of discharge.
- NiMH boundary: a doorbell that records continuously, streams 4K over a weak link with constant retries, or must charge below 0 C is better served by a Li-ion pack or a wired supply; sealed NiMH fits the PIR-sleep, 2K, 2-6 W panel class.


## A doorbell is a camera that spends its life asleep

A battery video doorbell has no active standby mode. The image sensor is powered down, the Wi-Fi radio is off, and a low-power PIR front end watches the porch through a comparator or a dedicated wake pin. When the PIR fires, the system-on-chip boots, the sensor takes a first frame, the Wi-Fi radio associates to the router and the stream starts. After the event the whole chain shuts down again, unless the user has opened live view.

That duty cycle is why a doorbell can run from a solar panel the size of a postcard. The energy is not in the sleep, it is in the few seconds per event and in the behaviour of the household: a delivery, a cat, a leaf, a neighbour, and the phone in someone's hand. Firmware that filters PIR triggers and shortens the pre-roll saves more energy than a larger cell of the same chemistry.

The blocks on the pack are the PIR front end, the real-time clock, the SoC with its power management IC, the image sensor, the infrared LED driver, the Wi-Fi and Bluetooth radio, the audio codec, the speaker driver, the microSD card and the chime radio. The table lists them with a typical value and the failure each one contributes to the design.


| Block | Typical value at 3.6 V | When it draws | What it sets |
| --- | --- | --- | --- |
| PIR front end and RTC | 0.15-0.35 mA | always | standby shelf life |
| SoC boot and sensor init | 60-120 mA | 0.3-0.6 s per event | wake overhead |
| Wi-Fi association and DHCP | 150-300 mA | 1-3 s per event | link quality and retries |
| Video stream, 2K H.265 | 250-360 mA | 10-30 s per event | event energy |
| IR LED array, 850 nm | 120-250 mA | when dark and streaming | night energy |
| Two-way talk | 300-450 mA | as long as the user talks | largest single event |
| Chime relay, 433/868 MHz | 25-40 mA | 50 ms per transmission | peak coincidence |
| microSD write | 20-50 mA | during recording | local storage mode |



## Standby current decides the shelf, not the pack

In sleep the pack feeds the PIR front end, a load switch leakage path, the RTC and the quiescent current of one or two regulators. A well-designed board stays below 0.25 mA at 3.6 V; a careless one with a permanently enabled LDO and a blinking LED can reach 1-2 mA and multiply the standby budget by eight. The first measurement on a new design is therefore the sleep current at room temperature and at 0 C, with the radio disabled and the sensor powered down by a load switch.

Self-discharge of the cell now competes with the load. A standard NiMH cell loses 15-20% of its charge a month at 20 C, which on a 2.5 Ah pack is 375-500 mAh, or 12-17 mAh a day - more than the entire electronics standby. A low-self-discharge cell loses 10-15% a month, about 8-12 mAh a day, and a premium LSD type claims under 10%. On a standby-dominated product the self-discharge rate is a specification line, not a footnote.

The combination of a continuous solar trickle and a large pack changes the meaning of self-discharge: the panel replaces the loss while the sun shines, and the pack only has to survive the dark period. That is why a 2.5 Ah LSD pack behind a 2-4 W panel behaves better than a 2.0 Ah high-capacity cell in the same box, even though the high-capacity cell wins on the datasheet.


| Term | Typical value | Charge per day at 3.6 V | Note |
| --- | --- | --- | --- |
| PIR front end and RTC | 0.15-0.25 mA | 3.6-6.0 mAh | always on |
| Regulator leakage | 0.02-0.10 mA | 0.5-2.4 mAh | load-switch the sensor rail |
| Status LED blinking | 0.2-1.0 mA | 5-24 mAh | remove in sleep |
| Cell self-discharge, standard | 15-20 % per month | 12-17 mAh | 2.5 Ah pack at 20 C |
| Cell self-discharge, LSD | 10-15 % per month | 8-12 mAh | 2.5 Ah pack at 20 C |
| Panel harvest, 3 W, winter | 0.4-0.9 Wh | 110-250 mAh | at 25-45 % of rating |



## The wake burst: a staircase of currents

A PIR trigger does not switch on a steady load. The sequence is a staircase: the PIR comparator wakes the MCU, the MCU asserts the power-enable lines and boots the SoC, the SoC loads firmware and initialises the sensor, the Wi-Fi radio scans and associates, DHCP and NAT complete, and only then does the first frame leave the device. Each step has its own current and duration, and the whole staircase ends in the same place, a stream at 250-360 mA.

The association step is the least predictable. A good signal and a stored key bring it to 1-1.5 s; a weak signal at the edge of the router's range, a busy channel or a wrong band setting pushes it to 3-5 s with retries, and every retry costs 150-300 mA. On a doorbell, the router is usually indoors and the door is outside, sometimes behind a metal frame, so the link budget and the antenna placement are energy parameters as much as radio parameters.

The pack sees all of this through its internal resistance. A 3S pack of three 2.5 Ah 18650 NiMH cells at 25-35 mOhm each presents 75-105 mOhm plus nickel strip, connector and PTC, call it 110-150 mOhm. A 500 mA Wi-Fi transmit burst then sags the terminal voltage by 55-75 mV, which is harmless on a full pack and matters near end of discharge, when the cell voltage is already heading for 3.0 V.


| Phase | Current at 3.6 V | Duration | Charge per event |
| --- | --- | --- | --- |
| PIR trigger and MCU wake | 20-60 mA | 0.05-0.15 s | 0.001-0.003 mAh |
| SoC boot and sensor init | 60-120 mA | 0.3-0.6 s | 0.005-0.020 mAh |
| Wi-Fi scan and association | 150-300 mA | 1.0-3.0 s | 0.04-0.25 mAh |
| Pre-roll capture | 250-350 mA | 0.5-1.0 s | 0.03-0.10 mAh |
| Stream, daytime | 250-360 mA | 6-15 s | 0.4-1.5 mAh |
| Pack sag at 500 mA peak | 55-75 mV | burst | not an energy term |



## Night vision roughly doubles the event

When the photoresistor or the sensor's ambient light reading drops below the threshold, the doorbell switches on an array of 850 nm or 940 nm infrared LEDs. Two to four LEDs at 60-80 mA each add 120-250 mA to the stream, so a 10 s night event draws 380-600 mA and costs 1.2-1.8 mAh instead of 0.7-1.0 mAh. The 940 nm type emits less visible red glow and costs more current for the same image brightness, which is a specification choice with an energy price.

Night events are also more frequent than intuition suggests. Moths, foxes, car headlights sweeping the porch, and a lighting threshold set too high all produce night triggers. PIR sensitivity and the IR threshold are the two firmware settings that decide whether the night budget is one event or fifteen. A common commissioning result is that a doorbell streams at night twice as long as by day, because the sensor's low-light exposure time is longer.

Cold nights add a second effect. At -10 C a NiMH cell keeps 80-85% of its capacity and its resistance rises by half or more; the 250 mA IR burst gives a slightly deeper sag, and the low-voltage cutoff, if it is set at 3.3 V to protect the pack, may trip during the burst before the cell is actually empty. The cutoff must be filtered over seconds, not sampled per burst.


| Load | Daytime event | Night event | Difference |
| --- | --- | --- | --- |
| SoC and sensor | 250-330 mA | 250-330 mA | unchanged |
| IR LED array | 0 | 120-250 mA | added for the stream duration |
| Wi-Fi transmit bursts | 400-600 mA peak | 400-600 mA peak | unchanged |
| Event charge, 10 s | 0.7-1.0 mAh | 1.2-1.8 mAh | about double |
| Event charge, 20 s | 1.4-2.0 mAh | 2.3-3.3 mAh | about double |



## Live view and two-way talk are the large events

A user who opens the app and watches for a minute changes the budget more than ten visitors. Live view holds the stream open for 30-60 s at 300-400 mA, 2.5-6.7 mAh, and two-way talk adds the speaker driver and audio codec for another 20-50 mA. Three such sessions a day are 8-20 mAh, comparable to a whole day of standby and events combined.

There is no firmware trick that makes live view cheap; the honest design response is to know how often it happens and to size the panel for it. Doorbells in shared corridors or on a family home get opened several times a day; a warehouse gate is almost never opened live. If the usage model is unknown, the design should assume two sessions a day of 30 s and state the assumption in the datasheet.

The other large session is remote configuration: changing Wi-Fi credentials, updating firmware over the air or pulling a microSD clip over the network holds the radio on for tens of seconds to minutes. A firmware update of 1-2 MB over Wi-Fi at the door can cost 5-15 mAh, and the update should refuse to start below a pack voltage threshold so that a failed write does not brick the unit in winter.


| Session | Current | Duration | Charge |
| --- | --- | --- | --- |
| Live view, one minute | 300-400 mA | 60 s | 5.0-6.7 mAh |
| Two-way talk, 20 s | 350-450 mA | 20 s | 1.9-2.5 mAh |
| Firmware update, 1-2 MB | 300-400 mA | 60-120 s | 5.0-13.3 mAh |
| Clip download from card | 200-350 mA | 20-60 s | 1.1-5.8 mAh |
| Wi-Fi re-association after outage | 150-300 mA | up to 30 s | 1.3-2.5 mAh |



## The chime relay is negligible in energy and relevant in peak

Most solar doorbells are sold with one or more plug-in chimes that talk to the button over 433 MHz or 868 MHz. The doorbell transmits a short coded packet, 30-60 ms, at 25-40 mA, three times for reliability: about 0.0005-0.001 mAh. Even a hundred presses a month do not show up in the energy budget.

What does show up is timing. The chime packet is sent at the same instant as the Wi-Fi association and the first video frames, so the peak currents overlap. A pack already at 3.1 V and 0 C can dip under the SoC's brown-out threshold on that coincidence and reboot, producing the classic field complaint that the doorbell reboots when the visitor presses the button. The fix is a bulk capacitor on the 3.6 V rail, a brown-out threshold set below the burst sag, and a pack with margin.

The relay in the chime and the RF front end in the doorbell are also the parts most exposed to ESD from a visitor's hand. A TVS diode on the button line and a series resistor are cheap; a field return caused by a missing one is not. The button cell, if the doorbell has a wired button powered by a small coin cell, is a separate logistics line and not part of the NiMH pack.


| Item | Value | Effect on design |
| --- | --- | --- |
| Chime transmit current | 25-40 mA | overlaps Wi-Fi association |
| Burst duration | 30-60 ms, 3 repeats | negligible charge |
| Coincident peak | 450-650 mA | bulk capacitor and cutoff filter |
| Button ESD path | 8 kV contact class | TVS plus series resistor |
| Chime frequency | 433 or 868 MHz | antenna keep-out in the housing |



## Panel harvest on a door that does not face the sun

A doorbell panel is small, flat and mounted where the door is, which is rarely the ideal azimuth and sometimes is not the sunny side of the building at all. A 3 W rated panel in a good location, facing the equator at 40 degrees latitude, produces roughly 1.2-2.0 Wh a day in summer and 0.3-0.7 Wh in December, with a 50-70% loss in partial shade. The same 3 W panel on a north-facing door in winter is a decorative object.

The energy a panel delivers lands at a voltage that depends on the cell count and temperature: 5 V nominal in full sun, 3.7-4.6 V at the maximum power point in heat. Feeding a 3S NiMH pack through a linear regulator wastes the difference; a buck converter harvests at the 4.5-5 V point and charges at about 85-90% efficiency. At this power level, fractional open-circuit MPPT sampled every few minutes is enough and cheaper than a full tracking converter.

The panel also has to be sized for the season, not the year. A doorbell that balances in June and dies in December is mis-sized. The rule from the energy table in the last section is that the December harvest in the actual mounting position must cover the daily load plus the self-discharge, and the pack must cover the longest expected run of dark, snow-covered or heavily shaded days. If the site cannot meet that, the product needs a second panel, a wired chime as the only camera, or a chemistry with a lower charge loss.


| Mounting | 3 W panel, June | 3 W panel, December | Consequence |
| --- | --- | --- | --- |
| South-facing, full sun | 1.6-2.0 Wh | 0.5-0.7 Wh | covers 25-45 mAh/day |
| South-facing, 4 h shade | 0.8-1.2 Wh | 0.2-0.4 Wh | needs load reduction |
| East or west wall | 1.0-1.5 Wh | 0.3-0.5 Wh | covers quiet porch |
| North-facing door | 0.3-0.6 Wh | 0.08-0.2 Wh | not viable in winter |
| 5 W panel, south | 2.7-3.4 Wh | 0.8-1.2 Wh | covers live view users |



## Daily energy balance and the autonomy table

Adding the rows gives the daily load at 3.6 V. Standby and self-discharge contribute 12-20 mAh; twenty daytime events at 0.85 mAh add 17 mAh; one night event adds 1.5 mAh; two live-view sessions add 10-13 mAh; one firmware update a quarter adds an average of 0.1-0.2 mAh a day. The total for an active porch is 40-52 mAh a day, or 0.14-0.19 Wh, and a quiet porch with ten events and no live view sits near 25 mAh.

On the supply side a south-facing 3 W panel delivers 110-250 mAh a day at the pack voltage in winter and 400-550 mAh in summer. The annual surplus is large and the December margin is thin, which is exactly why the pack, not the panel, is the buffer. A 3S 2.5 Ah pack at 70% depth of discharge gives 1.75 Ah usable, 35-70 sunless days at the active-porch load, and much more in summer.

The boundary is where the numbers leave the envelope. A doorbell that records continuously to microSD, streams 4K at a weak signal with frequent retries, offers 24/7 cloud recording, or is specified for -20 C charging with a 1 W panel will want a Li-ion cell or a wired supply. Within the PIR-sleep, 2K, 2-4 W panel, 3.6 V band, a well-built 3S NiMH pack is the safer pack: it does not catch fire in a fault, it tolerates full discharge, and it is available in AA and 18650 formats anywhere a replacement is needed.


| Scenario | mAh/day at 3.6 V | Wh/day | Days on 3S 2.5 Ah at 70% DoD |
| --- | --- | --- | --- |
| Quiet porch, 10 events, no live view | 22-28 | 0.08-0.10 | 62-80 |
| Active porch, 20 events, 2 live views | 40-52 | 0.14-0.19 | 34-44 |
| Night-heavy, 30 events, 4 at night | 55-70 | 0.20-0.25 | 25-32 |
| Live-view heavy, 6 sessions, 1 update/week | 75-95 | 0.27-0.34 | 18-23 |
| Continuous recording to card | 250-350 | 0.9-1.3 | 5-7, boundary |

## Syndication and live links

- Canonical Ueeshop article: https://weijiangpower.com/news/solar-wireless-video-doorbell-nimh-load-profile-standby-wake-video-stream-night-ir-two-way-talk-chime-relay
- GitHub note: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH66-S07A.md
- Series index: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH66-INDEX.md
- LinkedIn company page: https://www.linkedin.com/company/weijiang-power
- Facebook brand page: https://www.facebook.com/profile.php?id=61593945272969
- WhatsApp channel: https://whatsapp.com/channel/0029Vb9GVbiADTO7kZ926F3e

All currents, energies and runtimes are design values. Verify the actual wake duration, night IR duty, ring/chime relay current and local winter solar yield before production.

