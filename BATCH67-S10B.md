# Selecting and Sizing NiMH Packs for Solar Wireless Smoke Alarms: 3S AA or 9 V, Low Self-Discharge Cells, Trickle Charge Control, Cold Charging and Ten-Year Sizing

**Series:** Solar Wireless Smoke Alarm NiMH Power · S10B · B · Selection and design  
**Canonical:** https://weijiangpower.com/news/selecting-sizing-nimh-packs-solar-wireless-smoke-alarms-3s-aa-9v-low-self-discharge-trickle-charge-cold-charging-ten-year-sizing  
**Publisher:** Weijiang Power (Huizhou Shenzhou Super Power Technology)  
**Scope:** NiMH cells and packs. Lithium is mentioned only as a boundary, not as a product claim.

The specification for a smoke alarm pack is written by ten years of sitting still and ten minutes of shouting. The alarm needs a pack that loses little charge when idle, holds a 500 mA sounder pulse without collapsing, accepts a trickle of 5-50 mA from a small panel without overcharging, and is still serviceable after a decade of daily top-ups.

This is the selection and design paper of the solar wireless smoke alarm series. It compares the 9 V block with 3S AA and 3S 18650 strings, sets the internal-resistance budget for the sounder, explains why low-self-discharge cells are mandatory, describes charge control from a 0.5-1.2 W panel with a 0 C lockout, and closes with a ten-year sizing method.


## Key facts at a glance

Design values for a photoelectric smoke alarm with a 3.6 V pack, a 400-700 mA piezo sounder and a 0.5-1.2 W panel. They are typical figures for the class; confirm them against the actual alarm standard, sounder and charger.

- Ten years is 17 cycles, not 3,000: at 9.4 mAh a day a 2.0 Ah pack is emptied 17 times in ten years, so calendar life, corrosion and electrolyte dry-out decide the service life, not cycle life.
- Three formats: a 9 V NiMH block (6S, 250 mAh) is 2.7 Wh; 3S AA LSD at 2.0 Ah is 7.2 Wh; 3S 18650 LSD at 2.5 Ah is 9.0 Wh.
- The sounder sets the resistance budget: 3S AA welded is 180-250 mΩ (0.09-0.13 V sag at 500 mA), 3S 18650 is 60-120 mΩ, and a 9 V block at 1.2-1.8 Ω sags 0.6-0.9 V, which is not acceptable.
- Low self-discharge is mandatory: LSD cells lose 10-15% a month against 15-20% for standard cells; on a 2.0 Ah pack that is the difference between 6.7-10 and 10-13 mAh a day.
- Trickle charging at tens of milliamps: a 0.5-1.2 W panel yields 35-145 mAh a day, which is C/40 to C/14 on 2.0 Ah: too low for -dV termination, so the charger uses a voltage clamp at 1.45-1.50 V per cell or a timer.
- Charge window 0-45 C: a temperature lockout at 0 C and a second limit near 45 C are required; temperature compensation of -3 to -5 mV per C per cell keeps the clamp honest.
- Weld the pack: a spring holder adds 30-80 mΩ per contact and 0.1-0.3 V at the sounder peak, and it is the first thing to corrode in a ceiling over ten years.
- NiMH boundary: where no daylight reaches the panel, a LiSO2 primary cell is the right choice; a Li-ion pack has a 5-7 year calendar life and cannot charge below 0 C.


## The alarm is a ten-year product, so the pack is a ten-year component

Smoke alarms are specified, sold and certified on the promise that the battery lasts years without attention. At 9.4 mAh a day a 2.0 Ah pack is emptied about 17 times in ten years, so the usual battery question, how many cycles, is the wrong question. The right questions are how fast the cell loses charge on the shelf, how well it accepts a trickle current at 1.45 V per cell, and whether its seals survive a decade of temperature swings on a ceiling.

Sizing therefore starts from the reserve, not the cycle life. The pack has to carry the daily load through the longest dark spell, plus the alarm event, plus the low-battery warning period, and it has to do that with a cell that still holds most of its rated capacity at year eight. A 2.0 Ah LSD cell at 80% end-of-life capacity and 70% depth of discharge gives 1.1 Ah of usable charge, which is 120 days at 9.4 mAh a day.

The design targets for the pack, the charger and the sounder are set in the table, together with the consequence of missing each one.


| Requirement | Design target | Why it matters | If missed |
| --- | --- | --- | --- |
| Daily load at 3.6 V | 8-12 mAh/day | sets the panel and the reserve | dark-spell failures |
| Sounder pulse | 500 mA, 10 min | largest single load | brown-out reset during alarm |
| Pack resistance | under 250 mΩ | keeps sag under 0.15 V | false low-battery, reset |
| Self-discharge | LSD, 10-15%/month | dominant daily loss | pack flat in 3-5 months |
| Charge acceptance | trickle at C/40 to C/14 | panel is small | overcharge or no charge |
| Temperature limits | charge 0-45 C | sealed cell safety | venting, capacity loss |
| Service life | 10 years, replaceable | product promise | premature alarm failure |



## Three formats: 9 V, 3S AA and 3S 18650

The classic smoke alarm runs on a 9 V block: a 6S alkaline stack of 550-650 mAh that is replaced once a year. A rechargeable 9 V NiMH block is 6S at 200-250 mAh, about 2.7 Wh, and its six small cells have a pack resistance of 1.2-1.8 Ω. The same 9 V format is therefore fine for a 25 mA standby alarm and poor for a 500 mA sounder, because 0.6-0.9 V of sag on a six-cell string lands on the sounder driver.

A 3S AA string changes the arithmetic. Three LSD AA cells at 2.0 Ah give 7.2 Wh, 180-250 mΩ of welded pack resistance and a sag of 0.09-0.13 V at 500 mA. The pack is larger than a 9 V block but it fits the same ceiling disc if the plastic is designed for it, and it is the format most solar smoke alarms use. A 3S 18650 LSD string gives 9.0 Wh in less volume with 60-120 mΩ and is the choice where the ceiling alarm also carries a camera or a Wi-Fi radio.

The comparison in the table is on the same load, 9.4 mAh a day and a 500 mA sounder peak, so the formats can be compared directly.


| Format | Nominal, capacity | Energy | Pack resistance | Sag at 0.5 A | Verdict |
| --- | --- | --- | --- | --- | --- |
| 9 V NiMH, 6S | 7.2 V, 250 mAh | 2.7 Wh | 1.2-1.8 Ω | 0.6-0.9 V | legacy format, poor for the sounder |
| 3S AA LSD, 2.0 Ah | 3.6 V, 2.0 Ah | 7.2 Wh | 180-250 mΩ | 0.09-0.13 V | recommended |
| 3S AA LSD, 2.5 Ah | 3.6 V, 2.5 Ah | 9.0 Wh | 160-220 mΩ | 0.08-0.11 V | longer dark-spell reserve |
| 3S 18650 LSD, 2.5 Ah | 3.6 V, 2.5 Ah | 9.0 Wh | 60-120 mΩ | 0.03-0.06 V | smallest volume |
| 4S AA (4.8 V) | 4.8 V, 2.0 Ah | 9.6 Wh | 240-330 mΩ | 0.12-0.17 V | needs a 4.8 V charger |



## The sounder pulse sets the resistance budget

The pack has to deliver 400-700 mA for ten minutes and keep the voltage above the brown-out of the ASIC and above the minimum of the piezo driver. With a 3.6 V nominal pack and a 3.0 V brown-out there is 0.6 V of headroom; the sag at the sounder peak, the low-temperature increase of resistance and the state of charge all come out of that headroom. The resistance budget is therefore not a cell property to discover at the end of the design, it is an input.

At -10 C, the internal resistance of a NiMH cell roughly doubles. A 3S AA pack at 240 mΩ room temperature becomes 450-480 mΩ, and a 700 mA peak sags 0.32-0.34 V. At 30% state of charge the open-circuit voltage is about 3.45 V, so the pack terminal is 3.11-3.13 V: passing, but with only 0.1 V left. Any extra resistance from a LDO, a fuse or a long wiring loom has to be counted before the pack is chosen.

The table shows the sag budget for the three formats at 20 C and at -10 C, with a 500 mA sounder and a 700 mA peak.


| Format | R at 20 C | Sag at 0.5 A, 20 C | R at -10 C | Sag at 0.7 A, -10 C | Terminal at 3.45 V OCV |
| --- | --- | --- | --- | --- | --- |
| 9 V NiMH 6S | 1.2-1.8 Ω | 0.60-0.90 V | 2.2-3.2 Ω | 1.54-2.24 V | fails |
| 3S AA LSD | 180-250 mΩ | 0.09-0.13 V | 340-470 mΩ | 0.24-0.33 V | 3.12-3.21 V |
| 3S 18650 LSD | 60-120 mΩ | 0.03-0.06 V | 110-220 mΩ | 0.08-0.15 V | 3.30-3.37 V |
| 4S AA | 240-330 mΩ | 0.12-0.17 V | 450-620 mΩ | 0.32-0.43 V | 3.93-4.04 V |
| 3S AA in a spring holder | 260-400 mΩ | 0.13-0.20 V | 500-760 mΩ | 0.35-0.53 V | 3.03-3.10 V |



## Low self-discharge cells and the trickle regime

A 2.0 Ah standard cell loses 10-13 mAh a day; a low-self-discharge cell loses 6.7-10; a premium type under 6.7. The difference over a 100-day dark spell is 300-600 mAh, which is the difference between a comfortable reserve and a flat alarm. LSD cells achieve their retention with a modified electrolyte and separator, at the cost of a slightly lower capacity per volume and a higher price, and for this product both are acceptable.

Trickle charging at 5-50 mA is kind to a NiMH cell if it is done at the right voltage. At 1.40-1.42 V per cell the cell reaches full charge and the current tapers; at 1.45-1.50 V it holds full charge with a small recombination current; above 1.55 V the cell heats and venting starts. The clamp has to be temperature compensated, because the voltage at which a NiMH cell stops accepting current falls as temperature rises.

A small panel cannot deliver the current step that -dV termination needs, and it does not need to. The charger holds the pack at the temperature-compensated clamp voltage, counts time at that voltage, and stops if the temperature leaves the window. The pack is never fast charged, never deeply discharged, and is cycled only when a long dark spell empties part of it.


| Cell | Self-discharge | Capacity, AA | Price index | Use |
| --- | --- | --- | --- | --- |
| Standard NiMH | 15-20%/month | 2.3-2.6 Ah | 1.0 | not suitable |
| Low self-discharge | 10-15%/month | 1.9-2.2 Ah | 1.3 | baseline |
| Premium LSD | under 10%/month | 1.8-2.1 Ah | 1.6 | longest dark reserve |
| High-capacity standard | 20%+/month | 2.6-2.8 Ah | 1.1 | wrong trade for this load |
| LSD at 45 C | x1.6-1.9 | derated | - | charge lockout |



## Charging from a 0.5-1.2 W panel: clamp, timer and a 0 C lockout

A 0.5 W panel at 5.5-6 V produces 60-150 mA at peak sun and 35-60 mAh over a December day at 3.6 V; a 1.2 W panel produces 85-145 mAh a day. The charger sees a source that is current-limited, intermittent and cold in the morning. A linear or switching charger with a 3.6 V pack input range, a blocking diode and a 15-25 µA quiescent current is enough; the energy lost in a linear pass element is small at these currents.

The control law is a clamp plus a timer. When the panel voltage is above the start threshold, the charger enables and holds the pack at 1.45 V per cell, compensated by -3 to -5 mV per C per cell; a timer limits the time at clamp voltage in case the pack is weak; a temperature sensor inside the pack blocks charging below 0 C and above 45 C. There is no -dV step, no fast-charge state and no need for a sense resistor beyond a 0.1 Ω or a MOSFET RDS(on) measurement.

Cold matters twice. A ceiling alarm can be colder than the room in a power cut, and a pack at -5 C must not be charged even if the panel is in bright winter sun through the window. The lockout must be on the pack temperature, not on the board temperature, because a charger board next to a warm panel can read 5 C higher than the cells.


| Charger item | Value | Note |
| --- | --- | --- |
| Panel | 0.5-1.2 W, 5.5-6 V | south window or roof edge |
| Charge current at peak sun | 60-150 mA | C/30 to C/13 on 2.0 Ah |
| Clamp voltage | 1.45-1.50 V per cell | 4.35-4.50 V pack |
| Temperature compensation | -3 to -5 mV/C/cell | clamp falls as T rises |
| Lockout | 0 C charge, 45 C charge | sensed in the pack |
| Quiescent current | 15-25 µA | dark hours on the pack |
| Termination | voltage clamp plus timer | no -dV at these currents |



## Sizing for ten years and the dark month

Take the pack through the four arithmetic steps. The daily load is 9.4 mAh; the longest dark spell assumed for a window panel is 60-100 days; the end-of-life capacity allowance is 80%; the usable depth of discharge is 70%; and the low-battery warning reserve is 30 mAh. A 2.0 Ah LSD pack gives 2000 x 0.8 x 0.7 = 1,120 mAh usable, which is 119 days at 9.4 mAh a day: enough for a 100-day dark spell with the warning reserve held back.

A 2.5 Ah pack in the same calculation gives 148 days, which is the right size for a north-facing window or a site with a longer winter. Going to 3.0 Ah or a 4S string buys nothing: the panel, not the cell, is the limit, and a larger pack simply takes longer to reach full charge from 100 mA.

The table runs the four sizes through the same sum with the same assumptions, so the reserve can be read directly.


| Pack | Rated energy | Usable at 80% and 70% DoD | Days at 9.4 mAh/day | Verdict |
| --- | --- | --- | --- | --- |
| 9 V NiMH 250 mAh | 2.7 Wh | 140 mAh | 15 days | not a solar product |
| 3S AA 2.0 Ah LSD | 7.2 Wh | 1,120 mAh | 119 days | fits a south window |
| 3S AA 2.5 Ah LSD | 9.0 Wh | 1,400 mAh | 148 days | fits a north window |
| 3S 18650 2.5 Ah LSD | 9.0 Wh | 1,400 mAh | 148 days | fits a small housing |
| 3S AA 3.0 Ah | 10.8 Wh | 1,680 mAh | 179 days | no gain, slower recharge |



## Pack construction: welded tabs, PTC and the sealed ceiling enclosure

A ceiling alarm has no service access beyond the battery door, so the pack is a permanent component as much as the ASIC. Cells are welded with nickel tabs, 0.15 x 5 mm or 0.2 x 6 mm, with a 10-15 mΩ contribution per weld; a spot-welded 3S pack stays at 180-250 mΩ, while a spring holder adds 30-80 mΩ per contact and loosens with thermal cycling and corrosion. The pack is wrapped with a PTC and, where the alarm standard asks for it, a thermal fuse.

The protection is different from a power tool pack. There is no high-current discharge, so the PTC is chosen for a 1-2 A hold current and a 0.5-2 s trip at 3-5 A, and a blocking diode or a small MOSFET isolates the charger at night. The NTC for the temperature lockout is placed between the cells and potted to the pack, not on the board. If the pack is replaceable by the user, the connector has to be keyed and gold-plated or the contact resistance will creep up over a decade.

The enclosure matters to the pack. A white ceiling disc in direct summer sun in a glass-roofed room can reach 50 C, and the pack sits at the top of the disc; a thermal path from the cells to the plastic, a white or off-white shell and a charger lockout above 45 C keep the pack out of the region where self-discharge doubles and charge acceptance falls.


| Construction item | Choice | Effect on the pack |
| --- | --- | --- |
| Cell connection | welded nickel tabs | 180-250 mΩ for 3S |
| Alternative | spring holder | +30-80 mΩ per contact, corrosion risk |
| Overcurrent | PTC, 1-2 A hold | protects the sounder fault |
| Thermal | thermal fuse, 72-77 C | one-shot if charger fails |
| Temperature sense | NTC potted to cells | 0 C and 45 C lockout |
| Replaceable option | keyed gold-plated connector | keeps contact resistance low |
| Wrapping | heat-shrink, 0.1 mm | insulation and mechanical hold |



## The chemistry boundary

Three chemistries compete for the ceiling alarm. Primary lithium (LiSO2) has a shelf life of ten years, works from -40 C to +70 C and cannot be recharged; it is the right answer when nothing charges the battery. Li-ion cells have a calendar life of 5-7 years, cannot be charged below 0 C and are limited to about 45 C; they fit a premium alarm that also carries a camera. Sealed NiMH has a 10-year reachable calendar life when it is kept at 1.45 V per cell, tolerates -10 C discharge, and charges only above 0 C.

The solar trickle is what makes NiMH work here. Without the panel, self-discharge empties a 2.0 Ah pack in two to four months; with the panel, the pack is held at full charge every sunny day and only the dark weeks come out of its reserve. In that regime the pack spends its life near full charge, which is the comfortable state for NiMH and the reason the 17 cycles of a decade cost almost no capacity.

The boundary is therefore a daylight boundary. If the panel sees daylight, on a window or a roof, sealed NiMH is the design that fits the ten-year promise. If it does not, the product should be a primary lithium alarm and the solar panel should not be marketed as its power source.


| Criterion | Sealed NiMH | Primary LiSO2 | Li-ion |
| --- | --- | --- | --- |
| Daylight at the panel | required | not required | optional |
| Operating range | -10 to +55 C | -40 to +70 C | -10 to +60 C |
| Charge range | 0 to 45 C | not rechargeable | 0 to 45 C |
| Calendar life | 8-10 years at 1.45 V/cell | 10 years | 5-7 years |
| Self-discharge | 10-15%/month LSD | under 1%/year | 2-3%/month |
| Best fit | solar ceiling alarm | no daylight alarm | camera alarm |

## Syndication and live links

- Canonical Ueeshop article: https://weijiangpower.com/news/selecting-sizing-nimh-packs-solar-wireless-smoke-alarms-3s-aa-9v-low-self-discharge-trickle-charge-cold-charging-ten-year-sizing
- GitHub note: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH67-S10B.md
- Series index: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH67-INDEX.md
- LinkedIn company page: https://www.linkedin.com/company/weijiang-power
- Facebook brand page: https://www.facebook.com/profile.php?id=61593945272969
- WhatsApp channel: https://whatsapp.com/channel/0029Vb9GVbiADTO7kZ926F3e

All currents, energies and runtimes are design values. Verify the actual standby current, chamber pulse, siren and strobe currents and local winter solar yield before production.

