# What a Solar Fence Energizer Demands from a NiMH Pack: Pulse Energy, the 1.2 s Pulse Interval, Standby Controller, LED Indicator and Cold-Night Margin

**Series:** Solar Fence Energizer NiMH Power · S12A · A · Load profile and principles  
**Canonical:** https://weijiangpower.com/news/solar-fence-energizer-nimh-load-profile-pulse-energy-pulse-interval-standby-controller-led-indicator-cold-night-margin  
**Publisher:** Weijiang Power (Huizhou Shenzhou Super Power Technology)  
**Scope:** NiMH cells and packs. Lithium is mentioned only as a boundary, not as a product claim.

A fence energizer is a capacitor charger with a transformer on the end. It draws energy from a 12 V battery at a low average current, stores it in a high-voltage capacitor, and every 1.2 s or so dumps the capacitor into the fence as a short, high-voltage pulse. Unlike every other product in this series, its load is not a radio and not a motor: it is a continuous pulse train whose daily energy is set by the stored energy and the pulse interval.

This is the load-profile paper of the solar fence energizer series. It separates the energy drawn per pulse, the effect of the pulse interval, the standby controller and the LED indicator, and the current pulse that charges the capacitor, and adds them into a daily Wh budget for a 12 V 10S NiMH pack. The next two papers cover pack selection and the test and certification route.


## Key facts at a glance

Design values for a 1 J-class farm fence energizer running from a 12 V 10S NiMH pack in a solar-powered enclosure. They are typical figures for the class, not catalogue maxima; confirm them against the actual transformer, capacitor and controller.

- Stored energy is not drawn energy: a 1.0 J output pulse needs 1.5-1.8 J from the pack at 55-65% charging efficiency, so the pack sees about 1.7 J per pulse.
- The pulse interval sets the day: 1.2 s is 50 pulses a minute, 3,000 an hour, 72,000 a day; at 1.7 J per pulse that is 122 kJ or 33.8 Wh a day.
- Into a real fence only 0.3-0.5 J arrives: the rest is lost in the transformer, the spark gap and the fence impedance; the pack pays for the stored energy, not the delivered energy.
- Standby is small against the pulses: the controller, the LED and the quiescent electronics draw 4-10 mA at 12 V, 1.2-2.9 Wh a day, under a tenth of the pulse train.
- Inrush is the peak: the capacitor charge is 6-10 A for 5-20 ms, and a 10S pack of 60-250 mΩ sags 0.6-2.5 V on that pulse; the controller must not drop out during the charge.
- Cold doubles the sag: at -20 C the pack resistance rises 2.5-3 times and capacity falls to 70-75%; the design case is -20 C at 20% state of charge with a 10 A charge pulse.
- The daily budget is 32-40 Wh/day for a 1 J unit: a 10S F 12 Ah pack is 144 Wh, 100 Wh usable, 2.8 days without sun; a 25-40 W panel returns 60-110 Wh a day in December.
- NiMH boundary: 0.1-1 J units fit sealed NiMH; 5 J and above, or sites with more than two sunless days, are LiFePO4 or AGM territory.


## A fence energizer is a capacitor charger, not a motor

The energy path runs from the 12 V pack to an inverter or a flyback stage, which charges a film capacitor to 300-400 V, and from the capacitor through a step-up transformer and a spark gap to the fence terminal. A controller sequences the charge, fires the output switch at a fixed interval, and repeats. The output is a short pulse of a few tenths of a millisecond; the input is a current pulse of 6-10 A that lasts 5-20 ms while the capacitor refills.

That structure makes the load easy to model and easy to get wrong. The energy drawn from the pack per pulse is the capacitor energy divided by the charging efficiency; the daily energy is that value times the number of pulses a day. A 1 J output at 60% efficiency and a 1.2 s interval is 33.8 Wh a day before any standby load, which is the same order as a small LED floodlight and far more than any radio product in this series.

The blocks in the table are what the pack sees, with a typical value and what each one sets.


| Block | Typical value at 12 V | When it draws | What it sets |
| --- | --- | --- | --- |
| Capacitor charge, 1 J output | 1.5-1.8 J per pulse | 6-10 A for 5-20 ms | daily Wh |
| Charge converter loss | 35-45% of the pulse energy | during the charge | efficiency |
| Controller and timer | 3-8 mA | always | standby Wh |
| LED indicator | 1-2 mA | pulsing, 10-50 ms | visible status |
| Quiescent electronics | 0.5-2 mA | always | standby floor |
| Fence monitoring input | 0.1-0.5 mA | always | fault detection |



## Energy per pulse and how it scales

The nameplate class of an energizer is its stored energy per pulse, usually quoted in joules: 0.1 J for a small garden unit, 1 J for a farm fence, 5 J for a long perimeter. The energy the pack actually supplies is higher by the charging efficiency, which for a flyback or a push-pull stage at this power is 55-65%. A 1.0 J pulse costs 1.5-1.8 J at the pack; a 0.2 J pulse costs 0.31-0.36 J; a 5 J pulse costs 7.7-9.1 J.

The delivered energy into the fence is lower still. The output transformer, the spark gap and the fence impedance absorb a large fraction of the stored energy, and the standard defines the output in terms of the energy that can be delivered to a specified load. A 1 J energizer delivering 0.3-0.5 J into a real fence is normal. The pack is sized on the stored energy, not on the delivered energy, because that is what the charger has to replace.

The table lists the three classes with stored, drawn and delivered energy and the daily energy each one implies at a 1.2 s interval.


| Class | Stored energy | Drawn from the pack | Delivered to a fence | Daily energy at 1.2 s |
| --- | --- | --- | --- | --- |
| Garden | 0.1 J | 0.15-0.18 J | 0.03-0.05 J | 3.0-3.6 Wh/day |
| Garden, large | 0.2 J | 0.31-0.36 J | 0.06-0.10 J | 6.2-7.2 Wh/day |
| Farm | 1.0 J | 1.5-1.8 J | 0.3-0.5 J | 30-36 Wh/day |
| Farm, heavy | 2.0 J | 3.1-3.6 J | 0.6-1.0 J | 62-72 Wh/day |
| Perimeter | 5.0 J | 7.7-9.1 J | 1.5-2.5 J | 154-182 Wh/day |



## The pulse interval and duty cycle decide the daily Wh

The controller fires the output switch on a fixed interval, typically 1.0-1.5 s for a farm unit, and the standard limits how short that interval may be so that the fence does not deliver too much energy in a minute. Every interval has the same energy per pulse; the daily energy is inversely proportional to the interval. A 1.2 s interval is 72,000 pulses a day; a 1.5 s interval is 57,600; a 2.0 s interval is 43,200; a 3.0 s interval is 28,800.

That proportionality is the first design lever. A farm fence does not need 50 pulses a minute to deter stock; 30-40 is common, and a 1.5 s or 2.0 s interval cuts the daily energy by 20-40% with no change in the pack or the panel. The second lever is the stored energy: a 0.5 J unit at 1.5 s draws 11-13 Wh a day, which a 10S 4/3A pack of 48 Wh covers for three days.

The table shows the daily energy of a 1 J unit at five intervals, at 1.7 J drawn per pulse.


| Pulse interval | Pulses per day | Daily energy at 1.7 J/pulse | Note |
| --- | --- | --- | --- |
| 1.0 s | 86,400 | 40.8 Wh | standard minimum interval |
| 1.2 s | 72,000 | 33.8 Wh | design case |
| 1.5 s | 57,600 | 27.2 Wh | common farm setting |
| 2.0 s | 43,200 | 20.4 Wh | smaller panel |
| 3.0 s | 28,800 | 13.6 Wh | bank/garden fence |



## Standby controller, LED and monitoring

The controller is a microcontroller and a gate driver that run continuously at 3-8 mA from 12 V, 0.86-2.3 Wh a day. The LED indicator that shows the pulse rate flashes for 10-50 ms per pulse, 1-2 mA average, 0.3-0.6 Wh a day; on some units the LED flashes on every pulse, which makes it a pulse-rate load and not a standby one. A fence monitoring input that measures the voltage on the fence terminal draws 0.1-0.5 mA. The total standby is 4-10 mA, 1.2-2.9 Wh a day, under a tenth of the pulse train.

Standby looks small next to 34 Wh a day, and it becomes the design case when the pulse train stops. Many energizers have a night mode, a power-saving mode or a standby mode that reduces the pulse rate or stops the output when the fence is shorted; in that state the pack sees only the controller and the LED. A unit that is left in standby for a week should not drain the pack: 10 mA at 12 V is 2.9 Wh a day, 20 Wh in a week, 14% of a 12 Ah F pack.

The LED is the user-visible part of the load and the one that is most often left out of the budget. A 2 mA LED that flashes on every pulse at 1.2 s is on 3% of the time at 2 mA, which is 0.06 mA average, 0.017 Wh a day; an LED that is on continuously at 2 mA is 0.58 Wh a day, thirty times more. The difference is a firmware line.


| Standby item | Current at 12 V | Wh per day | Note |
| --- | --- | --- | --- |
| Controller and gate driver | 3-8 mA | 0.86-2.3 | always |
| LED indicator, pulse flash | 2 mA, 3% duty | 0.02 | per pulse |
| LED indicator, continuous | 2 mA | 0.58 | avoid |
| Quiescent electronics | 0.5-2 mA | 0.14-0.58 | always |
| Fence monitor input | 0.1-0.5 mA | 0.03-0.14 | always |
| Standby total | 4-10 mA | 1.2-2.9 | design case in standby |



## Inrush: the 6-10 A capacitor charge pulse

The capacitor does not charge at a constant current. The primary switch pulls a current ramp of 6-10 A for 5-20 ms, then the converter waits while the capacitor holds, then it charges again for the next pulse. The average current is small, 1.5-3 A during the charge window, but the peak is what the pack sees and what the pack resistance has to carry. A 10S F cell string at 12 Ah has a pack resistance of 60-90 mΩ and sags 0.6-0.9 V at 10 A; a 10S 4/3A 4 Ah string at 200-250 mΩ sags 2.0-2.5 V.

The sag matters for two reasons. The controller's supply rail has to stay above its dropout during the charge pulse, which means the 12 V rail can fall to 9.5-10 V on a 4/3A pack at -20 C and still run the controller; and the converter's input current rises as the input voltage falls, so a pack that sags more draws more current for the same energy, which sags it further. The design case is the lowest pack voltage at the coldest temperature, not the nominal 12 V.

The table shows the sag of four 10S strings at a 10 A charge pulse, at 20 C and at -20 C and 20% state of charge.


| 10S string | R at 20 C | Sag at 10 A, 20 C | R at -20 C | Sag at 10 A, -20 C | Terminal at 12.0 V OCV |
| --- | --- | --- | --- | --- | --- |
| AA 2.5 Ah | 300-400 mΩ | 3.0-4.0 V | 750-1,100 mΩ | 7.5-11.0 V | 1.0-4.5 V, not usable |
| 4/3A 4 Ah | 200-250 mΩ | 2.0-2.5 V | 500-700 mΩ | 5.0-7.0 V | 5.0-7.0 V, marginal |
| F 12 Ah | 60-90 mΩ | 0.6-0.9 V | 150-260 mΩ | 1.5-2.6 V | 9.4-10.5 V |
| F 13 Ah | 55-80 mΩ | 0.55-0.8 V | 140-240 mΩ | 1.4-2.4 V | 9.6-10.6 V |
| D 10 Ah | 80-120 mΩ | 0.8-1.2 V | 200-340 mΩ | 2.0-3.4 V | 8.6-10.0 V |



## Cold night: -20 C pulse sag and capacity

A fence energizer is often in a field in winter, and the coldest night is when the electric fence matters most. At -20 C a NiMH cell delivers 70-75% of its room-temperature capacity and its internal resistance rises by 2.5-3 times. A 10S F 12 Ah pack that sags 0.6-0.9 V at 20 C sags 1.5-2.6 V at -20 C; at 20% state of charge the open-circuit voltage is 11.6-12.0 V instead of 12.4-12.6, so the terminal on the pulse is 9.4-10.1 V, still above the controller dropout of 9 V.

The controller sees that sag as an input voltage dip and compensates: the converter draws more current at the lower voltage, the pulse charge takes longer, and the interval is fixed by the controller. The net effect is that a cold pack delivers the same energy per pulse until it reaches the low-voltage cutoff, which should be set at 10.0-10.5 V for a 10S pack rather than 11.0 V, or the energizer will shut down with capacity still in the cells.

Charging is the other cold limit. NiMH must not be charged below 0 C, so the charger locks out at 0 C and the pack carries the load until the sun warms the enclosure. On a winter day the enclosure warms to 5-15 C by mid-morning, the panel starts charging, and the pack is back to full by early afternoon if the panel is sized on December.


| Condition | Capacity | R multiplier | OCV at 20% SOC | Terminal at 10 A |
| --- | --- | --- | --- | --- |
| 20 C, 50% SOC | 100% | 1.0 | 12.2 V | 11.3-11.6 V |
| 0 C, 50% SOC | 90-95% | 1.4-1.6 | 12.1 V | 10.8-11.4 V |
| -10 C, 20% SOC | 80% | 1.9-2.2 | 11.9 V | 10.1-11.0 V |
| -20 C, 20% SOC | 70-75% | 2.5-3.0 | 11.7 V | 9.4-10.1 V |
| -20 C, 10 A on 4/3A | 70-75% | 2.5-3.0 | 11.7 V | 5.0-7.0 V, fails |



## The daily budget and the 20-40 W panel

Adding the lines for a 1 J farm unit at 1.2 s: pulse train 33.8 Wh, controller 1.44 Wh, LED 0.02 Wh, quiescent 0.2 Wh gives 35.5 Wh a day, with a range of 32-40 Wh depending on the interval and the efficiency. Over a month that is 1.07 kWh, over a winter half a year 6.4 kWh, and over five years 65 kWh, which is what the panel has to replace and the pack has to carry between sunny days.

The panel is sized on December and on the autonomy the site needs. A 25 W panel in a December at 3.0 peak sun hours returns 25 x 3.0 x 0.7 = 52 Wh a day; a 40 W panel returns 84 Wh. A 10S F 12 Ah pack at 144 Wh, 70% usable, gives 100 Wh of reserve, which is 2.8 days at 35.5 Wh a day. For a site that can see three sunless days the pack is the size; for a site that sees a week, two strings in parallel or a larger panel is required.

The table runs four panel and pack combinations through the December arithmetic.


| Panel | December yield | Daily load | Net per day | Pack 10S F 12 Ah: days of reserve |
| --- | --- | --- | --- | --- |
| 20 W | 42 Wh | 35.5 Wh | +6.5 Wh | 2.8 days, slow recovery |
| 25 W | 52 Wh | 35.5 Wh | +16.5 Wh | 2.8 days, one-day recovery |
| 40 W | 84 Wh | 35.5 Wh | +48.5 Wh | 2.8 days, full charge in a day |
| 40 W, two days of cloud | about 20 Wh/day | 35.5 Wh | -15.5 Wh | 2.8 days to 70% DoD |
| 60 W, shaded site | 50 Wh | 35.5 Wh | +14.5 Wh | 3.0 days, 12 Ah pack |



## Three classes and the chemistry boundary

The arithmetic separates the three energizer classes cleanly. A 0.2 J garden unit at a 1.5 s interval draws 5.5-7 Wh a day, which a 10S AA 2.5 Ah pack of 30 Wh covers for three to four days and a 5-10 W panel replaces daily. A 1 J farm unit draws 32-40 Wh a day, which a 10S F 12 Ah pack of 144 Wh covers for 2.8 days and a 25-40 W panel replaces daily. A 5 J perimeter unit draws 150-180 Wh a day, which is two 12 Ah strings, a 80-120 W panel and a current share of the pack that makes LiFePO4 the better choice.

The chemistry boundary is therefore a power boundary. Sealed NiMH is comfortable up to about 1 J, where the pack is 10S F cells and the charge current is 0.1-0.2C. Above 2 J the daily energy, the charge current and the depth of discharge all rise and LiFePO4 wins on weight, cycle life and charge efficiency; an AGM lead-acid battery still works in warm climates at the lowest cost per Wh. NiMH sits between them: no maintenance, no acid, a 600-1,000 cycle life at 70% depth of discharge and a 5-8 year calendar life.

The boundary table sets out the three chemistries on the fence energizer load.


| Class and daily energy | Sealed NiMH | LiFePO4 | AGM |
| --- | --- | --- | --- |
| 0.2 J garden, 5.5-7 Wh/day | fits: 10S AA 2.5 Ah | fits | possible |
| 1 J farm, 32-40 Wh/day | fits: 10S F 12 Ah | fits | fits |
| 2 J heavy, 62-72 Wh/day | marginal: 10S F 13 Ah | fits | fits |
| 5 J perimeter, 150-180 Wh/day | no: charge rate and weight | fits | fits, 2 x 100 Ah |
| Cold -20 C, daily | fits with 70% capacity | needs low-temp charge | fits with derating |
| Cycle life at 70% DoD | 600-1,000 | 2,000-4,000 | 200-400 |

## Syndication and live links

- Canonical Ueeshop article: https://weijiangpower.com/news/solar-fence-energizer-nimh-load-profile-pulse-energy-pulse-interval-standby-controller-led-indicator-cold-night-margin
- GitHub note: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH67-S12A.md
- Series index: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH67-INDEX.md
- LinkedIn company page: https://www.linkedin.com/company/weijiang-power
- Facebook brand page: https://www.facebook.com/profile.php?id=61593945272969
- WhatsApp channel: https://whatsapp.com/channel/0029Vb9GVbiADTO7kZ926F3e

All currents, energies and runtimes are design values. Verify the actual stored pulse energy, pulse interval, transformer efficiency and local winter solar yield before production.

