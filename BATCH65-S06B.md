# Selecting and Sizing NiMH Packs for Solar Active Infrared Beam Barriers: 3S 3.6 V, 4S 4.8 V, 6 V 4xAA, Pulse Current, Cold Charging and Panel Budget

**Series:** Solar Active Infrared Beam Barrier NiMH Power · S06B · B · Selection and design  
**Canonical:** https://weijiangpower.com/news/selecting-sizing-nimh-packs-solar-active-infrared-beam-barriers-3s-4s-6v-4xaa-pulse-current-cold-charging-panel-budget  
**Publisher:** Weijiang Power (Huizhou Shenzhou Super Power Technology)  
**Scope:** NiMH cells and packs. Lithium is mentioned only as a boundary, not as a product claim.

There are four ways to build a solar beam barrier pack, and three of them are defensible. A 3S 3.6 V pack with a boost converter for a 4.8 V LED string, a 4S 4.8 V pack that drives the string directly, a 6 V 4xAA pack for short-range units, and a 5S 6 V pack for legacy heads. The choice is decided by the emitter string voltage, the receiver supply, the charger IC and the panel, in that order.

This is the selection paper in the solar beam barrier series. It starts from the night energy established in the first paper, converts it into usable and then nameplate capacity, applies depth of discharge, cold capacity and end-of-life factors, and closes with a winter panel budget and the 0 C charging rule. It is arithmetic, not opinion, and every factor is written down so a reviewer can change one number and see the result.


## Key facts at a glance

Values for a 1-2 Wh per night outdoor beam pair with a 2-6 W panel. They are illustrative for the class; a specific product should replace them with measured currents and the cell datasheet.

- Architecture follows the emitter: a 4.8 V infrared LED string runs direct from 4S and needs a boost from 3S; a 3.3 V logic rail needs a buck or an LDO from 4S and is direct from 3S.
- Size from usable energy: usable is nameplate times depth of discharge times cold capacity times end-of-life, and each of those is a separate decision.
- Baseline example: 1.3 Wh per night, five nights of autonomy, 70% depth of discharge, 85% cold and 90% end-of-life give 12.1 Wh nameplate, which rounds to 3S 4 Ah or 3S 3.5 Ah.
- Heater example: 5.3 Wh per night with a 1 W heater raises the requirement to 49 Wh nameplate, which is 3S 14 Ah and is no longer a small pack.
- 4S is more efficient at the emitter: direct drive avoids an 8-12% boost loss, but the pack runs at 5.8 V full charge and needs a charger rated for it.
- Charge acceptance caps the harvest: a 4 Ah pack accepts 0.4 A at 0.1C, so a 6 W panel that could deliver 1.4 A at 4.2 V is limited by the pack, not by the sky.
- 0 C is a hard stop: charging must be inhibited below 0 C, so a winter pack enters the season at whatever state of charge the autumn left it.
- Protection is not optional: a PTC of 3-5 A hold, a fuse, a reverse-polarity FET and a TVS on the panel input cost less than a field failure.


## Start from the night, not from the mAh label

A pack label states capacity at a 0.2C discharge to 1.0 V per cell at 20 C. None of those conditions match a beam barrier, which discharges at 0.01C, sits at high state of charge, and may be at -10 C. The label is a starting point, and the usable energy is what the product actually gets.

The sequence is fixed: measure the night energy in Wh, decide the autonomy in nights, divide by the depth of discharge, then by the cold capacity factor, then by the end-of-life factor, and only then choose a cell and a count. Skipping a factor is how a product ends up with four nights of autonomy in June and two in January.

The same sequence applies to the panel. A panel is sized by the worst month, not the best, and by the pack charge acceptance, not by the panel nameplate. Both of those are worked examples below.


| Step | Formula | Baseline | Heater case |
| --- | --- | --- | --- |
| Night energy | sum of block energies | 1.28 Wh | 5.28 Wh |
| Autonomy | nights required | 5 | 5 |
| Energy required | night x autonomy | 6.4 Wh | 26.4 Wh |
| Depth of discharge | usable fraction | 0.70 | 0.70 |
| Cold factor | capacity at -20 C | 0.85 | 0.85 |
| End-of-life | capacity at 80% SOH | 0.90 | 0.90 |
| Nameplate | required / (DoD x cold x EOL) | 12.1 Wh | 49.3 Wh |



## Three architectures, and what each one costs

A 3S pack is the default for a 3.3 V receiver and a boosted emitter. The boost runs at 85-92% efficiency, so 1 Wh of emitter energy costs 1.09-1.18 Wh from the pack, and the switching node must be kept away from the photodiode front end. The advantage is a well-known charger profile and a 4.35 V full-charge ceiling that most off-the-shelf solar chargers handle.

A 4S pack drives a 4.8 V string directly and removes the boost loss, but it raises the full-charge voltage to 5.8 V, which needs a charger and a receiver regulator rated for it. It also puts four cells in series, so the weakest cell limits the string and the balancing question becomes real.

A 6 V 4xAA pack is the cheapest short-range option and is common in 30 m residential units. Its problem is that four AA cells in a sealed housing have limited thermal mass, so a 1 W heater is a large fraction of their capacity. A 5S pack exists for legacy 6 V heads and is otherwise a niche.


| Architecture | Nominal | Full charge | Cutoff | Emitter drive | Best for |
| --- | --- | --- | --- | --- | --- |
| 3S | 3.6 V | 4.35 V | 3.0 V | boost to 4.8 V | general outdoor, 30-60 m |
| 4S | 4.8 V | 5.80 V | 4.0 V | direct 4.8 V | efficiency-first, 60-100 m |
| 6 V 4xAA | 4.8 V | 5.80 V | 4.0 V | direct or boost | short range, low cost |
| 5S | 6.0 V | 7.25 V | 5.0 V | direct 6 V | legacy heads |
| 3S + heater | 3.6 V | 4.35 V | 3.0 V | boost | cold sites, larger pack |



## The capacity equation, with every factor written down

The equation is short enough to put on one line: nameplate Wh equals night Wh times autonomy nights divided by depth of discharge, cold factor and end-of-life factor. The interesting part is the choice of each factor, because each one is a product decision rather than a physics constant.

Depth of discharge for a solar product is usually 70%, not 100%, because the pack must absorb a bright day after a deep night and because cycle life at 100% depth is shorter. A 70% depth of discharge also leaves headroom for the voltage sag of the emitter pulse at the bottom of the curve.

The cold factor is taken at the lowest expected operating temperature, not at the lowest storage temperature. A unit rated to -20 C uses 0.65-0.75 of its 20 C capacity, and the resistance rises by two to three times, which matters more for the pulse than for the energy. End-of-life is usually 80% of beginning-of-life capacity after 500-1000 cycles, which gives the 0.9 factor used here.


| Factor | Value used | Range seen in practice | Why it matters |
| --- | --- | --- | --- |
| Depth of discharge | 0.70 | 0.60-0.80 | cycle life and recharge headroom |
| Cold capacity | 0.85 at -10 C | 0.65-0.75 at -20 C | winter autonomy |
| Cold resistance | 2-3x | 1.5-3x | emitter pulse sag |
| End of life | 0.90 | 0.80-0.95 | fifth-winter capacity |
| Self-discharge | 3%/month at 20 C | 3-8%/month | shelf life and summer heat |
| Charge efficiency | 0.90 | 0.85-0.95 | panel harvest |
| Wiring and PTC loss | 0.02-0.05 V at 1 A | design specific | effective cutoff |



## Worked example: a 60 m beam pair in a temperate climate

Take a 60 m pair with a 1 A emitter at 80 us and 250 Hz, a receiver at 8 mA and a supervision radio that averages 1.2 mA. The night energy is 1.28 Wh over 12 hours. Five nights of autonomy is 6.4 Wh, and with the three factors the nameplate requirement is 12.1 Wh.

At 3.6 V nominal that is 3.36 Ah, so the choice is 3S 3.5 Ah or 3S 4 Ah. A 4 Ah pack stores 14.4 Wh, delivers 7.6 Wh usable after the factors, and covers five nights with 1.2 Wh of margin. It also keeps the emitter pulse sag under 0.2 V at -10 C if the pack resistance stays below 200 mOhm.

The panel for this case is modest. A 3 W panel with four equivalent sun hours and a 0.7 derating produces 8.4 Wh in June and about 3.5 Wh in December. Against 1.28 Wh per night the December margin is thin but positive; a 4 W panel makes it comfortable, and the cost difference is small compared with a service call.


| Quantity | Value | Unit | Note |
| --- | --- | --- | --- |
| Emitter average | 20 | mA | 1 A, 80 us, 250 Hz |
| Receiver average | 8 | mA | front end plus AGC |
| Housekeeping | 1.6 | mA | MCU and radio average |
| Night energy | 1.28 | Wh | 12 h |
| Five-night energy | 6.4 | Wh | autonomy |
| Nameplate | 12.1 | Wh | after 0.70 x 0.85 x 0.90 |
| Pack | 3S 4 Ah | 14.4 Wh | margin 1.2 Wh |
| Panel | 4 W | 3.5-8.4 Wh/day | December to June |



## Worked example: the same pair with a dew heater

Add a 1 W heater that runs four hours per night in winter and the night energy becomes 5.28 Wh. Five nights is 26.4 Wh, and the same factors produce a 49.3 Wh nameplate requirement, which is 3S 14 Ah at 3.6 V.

That is a different product. A 3S 14 Ah pack is 42 AA cells or 14 D cells, weighs over a kilogram, and needs a 15-20 W panel to recharge in December. At that point the honest comparison is a 4S 5 Ah Li-ion pack, which stores 72 Wh in a much smaller volume and accepts charge faster.

The lesson is not that NiMH fails; it is that the heater is the design decision. If the site can use a coated window, a hood and a thermostat that only runs below 3 C, the heater energy drops to 1-2 Wh and the NiMH pack returns to 3S 6-8 Ah. That is a specification conversation with the customer, not a chemistry conversation.


| Quantity | Value | Unit | Note |
| --- | --- | --- | --- |
| Electronics night | 1.28 | Wh | unchanged |
| Heater night | 4.0 | Wh | 1 W for 4 h |
| Total night | 5.28 | Wh | winter |
| Five nights | 26.4 | Wh | autonomy |
| Nameplate | 49.3 | Wh | same factors |
| Pack option A | 3S 14 Ah | 50.4 Wh | heavy, 15-20 W panel |
| Pack option B | 4S 5 Ah Li-ion | 72 Wh | smaller, faster charge |
| Pack option C | 3S 8 Ah + thermostat | 28.8 Wh | heater limited to 2 Wh |



## The panel budget is a winter calculation

A panel is rated at 1000 W/m2 and 25 C. A vertical or horizontal outdoor installation sees 2-4 equivalent sun hours in December at mid-latitude, and the panel temperature is well above 25 C in summer and well below it in winter. A 0.7 derating for temperature, angle, dust and charge efficiency is realistic, and dirty glass can take another 10%.

The relevant comparison is harvest versus load in the worst month, with a margin for a week of snow or overcast. A product that breaks even in December has no margin and will fail in the first cold snap; a product with 1.5x margin survives.

The panel must also be matched to the pack. A 10 W panel at 4.2 V can deliver 2.4 A, which a 4 Ah pack accepts at only 0.4 A. The extra panel area does not charge the pack faster; it just runs the electronics directly through the charger and dissipates the rest. Matching the panel to the acceptance current is cheaper than adding cells.


| Month | Equivalent sun | Panel 4 W | Harvest | Load | Margin |
| --- | --- | --- | --- | --- | --- |
| June | 5.0 h | 4 W | 14.0 Wh | 1.28 Wh | 10.9x |
| September | 3.5 h | 4 W | 9.8 Wh | 1.28 Wh | 7.7x |
| December | 1.8 h | 4 W | 5.0 Wh | 1.28 Wh | 3.9x |
| January, snow | 0.8 h | 4 W | 2.2 Wh | 1.28 Wh | 1.7x |
| December + heater | 1.8 h | 4 W | 5.0 Wh | 5.28 Wh | 0.95x deficit |



## Charge acceptance and the 0 C rule

A NiMH pack accepts charge at roughly 0.1C without a strong temperature rise, 0.2-0.3C with a delta-V termination and a temperature sensor, and 0.5C only in a designed fast-charge system with a backup timer. In a sealed outdoor housing at 40 C ambient, the practical ceiling is lower than the datasheet suggests.

The 0 C rule is absolute for the chemistry used here: charging below 0 C causes lithium plating on the negative electrode in the form of dendrites and permanently reduces capacity. The charger must read the cell temperature, not the ambient, and inhibit charge until the pack is above 0 C, ideally above 5 C.

The consequence is a winter state-of-charge problem. If the pack enters December at 60% because November was cloudy, and charging is inhibited for six weeks, the product has 60% of its capacity for the hardest part of the year. Sizing must therefore include a pre-winter full-charge routine, or accept a lower autonomy figure.


| Pack | Capacity | 0.1C accept | Panel peak current | Limiting factor |
| --- | --- | --- | --- | --- |
| 3S 2 Ah | 7.2 Wh | 0.2 A | 0.7 A at 4.2 V from 3 W | pack |
| 3S 4 Ah | 14.4 Wh | 0.4 A | 1.4 A from 6 W | pack |
| 3S 8 Ah | 28.8 Wh | 0.8 A | 2.4 A from 10 W | pack |
| 4S 5 Ah | 24.0 Wh | 0.5 A | 1.4 A from 6 W | pack |
| 3S 4 Ah at 45 C | 14.4 Wh | 0.25 A | 1.4 A | temperature |



## Protection, connectors and the bill of materials

The protection chain for a solar beam barrier is short but specific. A PTC of 3-5 A hold protects the pack against an emitter fault; a fuse protects the wiring; a reverse-polarity FET protects the charger when the panel is connected backwards; a TVS on the panel input absorbs the inductive kick of a long cable; and a conformal coat protects the receiver against condensation.

The connector is a reliability item, not a commodity. A JST-VH or a sealed circular connector with gold-plated contacts survives a few hundred field mate cycles; a 2.54 mm header does not. The pack itself should be potted or sleeved so that condensation cannot bridge the cells.

The bill of materials below is the minimum that a reviewer will expect to see for an outdoor alarm product. Anything less is a prototype, and the difference shows up in the third winter rather than the first week.


| Item | Specification | Purpose | Failure if omitted |
| --- | --- | --- | --- |
| PTC | 3-5 A hold, 3S string | emitter and wiring fault | fire risk in a sealed box |
| Fuse | 5 A slow-blow | catastrophic short | pack damage |
| Reverse FET | 30 V, low Rds | panel miswire | charger destroyed |
| TVS | SMBJ 18A | cable transient | MCU latch-up |
| Conformal coat | acrylic or silicone | condensation | leakage and corrosion |
| Sealed connector | IP67 circular | field service | intermittent contact |
| Thermistor | 10 k NTC on cells | 0 C charge inhibit | cold charging damage |

## Syndication and live links

- Canonical Ueeshop article: https://weijiangpower.com/news/selecting-sizing-nimh-packs-solar-active-infrared-beam-barriers-3s-4s-6v-4xaa-pulse-current-cold-charging-panel-budget
- GitHub note: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH65-S06B.md
- Series index: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH65-INDEX.md
- LinkedIn company page: https://www.linkedin.com/company/weijiang-power
- Facebook brand page: https://www.facebook.com/profile.php?id=61593945272969
- WhatsApp channel: https://whatsapp.com/channel/0029Vb9GVbiADTO7kZ926F3e

All currents, energies and runtimes are design values. Verify the actual emitter duty cycle, receiver AGC range, heater duty and local winter solar yield before production.

