# What a Solar Wireless PIR Alarm Demands from a NiMH Pack: Sleep Current, Wake Burst, 868 MHz Transmit and Cold-Night Margin

**Series:** Solar Wireless PIR Alarm NiMH Power · S09A · A · Load profile and principles  
**Canonical:** https://weijiangpower.com/news/solar-wireless-pir-alarm-nimh-load-profile-sleep-current-wake-burst-868-mhz-transmit-cold-night-margin  
**Publisher:** Weijiang Power (Huizhou Shenzhou Super Power Technology)  
**Scope:** NiMH cells and packs. Lithium is mentioned only as a boundary, not as a product claim.

A solar wireless PIR alarm is the lowest-power device in this series by two orders of magnitude. It sleeps at 5-25 microamps, wakes on a moving body, sends a 40 ms radio packet three times, and goes back to sleep. The charge it spends on a hundred triggers is less than the charge its own cells lose by self-discharge in a single day. That inversion - the cell leaking more than the circuit uses - is the whole design problem.

This is the load-profile paper of the solar wireless PIR alarm series. It separates the sleep current, the wake burst, the 868 MHz transmit and its retries, the self-discharge term, and the cold-night margin that decides whether the alarm still transmits at -20 C on a half-empty pack. The next two papers cover pack selection and the test and certification route.


## Key facts at a glance

Design values for a battery PIR detector or driveway alarm node with a 3.6 V 3S NiMH pack, a 0.5-1 W solar panel and an 868 MHz or 433 MHz transmitter. They are typical figures for the class, not catalogue maxima; confirm them against the actual PIR front end, MCU and radio.

- Sleep is 5-25 microamps: a 10 microamp sleep at 3.6 V is 0.24 mAh a day. A year of sleep is 88 mAh, less than 4% of a 2.3 Ah AA pack.
- The wake burst is milliseconds: PIR comparator and MCU wake 2-5 ms, a sensor read, then three 40 ms transmissions at 25-45 mA: 0.001-0.002 mAh per trigger.
- A hundred triggers a day cost 0.1-0.2 mAh: the event load is trivial; even a thousand triggers a day is 1-2 mAh, comparable to the sleep current.
- Self-discharge outruns everything: a standard NiMH pack loses 15-20% a month (12-17 mAh/day on 2.3 Ah); a low-self-discharge pack loses 10-15% (8-12 mAh/day) - 20 to 40 times the active load.
- 868 MHz transmit is a duty-cycle event: 25 mW ERP at +14 dBm for 40 ms, repeated three times for reliability, inside the 1% duty-cycle band of 868.0-868.6 MHz; the retries are the energy, not the first packet.
- A 0.5 W panel covers the self-discharge in winter: 0.5 W at 20% derated efficiency for 4 h is 0.4 Wh, 110 mAh at 3.6 V, against an 8-12 mAh/day loss.
- Cold is a voltage event: at -20 C the cell keeps 65-75% of its capacity and doubles its resistance; the 45 mA pulse adds 10-20 mV of sag on a 3S pack, and the MCU brown-out at 2.7-3.0 V must be cleared by filter time, not by a higher pack.
- NiMH boundary: a camera or a 2.4 GHz Wi-Fi alarm node is not this load and belongs to the doorbell paper; a sealed NiMH 3S pack fits the 868 MHz PIR node that runs for years on a 0.5-1 W panel.


## A PIR alarm is asleep 99.99% of the time

A wireless PIR alarm node has three blocks: a pyroelectric sensor with its FET preamplifier and a comparator that watches for a slow, differential signal; a microcontroller that is asleep until the comparator wakes it; and a sub-GHz radio that transmits to a siren, a chime or a hub. The sensor sees a warm body move across its three or four zones, the comparator toggles, the MCU wakes, samples a second signal to confirm the event, encodes the message and transmits it three times. Then everything powers down to the sleep state again.

The load is therefore an impulse train, not a current. The average current is the sleep current plus the event energy divided by the day, and the event energy is so small that the average is dominated by the sleep current and, below about 10 microamps, by self-discharge. This is why a PIR alarm can claim a two-year battery life from one AA cell, and why the engineering effort goes into the sleep current, the PIR front-end bias, and the choice of a low-self-discharge cell rather than into capacity.

The installation context sets the rest of the design. The node goes on a fence post, a gate pillar, a wall by a driveway or an outbuilding. There is no mains, the sun may be partly shaded by a tree, and the unit must survive rain and frost. The solar panel is small because the load is small, and the pack is small because the panel is small. The table lists the blocks and what each one contributes.


| Block | Sleep current at 3.6 V | Active current | What it sets |
| --- | --- | --- | --- |
| PIR sensor and FET input | 1-5 microamps | bias, not pulsed | sleep floor |
| Comparator and reference | 1-5 microamps | - | sleep floor |
| MCU in stop mode with RTC | 0.5-2 microamps | 5-10 mA for 5-20 ms | wake overhead |
| 868 MHz transmitter | 0.1 microamps | 25-45 mA for 40 ms x 3 | event energy |
| Linear regulator quiescent | 2-10 microamps | 30-80 mA | regulator choice |
| Low-battery ladder | resistor divider | 2-5 microamps continuous | hidden load |
| Self-discharge, LSD cell | - | 8-12 mAh/day on 2.3 Ah | the dominant term |



## Sleep current: the first number that matters

At 10 microamps the daily charge is 0.24 mAh; at 100 microamps it is 2.4 mAh. Both seem small against a 2.3 Ah pack, and they are: 0.24 mAh a day is 88 mAh a year, 4% of the pack. The difference matters only when the design is meant to run without a panel for months or when the panel is tiny. A 0.5 W panel in December produces 15-30 mAh a day at the pack; the sleep current is not what limits it.

The hidden loads do matter. A resistor divider across the battery to measure voltage draws 3.6 V divided by 1 MOhm, 3.6 microamps; a green LED drawing 2 mA when the unit is armed is 48 mAh a day, five times the self-discharge. A linear regulator with a 50 microamp quiescent current costs 1.2 mAh a day. The design rules are to switch the sensor and radio with a load switch, never leave an indicator LED lit, measure the battery voltage with a switched divider or the MCU's internal reference, and choose a regulator with a quiescent current under 10 microamps.

The PIR front end is the one block that cannot be switched off completely, because it must detect the event that wakes the rest. Its bias current is a design choice: a 5 microamp bias gives a low-noise signal but a slow settling time after a wake; a 10 microamp bias is faster. The comparator's window and hold time decide the false alarm rate, and false alarms cost energy as well as patience. A unit that triggers on every sun-warmed cat uses more energy in a week than one that triggers once a day.


| Sleep element | Typical current | mAh/day at 3.6 V | Design note |
| --- | --- | --- | --- |
| PIR sensor and FET | 1-5 microamps | 0.02-0.12 | keep bias low, no pulse |
| Comparator and reference | 1-5 microamps | 0.02-0.12 | nanopower part |
| MCU stop mode and RTC | 0.5-2 microamps | 0.01-0.05 | stop not idle |
| Regulator quiescent | 2-10 microamps | 0.05-0.24 | LDO or buck in PFM |
| Voltage divider, continuous | 3-5 microamps | 0.07-0.12 | use a switched divider |
| Indicator LED, 2 mA | always on | 48 | never do this |
| Total, well designed | 8-15 microamps | 0.19-0.36 | sleep floor |



## The wake burst: PIR, MCU and radio

When the comparator fires, the MCU leaves stop mode in 2-5 ms, starts a reference, samples the PIR signal again to confirm the event, reads the temperature or tamper inputs, formats a packet and turns on the radio. The radio synthesizer settles in 0.3-1 ms and transmits 40 ms, three times, with 20-50 ms gaps. The whole event is 200-400 ms long and draws 5-45 mA depending on the phase. The event charge is 0.001-0.002 mAh; a thousand events a day is 1-2 mAh.

The details that move the number are the confirmation logic and the retries. A single-sample PIR trigger that transmits on every edge has more false alarms; a two-sample confirmation with a 100 ms window eliminates most of the noise at the cost of a longer wake, still under 1 mAh a day. Three transmissions with a random gap make the packet survive a collision with another node; two transmissions are enough in a sparse installation. A low-battery report once a day is another 0.002 mAh and is worth keeping.

The pulse also tests the pack. At 45 mA on a 3S pack of 110 mOhm, the sag is 5 mV at 20 C and 10 mV at -20 C; that is small, but the MCU's brown-out detector sits at 2.7-3.0 V and the PIR bias may shift at 3.0 V. A pack that is at 20% state of charge at -20 C sits at 3.3-3.4 V open-circuit and the burst brings it to 3.29 V, still above brown-out. The failure case is an aged, unmatched or high-resistance pack, where the sag can reach 100-200 mV and the node resets on the transmit - the classic alarm that only reports when it is warm.


| Phase | Current | Duration | Charge per event |
| --- | --- | --- | --- |
| Comparator and MCU wake | 2-8 mA | 2-5 ms | 0.00001 mAh |
| PIR confirmation and ADC | 3-8 mA | 1-3 ms | 0.00001 mAh |
| Radio synthesizer settle | 8-15 mA | 0.3-1 ms | 0.000003 mAh |
| Transmit 868 MHz, 14 dBm | 25-45 mA | 40 ms x 3 | 0.0008-0.0015 mAh |
| MCU housekeeping and sleep | 1-3 mA | 10-20 ms | 0.00001 mAh |
| Total per event | - | 200-400 ms | 0.001-0.002 mAh |



## Self-discharge outruns the load

A NiMH cell loses charge on the shelf through the slow reaction of the alloy with the electrolyte. A standard cell loses 15-20% of its rated capacity a month at 20 C, more at 40 C; a low-self-discharge cell, with a modified alloy and a thicker separator, loses 10-15% a month and holds 70-85% after a year. On a 2.3 Ah 3S AA pack the standard cell loses 345-460 mAh a month, 11-15 mAh a day; the LSD cell loses 230-345 mAh a month, 8-11 mAh a day.

Compare that with the active load of 0.3-0.5 mAh a day. The cell leaks 20 to 40 times what the circuit uses. On a sunny site the panel replaces the loss and the number is invisible; on a shaded site or a northern winter it is the whole budget. The design consequences are: choose LSD cells even at a small capacity penalty; size the panel for the self-discharge term in December, not the active load; and accept that a 3S pack with no panel will be empty in 4-7 months even if the alarm never triggers.

Temperature multiplies the loss. Self-discharge roughly doubles for every 10 C above 20 C, so a fence-post enclosure in the sun at 45-50 C loses 25-40% a month even with an LSD cell. That is why the pack sits on the shaded side of the post, the enclosure is white and vented, and the datasheet quotes the self-discharge at 20 C with a note about the installation temperature. A pack at 50 C for a summer loses as much charge as the whole active load of the year.


| Cell type | Loss at 20 C | Per day on 2.3 Ah | Loss at 45 C | Per day at 45 C |
| --- | --- | --- | --- | --- |
| Standard NiMH AA | 15-20 %/month | 11-15 mAh | 35-45 %/month | 27-35 mAh |
| LSD NiMH AA | 10-15 %/month | 8-11 mAh | 25-30 %/month | 19-23 mAh |
| LSD 18650 | 10-15 %/month | 8-11 mAh | 25-30 %/month | 19-23 mAh |
| Active load, 100 triggers | 0.3-0.5 mAh/day | 0.3-0.5 mAh | unchanged | 0.3-0.5 mAh |
| Sleep current, 10 microamps | 0.24 mAh/day | 0.24 mAh | unchanged | 0.24 mAh |



## The cold night: capacity, impedance and the voltage floor

At -20 C a NiMH cell keeps 65-75% of its capacity and its internal resistance rises to 1.8-2.2 times the 20 C value. For the alarm node that is not a capacity problem - the load is tiny - but a voltage problem at the end of a long discharge. A 3S pack of LSD AA cells at 20% state of charge sits at 3.5-3.6 V open-circuit at 20 C and 3.2-3.3 V at -20 C; the 45 mA transmit pulse adds 5-10 mV on a new pack and 20-60 mV on an aged or mismatched one.

The MCU brown-out detector is the tripwire. Most 3.3 V microcontrollers have a brown-out at 2.7-3.0 V, programmable in steps; the PIR preamplifier and the comparator reference may be less tolerant and drift first. The design should set the brown-out at the lowest safe level, add a 100-470 microfarad bulk capacitor on the 3.6 V rail to carry the 40 ms transmit pulse, and filter the brown-out with a 2-5 ms delay so that a pulse does not reset the MCU. A node that resets on transmit loses the event, reports a tamper, and drains the pack by rebooting repeatedly.

The other cold-night effect is on the report. An alarm node that checks its battery voltage during a transmit pulse and reports low battery at 3.3 V will report low battery in every cold snap and recover by noon. The voltage check should be taken at rest, with a correction for temperature, or simply reported as a trend. A temperature sensor on the pack is worth its microamps: it tells the receiver whether a missing heartbeat is a dead battery or a cold night, and it lets the charger lock out below 0 C.


| Condition | Open-circuit, 3S | Sag at 45 mA | Bus during transmit | Result |
| --- | --- | --- | --- | --- |
| 20 C, 80 % SOC, new pack | 3.75 V | 5 mV | 3.74 V | comfortable |
| 20 C, 20 % SOC, new pack | 3.55 V | 5 mV | 3.54 V | comfortable |
| -20 C, 50 % SOC, new pack | 3.45 V | 10 mV | 3.44 V | comfortable |
| -20 C, 20 % SOC, aged pack | 3.20 V | 40 mV | 3.16 V | marginal |
| -20 C, 5 % SOC, mismatched | 3.00 V | 100 mV | 2.90 V | brown-out risk |



## Range, retries and the duty-cycle rule

The 868 MHz band has rules that shape the energy. In the 868.0-868.6 MHz sub-band the limit is 25 mW ERP with a duty cycle of 1%; in 868.7-869.2 MHz it is 25 mW with 0.1%; in 869.4-869.65 MHz it is 500 mW with 10%. A PIR node that transmits three 40 ms packets per event uses 120 ms of air time; at 1% duty that is a budget of 864 ms a minute, or about seven events a minute before the rule binds. In practice the duty cycle is never the limit for an alarm node, but a node that retries on a lost acknowledgement without limit can break it.

Range is the energy issue behind the retries. An 868 MHz link at 25 mW between two fence-post nodes, through a hedge or a wall, has 10-20 dB less margin than the open-field figure; a node that does not receive an acknowledgement retransmits the packet and waits. A hub with an acknowledged protocol should limit retries to three or four and then report the failure at the next heartbeat; a node with a one-way protocol simply sends the three packets. The receiver's sensitivity and antenna height buy more than a higher transmit power: +6 dB at the receiver halves the retries.

The heartbeat is the other periodic transmission. A node that reports every 30 minutes sends 48 packets a day, 0.05-0.1 mAh, still small; a node that reports every minute sends 1,440 packets, 1.5-3 mAh, which is visible against the self-discharge. The heartbeat interval is a trade between battery life and the hub's knowledge that the node is alive. A 4-6 hour heartbeat plus an immediate event report is enough for a driveway alarm; a security-grade supervised detector wants 10-30 minutes and a bigger pack or a smaller self-discharge term.


| Mode | Packets per day | Air time per day | Charge per day |
| --- | --- | --- | --- |
| Event-only, 50 triggers x 3 | 150 | 6 s | 0.1-0.2 mAh |
| Event 100 triggers x 3 | 300 | 12 s | 0.2-0.4 mAh |
| Heartbeat 30 min | 48 | 1.9 s | 0.04-0.07 mAh |
| Heartbeat 10 min | 144 | 5.8 s | 0.1-0.2 mAh |
| Heartbeat 1 min | 1440 | 57.6 s | 1.0-2.0 mAh |
| Retry storm, no ack limit | unbounded | duty-cycle breach | can empty pack in days |



## Panel harvest on a fence post in winter

A 0.5 W panel on a fence post is not the same product as a 150 W array on a roof. Its 0.5 W rating is at 1 kW/m2 and 25 C; at a 40 degree latitude in December the noon sun delivers 200-350 W/m2, the panel runs at 10-25 C, and it is shaded part of the day by the post, the fence, a tree or snow. The realistic December yield is 0.08-0.25 Wh a day, 20-60 mAh at 4 V, which is enough for the 8-12 mAh a day of self-discharge if the mounting is good, and not enough if the panel faces away from the sun or is half covered.

Orientation is the first lever, tilt the second. A panel facing the equator at 30-45 degrees tilt gets 2-3 times the December yield of a vertical panel facing the wrong way. On a fence post the panel is usually mounted on the top or the side facing the sun at a fixed tilt; a bracket that lets the installer set the tilt is worth more than a bigger panel. Shade from a post or a branch across a quarter of the panel can lose half the daily yield because the bypass diode only protects the shaded substring and the rest of the panel is dragged by the string.

The panel also has to charge the pack through the right converter. A 0.5-1 W panel at 6 V nominal has a maximum power point at 5 V in sun and 4.2 V in shade, close to the 3S pack's 4.0-4.2 V top. A linear charger that clamps the panel to the pack voltage loses the top of the curve; a small buck or a pulse-charging converter that holds the panel at 5 V and feeds the pack at 0.1-0.2C extracts 15-25% more in winter. The converter's own quiescent current must be under 20 microamps, or it eats the gain at night.


| Mounting | 0.5 W December yield | 20-60 mAh target | Verdict |
| --- | --- | --- | --- |
| Top of post, tilt 30 degrees, south | 0.15-0.25 Wh/day | 35-60 mAh, pass | covers self-discharge |
| Side of post, vertical, south | 0.08-0.15 Wh/day | 20-35 mAh, pass | covers LSD self-discharge |
| Wrong azimuth, vertical | 0.03-0.08 Wh/day | 7-20 mAh, marginal | reduce drift or move |
| Quarter shaded | 0.05-0.12 Wh/day | 12-30 mAh | marginal in December |
| Snow-covered, one week | 0 Wh | 0 mAh | pack must carry the week |



## Daily energy balance and the autonomy table

Add it up for a well-designed node with an LSD 3S AA pack of 2.3 Ah: self-discharge 8-11 mAh a day, sleep current 0.24 mAh, 100 triggers 0.2-0.4 mAh, a six-hour heartbeat 0.02-0.03 mAh, and a cold-weather correction that is small. The total is 8.5-12 mAh a day, 0.03-0.043 Wh, of which 90-95% is the cell leaking. The panel in December - top of post, south, 30 degree tilt - delivers 35-60 mAh, four to seven times the load, and the surplus goes into the pack or is dissipated as overcharge at full.

Autonomy is therefore counted from the self-discharge. A 3S 2.3 Ah LSD pack at 70% depth of discharge gives 1.6 Ah usable, 135-190 days at 8.5-12 mAh a day with no sun at all - but only if the pack is LSD. A standard cell at 11-15 mAh a day gives 107-145 days. A 3S 1.9 Ah AA pack gives 110-155 days; a 3S 2.5 Ah 18650 pack gives 150-205 days. The number is long enough that the panel is a top-up, not a lifeline, and the node's advertised battery life is set by the calendar ageing of the cell, not by the winter.

The boundary is where the assumptions break. A node that sends a heartbeat every minute, a 2.4 GHz Wi-Fi node that streams video, a site with no sun for months, or a device under a dense canopy that shades the panel year-round is outside this load class. A node that must charge below 0 C is outside the NiMH envelope. Within the 868 MHz PIR, 0.5-1 W panel, 3S NiMH class, the pack is small, safe, and replaceable, and the whole design problem is the 10 microamps of sleep and the 10% a month of self-discharge.


| Scenario | mAh/day | Days on 3S 2.3 Ah LSD at 70 % DoD | Days on 3S 2.3 Ah standard |
| --- | --- | --- | --- |
| Quiet, 20 triggers, 6 h heartbeat | 8.5-11 | 145-190 | 115-145 |
| Active, 100 triggers | 8.7-12 | 135-185 | 107-140 |
| Busy, 500 triggers | 9.6-14 | 114-165 | 91-125 |
| Heartbeat 1 min, 100 triggers | 10.5-15.5 | 105-152 | 83-110 |
| Wi-Fi camera node | 40-95 | 17-40 | 13-30, different class |

## Syndication and live links

- Canonical Ueeshop article: https://weijiangpower.com/news/solar-wireless-pir-alarm-nimh-load-profile-sleep-current-wake-burst-868-mhz-transmit-cold-night-margin
- GitHub note: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH66-S09A.md
- Series index: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH66-INDEX.md
- LinkedIn company page: https://www.linkedin.com/company/weijiang-power
- Facebook brand page: https://www.facebook.com/profile.php?id=61593945272969
- WhatsApp channel: https://whatsapp.com/channel/0029Vb9GVbiADTO7kZ926F3e

All currents, energies and runtimes are design values. Verify the actual sleep current, transmit burst length, supervision interval and local winter solar yield before production.

