# Selecting and Sizing NiMH Packs for Solar Driveway Alarms: 3S AA or 3S 18650, Low Self-Discharge Cells, Panel Matching, Charge Control and Cold Charging

**Series:** Solar Driveway Alarm NiMH Power · S11B · B · Selection and design  
**Canonical:** https://weijiangpower.com/news/selecting-sizing-nimh-packs-solar-driveway-alarms-3s-aa-3s-18650-low-self-discharge-panel-matching-charge-control-cold-charging  
**Publisher:** Weijiang Power (Huizhou Shenzhou Super Power Technology)  
**Scope:** NiMH cells and packs. Lithium is mentioned only as a boundary, not as a product claim.

A driveway alarm pack is specified by the month it has to survive, not by the load it has to feed. The load is 9 mAh a day and never changes; the supply changes from 300 mAh a day in June to 30 in December and to nearly nothing under a shaded tree. The pack is the reservoir between those two numbers.

This is the selection and design paper of the solar driveway alarm series. It compares 3S AA with 3S 18650 and 2S 18650, explains why low-self-discharge cells are mandatory and how to match the panel to the worst month, describes charge control at tens of milliamps with a 0 C lockout for a post that freezes, and closes with a five-to-ten-year sizing method.


## Key facts at a glance

Design values for an outdoor PIR transmitter with a 3.6 V pack, a 0.3-1 W panel and a daily load of 9 mAh. They are typical figures for the class; confirm them against the actual post temperature, panel shading and PIR current.

- Five years is eight cycles: at 9 mAh a day a 2.0 Ah pack is emptied eight times in five years and sixteen in ten; calendar life in a post that sees 60 C in summer decides the service life.
- Three formats: 3S AA LSD at 2.0 Ah is 7.2 Wh and 180-250 mΩ; 3S 18650 LSD at 2.5 Ah is 9.0 Wh and 60-120 mΩ; 2S 18650 at 2.5 Ah is 6.0 Wh and needs a 2.4 V charger.
- The panel is set by December: a 0.5 W panel returns 30-55 mAh a day at 3.6 V, a 1 W panel 60-110 mAh, and a 0.3 W panel in shade 8-20 mAh; the load is 9 mAh a day.
- Trickle charging at tens of milliamps: 30-110 mAh a day on 2.0 Ah is C/65 to C/18, far too low for -dV termination, so the charger uses a voltage clamp at 1.45-1.50 V per cell or a timer.
- Charge window 0-45 C: the post can be at -20 C overnight and +60 C in the sun; charging must lock out below 0 C and above 45 C, with the NTC on the cells.
- Shade the pack, not the panel: a post at 55 C doubles the self-discharge of the cell; a white housing and a thermal gap are worth more than a larger cell.
- Weld the tabs: a spring holder adds 30-80 mΩ per contact and 0.03-0.08 V at the transmit burst, and is the first thing to corrode on a post.
- NiMH boundary: a post in deep shade all winter, or one carrying a camera or a 4G radio, is outside the NiMH class; PIR-only, daylight-assisted posts are where sealed NiMH fits.


## The specification starts with five years on a fence post

A driveway transmitter is mounted on a post at 1-2 m, facing the drive, with the panel above it. It sees full sun in summer, frost in winter, rain, dust and the occasional football. The pack inside has to keep working for five to ten years without a service visit, and the first number in the specification is not its capacity but its calendar life at the post temperature.

The load is known: 9 mAh a day at 3.6 V, 0.032 Wh, dominated by self-discharge. The supply is known only as a distribution: 30-110 mAh a day in December from a 0.5-1 W panel and 180-300 mAh in June. The pack has to carry the difference through a dark spell, survive the voltage sag of 50 mA transmit bursts at -20 C, and accept whatever current the panel can give without overcharging.

The requirements table is the input to the rest of the paper.


| Requirement | Design target | Why it matters | If missed |
| --- | --- | --- | --- |
| Daily load | 8-12 mAh/day | sets the panel and the reserve | dark-spell failures |
| Transmit peak | 50-80 mA, 300 ms | largest single load | lost message, brown-out |
| Pack resistance | under 300 mΩ | keeps sag under 0.05 V at 50 mA | false low voltage at -20 C |
| Self-discharge | LSD, 10-15%/month | dominant daily loss | pack flat in 2-4 months |
| Charge acceptance | trickle at C/65 to C/18 | panel is small | overcharge or no charge |
| Temperature | charge 0-45 C, discharge -20 C | post climate | venting, capacity loss |
| Service life | 5-10 years | post is hard to reach | premature replacement |



## Three formats: 3S AA, 3S 18650 and 2S 18650

Three cells in series is the natural format for a 3.6 V PIR transmitter, because the PIR amplifier, the radio and the MCU all run comfortably from 3.0-4.2 V and the brown-out sits near 2.8-3.0 V. A 3S AA string of LSD cells is 7.2 Wh with 180-250 mΩ of welded pack resistance; a 3S 18650 string is 9.0 Wh in a smaller volume with 60-120 mΩ; a 2S 18650 string is 6.0 Wh at 2.4 V and needs a different charger and a 2.4 V brown-out check.

The 2S format is tempting because two cells are cheaper than three, but its 2.4 V rail leaves only about 0.2-0.4 V above the brown-out of a 2.4 V design at -20 C and 20% state of charge. Where the electronics can run from 2.0 V it is a valid choice and the table keeps it for comparison; where the radio needs 3.0 V it is not.

The comparison in the table is on the same load and the same December panel, so the formats can be compared directly.


| Format | Nominal, capacity | Energy | Pack resistance | Sag at 50 mA | Verdict |
| --- | --- | --- | --- | --- | --- |
| 3S AA LSD, 2.0 Ah | 3.6 V, 2.0 Ah | 7.2 Wh | 180-250 mΩ | 0.009-0.013 V | recommended |
| 3S AA LSD, 2.5 Ah | 3.6 V, 2.5 Ah | 9.0 Wh | 160-220 mΩ | 0.008-0.011 V | longer reserve |
| 3S 18650 LSD, 2.5 Ah | 3.6 V, 2.5 Ah | 9.0 Wh | 60-120 mΩ | 0.003-0.006 V | smallest volume |
| 2S 18650 LSD, 2.5 Ah | 2.4 V, 2.5 Ah | 6.0 Wh | 40-80 mΩ | 0.002-0.004 V | only for 2.4 V electronics |
| 3S AA in a spring holder | 3.6 V, 2.0 Ah | 7.2 Wh | 260-400 mΩ | 0.013-0.020 V | not recommended |



## How small can the panel be

The panel is the source and the pack is the reservoir; the question is how small the source can be while the reservoir still fills. A 0.5 W panel at 5.5-6 V delivers about 60-110 mA at peak sun and 30-55 mAh over a December day at 3.6 V; the load is 9 mAh, so the panel covers the load three to six times over on a clear December day and replaces the self-discharge on any day with an hour of sun.

Two things shrink the panel without changing its rating. Shading at the post, from a tree or a fence, cuts the daily yield far more than it cuts the peak, because a partially shaded panel loses most of the string; and a north-facing mounting loses 30-50% in winter. The panel should be sized on the worst month with the actual shading, which in practice means 0.5 W for an open post and 1 W for a post with trees or a north aspect.

The panel voltage also has to be chosen for the charger. A 5.5-6 V panel is the standard for a 3.6 V pack with a linear charger; a 9 V panel adds heat in the pass element without adding energy. The blocking diode prevents the pack from discharging into the panel at night, and its forward drop of 0.2-0.3 V has to be counted when the panel is already small.


| Panel | Peak power | December yield at 3.6 V | Daily load | Days to refill 1,400 mAh |
| --- | --- | --- | --- | --- |
| 0.3 W, 5.5 V | 0.3 W | 8-20 mAh | 9 mAh | 70-175 days |
| 0.5 W, 5.5 V | 0.5 W | 30-55 mAh | 9 mAh | 25-47 days |
| 1 W, 5.5 V | 1.0 W | 60-110 mAh | 9 mAh | 13-23 days |
| 1 W with 40% shade | 0.6 W effective | 36-66 mAh | 9 mAh | 21-39 days |
| 1 W, north-facing post | 0.7 W effective | 30-55 mAh | 9 mAh | 25-47 days |



## Charge control at 5-110 mA

The charger sees a current source, not a voltage source. A 0.5-1 W panel delivers 20-110 mA into a 3.6 V pack for a few hours a day, which is C/65 to C/18 on a 2.0 Ah pack. At those rates the nickel chemistry reaches full charge at a lower voltage than at 0.1C and never produces the -dV signature that a fast charger uses; the only reliable signal is the temperature-compensated clamp voltage.

The control law is: when the panel voltage exceeds the pack voltage by the blocking diode drop, enable the charge path and hold the pack at 1.45 V per cell, compensated by -3 to -5 mV per C per cell. A timer limits the time at the clamp, and the temperature sensor blocks the charge below 0 C and above 45 C. A linear pass element dissipates only (Vpanel - Vpack) x I, which at 2 V and 100 mA is 0.2 W: acceptable, and the reason a 5.5-6 V panel is preferred over a 9 V one.

The charger quiescent current has to be counted in the dark. A 20 µA quiescent current at night is 0.48 mAh a day, half of the standby load; a charging path that leaks 100 µA back into the panel is 2.4 mAh a day and the single most common reason a small-panel alarm goes flat. The blocking diode has to be a low-leakage type, and the charger has to be verified in the dark, not only in the sun.


| Charger item | Value | Note |
| --- | --- | --- |
| Panel | 0.3-1 W, 5.5-6 V | sized on December with shading |
| Charge current at peak sun | 20-110 mA | C/65 to C/18 on 2.0 Ah |
| Clamp voltage | 1.45-1.50 V per cell | 4.35-4.50 V pack |
| Temperature compensation | -3 to -5 mV/C/cell | clamp falls as T rises |
| Lockout | 0 C charge, 45 C charge | NTC on the cells |
| Quiescent current | 10-20 µA dark | under 0.5 mAh/day |
| Termination | voltage clamp plus timer | no -dV at these currents |



## Sizing for dark weeks and a long winter

The pack is sized from the longest dark spell the site can see and the end-of-life capacity of the cell. Take a family driveway: 9 mAh a day, a 100-day dark spell for a shaded post, 80% end-of-life capacity and 70% usable depth of discharge. A 2.0 Ah LSD pack gives 2000 x 0.8 x 0.7 = 1,120 mAh, which is 124 days at 9 mAh a day: enough for the dark spell with a 15% reserve for the low-battery message.

A 2.5 Ah pack gives 155 days and is the right size for a north-facing or shaded post. A 3.0 Ah pack gives 186 days and is past the point of usefulness: it takes longer to recharge from the same panel, and the extra capacity is never reached in a winter that has any sun at all. The panel, not the cell, is the limit in almost every installation.

The table runs five pack options through the same sum with the same assumptions.


| Pack | Rated energy | Usable at 80% and 70% DoD | Days at 9 mAh/day | Verdict |
| --- | --- | --- | --- | --- |
| 2S 18650 2.5 Ah | 6.0 Wh | 840 mAh | 93 days | only for a sunny site |
| 3S AA 1.5 Ah | 5.4 Wh | 840 mAh | 93 days | short reserve |
| 3S AA 2.0 Ah LSD | 7.2 Wh | 1,120 mAh | 124 days | recommended |
| 3S AA 2.5 Ah LSD | 9.0 Wh | 1,400 mAh | 155 days | shaded or north post |
| 3S 18650 2.5 Ah LSD | 9.0 Wh | 1,400 mAh | 155 days | same, smaller housing |



## Cold charging, post temperature and enclosure design

A post in winter can be at -20 C at night and at +10 C in the sun on the same day. NiMH charging must be blocked below 0 C, because the oxygen recombination that accepts the charge at low temperature also builds pressure in a sealed cell; it must also be blocked above 45 C, where charge acceptance collapses and heat accelerates self-discharge. The sensor for both limits has to be on the cells, not on the board next to the panel.

Heat is the hidden killer. A white housing in full summer sun runs 10-15 C above air temperature, and a black one 20-25 C above; the pack at the top of the post sees 55-60 C in an Arizona summer and 45-50 C in a European one. Self-discharge doubles every 10 C, so a pack that is rated 10 mAh a day at 20 C is losing 25-35 mAh a day at 55 C, and a 0.5 W panel cannot cover that in the dark months.

The design rules are simple: put the pack low in the housing and the panel above it, leave an air path that does not let water in, use a white or light-grey shell, and mount the whole unit so that the panel can be angled at the winter sun. If the housing is black for style reasons, the pack needs a thermal break from the lid and the charger needs a 45 C lockout that actually works in the sun.


| Condition | Air temperature | Housing | Pack temperature | Self-discharge multiplier |
| --- | --- | --- | --- | --- |
| Summer sun, white housing | +35 C | white, ventilated | +42 to +48 C | 1.9-2.3x |
| Summer sun, black housing | +35 C | black, sealed | +55 to +60 C | 2.5-2.8x |
| Winter night | -20 C | any | -20 C | 0.5-0.6x |
| Winter sun | +5 C | white | +15 to +25 C | 1.0-1.2x |
| Spring, shaded post | +15 C | any | +15 C | 0.8-0.9x |



## Pack construction for a sealed outdoor post

The pack lives behind a sealed cover that is opened once every five years if at all, so the cell connection is as important as the cell. Welded nickel tabs of 0.15 x 6 mm give 180-250 mΩ for a 3S AA pack; a spring holder adds 30-80 mΩ per contact and that resistance creeps up with thermal cycling and corrosion. The holder is also the first part to fill with condensation and the first to fail.

Protection is simple. A PTC of 1-2 A hold current protects the pack against a radio fault or a shorted tab; a thermal fuse at 72-77 C is a one-shot for a charger failure; the temperature sensor is potted between the cells and monitored by the charger. The pack is wrapped in heat-shrink, the leads are soldered to a keyed connector with plated contacts, and the connector is filled with a neutral grease or a gel if the enclosure is not fully sealed.

Mechanically, the pack must not rattle. A 3S AA string in a post that is hit by a football, by a car mirror or by a strimmer has to be held with foam or a moulded cradle; a loose pack works its tabs and rises in resistance over a few years. The packing also keeps the NTC in contact with the cells, which is what makes the temperature lockout work.


| Construction item | Choice | Effect on the pack |
| --- | --- | --- |
| Cell connection | welded nickel tabs | 180-250 mΩ for 3S |
| Alternative | spring holder | +30-80 mΩ per contact, corrosion |
| Overcurrent | PTC, 1-2 A hold | protects a radio fault |
| Thermal | thermal fuse, 72-77 C | one-shot on charger failure |
| Temperature sense | NTC potted to cells | 0 C and 45 C lockout |
| Mechanical hold | foam or moulded cradle | protects welds |
| Connector | keyed, plated | stable contact resistance |



## The chemistry boundary

Sealed NiMH fits the PIR-only post because the load is small, the panel is small and the chemistry tolerates being held at full charge by a trickle every sunny day. Li-ion has a 5-7 year calendar life and cannot be charged below 0 C, which is a real limit for a post that sees -20 C; a Li-ion pack would need a heater or a low-temperature charger. Primary LiSO2 works in the cold and lasts years but the panel cannot recharge it, so the product would be a primary-battery post with a solar panel that does nothing.

The boundary is therefore the same as in the smoke alarm: daylight and load. If the panel sees an hour of sun a day and the load is under 10 mAh a day, sealed NiMH with an LSD cell is the design that fits five to ten years on a post. If the post is in deep shade, or the load is a camera or a 4G radio, the answer is a different chemistry or a different product.

The table sets out the three cases and the decision rule.


| Criterion | Sealed NiMH | Li-ion | LiSO2 primary |
| --- | --- | --- | --- |
| Daylight at the panel | one hour a day is enough | optional | not used: not rechargeable |
| Operating range | -20 to +60 C | -10 to +60 C | -40 to +70 C |
| Charge range | 0 to 45 C | 0 to 45 C | not rechargeable |
| Calendar life | 5-10 years at 1.45 V/cell | 5-7 years | 3-5 years at this load |
| Daily load | 8-12 mAh | any | up to 3 mAh for 5 years |
| Best fit | PIR-only post | camera or 4G post | shaded post, no panel |

## Syndication and live links

- Canonical Ueeshop article: https://weijiangpower.com/news/selecting-sizing-nimh-packs-solar-driveway-alarms-3s-aa-3s-18650-low-self-discharge-panel-matching-charge-control-cold-charging
- GitHub note: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH67-S11B.md
- Series index: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH67-INDEX.md
- LinkedIn company page: https://www.linkedin.com/company/weijiang-power
- Facebook brand page: https://www.facebook.com/profile.php?id=61593945272969
- WhatsApp channel: https://whatsapp.com/channel/0029Vb9GVbiADTO7kZ926F3e

All currents, energies and runtimes are design values. Verify the actual PIR sleep current, transmit burst length, event rate and local winter solar yield before production.

