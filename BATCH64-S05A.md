# What a Solar Motion Security Light Demands from a NiMH Pack: Armed Standby, PIR Trigger, Boost Burst, Dim Mode and Dawn Recharge

**Series:** Solar Motion Security Light NiMH Power · S05A · A · Load profile and principles  
**Canonical:** https://weijiangpower.com/news/solar-motion-security-light-nimh-load-profile-armed-standby-pir-trigger-boost-burst-dim-mode-dawn-recharge  
**Publisher:** Weijiang Power (Huizhou Shenzhou Super Power Technology)  
**Scope:** NiMH cells and packs. Lithium is mentioned only as a boundary, not as a product claim.

A solar motion security light is not a lamp with a battery. It is a battery charger that occasionally becomes a floodlight. The panel charges for a few hours, the pack sits at a high state of charge for weeks, and the light delivers 10–30 W for 20–60 seconds when a person walks past. Between those events the product may run a dim mode for several hours every night.

This is the load-profile paper in the solar motion security light series. It separates four loads that are usually lumped together: armed standby in microamps, the PIR trigger burst in amps, the dim mode in watts-hours, and the dawn recharge in charge-acceptance terms. The second paper turns those numbers into a 3S, 4S or 6 V pack specification; the third paper covers the luminaire and battery tests that prove it.


## Key facts at a glance

Design values for a 10–20 W LED floodlight with a PIR sensor, a boost driver running from a 3.6 V or 4.8 V pack, and a 5–20 W solar panel. They are typical figures; confirm them against the actual LED, driver, PIR and firmware.

- Armed standby is tiny: a PIR front end, a sleeping MCU and a charger quiescent path can total 0.2–1.5 mA, which is 0.02–0.13 Wh per day at 3.6 V, not the main load.
- The trigger is the current problem: a 15 W LED at 3.6 V draws about 4.7 A through a boost converter at 88% efficiency, and about 5.7 A at the 3.0 V end of discharge.
- The dim mode is the energy problem: 10% output for 5 hours at 15 W nameplate is 7.5 Wh, five to ten times the energy of the trigger events.
- Daily energy is 6–15 Wh: an eco setting with a short dim window sits near 6 Wh; a 20% dim for 6 hours plus frequent triggers reaches 15 Wh.
- The panel is not the limit at dawn: a 15 W panel can deliver 15–30 Wh in winter sun, but a 3S 5 Ah NiMH pack accepts only 0.75 A at 0.15C, so charge acceptance caps the daily harvest.
- Cold changes the pulse: at −20°C a NiMH cell keeps 65–75% of its capacity and its internal resistance roughly doubles, so the same 4.7 A burst sags twice as far.
- NiMH fits the mid-power segment: 3×AA and 4×AA packs of 1–5 Ah are the natural choice for 5–15 W products where the pack is replaceable and the ambient range is wide.
- NiMH boundary: a 30 W floodlight that runs 30 minutes at full output needs a 3S pack above 10 Ah or a Li-ion pack; NiMH is not the right answer for that duty cycle.


## The product is a charger that occasionally becomes a floodlight

A solar motion light has six functional blocks: the panel, the charge controller, the pack, the PIR front end and its Fresnel lens, the microcontroller, and the LED driver with its boost stage. In daylight the panel charges the pack; at dusk the MCU arms the PIR; at night a trigger starts a timed burst; and before dawn the product may run a dim mode or switch off.

The pack therefore sees a duty cycle that is the opposite of a camera or a radio: it is held near full charge for most of its life, discharged in short high-current bursts, and recharged the next morning. That pattern stresses different things than a deep-cycle application. Calendar ageing at high state of charge, charge acceptance at dawn, and pulse resistance at low temperature matter more than cycle count.

The design mistake that shows up most often is sizing the pack from the LED wattage alone. A 15 W LED does not need 15 Wh per hour of operation; it needs 17 W of DC input at 88% boost efficiency, and it needs that input at the pack voltage, which means 4.7 A. A pack that stores enough energy can still fail the first cold trigger because its resistance is too high.


| Block | Typical value | What it sets | Where it fails |
| --- | --- | --- | --- |
| LED array | 10–20 W, 100–130 lm/W | Luminous output and burst current | Thermal pad and lens ageing |
| Boost driver | 85–90% efficiency | Pack current at low state of charge | Undervoltage lockout at 2.7–3.0 V |
| PIR front end | 10–30 µA quiescent | Armed standby floor | False triggers from heat sources |
| MCU | 5–20 µA sleep | Housekeeping and timers | Firmware that never sleeps |
| Charge controller | 0.1–1 mA quiescent | Standby and dawn recharge | Linear regulator heat |
| Pack | 3S 1–6 Ah or 4S 1–4 Ah | Autonomy and pulse delivery | Resistance and cold capacity |



## Armed standby is microamps, and that is not where the design fails

A pyroelectric PIR sensor with a low-power comparator draws 10–30 µA. A sleeping microcontroller adds 5–20 µA, and a charge controller may add 0.1–1 mA if it uses a linear regulator with a always-on feedback divider. The sum is 0.2–1.5 mA, or 5–36 mAh per day, which at 3.6 V is 0.02–0.13 Wh. Against a 6–15 Wh daily load this is noise.

The standby number still matters for two reasons. First, a product that is installed in a warehouse or under an eave may never trigger, and then the only load is standby plus self-discharge; a 1.5 mA drain on a 3S 2 Ah pack is 36 mAh per day, or 1.3 Ah over 36 days, which is a real shelf-life problem. Second, standby current rises with temperature and with humidity: a contaminated board can leak 1–5 mA through flux residue, and a wet connector can leak more.

Measure standby at 25°C and at 60°C inside the sealed housing, and measure it with the panel disconnected. A panel that leaks back through the charge path at night can turn a 0.3 mA design into a 3 mA design, and that is the failure mode that empties packs on cloudy weeks.


| Standby path | Typical current | Energy at 3.6 V, 24 h | Note |
| --- | --- | --- | --- |
| PIR sensor and comparator | 10–30 µA | 0.001–0.003 Wh | Sets the floor |
| MCU in stop mode | 5–20 µA | 0.0005–0.002 Wh | Watchdog and RTC add load |
| Charge controller quiescent | 0.1–1 mA | 0.009–0.086 Wh | Linear designs are worse |
| Indicator LED | 1–5 mA | 0.09–0.43 Wh | Often left on in prototypes |
| Panel reverse leakage | 0–2 mA | 0–0.17 Wh | Blocking diode or FET needed |
| Humidity leakage | 0.5–5 mA | 0.04–0.43 Wh | Conformal coat and gasket |



## The PIR trigger is a boost-converter current problem

The LED array is a string that needs 18–36 V, while the pack is at 3.0–4.35 V for a 3S pack or 4.0–5.8 V for a 4S pack. A boost converter raises the voltage and, by conservation of energy, lowers the current on the high side and raises it on the low side. At 88% efficiency a 15 W LED needs 17.0 W from the pack: 4.7 A at 3.6 V, 5.7 A at 3.0 V, and 9.5 A for a 30 W array.

That current flows through the pack, the PTC, the connector and the PCB trace. A 3S pack built from 2 Ah AA cells may have 75–120 mΩ of resistance, so a 4.7 A burst drops 0.35–0.56 V before the driver sees it. Starting from 3.6 V the driver input falls to 3.0–3.2 V, which is already at the edge of its undervoltage lockout; starting from 3.3 V the light either dims or drops out.

The trigger also has a second current component: the LED driver's input capacitor charges in a few hundred microseconds, and the PTC has a thermal time constant of seconds. A PTC rated 5 A hold and 10 A trip at 25°C may trip at 60°C with 4 A, because its hold current derates with temperature. The result is a light that works on the bench and blackouts in a hot enclosure after the third trigger.


| LED array | Boost input at 3.6 V | Input at 3.0 V | Pack resistance for <0.4 V sag | Comment |
| --- | --- | --- | --- | --- |
| 6 W | 1.9 A | 2.3 A | 170 mΩ | AAA packs are adequate |
| 10 W | 3.2 A | 3.8 A | 105 mΩ | AA 2 Ah minimum |
| 15 W | 4.7 A | 5.7 A | 70 mΩ | AA 2.5 Ah or 4S |
| 20 W | 6.3 A | 7.6 A | 50 mΩ | 4S preferred |
| 30 W | 9.5 A | 11.4 A | 35 mΩ | NiMH marginal, Li-ion usual |



## Dim mode is the load that actually sizes the pack and the panel

Many solar security lights are not dark until they trigger. They run a dim mode at 5–30% of full output from dusk until a cut-off hour, both to provide ambience and to keep the PIR and camera happy. That dim mode is a continuous load of 0.5–6 W for 3–6 hours, and it dominates the daily energy budget.

A 15 W light at 10% is 1.5 W electrical, and over 5 hours that is 7.5 Wh. At 20% it is 15 Wh, which is more than most 3S 4 Ah packs can deliver with a 70% depth-of-discharge limit. The dim level and the dim window are therefore the two firmware parameters that decide whether the product survives a cloudy week, and they should be treated as design inputs, not as user preferences.

Dim mode also interacts with the trigger: the driver must ramp from 10% to 100% within 100–300 ms, and the pack sees a step from 1.5 W to 17 W. Some drivers overshoot the LED current during that ramp, and the overshoot is what trips the PTC. Check the ramp with a current probe, not only with a lux meter.


| Mode | Electrical power | Duration | Daily energy | Share of a 10 Wh budget |
| --- | --- | --- | --- | --- |
| Off, armed only | 0.002 W | 24 h | 0.04 Wh | 0.4% |
| Dim 5% | 0.75 W | 6 h | 4.5 Wh | 45% |
| Dim 10% | 1.5 W | 5 h | 7.5 Wh | 75% |
| Dim 20% | 3.0 W | 5 h | 15.0 Wh | 150% |
| Trigger burst | 17 W input | 12 × 40 s | 2.0 Wh | 20% |
| Full night, no dim | 17 W input | 1 × 60 s | 0.3 Wh | 3% |



## A daily energy budget with three honest scenarios

The budget should be built from measured states, not from the label. A 15 W product with a 10% dim for 5 hours, twelve 40-second triggers at full output, and 0.4 mA standby uses about 9.5 Wh per day. The same product with a 20% dim for 6 hours and twenty triggers uses about 21 Wh per day, which is beyond a 3S 5 Ah pack's usable energy.

The difference between those two scenarios is firmware, not hardware. That is why the pack specification must state the dim level and the dim hours it is designed for, and why a product sold with a 'boost' mode needs a pack sized for the boosted duty cycle, not for the average.

The third scenario is the one that catches installers: a unit mounted under a carport where the panel sees two hours of indirect light. The load is the same 9.5 Wh, but the harvest may be 4–6 Wh, so the pack cycles deeper every night and reaches its low-voltage cut-off within a week. The fix is a larger panel or a lower dim level, not a larger pack alone.


| Scenario | Dim | Triggers | Daily load | Required usable energy for 2 days |
| --- | --- | --- | --- | --- |
| Eco | 5% × 4 h | 8 × 30 s | 3.3 Wh | 6.6 Wh |
| Standard | 10% × 5 h | 12 × 40 s | 9.5 Wh | 19.0 Wh |
| High | 20% × 6 h | 20 × 40 s | 21.0 Wh | 42.0 Wh |
| Security only | none | 30 × 60 s | 8.8 Wh | 17.6 Wh |
| Dark site | none | 2 × 30 s | 0.5 Wh | 1.0 Wh |



## Dawn recharge is limited by charge acceptance, not by panel watts

A 3S 5 Ah NiMH pack at 0.15C accepts 0.75 A, or about 2.7 W at 3.6 V. Over four effective charging hours that is 3 Ah, or 10.8 Wh. A 15 W panel can deliver 15–30 Wh in good winter sun and 25–45 Wh in summer, but the pack cannot absorb the surplus; the charge controller must either throttle the panel or divert the excess.

This is the most common mismatch in solar light design. Teams buy a 30 W panel to fix a winter deficit and see no improvement, because the bottleneck is the 0.1C charge rate of a small pack. The correct fix is a larger pack, a higher charge rate within the cell datasheet limit, or a controller that runs the light directly from the panel during daylight.

Charge acceptance also falls with temperature. At 0°C the charge efficiency drops and at −5°C most NiMH cells must not be charged at all because the negative-delta-V termination becomes unreliable and the cell can go into thermal runaway on overcharge. A solar light in a cold climate needs a charge inhibit below 0°C, which means the pack must survive a winter on stored energy plus whatever the controller allows above freezing.


| Panel | Winter harvest, 1.5 peak-sun h | Summer harvest, 4.5 h | Accepted by 3S 5 Ah at 0.15C | Verdict |
| --- | --- | --- | --- | --- |
| 5 W | 5 Wh | 16 Wh | 10.8 Wh | Panel-limited |
| 10 W | 10 Wh | 32 Wh | 10.8 Wh | Balanced |
| 15 W | 15 Wh | 47 Wh | 10.8 Wh | Pack-limited in summer |
| 20 W | 20 Wh | 63 Wh | 10.8 Wh | Waste without MPPT load |
| 30 W | 30 Wh | 94 Wh | 10.8 Wh | Only useful with direct load |



## Cold, heat and the sealed housing change every number

A NiMH cell at −20°C delivers 65–75% of its 25°C capacity and its internal resistance rises by a factor of two to three. For a 4.7 A burst that means the sag doubles: a pack that dropped 0.4 V at 25°C drops 0.8–1.2 V at −20°C, and the driver's undervoltage lockout trips. The light appears to fail in exactly the weather when security matters most.

Heat is the other end. A sealed IP65 housing with a 15 W LED, a 1.5–2 W driver loss and a black cover can reach 60–70°C internally in summer sun. NiMH charge efficiency falls above 45°C, and a pack held at 60°C at high state of charge ages several times faster than one at 25°C. The pack should be placed away from the LED thermal pad, and the charge current should be derated above 45°C.

The housing also decides humidity behaviour. A gasket that passes IPX5 may still breathe moisture in over a year of day-night cycling, and a pack that sits in a puddle of condensate will corrode its nickel tabs. A breather membrane, a desiccant sachet and a conformal-coated PCB are cheap relative to a field failure.


| Condition | Capacity | Internal resistance | Charge allowed | Design response |
| --- | --- | --- | --- | --- |
| 25°C | 100% | 1.0× | Yes, 0.05–0.15C | Reference |
| 0°C | 85–90% | 1.4× | Marginal, inhibit | Charge inhibit below 0°C |
| −10°C | 75–85% | 1.8× | No | Reduce burst power |
| −20°C | 65–75% | 2.0–3.0× | No | 4S or larger pack |
| 45°C | 95–100% | 0.9× | Derate to 0.05C | Keep pack away from LED |
| 60°C | 90–95% | 0.9× | Derate or inhibit | Thermal partition |



## Where NiMH fits in a solar motion light, and where it does not

NiMH is the mainstream choice for solar security lights in the 5–15 W class, especially where the pack is a 3×AA or 4×AA cassette that the user can replace. The cells are tolerant of overcharge at the low currents a small panel delivers, they do not need a protection board per cell, and they are not restricted for air transport under IATA A199. A 3S 2.5 Ah pack stores 9 Wh and delivers a 4.7 A burst with acceptable sag when it is warm.

Above about 20 W the arithmetic turns against NiMH. A 30 W light needs 9.5 A at 3.6 V, which requires a pack of 10 Ah or more to keep the sag under 0.4 V, and that pack is larger and heavier than a 3S Li-ion pack of the same energy. Products that run 30 minutes at full output, or that need 3 days of autonomy in a northern winter, are Li-ion designs.

The boundary is not a chemistry preference, it is a duty-cycle statement: sealed NiMH fits products with an average load below 15 Wh/day, a peak below 6 A, a dim window under 5 hours, and an ambient range of −20 to +60°C. Push beyond any of those and the honest answer is a different architecture, not a bigger NiMH pack.


| Product class | Typical LED | Typical pack | NiMH verdict | Reason |
| --- | --- | --- | --- | --- |
| Path light | 1–3 W | 3×AA 0.5–1 Ah | Excellent | Low current, wide temperature |
| Wall light | 5–8 W | 3×AA 1.5–2 Ah | Good | Burst under 3 A |
| Security flood | 10–15 W | 3S 2.5–5 Ah | Good with 4S option | Burst 4–6 A |
| High-output flood | 20–30 W | Li-ion 3S 4–10 Ah | Marginal | Burst above 7 A |
| Long dim, 6 h+ | 10 W | Li-ion or 3S 8 Ah | Poor | Energy density |
| Cold climate, −30°C | 10 W | Li-ion with heater | Poor | Charge inhibit and capacity |

## Syndication and live links

- Canonical Ueeshop article: https://weijiangpower.com/news/solar-motion-security-light-nimh-load-profile-armed-standby-pir-trigger-boost-burst-dim-mode-dawn-recharge
- GitHub note: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH64-S05A.md
- Series index: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH64-INDEX.md
- LinkedIn company page: https://www.linkedin.com/company/weijiang-power
- Facebook brand page: https://www.facebook.com/profile.php?id=61593945272969
- WhatsApp channel: https://whatsapp.com/channel/0029Vb9GVbiADTO7kZ926F3e

All capacities and runtimes are design values. Verify the actual load profile, solar yield, charge termination and enclosure temperature before production.

