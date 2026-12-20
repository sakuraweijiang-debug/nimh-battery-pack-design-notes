# Selecting and Sizing NiMH Packs for Solar Barrier Gates: 10S and 20S Architecture, High-Rate Cells, Inrush Margin, Cold Charging and Panel Budget

**Series:** Solar Barrier Gate NiMH Power · S08B · B · Selection and design  
**Canonical:** https://weijiangpower.com/news/selecting-sizing-nimh-packs-solar-barrier-gates-10s-20s-high-rate-cells-inrush-margin-cold-charging-panel-budget  
**Publisher:** Weijiang Power (Huizhou Shenzhou Super Power Technology)  
**Scope:** NiMH cells and packs. Lithium is mentioned only as a boundary, not as a product claim.

A barrier gate pack is sized for a half second and then for twenty-four hours. The half second is the inrush - 8-12 A that must not pull the 24 V bus under the controller lockout when the pack is cold and half empty. The twenty-four hours is the standby and safety load - 0.5-1.5 W that runs whether or not there is a car. Both have to be covered by a 20S NiMH string charged from a 150-200 W panel.

This is the selection paper of the solar barrier gate series. It starts from the motor and controller and works back to the cell: D, F or 4/3A; 10S 12 V or 20S 24 V; the string resistance for the inrush; what cell matching means in a 20-cell string; how to charge 12 V and 24 V strings from a 36 V panel; and what protection and mechanical details a cabinet-mounted pack needs.


## Key facts at a glance

Practical values for a 150-350 Wh pack built from 1.2 V D, F or 4/3A NiMH cells, feeding a 12 V 10S or 24 V 20S barrier gate controller and charged from a 100-200 W solar array. Confirm the controller's input range and lockout threshold before fixing the string length.

- 10S for 12 V gates, 20S for 24 V gates: a 10S string runs 10.0-13.5 V and a 20S string 20.0-27.0 V, which bracket the controller input with a wide margin for the 3-4 V inrush sag.
- D and F cells carry the inrush: a 10 Ah D cell at 8-10 mOhm and a 12-13 Ah F cell at 6-8 mOhm deliver 1-1.5C pulses comfortably; 20S of D gives 240 Wh, 20S of F gives 288-312 Wh.
- The string resistance is the whole string, not the cell: 20 x 8 mOhm cells, nickel strip, a 30 A fuse, a contactor and cables: 0.22-0.30 Ohm, so a 10 A inrush sags 2.2-3.0 V at 20 C and 3.5-4.5 V at -20 C.
- Match cells in a 20S string: capacity within 2-3% and open-circuit voltage within 10 mV per cell; an unmatched cell is the first one to reverse at end of discharge and to boil at overcharge.
- A 150-200 W panel charges at 0.1-0.15C: 1-2 A at 24-28 V into a 12 Ah string, which is inside the NiMH window and gives 3-6 h bulk charge on a clear day, with a 30-50 W MPPT controller.
- Charge stops at 0 C: a pack thermistor and a charger lock-out are mandatory; a panel-charged string in winter needs to enter the season at 50-70% to have cold margin, not 100%.
- Protection for a long string: a 30 A fuse, a 20-40 A contactor or latching relay, a thermal cutout at 72-77 C and a supervisory board that monitors sub-strings of 4-5 cells, because a 20S string cannot be balanced by a single 2-wire charger.
- NiMH boundary: a 48 V 40S pack, a 1 kW drive or a battery cabinet that must charge at -10 C is the LiFePO4 range; sealed NiMH fits 12 V and 24 V, 150-350 Wh, 20-150 cycles a day.


## Start from the motor nameplate and the controller input

The motor tells the pack two numbers: the peak current during acceleration and the voltage at which the drive makes its torque. A 24 V brushless gear motor rated 0.4-0.8 kW draws 8-12 A at the start and 1.5-3 A in the run; a 12 V brushed motor for a 3 m arm draws 10-15 A at 12 V. The pack's continuous rating has to exceed both at the coldest temperature, and its resistance sets how much the bus sags during the peak.

The controller adds three limits: an under-voltage lockout, typically 20-21 V on a 24 V unit and 10-10.5 V on a 12 V unit; an over-voltage ceiling, typically 30 V or 14.5 V for the charging input; and a charge current the internal regulator or the external MPPT controller can accept. A 24 V 20S NiMH string at 1.45 V per cell tops out at 29 V, inside the 30 V ceiling, and a 12 V 10S string at 14.5 V tops out inside a 15 V ceiling. A 4S lead-acid charger profile that reaches 14.4 V for 12 V is a fair match; an equalising charge at 15.5 V is not.

The temperature range sets the margin. A pack selected at 20 C for a 2.5 V sag will sag 3.5-4.5 V at -20 C and may drop below the lockout on a 20% state of charge. The rule used in the sizing table is that the bus at end of discharge (20% SOC, 22-24 V on 20S) minus the cold inrush sag must stay 1 V above the controller lockout. That one line eliminates most wrong pack proposals before a cell is chosen.


| Parameter | 12 V 10S gate | 24 V 20S gate | Check |
| --- | --- | --- | --- |
| Nominal voltage | 12.0 V | 24.0 V | controller nominal |
| Full charge, 1.45 V per cell | 14.5 V | 29.0 V | below controller ceiling |
| End of discharge, 1.0 V per cell | 10.0 V | 20.0 V | above lockout when sag added |
| Inrush current | 10-15 A | 8-12 A | drive datasheet |
| Run current | 2-4 A | 1.5-3 A | drive datasheet |
| Lockout, typical | 10.0-10.5 V | 20.0-21.0 V | measure the actual unit |
| Design sag, cold, 20 % SOC | < 1.0 V | < 2.0 V | remaining margin 1 V |



## Cell families for 10 A pulses: D, F, 4/3A and 18650 high-rate

The D cell is the workhorse. A 1.2 V, 8-10 Ah NiMH D cell in a 20S string gives 24 V at 10 Ah, 240 Wh, weighs about 1.7 kg per cell or 34 kg for the string, and has 8-12 mOhm internal resistance: 10 A is a 1C discharge with a 80-120 mV sag per cell. The D cell is widely available, survives a 50% duty pulse, and is the lowest-cost per watt-hour of the formats that can deliver 10 A.

The F cell is the uprated option. 1.2 V, 12-13 Ah, 6-9 mOhm, 20S gives 288-312 Wh at about 2.3 kg per cell, 46 kg for the string. The F cell cuts the sag by a quarter at 10 A and adds 20-30% capacity, which is what a 5-6 m arm or a 150-cycle site needs. The 4/3A cell, 3.8-4.5 Ah at 20-30 mOhm, is not a good fit for a 20S 10 A gate; it is more useful in 10S 12 V gates with a 5-6 A drive. High-rate 18650 NiMH cells in a 20S8P (160 cells) construction give the same energy and better pulse behaviour but a more complex pack; they are used where the cabinet height is limited.

Format choice is also a weight and handling question. A 20S F string of 46 kg needs a steel tray, a lifting handle and a two-person installation; a 20S D string of 34 kg needs the same but is easier. A pack that the installer cannot lift into a roadside cabinet is a design problem, not an installer problem. Weijiang makes D, F, 4/3A and 18650 NiMH cells and can build the string in a hard plastic carrier sized to the cabinet, which simplifies that part of the design.


| Cell | Capacity | Resistance | 20S pack energy | Weight, 20S | Best for |
| --- | --- | --- | --- | --- | --- |
| D | 8000-10000 mAh | 8-12 mOhm | 230-288 Wh | 30-36 kg | 24 V, 3-5 m arm, 100 cycles |
| F | 12000-13000 mAh | 6-9 mOhm | 288-374 Wh | 42-50 kg | 24 V, 5-6 m arm, 150 cycles |
| 4/3A | 3800-4500 mAh | 20-30 mOhm | 110-130 Wh | 8-10 kg | 12 V, 3 m arm, 5-6 A drive |
| 18650 high-rate | 2500 mAh | 12-18 mOhm | 240 Wh in 20S8P | 28-30 kg | height-limited cabinet |
| AA, 4S | 2000 mAh | - | n/a | n/a | not for gates |



## 10S 12 V and 20S 24 V: choosing the architecture

Everything else being equal, 24 V is the better gate voltage: half the current for the same motor power, thinner cables, a smaller fuse, less sag in the cabling between the cabinet and the column. A 24 V 20S string is 20 cells, which needs two more cells than the 12 V 10S equivalent per watt-hour but at a lower current. Most solar barrier gate controllers on the market today are 24 V, and the 12 V design is a legacy retrofit market and the smallest arms.

The 10S 12 V architecture wins in three cases: a 3 m arm with a 12 V brushed motor, an existing 12 V controller and accessories that cannot be changed, and a cabinet with limited height that takes two strings of ten cells instead of one of twenty. In the 12 V case the inrush is 10-15 A, which the 10S D string handles at 1-1.5C, and the sag is 0.8-1.2 V at 20 C. The pack has 10 cells rather than 20, so the matching problem is halved and the cost is lower.

The 48 V 40S option exists but is outside the NiMH sweet spot. Forty cells in series at 12 Ah is 576 Wh and 95 kg, the string matching is harder, and the market has standardised on LiFePO4 with a BMS at that size. If the site needs 48 V or a 1 kW drive, the right recommendation is LiFePO4, and a NiMH supplier should say so rather than quote a 40S string that will fail in the second winter.


| Criterion | 10S 12 V | 20S 24 V | 40S 48 V |
| --- | --- | --- | --- |
| Typical arm and drive | 3 m, 0.3 kW | 4-6 m, 0.5-0.8 kW | 6 m, 1 kW |
| Inrush | 10-15 A | 8-12 A | 20-25 A |
| Typical pack | 10D 10 Ah, 120 Wh | 20D 10 Ah, 240 Wh | 40F 12 Ah, 576 Wh |
| Pack weight | 17-18 kg | 34-36 kg | 90-95 kg |
| Cable and fuse | 16 mm2, 40 A | 10 mm2, 30 A | 10 mm2, 60 A |
| String management | 10 cells, simple | 20 cells, sub-string monitor | not recommended in NiMH |



## Inrush sag: sizing the string resistance

The resistance that matters is measured at the pack terminals under a 10 A pulse at 0 C. It is the sum of the cell resistance at that temperature, the nickel strip between cells, the fuse and the contactor, the cable to the controller and the connector. In a 20S D string: 20 x 8-12 mOhm cells = 160-240 mOhm, strip and welds 15-25 mOhm, fuse 5 mOhm, contactor 5-10 mOhm, cables 10 mOhm, total 195-290 mOhm at 20 C. At 0 C the cell term rises 1.4x, to 220-340 mOhm, and at -20 C to 300-430 mOhm.

Apply 10 A to 250 mOhm and the sag is 2.5 V; at -20 C to 380 mOhm the sag is 3.8 V. The bus in a 20S string at 20% SOC is 22-23 V; minus 3.8 V is 18.2-19.2 V, which is below a 20-21 V lockout. That is the calculation behind the design rule: at 20% SOC and -20 C, the gate must either lower the inrush with a soft start, keep a warmer pack, or run a larger cell. The F cell at 6-9 mOhm cuts the cell term by 25-30% and the sag to 2.6-3.2 V, which restores the margin on a 5-6 m arm.

The soft start is the cheapest lever: a controller with a 0.5-1 s ramp instead of a step limits the peak to 5-6 A, halving the sag, at the cost of a slower opening. The second lever is the pack's operating temperature: a cabinet that is not sunlit and a pack that is not against the steel wall keeps 5-8 C more in winter, which is 10-15% less resistance. The third is the cell format. The sizing table below puts the three together for the common gate classes.


| Configuration | Pack resistance, 20 C | Sag, 10 A, 20 C | Sag, 10 A, -20 C | Bus at 20 % SOC, -20 C |
| --- | --- | --- | --- | --- |
| 20S D, hard start | 195-290 mOhm | 2.0-2.9 V | 3.4-4.4 V | 18.0-19.4 V, lockout risk |
| 20S D, soft start 6 A | 195-290 mOhm | 1.2-1.7 V | 2.0-2.6 V | 19.6-21.0 V, marginal |
| 20S F, hard start | 160-230 mOhm | 1.6-2.3 V | 2.6-3.4 V | 19.0-20.4 V, pass with margin |
| 20S F, soft start | 160-230 mOhm | 1.0-1.4 V | 1.6-2.0 V | 20.0-21.4 V, comfortable |
| 10S D, hard start, 12 V | 100-150 mOhm | 1.0-1.5 V at 10 A | 1.7-2.3 V | marginal without soft start |



## Charging 12 V and 24 V strings from a 150-200 W array

A 150 W panel at a fixed tilt in a temperate latitude produces 450-600 Wh on a June day and 100-180 Wh on a December day, enough to charge a 240-320 Wh pack on most winter days if the load is 25-45 Wh a day. The array's maximum power point is 18 V for a 12 V-nominal 36-cell panel and 36 V for a 24 V-nominal 72-cell panel, so a 24 V 20S NiMH string at 24-29 V is charged from a 36 V panel through a buck MPPT controller, and a 12 V 10S string at 12-14.5 V from an 18 V panel, also through a buck.

The charge current from 150 W at 24 V is 4-5 A peak during the bulk phase, which on a 10-12 Ah string is 0.35-0.5C, at the top of the gentle range. The controller should taper to 0.05C at the 28.5-29 V top and then switch to float or to a residual trickle. NiMH does not need a float charge the way lead-acid does; a constant 29 V on a 20S NiMH string at 25 C is overcharge, and at 45 C it is damaging. A charge controller with an NiMH or NiCd profile, a temperature-compensated set point and a hard 0-45 C window is the right unit; a lead-acid MPPT controller that holds 28.8 V forever is not.

The array and the pack have to be sized together for December. A 24 V 20S 10 Ah pack is 240 Wh, 168 Wh usable, which is 4-6 days of a 30 Wh load. The 150 W array in December supplies 100-180 Wh a day, comfortably above the 30 Wh load on a sunny day and below it on a cloudy one, so the pack draws down by 10-30 Wh per dark day and recovers on the next sunny day. A 100 W array halves the December harvest and turns the gate into a load-management project. The table gives the balance for the common sizes.


| Item | Value | December | June |
| --- | --- | --- | --- |
| Array power | 150 W, fixed tilt | 100-180 Wh/day | 450-600 Wh/day |
| MPP voltage | 36 V for 24 V string | 32-38 V | 30-36 V |
| Charge current, bulk | 4-5 A at 24 V | 1.5-2.5 A average | 5-8 A peak, tapered |
| Charge rate | 0.35-0.5C on 10 Ah | gentle | at top of range, taper |
| Top voltage, 25 C | 28.5-29.0 V (1.43-1.45 V/cell) | temperature compensated | same |
| Load | 30 Wh/day | margin thin on cloudy days | surplus |



## Balancing, matching and protection in long strings

A 20-cell series string has no natural balancing mechanism. NiMH cells accept overcharge and convert it into heat and gas, which is how a series string equalises - the full cells get overcharged while the others catch up - but the full cells get hot, dry out and lose capacity first. In a 20S string it is the same cell that is always first to full and the same cell that is first to empty, and after two winters that cell sets the pack capacity. That is why cell matching matters more in a solar gate than in a three-cell doorbell.

The practical rules are: grade cells by capacity within 2-3% and open-circuit voltage within 10 mV; build each string from one manufacturing lot; measure the string's sub-string voltages, four to five cells per tap, through a supervisory board that wakes every few minutes and reports an over- or under-voltage cell group; and never charge a 20S string from a single 2-wire charger without over-temperature and voltage monitoring. A simple 4-tap monitor for a 20S string is an inexpensive board, and it turns a silent failure into an alarm on the app or the controller display.

Protection on the DC side: a 30 A automotive blade fuse on the positive lead for short-circuit; a 20-40 A contactor or latching relay controlled by the controller's battery input for over-discharge and service isolation; a thermal cutout at 72-77 C bonded to the cell group in series with the charge path; an NTC 10 kOhm B25/50 3950 in the middle of the string for charge temperature; and a 60-90 A pre-charge resistor if the controller has a large input capacitor, so the inrush does not arc the contactor. The pack is wired with 10-16 mm2 cable and an SB50 or M8 stud connector.


| Item | Specification | Function |
| --- | --- | --- |
| Cell matching | capacity within 2-3 %, OCV within 10 mV | string capacity and life |
| String construction | one lot, spot welded 0.2 x 10 mm nickel | low resistance, consistency |
| Sub-string monitor | 4-5 cells per tap, 4 taps for 20S | weak-cell alarm |
| Main fuse | 30 A automotive blade | short circuit |
| Contactor | 20-40 A latching, 24 V coil | over-discharge and service |
| Thermal cutout | 72-77 C, in charge path | overcharge heat |
| NTC | 10 kOhm B25/50 3950, mid-string | charge window 0-45 C |
| Connector | SB50 or M8 stud, 16 mm2 | low-resistance join to controller |



## Mechanical, thermal and enclosure design

A 20S NiMH pack of D or F cells is 30-50 kg and fills a steel cabinet. The cells are held in a plastic carrier or a steel tray with flame-retardant dividers, compressed lightly to stop movement but not so tight that the sleeves rub through. The tray is bolted to the cabinet floor on rubber feet or a rubber mat, with the cells above any condensation level and away from the controller heatsink and the motor drive heat. The cabinet door is white or reflective, with a vent at the bottom and a vent at the top behind a rain baffle, so that the pack does not sit in a 60 C oven in summer.

Vibration is the other mechanical test. A barrier gate's cabinet sits next to the motor column, and the arm stopping at the top and bottom sends a shock through the cabinet every cycle: 100 cycles a day is 36,500 shocks a year. The cells should be held at the base and along the side, the inter-cell welds should not carry the weight, and the pack leads should have a slack loop and a strain relief. The first repair in the field is often a broken weld or a chafed cable, not a dead cell.

The pack should be serviceable in place: an SB50 connector to disconnect, a label with the wiring diagram, a date code and a fuse rating, and a fuse accessible without removing the pack. A 20S string that cannot be isolated is a lockout-tagout problem for a site electrician, and the buyer will ask. On the selection side, Weijiang builds the string in a hard plastic carrier with the fuse, NTC, contactor lead and connector pre-fitted, and supports the customer with the string wiring diagram, the packing drawing and the UN 3496 transport statement.


| Item | Requirement | Why |
| --- | --- | --- |
| Cell carrier | flame-retardant ABS or steel tray with dividers | vibration and thermal |
| Mounting | rubber feet, pack above cabinet floor | condensation and shock |
| Thermal | vented cabinet, away from heatsink, white door | pack below 45 C in charge |
| Vibration | base and side restraints, slack lead loop | 36,500 shocks a year |
| Service | SB50 disconnect, accessible fuse | lockout-tagout and service |
| Label | wiring, voltage, capacity, date, fuse | traceability |
| Documentation | drawing, UN 3496 statement, IEC 62133-1 report | carrier and customs |



## Sizing table and the boundary

The sizing table puts the site, the pack and the panel together. A quiet 30-cycle, 3 m arm site fits a 12 V 10S 4/3A 4 Ah pack (48 Wh) with a 50 W panel; a mid 100-cycle 4-5 m arm site fits 24 V 20S D 10 Ah (240 Wh) with a 150 W panel; a busy 300-cycle 5-6 m arm site wants 20S F 12 Ah (288-312 Wh) with a 200 W panel and soft start, and is close to the boundary; and a 48 V 1 kW site is outside NiMH. These are starting points for the calculation, not catalogue answers - the standby load and the December harvest decide the last 30%.

The boundary of sealed NiMH in solar barrier gates is therefore clear: 12 V and 24 V, 120-350 Wh, 20-150 cycles a day, inrush up to 12 A with a soft start or an F cell, and a climate where discharge at -20 C is needed but charging is locked out below 0 C. Inside that box NiMH is the most practical pack for a solar gate: it survives cold discharge, it does not need a heater, it fails benignly in a public place, and it costs less per Wh than LiFePO4. Outside the box - 48 V, 1 kW, 300 cycles a day, charge below 0 C - the honest recommendation is LiFePO4 with a heated BMS.

Weijiang's solar gate packs are built as 10S or 20S strings of D or F cells, matched, spot-welded, with a 30 A fuse, thermal cutout, NTC and connector, delivered in 7-15 days for samples and 15-25 days for production, with no strict MOQ on standard cells. A 20S D 10 Ah prototype pack is about 35 kg and ships as Class 9 under UN 3496 by sea; by air it is covered by IATA A199 as a sealed nickel-metal hydride battery, not restricted.


| Site | Daily load | Recommended pack | Panel | Autonomy at 70 % DoD |
| --- | --- | --- | --- | --- |
| Quiet, 30 cycles, 3 m arm | 15-25 Wh | 12 V 10S 4/3A 4.0 Ah, 48 Wh | 50 W | 1.4-2.2 days |
| Mid, 100 cycles, 4-5 m arm | 25-45 Wh | 24 V 20S D 10 Ah, 240 Wh | 150 W | 3.7-6.7 days |
| Busy, 200 cycles, 5 m arm | 40-55 Wh | 24 V 20S F 12 Ah, 288 Wh | 200 W | 3.7-5.0 days |
| Heavy, 300 cycles, 6 m arm | 45-70 Wh | 24 V 20S F 13 Ah, 312 Wh, soft start | 200-250 W | 3.1-4.9 days |
| 1 kW, 48 V site | 70+ Wh | outside NiMH envelope | LiFePO4 with heater | n/a |

## Syndication and live links

- Canonical Ueeshop article: https://weijiangpower.com/news/selecting-sizing-nimh-packs-solar-barrier-gates-10s-20s-high-rate-cells-inrush-margin-cold-charging-panel-budget
- GitHub note: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH66-S08B.md
- Series index: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH66-INDEX.md
- LinkedIn company page: https://www.linkedin.com/company/weijiang-power
- Facebook brand page: https://www.facebook.com/profile.php?id=61593945272969
- WhatsApp channel: https://whatsapp.com/channel/0029Vb9GVbiADTO7kZ926F3e

All currents, energies and runtimes are design values. Verify the actual motor inrush, gate travel time, loop-detector current and local winter solar yield before production.

