# Selecting and Sizing NiMH Packs for Solar Wireless Video Doorbells: 3S 18650 or 4S AA, Pulse Sag, Low Self-Discharge Cells, Cold Charging and Panel Budget

**Series:** Solar Wireless Video Doorbell NiMH Power · S07B · B · Selection and design  
**Canonical:** https://weijiangpower.com/news/selecting-sizing-nimh-packs-solar-wireless-video-doorbells-3s-18650-4s-aa-pulse-sag-low-self-discharge-cold-charging-panel-budget  
**Publisher:** Weijiang Power (Huizhou Shenzhou Super Power Technology)  
**Scope:** NiMH cells and packs. Lithium is mentioned only as a boundary, not as a product claim.

A doorbell pack is chosen twice: once for its energy and once for its ability to deliver a burst. The energy side is forgiving - a 3S 18650 pack of 2.5 Ah covers a month of quiet use without sun - but the burst side is not. Wi-Fi transmit peaks at 400-600 mA, and the pack has to hold the 3.6 V rail above the SoC brown-out threshold when it is at 20% state of charge and at 0 C.

This is the selection paper of the solar wireless video doorbell series. It compares the formats and architectures that fit a doorbell housing, prices the internal-resistance budget for a 0.6 A burst, discusses low-self-discharge cells, sets out charging from a 2-4 W panel, and finishes with a sizing table and the cases where NiMH is the wrong chemistry.


## Key facts at a glance

Practical values for a 2-6 Wh pack in a door-mounted enclosure, charged by a 2-4 W panel and feeding a Wi-Fi video SoC. Confirm the pulse current and brown-out threshold of the actual SoC before fixing the cell format.

- 3S is the native architecture: three NiMH cells give 3.0-4.2 V, which is the input range of the doorbell's 3.3 V buck-boost or its direct LDO-plus-boost rail, with no regulator between pack and burst load.
- 4S AA is the retail-friendly alternative: 4.8 V nominal, four AA cells that the household can replace anywhere, at the cost of a regulator or a 4S-ready SoC rail and 33% more cell weight for the same Ah.
- The resistance budget is 100-150 mOhm for 3S 18650: three 25-35 mOhm cells, nickel strip, connector and PTC. At a 600 mA Wi-Fi peak that is 60-90 mV of sag, acceptable down to about 3.25 V open-circuit.
- Cell choice is a trade between capacity and self-discharge: 2.5-2.7 Ah high-capacity cells lose 15-20% a month, low-self-discharge cells of 2.0-2.5 Ah lose 10-15%; the LSD cell usually wins over a 12-month field interval.
- Charging runs at 0.1-0.3C from a 2-4 W panel: 250-750 mA into a 2.5 Ah pack, which is inside the 0.1C-0.5C NiMH window and gentle enough to reach full charge with a dT/dt or -dV termination.
- Cold is a charging limit, not a discharge limit: discharge works to -20 C, but charging must stop below 0 C and above 45 C; an outdoor doorbell in winter needs a thermistor on the pack and a charge lock-out in firmware.
- The panel budget is set by December: a 3 W south-facing panel gives 110-250 mAh/day in December at the pack; the pack covers 18-80 days depending on use, so the panel and pack together have to cover the worst-case dark period.
- NiMH boundary: packs above about 6 Wh no longer fit an AA or 18650 doorbell housing economically, and a unit needing more than 100 mAh/day or sub-zero charging should use Li-ion cells or mains power.


## Start from the voltage window the doorbell accepts

A Wi-Fi doorbell SoC usually runs from 3.3 V or 2.8 V rails with a high-current 3.3 V path to the RF stage, and its own buck converters accept 2.7-5.5 V. A 3S NiMH pack swings from 4.2 V at full charge to 3.0 V at the recommended end-of-discharge, which maps directly onto that input window with a low-drop pass device and no switching regulator in the 600 mA path. The pack feeds the SoC, the sensor and the IR LED driver, and only the LEDs need a current source.

A 4S pack sits at 4.8 V nominal and 5.6 V at full charge, which is above the 5.5 V ceiling of many SoC input pins and forces a buck regulator or a 4S-tolerant load switch. That regulator costs 5-10% efficiency at burst and adds a switching node next to the Wi-Fi antenna, but the 4S architecture is what makes AA cells practical in the same enclosure. A 2S pack at 2.4 V is not suitable: the boost converter has to deliver 600 mA bursts from 2.2 V, and the cells work harder for the same energy.

The end-of-discharge threshold deserves the same attention as the chemistry. NiMH delivers most of its capacity between 1.2 and 1.1 V per cell; below 1.0 V per cell there is very little left and the risk of cell reversal in the weakest cell of a string rises. Setting the pack cutoff at 3.0 V for 3S and 4.0 V for 4S keeps 90-95% of the usable capacity and protects the string. The threshold must be filtered over 3-10 s so a Wi-Fi burst does not trip it.


| Architecture | Nominal / range | Regulator needed | Fits doorbell when |
| --- | --- | --- | --- |
| 3S 18650 NiMH | 3.6 V, 3.0-4.2 V | none, direct to SoC rail | SoC accepts 2.7-5.5 V |
| 3S AA NiMH | 3.6 V, 3.0-4.2 V | none | retail AAA/AA replacement preferred |
| 4S AA NiMH | 4.8 V, 4.0-5.6 V | buck to 3.6 V | SoC rated to 5.5 V and buck fitted |
| 2S 18650 NiMH | 2.4 V, 2.0-2.8 V | boost to 3.6 V | not recommended, burst current too high |
| 1S Li-ion 18650 | 3.7 V, 2.5-4.2 V | none | cheaper, but charging and safety differ |



## Three cell families: AA, 18650 and 4/3A

The AA format is the retail default. A 2000-2500 mAh AA NiMH cell is 14.5 mm by 50.5 mm, weighs about 30 g and costs a fraction of an 18650. Four AA cells in a holder give 4.8 V at 2.0-2.5 Ah, 9.6-12 Wh, in a pack that the household can refill from a supermarket shelf. The cost of the format is contact resistance: a sprung AA holder adds 20-50 mOhm per contact pair and is the most common cause of sag and intermittent resets in doorbell designs.

The 18650 NiMH format is the industrial default. A 2500-2700 mAh cell is 18.2 mm by 65 mm and 45-48 g; three cells spot-welded into a 3S pack give 3.6 V at 2.5 Ah, 9 Wh, a pack of about 145 g with a welded nickel strip of 10-20 mOhm instead of a spring contact. The larger cell also tolerates the burst better: the 18650 NiMH cell is built for 5-10C discharge, so 600 mA is a light load. A 4/3A cell at 3.8-4.5 Ah sits between the two and is used in some security products for its longer format.

The decision is usually not electrical. If the product is sold in channels where the user expects to buy batteries, AA wins; if the product is sealed and serviced by the installer, 18650 wins; if the door is in a cold climate and the panel is shaded, the 4/3A or a second string of AA wins. The table compares the three formats on the metrics that decide the doorbell.


| Format | Typical capacity | Internal resistance per cell | Pack contact resistance | Best for |
| --- | --- | --- | --- | --- |
| AA NiMH in holder | 2000-2500 mAh | 20-35 mOhm | 20-50 mOhm per pair | user-replaceable retail |
| AA welded pack | 2000-2500 mAh | 20-35 mOhm | 5-10 mOhm | sealed retail product |
| 18650 NiMH | 2500-2700 mAh | 25-35 mOhm | 10-20 mOhm strip | industrial, installer-serviced |
| 4/3A NiMH | 3800-4500 mAh | 20-30 mOhm | 10-20 mOhm strip | longer runtime, low self-discharge variants |
| Eneloop-class LSD AA | 1900-2000 mAh | 20-30 mOhm | 20-50 mOhm per pair | 12-month field intervals |



## 3S 18650 or 4S AA: the comparison that matters

Put the two default options side by side at the doorbell load. The 3S 18650 pack at 2.5 Ah stores 9.0 Wh; the 4S AA pack at 2.3 Ah stores 11.0 Wh, but only if the regulator lets it use the 4.8 V to 3.6 V band, which the buck does at 90-94% efficiency. On a 45 mAh/day load the 3S pack runs 35-45 sunless days at 70% depth and the 4S AA runs 40-55, but the 4S pack is 33% heavier and needs a regulator on the board.

The pulse behaviour reverses the comparison. The 3S pack has three cells in series, so the pack resistance is 3 x 30 mOhm plus 15 mOhm of strip and connector, about 105 mOhm. The 4S AA pack has four cells plus four contact pairs in a typical holder, 4 x 30 + 80 = 200 mOhm, nearly double. At 600 mA the 3S pack sags 63 mV and the 4S holder pack sags 120 mV; the 4S AA pack has to carry that sag through its buck converter, and the input capacitor has to handle it.

The cold-weather answer also favours 3S. Four cells in series means four chances for the weakest cell to limit the string; the capacity of a string is set by the weakest cell, and AA production tolerances are wider than 18650. If a 4S AA pack is chosen anyway - for retail battery availability, or for a 4.8 V motor or chime rail - weld the cells into a pack with a thermistor instead of using a spring holder, and specify LSD cells for the 12-month interval.


| Metric | 3S 18650, 2.5 Ah | 4S AA holder, 2.3 Ah | 4S AA welded, 2.3 Ah |
| --- | --- | --- | --- |
| Nominal energy | 9.0 Wh | 11.0 Wh | 11.0 Wh |
| Pack resistance | 90-110 mOhm | 170-220 mOhm | 120-150 mOhm |
| Sag at 600 mA | 55-65 mV | 100-130 mV | 70-90 mV |
| Regulator | none | buck 90-94% | buck 90-94% |
| Weight | 145-160 g | 135-145 g | 125-135 g |
| User-replaceable | no | yes | no |
| Supply chain | industrial cell | retail AA | retail AA |



## Internal resistance: the number that decides low-battery resets

A doorbell does not fail when its pack is empty; it fails when the pack is at 15% and a Wi-Fi burst pulls the rail under the brown-out level. That failure is a voltage-sag problem, not a capacity problem, and it is solved by lowering pack resistance or by giving the firmware a brown-out filter. The pack resistance is the sum of cell resistance, interconnect and protection: cells in series, strips in parallel and the PTC in series.

The NiMH cell's resistance is lowest at 50-80% state of charge and rises steeply below 10% and at low temperature: a cell at 30 mOhm at 20 C is 45-60 mOhm at -10 C and twice that near the end of discharge. The design case should therefore use 1.5-2.0 times the nominal cell resistance. A 3S pack with cells of 25 mOhm, a 10 mOhm strip and 15 mOhm of connector and PTC gives 115 mOhm at 20 C and 165-200 mOhm cold; at 600 mA the sag is 100-120 mV.

The protection devices themselves contribute. A resettable PTC of the 3-5 A hold rating that protects a 2.5 Ah pack has 15-40 mOhm in normal operation; a smaller 1.5 A part has more. A thermal fuse is 5-10 mOhm. Magnet wires and the connector contacts another 5-10 mOhm each. The table shows how the budget adds up and what it means at the burst and at cutoff.


| Resistance element | Typical value | Cold or EoL multiplier |
| --- | --- | --- |
| Cell, 18650 NiMH, 20 C | 25-35 mOhm x 3 | x 1.5 at 0 C, x 2 at EoL |
| Cell, AA NiMH, 20 C | 25-35 mOhm x 3 or 4 | x 1.5 at 0 C, x 2 at EoL |
| Nickel strip and welds | 8-15 mOhm | x 1.1 |
| Connector and wire | 5-15 mOhm | x 1.2 with oxidation |
| PTC, 3-5 A hold | 15-40 mOhm | rises near trip current |
| Thermal fuse | 5-10 mOhm | steady |
| Design sag at 600 mA, 20 C | 60-95 mV | 90-150 mV cold |



## Low self-discharge or high capacity

On a product that sits in sleep for a month, self-discharge is a load. A standard 2.6-2.8 Ah NiMH cell loses 15-20% of its charge a month at 20 C and more at 40 C in a sunlit door housing; a low-self-discharge 2.0-2.5 Ah cell loses 10-15% a month and holds 70-85% after a year. On a 2.5 Ah pack the difference is 4-6 mAh a day, which at a 40 mAh/day load is 10-15% of the budget.

Capacity is not lost by choosing LSD if the pack is sized for it. A 2.5 Ah LSD 18650 pack gives 9 Wh, the same as a 2.5 Ah standard cell, and a 2.0 Ah LSD AA pack gives 9.6 Wh at 4S, acceptable for the quiet porch. The cases where the high-capacity cell still wins are the heavy live-view user and the winter-month house with a shaded panel, where 0.3-0.5 Ah of extra capacity buys two to four more days of autonomy.

Temperature is the multiplier on both. Self-discharge roughly doubles every 10 C above 20 C; a doorbell housing in the sun reaches 50-60 C and a pack against the door leaf at 45 C loses its charge two to three times faster than the datasheet value. That is an argument for mounting the pack away from the sunlit face, insulating it from the housing skin, and choosing the LSD cell even at a small capacity penalty.


| Cell type | Capacity | Self-discharge at 20 C | At 45 C | Verdict for a doorbell |
| --- | --- | --- | --- | --- |
| Standard high-capacity 18650 | 2600-2700 mAh | 15-20 %/month | 35-45 %/month | summer-heavy, live-view sites |
| Standard high-capacity AA | 2400-2600 mAh | 15-20 %/month | 35-45 %/month | only if replaced yearly |
| LSD 18650 | 2400-2500 mAh | 10-15 %/month | 25-30 %/month | default choice |
| LSD AA | 1900-2000 mAh | 10-15 %/month | 25-30 %/month | default for 4S AA |
| LSD 4/3A | 3800-4200 mAh | 10-15 %/month | 25-30 %/month | long interval, shaded site |



## Charge management from a 2-4 W panel

A 2-4 W panel produces 110-250 mAh a day at the pack in December and 400-700 mAh in June, so the charge current is 10-40 mA average, rising with a smaller battery or a larger panel. NiMH accepts 0.1C-0.5C, which for a 2.5 Ah pack is 250 mA-1.25 A, so the panel is always in the gentle end. That is good for life, but it makes end-of-charge detection by -dV hard at low rates: the voltage drop at 0.05C is a few millivolts and buried in temperature drift.

The practical charge scheme is a constant-current step from the panel followed by a dT/dt termination at 0.3C or above, or a fixed-time 105-110% overcharge at lower rates, with a thermistor confirming the pack is between 0 C and 45 C. The charger has to understand the difference between a panel that dims (current falls) and a pack near full (current falls); a simple voltage comparator cannot. Most doorbell chargers use a pulse-charge or a timer-and-dT scheme with a pack thermistor; a small fuel gauge based on coulomb counting and voltage-resistance lookup gives the battery percentage the app displays.

The cold lock-out is not optional. Charging a NiMH cell below 0 C causes gas generation inside the cell and venting or electrolyte loss; charging above 45 C accelerates corrosion and reduces life. A doorbell that lives outdoors needs a thermistor in contact with the pack, a firmware that suspends charging at 0-45 C, and a state of charge that accounts for a week of no charge. A panel-derived charger that keeps pushing current into a frozen pack on a sunny January morning is a warranty claim in waiting.


| Charge parameter | Value for 2.5 Ah pack | Panel 3 W winter | Panel 3 W summer |
| --- | --- | --- | --- |
| Typical current | 250-750 mA (0.1-0.3C) | 10-25 mA avg | 40-70 mA avg |
| Termination | dT/dt 1 C/min or -dV | timer 110% overcharge | dT/dt if > 0.2C |
| Temperature window | 0-45 C | lock-out when < 0 C | derate above 45 C |
| Over-discharge | cutoff 3.0 V for 3S | recharge at 3.3 V | same |
| Trickle after full | 0.01-0.03C | accepted | accepted |
| Fuel gauge | coulomb count plus OCV | OCV after 2 h rest | same |



## Pack mechanical, protection and connector design

A doorbell pack is a sealed assembly with a two-wire or three-wire lead to the board. The cells are spot-welded with nickel strip, not soldered; the welds are insulated with Kapton or fish paper; the string has a PTC and a thermal fuse or a one-shot thermal cutout at 72-77 C in series with the positive lead; and a 10 kOhm NTC is bonded to the middle of the pack so the charger sees the cell temperature, not the housing. The pack is wrapped in heat-shrink or a flame-retardant sleeve and sits in a holder or is taped to the doorplate.

The connector and lead are the field failure points. A 2.0 mm or 2.5 mm pitch JST-style connector with latches, 22-24 AWG leads, and a strain relief loop gives 1-3 A capability and survives the 600 mA burst; an unlatched 1.25 mm connector for battery leads is a service call waiting to happen. The housing should let the pack be removed with one hand and should not pinch the lead when the doorbell is clipped onto its mount.

The enclosure is IP65 at least, with a gasket on the battery door and a drip path that does not lead to the connector. A pack that breathes moisture in through a sealed gasket during the day and condenses at night will corrode the nickel strip and the thermistor bond within a season. A Gore vent, a desiccant pack in the battery bay, or a conformal coat on the PCB side of the connector is part of the design, not an accessory.


| Item | Specification | Why |
| --- | --- | --- |
| Cell connection | spot-welded nickel strip, 0.15 x 8 mm | no soldering heat into the cell |
| Series protection | PTC 3-5 A hold plus thermal fuse 72-77 C | short circuit and overcharge heat |
| Temperature sensing | 10 kOhm NTC B25/50 3950, bonded to cell | charge window 0-45 C |
| Connector | JST PH 2.0 or XH 2.5, latched, 22-24 AWG | survives 600 mA bursts and vibration |
| Insulation | heat-shrink sleeve, fish paper, Kapton | prevents inter-cell short |
| Enclosure | IP65 gasket, drip path, optional vent | condensation control |
| Marking | capacity, voltage, date code, warning | service and traceability |



## Sizing table and the boundary

The sizing table turns the load scenarios into a pack. A quiet porch at 25 mAh a day fits a 3S 18650 2.0 Ah LSD pack with 45-60 sunless days; an active porch at 45 mAh a day wants 2.5 Ah LSD; the night-heavy user at 60 mAh a day wants 2.5-2.7 Ah or a 4/3A pack; the live-view heavy user at 85 mAh a day wants 3 Ah or more and a 5 W panel, and is at the point where a Li-ion cell or a wired doorbell is the better product decision.

There are honest cases where sealed NiMH is not the right answer. A 4K doorbell with continuous recording and a 1.5 W panel draws 250-350 mAh a day and will not run on a 3S 2.5 Ah pack through a cloudy week. A doorbell that must charge below 0 C cannot use NiMH at all. A doorbell with a 5 V USB rail and a 10 Wh budget will be smaller and lighter with one Li-ion cell. NiMH is the right chemistry for the 3.6-4.8 V, 5-15 Wh, PIR-sleep, 2K product where safety in a door-mounted enclosure and a replaceable AA option matter more than grams.

What Weijiang builds in this range is a 3S 18650 or 4S AA pack with spot-welded cells, NTC, PTC and thermal fuse in a shrinking sleeve, pre-wired to the customer's connector, with the capacity and IEC 62133-1 report per batch and an optional free-workshop IEC 61951-2 performance datasheet. Packs are made to order in 7-15 days for samples and 15-25 days for a production batch, with no strict MOQ on standard cells.


| Scenario | Daily load | Recommended pack | Sunless days at 70% DoD |
| --- | --- | --- | --- |
| Quiet porch, 10 events | 22-28 mAh | 3S 18650 2.0 Ah LSD | 45-60 |
| Active porch, 20 events, 2 live views | 40-52 mAh | 3S 18650 2.5 Ah LSD | 34-44 |
| Night-heavy, 30 events | 55-70 mAh | 3S 18650 2.5-2.7 Ah or 4/3A 4.0 Ah | 25-38 |
| Live-view heavy, 6 sessions, updates | 75-95 mAh | 3S 18650 3.0 Ah, 5 W panel | 22-28 |
| 4K continuous recording | 250-350 mAh | outside NiMH envelope | Li-ion or wired |

## Syndication and live links

- Canonical Ueeshop article: https://weijiangpower.com/news/selecting-sizing-nimh-packs-solar-wireless-video-doorbells-3s-18650-4s-aa-pulse-sag-low-self-discharge-cold-charging-panel-budget
- GitHub note: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH66-S07B.md
- Series index: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH66-INDEX.md
- LinkedIn company page: https://www.linkedin.com/company/weijiang-power
- Facebook brand page: https://www.facebook.com/profile.php?id=61593945272969
- WhatsApp channel: https://whatsapp.com/channel/0029Vb9GVbiADTO7kZ926F3e

All currents, energies and runtimes are design values. Verify the actual wake duration, night IR duty, ring/chime relay current and local winter solar yield before production.

