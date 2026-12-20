# What a Solar Wireless Smoke Alarm Demands from a NiMH Pack: Standby Polling, Alarm Sounder, 868 MHz Interconnect, Self-Discharge and Cold-Night Margin

**Series:** Solar Wireless Smoke Alarm NiMH Power · S10A · A · Load profile and principles  
**Canonical:** https://weijiangpower.com/news/solar-wireless-smoke-alarm-nimh-load-profile-standby-polling-alarm-sounder-868-mhz-interconnect-self-discharge-cold-night-margin  
**Publisher:** Weijiang Power (Huizhou Shenzhou Super Power Technology)  
**Scope:** NiMH cells and packs. Lithium is mentioned only as a boundary, not as a product claim.

A smoke alarm is the one battery product that must be ready after years of doing nothing. It sits on a ceiling, pulses a light into its sensing chamber every few seconds, blinks an LED, and waits. Then one night it draws 400 mA for ten minutes while the sounder runs. A solar panel at the window is not there to power those ten minutes; it is there to replace what self-discharge takes while the alarm waits.

This is the load-profile paper of the solar wireless smoke alarm series. It breaks the life of the product into chamber polling, the alarm sounder, the 868 MHz interconnect burst, the test button and indicator, and the self-discharge of the cell, and gives each one a current, a duration and a charge in milliampere-hours at 3.6 V. The next two papers cover pack selection and the test and certification route.


## Key facts at a glance

Design values for a ceiling-mounted photoelectric smoke alarm with a 3.6 V 3S NiMH pack, a 0.5-1.2 W solar panel and an 868 MHz interconnect radio. They are typical figures for the class, not catalogue maxima; confirm them against the actual chamber ASIC, sounder and firmware.

- Standby is tens of microamps: a photoelectric alarm with a pulsed chamber, an RTC and a sleeping radio draws 25-45 µA at 3.6 V, which is 0.6-1.1 mAh over a day.
- The chamber is polled, not watched: an infrared LED fires for 10-20 µs every 4-10 s and the ASIC samples the photodiode in the same window; the peak is 5-12 mA and the average is under a milliamp a day.
- The sounder is the largest load in the product: 85-95 dB at 3 m takes 400-700 mA pulsed from the pack; a 10-minute alarm event is 60-75 mAh, more than two months of standby.
- Interconnect is cheap in energy and expensive in timing: an 868 MHz burst is 40-80 mA for 40 ms, repeated two or three times, about 0.002-0.004 mAh per event, but it fires while the sounder is already loading the pack.
- Test and chirp are small but regular: a 10 s test at 400 mA is 1.1 mAh, about 0.16 mAh/day on a weekly schedule; a low-battery chirp is 10-30 mA for 30 ms every 48 s.
- Self-discharge dominates the day: a 2.0 Ah low-self-discharge pack loses 10-15% a month, 6.7-10 mAh a day, against a standby load near 1 mAh; a standard cell loses 15-20% and raises that to 10-13 mAh a day.
- The daily budget is 8-12 mAh/day at 3.6 V: 0.03-0.04 Wh a day. A 3S 2.0 Ah pack covers 140-180 sunless days at 70% depth of discharge, and a 0.5 W panel returns 35-60 mAh/day in December.
- NiMH boundary: an alarm whose panel sees no daylight, or that must work below -10 C with a sealed-for-life ten-year promise, is a primary lithium (LiSO2) design; sealed NiMH fits the daylight-assisted, user-replaceable class.


## A smoke alarm spends its life proving it is still awake

A ceiling smoke alarm has no user and no off switch. The product is a sensing chamber with an infrared LED and a photodiode, an application-specific circuit that drives the LED, samples the photodiode and decides whether the reading looks like smoke, a piezo sounder, a radio, a status LED, a test button and a battery. Everything except the polling loop is asleep almost all of the time.

The polling loop is what makes the standby current. Every 4-10 s the LED fires for tens of microseconds, the photodiode is sampled in the same window, and the result is compared with a stored clean-air baseline. Dust build-up raises the baseline slowly and the firmware tracks it; smoke raises the reading fast and the alarm state is entered. The average current is set by the pulse charge times the poll rate, not by the peak.

The solar part adds one more block: a panel, a blocking diode or a charger IC, and the control that decides when the tiny charge current is allowed into the pack. On a ceiling alarm the panel is usually remote, a small panel at the window wired to the unit, or the alarm is a model with the panel on a bracket. The table lists the blocks with a typical value and what each one sets.


| Block | Typical value at 3.6 V | When it draws | What it sets |
| --- | --- | --- | --- |
| Chamber LED and ASIC pulse | 5-12 mA | 10-20 µs every 4-10 s | standby average |
| MCU and RTC | 8-15 µA | always | standby floor |
| Radio, 868 MHz sleep and listen | 3-8 µA | always | supervision budget |
| Sounder, piezo | 400-700 mA pulsed | alarm and test only | alarm event energy |
| Interconnect transmit | 40-80 mA | 40 ms, 2-3 repeats | peak coincidence |
| Status LED | 1-5 mA | 1 ms per 45 s | visible standby |
| Charger quiescent | 8-20 µA | always when the panel is dark | standby floor |
| Low-battery chirp | 10-30 mA | 30 ms per 48 s | end-of-life signal |



## Chamber polling sets the standby floor

The standby current of a photoelectric alarm is a product of pulse charge and poll rate. An 8 mA pulse for 15 µs is about 0.033 µAh; at one poll every 8 s there are 10,800 polls a day, which is 0.36 mAh a day before the MCU, the radio sleep and the charger quiescent current are counted. Change the pulse to 12 mA for 20 µs every 4 s and the same block becomes 1.4 mAh a day: the first design decision, not the cell, decides whether the product is a 1 mAh/day alarm or a 2 mAh/day alarm.

Good firmware polls slowly while the baseline is quiet and speeds up when the reading drifts; the alarm standard only requires a defined response to a defined smoke density, and that budget belongs to the chamber and the ASIC, not to a fixed poll rate. A temperature reading every minute and a slow baseline tracker cost almost nothing and let a design keep the 8 s poll.

The radio sleep current and the charger quiescent current are the other two contributors at the microamp level. A linear charger with a 20 µA quiescent current and a permanently enabled regulator together can exceed the chamber average. On a solar product the charger is awake whenever the panel is dark, which is most of the night and all of a cloudy week; its quiescent current is a standby line, not a detail.


| Standby contributor | Typical value | mAh per day | Note |
| --- | --- | --- | --- |
| Chamber pulse, 8 mA x 15 µs x 10,800/day | 0.033 µAh per pulse | 0.36-0.54 | 4-10 s poll |
| MCU, RTC and baseline tracker | 8-15 µA | 0.19-0.36 | sleep mode |
| Radio sleep and listen windows | 3-8 µA | 0.07-0.19 | 868 MHz transceiver |
| Charger quiescent, dark | 8-20 µA | 0.19-0.48 | at night |
| LED blink, 1 mA x 1 ms x 1,920/day | 2.2 µA average | 0.05 | visible status |
| Leakage and dividers | 2-4 µA | 0.05-0.10 | board design |
| Standby total | 25-45 µA | 0.6-1.1 | design aim |



## The sounder is the largest load in the product

The piezo sounder is driven in a resonant burst at 3-4 kHz by a boost stage or a bridge from the pack. A 400-700 mA pulsed draw from 3.6 V is 1.4-2.5 W of electrical input for 85-95 dB(A) at 3 m. The current is not constant: a two-terminal piezo is driven at its resonant frequency with a square wave whose duty is set by the tone pattern, so the average over ten minutes is lower than the peak, typically 400-450 mA.

The energy of an alarm event is duration times average current. Ten minutes at 400 mA is 66.7 mAh; thirty minutes is 200 mAh, which is 10% of a 2.0 Ah pack. The alarm standard and the fire test decide the loudness and the minimum sound duration; the battery has to hold up through both the sounder load and the interconnect transmission that goes with it.

The pack also has to stay above the brown-out threshold of the ASIC while the sounder pulses. A three-cell AA string with 240 mΩ of pack resistance sags 0.10-0.13 V at 500 mA at room temperature, and twice that at -10 C. With a brown-out near 3.0 V, a pack at 20% state of charge and -10 C is the worst case the design has to pass.


| Alarm or test episode | Current at 3.6 V | Duration | Charge |
| --- | --- | --- | --- |
| Test button, weekly | 400 mA | 10 s | 1.1 mAh |
| Alarm, first 10 min | 400-450 mA | 600 s | 67-75 mAh |
| Alarm, 30 min | 400-450 mA | 1,800 s | 200-225 mAh |
| Escalating sounder, 85 to 95 dB | 500-700 mA peak | intermittent | up to 90 mAh in 10 min |
| Interconnect burst during alarm | 40-80 mA | 40 ms x 3 | 0.002-0.003 mAh |



## The 868 MHz interconnect burst is small and repeated

A wireless smoke alarm is almost never alone. The interconnect radio carries the alarm message to the other alarms in the dwelling, and in many products a low-battery or head-removed message as well. The transmitter draws 40-80 mA for about 40 ms per burst and repeats the burst two or three times with a random backoff so that several alarms do not collide on the same channel.

The charge per event is 0.002-0.004 mAh, which is nothing against a 67 mAh sounder event. What matters is coincidence and supervision. The burst happens while the sounder is running, so the peak adds; and the receiver wakes on a supervision schedule, typically every 300 s, to hear a heartbeat and to check that each paired alarm is still alive. That listening window, 5-10 mA for 2-5 ms, costs 0.01-0.02 mAh a day.

Supervision is also the reason a smoke alarm cannot go into a deep sleep and stay there. The radio must keep a low-power timer and a receive chain that is either duty-cycled or polled, and the pack must supply the wake-up without dipping below the reset level. On a 3S AA string the load is negligible; on a 9 V block with 1.2-1.8 Ω of resistance, the same burst is a visible voltage step.


| Radio event | Current | Duration | Charge or frequency |
| --- | --- | --- | --- |
| Alarm transmit burst | 40-80 mA | 40 ms | 0.001 mAh |
| Repeat bursts, 2-3 per event | 40-80 mA | 40 ms each | 0.002-0.004 mAh per event |
| Supervision reply | 40-60 mA | 30 ms | every 300 s: under 0.001 mAh/day |
| Listen window | 5-10 mA | 2-5 ms | every 300 s: 0.01-0.02 mAh/day |
| Low-battery message | 40-60 mA | 40 ms | once per hour at end of life |



## Test button, indicator LED and low-battery chirp

The test button is the one load the user controls. A ten-second test at 400 mA costs 1.1 mAh; on a weekly schedule that is 0.16 mAh a day amortised, and on a monthly schedule 0.04 mAh a day. The cost is small, but the test is the moment when the pack is asked to deliver its sounder current on demand, and a pack that has been sitting at 20% state of charge through a cold week may fail it.

The status LED is a 1 ms blink every 45 s at 1 mA, 0.05 mAh a day, and it is worth keeping: a red LED that has gone dark is the first sign the pack has emptied. The low-battery chirp is a 30 ms burst at 10-30 mA every 48 s. Its energy is negligible, but the alarm standard requires the warning to persist for a defined period before the alarm is disabled, typically 30 days, and the pack has to hold that reserve even when the panel receives nothing.

The last point is a sizing rule rather than a load: the pack must carry a 30-day warning reserve on top of the daily budget, and the charger must not keep an exhausted pack at low voltage for months while the chirp drains it. The charging control has to treat end of life as a state, not as a voltage threshold.


| User-visible function | Current | Duty | mAh per day |
| --- | --- | --- | --- |
| Weekly test, 10 s | 400 mA | 1 per week | 0.16 |
| Monthly test, 10 s | 400 mA | 1 per month | 0.04 |
| Status LED | 1 mA | 1 ms per 45 s | 0.05 |
| Low-battery chirp | 20 mA | 30 ms per 48 s | 0.0005 |
| Chirp reserve, 30 days | 20 mA plus standby | 30 days | about 30 mAh reserve |



## Self-discharge is the biggest line in the budget

Every nickel-metal hydride cell loses charge while sitting. A standard cell loses 15-20% of its capacity a month at 20 C, which on a 2.0 Ah pack is 300-400 mAh a month, or 10-13 mAh a day. A low-self-discharge cell loses 10-15% a month, 6.7-10 mAh a day, and a premium type claims under 10%. The standby electronics of a smoke alarm draw about 1 mAh a day, so the cell, not the circuit, is the main consumer.

Temperature moves the rate. Self-discharge follows an Arrhenius law and roughly doubles every 10 C, so a pack at the top of a ceiling near a skylight can lose charge 1.6-1.9 times faster than the datasheet figure at 20 C; at 0 C it is about half. A pack that is charged every day by a panel is held at full charge, and its self-discharge is replaced before it matters. A pack that sees no light is draining at 10 mAh a day with nothing to stop it.

This is the real reason a solar smoke alarm exists. The panel does not need to charge the pack; it needs to replace 8-10 mAh a day at 3.6 V, which is 0.03-0.04 Wh, and a 0.5 W panel does that five times over in winter. Without the panel the same pack covers only a few months and then goes flat in the one product that must never go flat.


| Cell type | Self-discharge per month at 20 C | mAh/day on 2.0 Ah | Note |
| --- | --- | --- | --- |
| Standard NiMH | 15-20% | 10-13 | needs a top-up charge |
| Low self-discharge, LSD | 10-15% | 6.7-10 | design choice |
| Premium LSD | under 10% | under 6.7 | higher cost |
| LSD at 40 C | x1.6-1.9 | 11-19 | ceiling heat |
| LSD at 0 C | x0.5-0.6 | 3.3-6 | cold ceiling |



## The daily mAh budget and the 0.5-1.2 W panel

Adding the lines: self-discharge 8.2, standby 1.0, weekly test 0.16, radio and LED 0.06 gives about 9.4 mAh a day, with a range of 8-12 mAh depending on cell type, temperature and test habits. That is 0.034 Wh a day at 3.6 V. Over a year it is 3.4 Ah, and over ten years 34 Ah, which on a 2.0 Ah pack is about 17 full cycles: cycle life is irrelevant and calendar life is everything.

The panel has to deliver that in December, not in June. A 0.5 W panel at a south-facing window returns about 35-60 mAh a day in December at 3.6 V after a 70% harvesting efficiency; a 1.2 W panel at a roof edge returns 85-145 mAh. A panel indoors at 300 lux returns 3-8 mAh a day, less than the alarm uses, so an indoor panel is a daylight assist and not a power source.

Two design notes follow. The panel voltage at peak must stay under the charger input rating on a cold bright morning, which is why a 5.5-6 V panel is used with a linear charger rather than an unclamped 12 V one. And the pack should be sized so that a fully charged pack carries the load through the longest expected dark spell: 1400 mAh of usable charge at 10 mAh a day is 140 days, which covers any winter and most string of cloudy weeks.


| Site and panel | December yield at 3.6 V | Daily load | Net per day |
| --- | --- | --- | --- |
| 0.5 W, window, north-facing | 20-35 mAh | 9.4 mAh | +11 to +26 mAh |
| 0.5 W, window, south-facing | 35-60 mAh | 9.4 mAh | +26 to +51 mAh |
| 1.2 W, roof edge | 85-145 mAh | 9.4 mAh | +76 to +136 mAh |
| 1.2 W, indoors at 300 lux | 3-8 mAh | 9.4 mAh | -6 to -1 mAh |
| 1.2 W, June, roof edge | 250-400 mAh | 9.4 mAh | +240 to +390 mAh |



## Cold night, ceiling heat and the chemistry boundary

The alarm standard operating range is typically -10 C to +55 C. At -10 C a NiMH cell delivers about 80% of its room-temperature capacity and its internal resistance roughly doubles; a 3S AA pack of 240 mΩ sags 0.24 V at a 500 mA sounder peak, leaving 3.36 V from a full pack, still well above a 3.0 V brown-out. The same pack at 20% state of charge and -10 C is the test to run.

Charging is the hard limit. NiMH cells must not be charged below 0 C, because the charge energy goes into oxygen recombination and raises pressure in a sealed cell. The charger therefore needs a temperature lockout at 0 C and a second limit near 45 C, where charge efficiency collapses and heat accelerates self-discharge. A ceiling near a window can be below freezing on a winter night and above 45 C on a summer afternoon; both limits will be reached in service.

Sealed NiMH fits the daylight-assisted alarm because its failure mode is graceful: the pack loses charge slowly, the panel tops it up daily, and the alarm reports its own low battery for a month before it stops. A LiSO2 primary cell is the right answer where there is no daylight at all; a Li-ion pack is possible but its calendar life and cold-charge limits sit poorly with a ten-year ceiling product.


| Scenario | NiMH pack | Primary LiSO2 | Li-ion pack |
| --- | --- | --- | --- |
| Daylight-assisted ceiling alarm | fits: rechargeable, 15-20 equivalent cycles | fits, not rechargeable | possible, 5-7 year calendar life |
| No daylight at all | no: self-discharge empties in 2-4 months | fits: ten-year primary | no |
| Ceiling above 45 C | charge disabled, standby only | fits | fits with derating |
| Coldest week below -10 C | fits with derating and lockout | fits to -40 C | charge lockout, discharge derating |
| User can replace the pack | fits | not intended | possible |

## Syndication and live links

- Canonical Ueeshop article: https://weijiangpower.com/news/solar-wireless-smoke-alarm-nimh-load-profile-standby-polling-alarm-sounder-868-mhz-interconnect-self-discharge-cold-night-margin
- GitHub note: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH67-S10A.md
- Series index: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH67-INDEX.md
- LinkedIn company page: https://www.linkedin.com/company/weijiang-power
- Facebook brand page: https://www.facebook.com/profile.php?id=61593945272969
- WhatsApp channel: https://whatsapp.com/channel/0029Vb9GVbiADTO7kZ926F3e

All currents, energies and runtimes are design values. Verify the actual standby current, chamber pulse, siren and strobe currents and local winter solar yield before production.

