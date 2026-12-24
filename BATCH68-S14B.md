# Solar Door and Window Contact Sensor Pack Selection: 2S or 3S AAA NiMH, a Nanowatt Charger and a Gap That Closes at -25 °C

**Series:** Solar Door and Window Contact Sensor NiMH Power · S14B · B · Selection and design  
**Canonical:** https://weijiangpower.com/news/solar-door-window-contact-sensor-nimh-pack-selection  
**Publisher:** Weijiang Power (Huizhou Shenzhou Super Power Technology)  
**Scope:** NiMH cells and packs. Lithium is mentioned only as a boundary, not as a product claim.

The contact pack has one job that dwarfs all others: lose less charge than the cell next to it. A 3S AAA NiMH pack at 1.0 Ah leaks about 1 mAh a day into its separator while the electronics draw 0.05 mAh. The design therefore starts from the cell's shelf behaviour, not from the event load, and then adds three constraints that a coin-cell product never had to think about: a charger that does not consume the pack at night, a charge scheme that never floats a NiMH cell, and a voltage margin that still keys the radio at -25 °C.

This is the selection and design paper of the solar door and window contact sensor series. It compares the realistic formats including the primary cell the product is competing with, writes the charger and panel specification, and walks through a warehouse loading-bay door as a sizing example. The third paper covers the test and certification route.


## Key facts at a glance

The numbers below are design targets for a 3.6 V, 868 MHz contact with 4.5-8 µA of standby electronics and 1-300 events a day. They are illustrative of a product class, to be re-measured on the actual board.

- 2S AAA NiMH, 1.0 Ah: 2.4 V, 2.4 Wh, 180-250 mΩ; works with a 2.1-3.6 V radio but leaves little margin at -25 °C.
- 3S AAA NiMH, 1.0 Ah: 3.6 V, 3.6 Wh, 250-350 mΩ; the same cells, one more, and the radio keys through the cold.
- 3S AA NiMH, 2.0 Ah: 7.2 Wh, 180-250 mΩ; for 200-event warehouse doors and 18-24 month reserves.
- CR2032 primary: 220-240 mAh at 3 V, self-discharge about 1% a year, 4-6 years at 0.13 mAh/day; NiMH loses 3% a month, 36% a year.
- Charger quiescent current must be under 2 µA or it becomes the biggest load in the product.
- No float voltage: charge with hysteresis, stop at 4.20 V, restart at 4.00 V, or terminate with a timer at 0.05-0.1 C for 1-2 h.
- Panel: 0.2-0.5 W at 6 V Vmp, buck to 4.2 V, with the panel or the cell disconnected at night to stop reverse leakage.
- Pack footprint: 3 AAA cells side by side are 44.5 x 31.5 x 10.5 mm and fit a 60 x 35 x 25 mm housing behind the reed.


## What the pack inherits from the load profile

The load profile gives four numbers: 1.1-1.4 mAh a day of total load, of which 1 mAh is self-discharge; 4.5-8 µA of standby current; a 40 mA burst for 90 ms; and an operating range from -25 °C to 70 °C for an outdoor contact. Around those sit the standards' expectations: the contact must report a tamper, must supervise itself with a periodic heartbeat and must keep working after a battery that has been in service for years.

The first number says that cell choice matters more than cell size. A 2.0 Ah cell with 15% a month self-discharge loses 3 mAh a day, which is worse than a 1.0 Ah low-self-discharge cell losing 1 mAh a day despite having twice the capacity. The second number says that the charger's quiescent current has to be in the same microamp class as the MCU's sleep current, or it will be the largest load in the product. The third says the pack has to hold voltage under a burst the electronics cannot avoid, and the fourth says the choice of 2S or 3S is really a choice about cold.

The table turns these into requirements with a target, what drives it and what happens if it is missed. It is written so that a cell vendor, a charger designer and a mechanical engineer can each sign the same page.


| Requirement | Target | Drives | If missed |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| S | e | l | f | - | d | i | s | c | h | a | r | g | e |
| 3 | % |  | a |  | m | o | n | t | h |  | o | r |  | b | e | t | t | e | r |
| l | o | w | - | s | e | l | f | - | d | i | s | c | h | a | r | g | e |  | c | e | l | l |  | b | l | e | n | d |
| d | a | i | l | y |  | l | o | a | d |  | d | o | u | b | l | e | s |  | o | r |  | t | r | i | p | l | e | s |



## 2S or 3S: the cold-weather question

A 2S AAA pack at 2.4 V nominal runs a modern sub-GHz radio directly, because most 868 MHz transceivers work down to 1.8-2.1 V and a Cortex-M0+ runs down to 1.8 V. At 20 °C the pack sits at 2.5-2.6 V on charge and the design has plenty of margin. At -25 °C, with a 40 mA transmit burst, a NiMH cell drops to about 1.05-1.10 V, which puts the 2S pack at 2.1-2.2 V, right at the edge of the radio's minimum and below the point where the transmitter power stays within its EN 300 220 mask. That is the case where the product fails its cold test and the datasheet's '-25 °C' becomes a lie.

A 3S AAA pack costs one more cell, 1.2 Wh of extra energy that is mostly wasted, a 50% larger footprint and a 3.6 V rail that needs a low-drop regulator for anything that insists on 3.3 V. In exchange it holds 3.2-3.3 V at -25 °C under the burst and keys the radio at full power through the cold. For an indoor contact 2S is defensible; for any contact that is certified to EN 50130-5 Class IV outdoor, 3S is the honest choice.

The third option is 3S AA at 2.0 Ah. It is the same 3.6 V rail with twice the reserve and lower internal resistance, at twice the volume. It is the right pack for a warehouse loading-bay door that sees 200 events a day and for installations where the panel is shaded and the reserve has to carry six months. The table compares the three against the primary cell they are all competing with.


| Format | Nominal, capacity | Energy | Pack resistance | Voltage at -25 °C, 40 mA | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 2 | S |  | A | A | A |  | L | S | D |
| 2 | . | 4 |  | V | , |  | 1 | . | 0 |  | A | h |
| 2 | . | 4 |  | W | h |
| 1 | 8 | 0 | - | 2 | 5 | 0 |  | m | Ω |
| 2 | . | 1 | - | 2 | . | 2 |  | V |
| i | n | d | o | o | r |  | o | n | l | y | , |  | m | a | r | g | i | n | a | l |  | c | o | l | d |



## Self-discharge versus the coin cell: the honest comparison

A CR2032 has 220-240 mAh and loses about 1% of its capacity a year, which is 0.2 mAh a month, or 0.007 mAh a day. That is why a well-designed primary contact runs four to six years: its standby electronics at 4.5 µA cost 0.11 mAh a day and its events at two a day cost 0.002 mAh a day, and the cell is empty after about 5 years. The NiMH pack's own self-discharge is 30 mAh a month, 150 times the coin cell's, which is why the same circuit on NiMH with no panel would last about three years and why the solar panel is not optional.

With a panel the comparison reverses. The NiMH pack's 1 mAh a day is replaced every day, the pack is not emptied, and the product's life becomes the life of the cell seals and the reed, which is ten years or more. The coin cell cannot be recharged and runs out at year five; a service call to replace it, at a loading bay or a pier door, costs more than the pack. That service-call arithmetic is the whole case for a solar contact, and it only holds if the charger does not eat the advantage.

The honest boundary is the indoor contact that never sees light. An indoor window in a basement, or a door in a windowless corridor, cannot run a 0.3 W panel. For those, a primary lithium cell is the right product and a NiMH solar contact is the wrong one. Where a panel can see a window or a wall for two hours a day, the solar NiMH contact wins on service life and on the cost of ownership.


| Item | CR2032 primary | 3S AAA NiMH plus panel |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| S | e | l | f | - | d | i | s | c | h | a | r | g | e |
| 0 | . | 0 | 0 | 7 |  | m | A | h | / | d | a | y |
| 1 | . | 0 |  | m | A | h | / | d | a | y | , |  | r | e | p | l | a | c | e | d |  | b | y |  | p | a | n | e | l |



## The charger: nanowatt quiescent current and no float voltage

A 0.2-0.5 W panel delivers 30-90 mA at 6 V into a buck converter, and the contact draws 1 mAh a day. The charger's own quiescent current is therefore the specification that matters most. A conventional buck controller that draws 50-150 µA at night from the pack becomes 1.2-3.6 mAh a day, which is more than the entire standby load and turns the solar design into a worse proposition than the coin cell. The controller must be a nanowatt part (a few hundred nanoamps) or a comparator-driven load switch that disconnects itself when the panel voltage collapses.

NiMH cells do not float. A pack held at 4.20 V with a trickle at 0.02 C recombines oxygen, heats and dries out, and in a sealed housing it fails in one to two years. The charger therefore has to work in cycles: charge only when the pack is below 4.00 V (1.33 V per cell), stop at 4.20 V or on a timer of 1-2 hours, then wait with the panel disconnected or limited to under 0.005 C until the pack falls back to 4.00 V. For a 0.3 W panel the cycle typically completes once every two to ten days, which is also what keeps the pack at a healthy 60-90% state of charge.

Two protections complete the charger. A 0 °C charge inhibit from the pack NTC, because a sunny January morning charges a cold pack below freezing and that is where NiMH cells lose capacity permanently. And a reverse-blocking element, because an unlit panel is a reverse-biased diode and a buck's input capacitance will leak microamps out of the pack all night. A single PFET or a Schottky in the return path costs a few microamps and closes both holes.


| Charger parameter | Target | Reason | Test |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| Q | u | i | e | s | c | e | n | t |  | c | u | r | r | e | n | t |
| u | n | d | e | r |  | 2 |  | µ | A |
| m | u | s | t |  | n | o | t |  | e | x | c | e | e | d |  | t | h | e |  | s | t | a | n | d | b | y |  | l | o | a | d |
| µ | A |  | m | e | t | e | r |  | o | n |  | t | h | e |  | p | a | c | k |  | a | t |  | n | i | g | h | t |



## The panel: small, lit, and pointed at the sun that exists

The panel is 0.2-0.5 W at 6 V Vmp. At 50 °N in December a horizontal 0.5 W panel yields about 0.3 Wh a day, which is 83 mAh at 3.6 V, sixty times the contact's 1.3 mAh. The panel is not sized by the daily load; it is sized by the worst month, the surface it is mounted on and the dirt it collects. A 0.2 W panel works for a bedroom window at 20 °C; a 0.5 W panel is right for a shaded warehouse door at 70 °C, where cell temperature cuts the panel's voltage slightly and dust cuts its current a lot.

Mounting decides whether the product works. A 10° tilt away from the wall sheds dust and rain, a 15° tilt in the northern hemisphere faces south, and a panel on a steel door must be isolated from the door's thermal mass with an air gap or a plastic stand-off because a 70 °C door cooks a panel from behind. A bypass diode is unnecessary in a single-string low-power panel, but a blocking diode or the charger's reverse-blocking FET is mandatory.

For an indoor contact lit by a window, the same charger works with an amorphous-silicon indoor cell of 2-10 cm2, which delivers 5-30 µAh a day at 200 lux. That is enough to cover events and part of the self-discharge, and it turns a five-year coin cell into a fifteen-year pack; what it is not is enough to run a 1 mAh a day self-discharge at 3.6 V without a larger interior cell or a lower-loss cell.


| Panel | December at 50 °N | Daily charge at 3.6 V | Fits |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 0 | . | 2 |  | W | , |  | 6 |  | V | , |  | o | u | t | d | o | o | r |
| 0 | . | 1 | 2 |  | W | h | / | d | a | y |
| 3 | 3 |  | m | A | h |
| b | e | d | r | o | o | m |  | w | i | n | d | o | w | , |  | a | w | n | i | n | g |



## Mechanical fit: the pack has to live behind the reed

A door contact's housing is 45-60 mm long and 25-35 mm deep because it has to look like a window sensor. Three AAA cells side by side are 44.5 mm long, 31.5 mm wide and 10.5 mm thick; they fill the entire thickness of a 25 mm housing and leave no room for the reed, the antenna or the marginal-gap LED. The design answer is to put the cells behind the mounting plate and the board on the front face, with the antenna at the end farthest from the metal door and the magnet positioned above the reed window in the corner of the housing.

Thermal placement matters as much as electrical placement. A panel on the outside of a steel door at 70 °C heats the housing to 65-70 °C, which drops the cells' charge retention and weakens the magnet. The pack should sit against a plastic or foam-insulated side of the housing, not against the door plate, and the NTC should be bonded to the middle cell on the side away from the door. Three to five millimetres of closed-cell foam is enough to take 5-8 K off the pack at midday.

The last mechanical item is service access. The pack should be removable without unscrewing the mounting plate, because the reed's alignment is set by the plate, and a service visit that moves the plate re-opens the gap question. A slide-out carrier with the same contact fingers and a pull tab is the design that survives a decade of field life.


| Constraint | Number | Design answer |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| H | o | u | s | i | n | g |  | d | e | p | t | h |
| 2 | 5 | - | 3 | 0 |  | m | m |
| c | e | l | l | s |  | b | e | h | i | n | d |  | t | h | e |  | p | l | a | t | e | , |  | b | o | a | r | d |  | o | n |  | t | h | e |  | f | a | c | e |



## Sizing example: a warehouse loading-bay door on a 0.5 W panel

Take a steel loading-bay door that opens 200 times a day: events 0.2 mAh, electronics 0.05 mAh, self-discharge 1.0 mAh, total 1.25 mAh a day. A 3S AAA 1.0 Ah pack carries 800 days of that with no sun at all, and a 3S AA 2.0 Ah pack 1,600 days. The 0.5 W panel delivers 83 mAh a day in December and 300-400 mAh a day in June, so the energy balance closes with a factor of sixty in the worst month.

The risk is not the energy; it is the mounting. The bay door is steel, so the gap drops to 8-12 mm at 20 °C and 7-11 mm at 70 °C, which means the installer must use the spacer supplied and the magnet must be the NdFeB grade, not ferrite. The door is also hot, so the pack sits on foam and the panel on a stand-off; the panel's own temperature at 70 °C reduces its power by about 20% relative to 25 °C, still far more than the contact needs.

In this configuration the product is a decade device: the panel replaces the self-discharge, the charge controller cycles the pack between 4.00 and 4.20 V, and the only service item is the reed or the magnet after a forklift strike. The next paper turns this design into the test and certification route that the EN 50131-2-6 opening contact standard and the EN 50131-1 system standard expect.


| Sizing step | Value | Comment |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| D | a | i | l | y |  | l | o | a | d |
| 1 | . | 2 | 5 |  | m | A | h |
| 0 | . | 2 |  | e | v | e | n | t | s |  | p | l | u | s |  | 0 | . | 0 | 5 |  | e | l | e | c | t | r | o | n | i | c | s |  | p | l | u | s |  | 1 | . | 0 |  | s | e | l | f | - | d | i | s | c | h | a | r | g | e |



## Where the solar contact stops being the right product

Three cases fall outside the solar NiMH contact. A windowless indoor installation with no panel: a CR2032 or a lithium AA is the honest answer, and the product should be a primary-cell contact. A -40 °C cold-store door: NiMH charge is impossible below 0 °C and discharge at -40 °C is not a rated condition, so a lithium primary or a heated enclosure is required. And a door with a gap below 7 mm on a thick steel frame: no amount of electrical design fixes a magnet that cannot reach the reed, and the answer is a different sensor, a roller-lever contact or a recessed magnetic contact.

Within its envelope, 3.6 V 3S NiMH with a nanowatt charger and a 0.2-0.5 W panel is a ten-year, service-free opening contact for the installations where a battery change is expensive: loading bays, gates, container doors, skylights and exposed windows. The design is unspectacular and deliberately so; its whole advantage is that it does almost nothing, very slowly, for a very long time.

The next paper takes the same pack and the same design into the test house: EN 50131-2-6 for the opening contact, EN 50131-1 for the system grade, EN 300 220 for the 868 MHz link, and IEC 62133-1 for the cell.


| Case | Verdict | Alternative |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| W | i | n | d | o | w | l | e | s | s |  | i | n | d | o | o | r | , |  | n | o |  | l | i | g | h | t |
| n | o | t |  | a |  | s | o | l | a | r |  | p | r | o | d | u | c | t |
| C | R | 2 | 0 | 3 | 2 |  | p | r | i | m | a | r | y |  | c | o | n | t | a | c | t |

## Syndication and live links

- Canonical Ueeshop article: https://weijiangpower.com/news/solar-door-window-contact-sensor-nimh-pack-selection
- GitHub note: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH68-S14B.md
- Series index: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH68-INDEX.md
- LinkedIn company page: https://www.linkedin.com/company/weijiang-power
- Telegram channel: https://t.me/weijiangpower
- WhatsApp channel: https://whatsapp.com/channel/0029Vb9GVbiADTO7kZ926F3e

All currents, energies and runtimes are design values. Verify the actual sleep current, reed sampling average, event rate, magnet gap on the target frame material and local winter solar yield before production.

