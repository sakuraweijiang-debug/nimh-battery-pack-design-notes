# Solar LPG and CO Gas Alarm Pack Selection: 3S AA NiMH, a Terminated Charge Controller and a Rail That Survives the Valve Inrush

**Series:** Solar LPG and CO Gas Alarm NiMH Power · S13B · B · Selection and design  
**Canonical:** https://weijiangpower.com/news/solar-lpg-co-gas-alarm-nimh-pack-selection-design  
**Publisher:** Weijiang Power (Huizhou Shenzhou Super Power Technology)  
**Scope:** NiMH cells and packs. Lithium is mentioned only as a boundary, not as a product claim.

The gas alarm pack has two personalities. For 22 hours and 50 minutes of every day it is a 4 mA trickle drain that wants to last twenty days without sun. For ten minutes it is a 600 mA siren and, at the instant of a leak, a 2.2 A inrush into a valve coil. A pack that is sized only on the daily milliampere-hours will fail at the siren; a pack sized only on the peak will be larger and heavier than the ceiling space allows.

This is the selection and design paper of the solar LPG and CO gas alarm series. It takes the load profile from the first paper, compares the plausible cell formats, sets the charge controller against a small panel, and writes the requirements table that the pack, the charger and the enclosure all inherit. The third paper covers the tests and the certification route.


## Key facts at a glance

The figures below are design targets for a 3.6 V combination alarm with the load profile of the first paper: about 91 mAh a day standby, a 550-700 mA siren, a 6 V latching valve and a 868 MHz radio. They are illustrative and representative of the product class.

- Standby reserve target: 20 days at 91 mAh/day needs 1.82 Ah usable, which a 2.0 Ah pack delivers at a 91% depth of discharge or a 2.5 Ah pack at 73%.
- 3S AA LSD 2.0 Ah: 7.2 Wh, 180-250 mΩ, sag 0.10-0.14 V at 550 mA.
- 3S 18650 LSD 3.0 Ah: 10.8 Wh, 60-120 mΩ, sag 0.13-0.26 V at the 2.2 A valve pulse.
- 9 V NiMH block, 6S 250 mAh: 2.7 Wh, 1.2-1.8 Ω, sag 0.66-1.0 V at 550 mA, unsuitable for the siren.
- Charge limit from a 2.5 W panel: 0.1 C is 200 mA on a 2.0 Ah pack; the panel can deliver 300-350 mA, so the controller must limit.
- Termination: -dV of 5-10 mV per cell, or dT/dt of 1 °C/min, with a top-off at 0.02 C for 2-4 h and no continuous trickle above 0.01 C.
- Charge temperature window 0-45 °C, discharge -20 to 60 °C; at -10 °C a NiMH cell gives roughly 70-80% of its 20 °C capacity.
- Honest boundary: a mains-powered LTE gas alarm with a 12 V valve and a 5-day backup is a LiFePO4 12.8 V 6-8 Ah product; NiMH owns the 3.6 V, 1-3 W solar class.


## What the pack inherits from the load profile

The load profile hands over four numbers: 91 mAh a day at 3.6 V, a 550-700 mA siren peak sustained for ten minutes, a 2.2 A inrush into the valve boost for two seconds, and an operating range from -20 °C on a boat to 50 °C beside a boiler. Around those sit the standards' housekeeping: the low-battery warning must arrive before the siren can no longer sound, and it must persist long enough to be noticed, typically 30 days.

Each number sets a different property. The daily charge sets capacity and panel size. The siren sets pack resistance and the bulk capacitance on the rail. The valve sets the peak current capability of the cells and the over-current limit of the charger's protection. The temperature range sets the cell's discharge derating and the charge window. A pack specification written on capacity alone would miss three of the four.

The table turns those four into requirements with a target, a design consequence and a failure mode. It is the document that the cell vendor, the BMS designer and the enclosure designer should all be working from, because the three of them each own part of the answer.


| Requirement | Target | Drives | If missed |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| D | a | i | l | y |  | c | h | a | r | g | e |  | a | t |  | 3 | . | 6 |  | V |
| 8 | 5 | - | 1 | 0 | 0 |  | m | A | h | / | d | a | y |
| 2 | . | 0 | - | 2 | . | 5 |  | A | h |  | c | a | p | a | c | i | t | y | , |  | 1 | - | 3 |  | W |  | p | a | n | e | l |
| l | o | w | - | b | a | t | t | e | r | y |  | n | u | i | s | a | n | c | e |  | i | n |  | w | i | n | t | e | r |



## Three formats and where each one stops working

A 9 V rechargeable NiMH block is the legacy format: six small cells in series, 200-250 mAh, 2.7 Wh, and a pack resistance of 1.2-1.8 Ω because the cells are tiny and the internal tabs are long. At the 550 mA siren that is 0.66-1.0 V of sag on a 7.2 V string, and the same six cells also have to sustain the 2.2 A valve pulse at over 2.6 V of sag. The 9 V format is fine for a low-current smoke alarm with a 25 mA sounder, and wrong for a gas alarm whose sounder is its biggest load.

A 3S AA string fixes the arithmetic. Three low-self-discharge AA cells at 2.0-2.5 Ah give 7.2-9.0 Wh with 180-250 mΩ and sag of only 0.10-0.14 V at 550 mA. It is the format most ceiling-mounted gas alarms use, it fits a 110-120 mm disc enclosure, and it puts the siren and the sensor heater directly on the pack rail without a boost. The 3S 18650 string at 3.0 Ah is the premium option: 10.8 Wh, 60-120 mΩ, and a sag of 0.13-0.26 V under the valve inrush, at roughly twice the energy density and a higher cell cost.

There is a fourth format for products that carry a 12 V latching valve and a cellular radio: 10S of AA or D cells at 12 V, or a LiFePO4 12.8 V 6-8 Ah pack. At that point the design is no longer a ceiling alarm; it is a mains or solar-powered gas control panel. The rational split is to keep NiMH in the 3.6 V ceiling product where the solar panel is 1-3 W and the reserve is 20 days, and to use LiFePO4 where the valve, the radio and the backup duration push the pack past 50 Wh.


| Format | Nominal and capacity | Energy | Pack resistance | Sag at 0.55 A | Sag at 2.2 A | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 9 |  | V |  | N | i | M | H | , |  | 6 | S |
| 7 | . | 2 |  | V | , |  | 2 | 5 | 0 |  | m | A | h |
| 2 | . | 7 |  | W | h |
| 1 | . | 2 | - | 1 | . | 8 |  | Ω |
| 0 | . | 6 | 6 | - | 1 | . | 0 |  | V |
| 2 | . | 6 | - | 4 | . | 0 |  | V |
| n | o | t |  | f | o | r |  | s | i | r | e | n | s |  | o | r |  | v | a | l | v | e | s |



## Resistance, sag and the two pulses that decide them

The siren pulse is long enough to be a capacity question and short enough to be a resistance question at the same time. A 2.0 Ah AA string at 250 mΩ drops 0.14 V at 550 mA, which is 3.9% of the rail and harmless; the same string drops 0.55 V at 2.2 A, which takes 3.6 V to 3.05 V at the terminals and, after the boost converter's own limit, is right at the point where a 3.3 V regulator starts to drop out. The design response is not a bigger pack but a capacitor: a 1-2 F supercapacitor charged to 5.4 V through a current-limited path delivers the 4.2 W valve pulse while the pack sees only a 0.3-0.5 A load, and the boost input never sees the inrush.

A second option is to fire the valve from the pack only after the siren has been silenced for two seconds, and to lock out the siren during the pulse. Sequencing is free and it removes the worst coincident load: 600 mA siren plus 2.2 A valve is 2.8 A, while either one alone fits the pack.

The third design detail is the pack's own protection. A PTC resettable fuse sized to hold 2.2 A at 25 °C but trip at 1.5 A at 60 °C will nuisance-trip after a valve pulse on a hot day. Choose a PTC whose hold current at 60 °C exceeds the pulse current, or use a foldback electronic limit that ignores a two-second excursion. This is a detail that only shows up in field returns, and it is worth a line in the pack specification.


| Pulse | Current | Duration | Sag on 3S AA 250 mΩ | Mitigation |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| S | i | r | e | n |
| 5 | 5 | 0 | - | 7 | 0 | 0 |  | m | A |
| 1 | 0 |  | m | i | n |
| 0 | . | 1 | 4 | - | 0 | . | 1 | 8 |  | V |
| 4 | 7 |  | µ | F |  | b | u | l | k | , |  | s | h | o | r | t |  | l | e | a | d | s |



## Charging from a 1-3 W panel without cooking the pack

A 2.5 W panel at 6 V Vmp delivers 300-350 mA in full sun, which is 0.15-0.18 C on a 2.0 Ah pack. That is over the 0.1 C continuous limit most AA NiMH cells are rated for, and far over the 0.05 C that keeps a sealed ceiling product cool. The charge controller therefore has to be a current-limited buck, not a series resistor. A buck rated at 5-24 V in, 4.2 V out, limited to 0.1 C, with input MPPT or at least a fixed 5.5 V input floor, and a temperature input from the pack NTC, is the minimum viable topology.

Termination is where solar NiMH chargers usually go wrong. The pack sits at full charge for days at a time, and a permanent trickle at even 1-2 mA per cell is an oxygen cycle that consumes water and warms the enclosure. The controller should terminate on a -dV of 5-10 mV per cell or a dT/dt of 1 °C/min, hold a top-off at 0.02 C for 2-4 h, then switch the panel off or drop to a pulse maintenance mode below 0.01 C. In a ceiling alarm the pack is sealed for years, so the charge algorithm is part of the cell's life test rather than a convenience.

Temperature complicates both ends. Below 0 °C a NiMH cell will accept charge but the oxygen recombination is slow and the cell can be permanently damaged, so the controller must inhibit charging below 0 °C and simply let the panel idle; above 45 °C the -dV signal becomes shallow and false peak detection is common, so the controller should terminate on temperature and time instead. Both inhibit windows are easily met by a 5 kΩ NTC epoxied to the middle cell and read by the charger's own ADC.


| Item | Value | Reason | Implementation |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P | a | n | e | l |
| 2 | . | 5 |  | W | , |  | 6 |  | V |  | V | m | p |
| 1 | . | 4 | x |  | t | h | e |  | w | o | r | s | t | - | m | o | n | t | h |  | l | o | a | d |  | a | t |  | 5 | 0 |  | ° | N |
| f | l | a | t |  | o | r |  | 1 | 5 | ° |  | m | o | u | n | t |



## Cold, hot and the balance between heater and charger

The pack lives in the same enclosure as a sensor that is deliberately hot and a ceiling or wall that is sometimes cold. At -10 °C the cell gives 70-80% of its rated capacity and its internal resistance roughly doubles, which turns the 0.14 V siren sag into 0.25-0.30 V and the 0.55 V valve sag into 0.9-1.1 V. The NTC that inhibits charging below 0 °C is the same thermistor that can be used to adjust the heater duty earlier in the chain, so a single sensor serves both the charge protection and the sensor compensation.

Heat is the other end. A boiler-room ceiling at 45-50 °C accelerates self-discharge, and the charger's termination must not depend on -dV in that window. The pack should be mounted away from the boiler flue and away from the sensor heater itself; the 30 mA heater dissipates 90 mW inside a sealed enclosure, and in a small IP65 disc that is enough to hold the air around the cells 3-5 K above ambient. That is a small effect but it is exactly the kind of detail that decides whether a ten-year claim survives a 1000-hour damp-heat test.

For the reserve calculation the worst month is both cold and dark, so the two effects compound in the same direction: higher heater duty, lower cell capacity, lower panel yield. A sizing that uses the annual mean temperature and the annual mean irradiance will be 30-50% optimistic in December. The next table is the month-by-month balance for a 2.5 W panel and a 2.0 Ah pack at 50 °N, flat-mounted, and it is the model the sizing decisions in this series use.


| Month | Panel yield, Wh/day | Load, Wh/day | Surplus, Wh/day | Pack change per month |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| D | e | c |
| 1 | . | 4 | 0 |
| 0 | . | 3 | 3 |
| + | 1 | . | 0 | 7 |
| + | 3 | 2 |  | m | A | h |  | n | e | t |



## Sizing example: a caravan combination alarm on a 2.5 W roof panel

Take a 3.6 V combination alarm in a caravan that is used year-round in northern Europe: 91 mAh a day standby, a 550 mA siren, no valve, 868 MHz radio and a 2.5 W panel lying flat on the roof. The load is 0.33 Wh a day. December yield at 50 °N from a flat panel is about 1.4 Wh a day after buck and dirt losses, so the pack ends the month with a small surplus; the reserve is the dark-spell buffer. A 2.0 Ah pack at 7.2 Wh carries 21 days of standby at 100% DOD, 19 days at 90%, and the low-battery warning setting at 20% state of charge leaves about 15 usable days.

Now add a valve. The 2.2 A boost input moves the format from 3S AA to 3S 18650 or adds a 1 F supercapacitor. The energy ledger barely moves: one valve event is 2.5-4 mAh. The cost moves: the pack gains 3.6 Wh and the board gains a supercap charger and a setback diode. That is the clearest example in the series of an event that is invisible in the energy budget and decisive in the component list.

Finally the radio. 868 MHz adds 0.03 mAh a day and nothing else. A Wi-Fi or LTE module adds an association or attach burst of 1-2 A and 100-300 ms and turns the design into a 12 V or LiFePO4 product. The rule of thumb: if the alarm is required to report to a phone, size the pack as a small control panel, not as a ceiling alarm.


| Configuration | Pack | Panel | Reserve, dark days | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 3 | . | 6 |  | V | , |  | 8 | 6 | 8 |  | M | H | z | , |  | n | o |  | v | a | l | v | e |
| 3 | S |  | A | A |  | 2 | . | 0 |  | A | h | , |  | 7 | . | 2 |  | W | h |
| 2 | . | 5 |  | W |
| 1 | 5 | - | 2 | 0 |  | d | a | y | s |
| N | i | M | H | , |  | r | e | c | o | m | m | e | n | d | e | d |



## Where NiMH is the honest answer and where it is not

NiMH is the right chemistry for the 3.6 V, 1-3 W solar gas alarm because it is the only rechargeable that matches a 3.0-3.6 V sensor and sounder rail directly, tolerates a 20-day float-free reserve with a monthly recharge and has a benign failure mode when a heater or a valve misfires. Its weaknesses are honest and should be written on the specification: 3% a month self-discharge in the best blends, a charge window that stops at 0 °C, and a memory-free but voltage-flat discharge curve that makes fuel gauging harder than on lithium.

Where the product needs a 12 V valve, a cellular uplink, a five-day mains-failure backup or a 10-year sealed life, the honest answer is LiFePO4 or a primary lithium cell. A 10-year sealed CO alarm in a domestic hallway is a primary lithium product; a solar rechargeable one is a serviceable product for caravans, boats, cabins and garages where a panel is present anyway.

The last boundary is temperature. A product sold for -30 °C winters needs either a heated enclosure, a lithium primary, or a chemistry that tolerates charging below 0 °C; NiMH does none of those. The design statement that survives an audit is the one that says what the product is for, and the three papers in this series are written so that the statement can be defended line by line.


| Requirement | NiMH 3S | LiFePO4 4S | Primary lithium | Best fit |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 3 | . | 6 |  | V |  | n | a | t | i | v | e |  | r | a | i | l |
| y | e | s |
| n | o | , |  | 1 | 2 | . | 8 |  | V |
| p | a | r | t | l | y |
| N | i | M | H |



## The pack specification in one page

The finished specification is short: 3S AA low-self-discharge NiMH, 2.0-2.5 Ah, welded tabs, 180-250 mΩ, 5 kΩ NTC on the centre cell, a PTC that holds 2.2 A at 60 °C for 2 s, a 1 F supercapacitor across the boost input where a valve is fitted, charge limited to 0.1 C and terminated, charging inhibited below 0 °C and above 45 °C, and a fuel gauge based on a voltage model plus coulomb count.

The panel side is equally short: 2.5 W for the base product and 3-5 W where the pack is a 18650 string, at 6 V Vmp, buck-charged with a 5.5 V input floor and a disconnect FET so the pack is not floated. The enclosure should hold the pack below the sensor and away from the heater so the 90 mW of heater power does not sit in the pack's own thermal bubble.

Everything else in the product is an event or a detail, and the third paper in the series is where those details are turned into a test plan that a notified body will accept.


| Specification line | Value | Verified by |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P | a | c | k |
| 3 | S |  | A | A |  | L | S | D | , |  | 2 | . | 0 | - | 2 | . | 5 |  | A | h | , |  | 1 | 8 | 0 | - | 2 | 5 | 0 |  | m | Ω |
| c | a | p | a | c | i | t | y |  | a | n | d |  | i | n | t | e | r | n | a | l |  | r | e | s | i | s | t | a | n | c | e |  | t | e | s | t |

## Syndication and live links

- Canonical Ueeshop article: https://weijiangpower.com/news/solar-lpg-co-gas-alarm-nimh-pack-selection-design
- GitHub note: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH68-S13B.md
- Series index: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH68-INDEX.md
- LinkedIn company page: https://www.linkedin.com/company/weijiang-power
- Telegram channel: https://t.me/weijiangpower
- WhatsApp channel: https://whatsapp.com/channel/0029Vb9GVbiADTO7kZ926F3e

All currents, energies and runtimes are design values. Verify the actual heater duty ratio, siren current, valve inrush and local winter solar yield on the production sample before release.

