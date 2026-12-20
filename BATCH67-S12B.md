# Selecting and Sizing NiMH Packs for Solar Fence Energizers: 10S 12 V Architecture, High-Rate Cells, Inrush Margin, Cold Charging and Panel Budget

**Series:** Solar Fence Energizer NiMH Power · S12B · B · Selection and design  
**Canonical:** https://weijiangpower.com/news/selecting-sizing-nimh-packs-solar-fence-energizers-10s-12v-architecture-high-rate-cells-inrush-margin-cold-charging-panel-budget  
**Publisher:** Weijiang Power (Huizhou Shenzhou Super Power Technology)  
**Scope:** NiMH cells and packs. Lithium is mentioned only as a boundary, not as a product claim.

A 12 V fence energizer pack is a 10S string that has to do two things at once: hold 100-150 Wh for dark days and deliver 6-10 A pulses without sagging below the controller dropout. The first requirement is capacity; the second is resistance. A cell that is good at one is not always good at the other, and the choice between them decides whether the unit starts a cold morning.

This is the selection and design paper of the solar fence energizer series. It describes the 10S 12 V architecture, compares AA, 4/3A, D and F cells, sets the resistance budget for the capacitor inrush, explains charge control on a 20-40 W panel with a 0 C lockout, and closes with an autonomy calculation for one to three sunless days.


## Key facts at a glance

Design values for a 1 J-class farm fence energizer with a 12 V 10S pack, a 6-10 A capacitor charge pulse and a 25-40 W panel. They are typical figures for the class; confirm them against the actual transformer, capacitor and controller.

- 10S is 12 V: ten NiMH cells give a 12.0 V nominal string, 12.0-12.5 V at rest and 14.0-14.5 V at the end of a charge; the charger and the controller are designed for a lead-acid-like 12 V window.
- Capacity sets the dark days: 35.5 Wh a day and 70% depth of discharge give 2.8 days from a 144 Wh 10S F 12 Ah pack, and about one day from a 48 Wh 10S 4/3A 4 Ah pack.
- Resistance sets the cold morning: 10 A on 60-90 mΩ (F cells) sags 0.6-0.9 V; the same 10 A on 200-250 mΩ (4/3A) sags 2.0-2.5 V and on 300-400 mΩ (AA) 3.0-4.0 V.
- F cells are the farm choice: 10S F 12 Ah at 144 Wh and 60-90 mΩ covers the 1 J load for 2.8 days and holds a 10 A pulse at -20 C above 9.4 V.
- Charge at 0.1-0.2C: a 25-40 W panel gives 1.4-2.8 A at 12 V, which is 0.12-0.23C on 12 Ah: a proper charge rate for NiMH, with a -dV or a temperature termination.
- Cold charging lockout at 0 C, and 45 C limit: a field enclosure can be at -20 C at night and +50 C in the sun; the NTC is on the cells and the charger blocks outside 0-45 C.
- Charge voltage 14.0-14.5 V: 1.40-1.45 V per cell for a continuous float, up to 1.55 V per cell for a full charge; a 10S pack must never exceed 15.5 V.
- NiMH boundary: 0.2-1 J units fit a 10S NiMH pack; 5 J units and one-day-and-night loads are LiFePO4 or AGM.


## 12 V nominal is a 10S NiMH string

The fence energizer world runs on 12 V because the lead-acid battery came first. A 10S NiMH string is the drop-in replacement: 12.0 V nominal, 12.0-12.5 V at rest, 13.8-14.5 V at the end of a charge, 10.0-10.5 V at the low-voltage cutoff. The charger, the controller and the low-voltage alarm are all designed around a 12 V lead-acid window, and a 10S NiMH string fits that window without a converter.

The cell count is not negotiable. Nine cells give 10.8 V nominal, which is below the cutoff of a 12 V controller and loses capacity at the bottom; eleven cells give 13.2 V nominal and a full-charge voltage of 15.4-16.5 V, which is above the charge limit of a 12 V system and stresses the controller. Ten cells is the only string that fits both ends.

The table lists the 10S string voltages against the lead-acid window the rest of the product expects.


| 10S item | Voltage | Lead-acid equivalent | Design note |
| --- | --- | --- | --- |
| Nominal | 12.0 V | 12 V | 10 cells |
| Rest, full | 12.6-13.0 V | 12.6-12.8 V | 1.26-1.30 V per cell |
| End of charge | 14.0-14.5 V | 14.4 V | 1.40-1.45 V per cell |
| Fast-charge peak | 15.0-15.5 V | 15.0 V | 1.50-1.55 V per cell |
| Low-voltage cutoff | 10.0-10.5 V | 10.5 V | 1.00-1.05 V per cell |
| Storage | 12.5-13.0 V | - | 50-70% SOC for long storage |



## Cell selection: AA, 4/3A, D and F

Four cell sizes compete for a 10S string. AA is the small end: 10S AA at 2.5 Ah is 30 Wh and 300-400 mΩ, enough for a 0.1-0.2 J garden unit but not for a 1 J farm unit. 4/3A at 4 Ah is 48 Wh and 200-250 mΩ, enough for a 0.5 J unit on a sunny site. D at 10 Ah is 120 Wh; F at 12-13 Ah is 144-156 Wh and 55-90 mΩ, the farm standard. The resistance falls as the cell gets larger, which is why the bigger cells are not just more capacity but better pulses.

The choice is made on the daily energy and the pulse current together. A 1 J unit at 35.5 Wh a day needs at least 100 Wh of usable pack for 2.8 days: 144 Wh of F cells at 70% depth of discharge is 100 Wh. The same load on 4/3A would give 34 Wh usable, under one day. The pulse current points the same way: 10 A on 4/3A sags 2.0-2.5 V, which the controller can survive at 20 C but not at -20 C.

The table compares the four sizes at the same 10S string and the same 10 A pulse.


| 10S string | Capacity | Energy | Resistance | Sag at 10 A, 20 C | Usable at 70% DoD | Verdict |
| --- | --- | --- | --- | --- | --- | --- |
| AA 2.5 Ah | 2.5 Ah | 30 Wh | 300-400 mΩ | 3.0-4.0 V | 21 Wh | garden 0.1-0.2 J |
| 4/3A 4 Ah | 4 Ah | 48 Wh | 200-250 mΩ | 2.0-2.5 V | 34 Wh | 0.5 J, sunny site |
| D 10 Ah | 10 Ah | 120 Wh | 80-120 mΩ | 0.8-1.2 V | 84 Wh | 1 J, 2.4 days |
| F 12 Ah | 12 Ah | 144 Wh | 60-90 mΩ | 0.6-0.9 V | 100 Wh | 1 J, recommended |
| F 13 Ah | 13 Ah | 156 Wh | 55-80 mΩ | 0.55-0.8 V | 109 Wh | 1 J, cold site |



## The resistance budget for the capacitor inrush

The capacitor charge is the one load that a fence energizer pack cannot average away. A 10 A pulse for 5-20 ms has an energy of 0.05-0.4 J, small, but the instantaneous voltage drop is R x I, and the controller sees that drop on its own supply rail. The design sets a maximum sag of 2.0-2.5 V at -20 C, which is the difference between the resting voltage and the controller dropout of 9.0-9.5 V.

Working back from that limit: at -20 C the pack resistance is 2.5-3 times the 20 C value, so a 10S F 12 Ah pack at 60-90 mΩ at 20 C is 150-260 mΩ at -20 C, and 10 A sags 1.5-2.6 V. A 10S 4/3A pack at 200-250 mΩ at 20 C is 500-700 mΩ at -20 C, and 10 A sags 5.0-7.0 V: it fails. The resistance budget for a 1 J unit is therefore under 100 mΩ at 20 C, which means F or D cells, not 4/3A.

The other resistance in the path matters as much as the cells. Busbars, fuses, a connector and the wiring from the pack to the converter add 10-30 mΩ; a 30 A blade fuse adds 5-10 mΩ; a poor crimp can add more than a cell. At 10 A, 20 mΩ is 0.2 V, which is 10% of the sag budget. The pack should be wired with 4-6 mm² cable and a fuse holder rated for the pulse, not a 5 x 20 mm glass fuse.


| Resistance budget item | Typical value | Sag at 10 A | Note |
| --- | --- | --- | --- |
| 10S F cells, 20 C | 60-90 mΩ | 0.6-0.9 V | the baseline |
| 10S F cells, -20 C | 150-260 mΩ | 1.5-2.6 V | design case |
| Busbars and welds | 5-15 mΩ | 0.05-0.15 V | nickel tabs and plate |
| Fuse and holder | 5-15 mΩ | 0.05-0.15 V | 30 A blade |
| Connector | 3-10 mΩ | 0.03-0.10 V | rated for 20 A |
| Cable, 1 m of 4 mm² | 5 mΩ | 0.05 V | round trip |
| Total at -20 C | 170-310 mΩ | 1.7-3.1 V | under the 2.5 V target with F 12 Ah |



## High-rate cells and the pulse duty

A fence energizer is not a power tool; its pulse duty is low, 5-20 ms every 1.2 s, and its average current is 2-3 A at 12 V. A standard energy cell or a low-self-discharge cell with F format and 6-9 mΩ per cell handles it without a high-rate design. What the cell needs is low resistance, good charge acceptance and a sealed construction that does not dry out in five years.

High-rate NiMH cells, the kind used in power tools and hybrid vehicles, have lower resistance still (3-5 mΩ per F cell) and accept charge faster, at the cost of higher self-discharge and a higher price. For a 1 J unit that pulses at 1.2 s the standard F cell is sufficient; for a 2 J unit or a 1.0 s interval the high-rate cell gives more margin at -20 C, and for a 5 J unit the string is no longer NiMH territory.

The table compares the two cell types on the fence load.


| Cell type | R per F cell | 10S pack R | Self-discharge | Use |
| --- | --- | --- | --- | --- |
| Standard F, 12 Ah | 6-9 mΩ | 60-90 mΩ | 15-20%/month | 0.5-1 J unit |
| LSD F, 12 Ah | 7-10 mΩ | 70-100 mΩ | 10-15%/month | 1 J unit, recommended |
| High-rate F, 10 Ah | 3-5 mΩ | 30-50 mΩ | 20-25%/month | 1-2 J, cold site |
| LSD D, 10 Ah | 8-12 mΩ | 80-120 mΩ | 10-15%/month | 1 J, budget |
| LSD 4/3A, 4 Ah | 20-25 mΩ | 200-250 mΩ | 10-15%/month | 0.2-0.5 J only |



## Charging on a 20-40 W panel

A 25-40 W panel at 17-18 V open circuit and 12 V nominal delivers 1.4-2.8 A into a 12 V pack at peak sun, 0.12-0.23C on 12 Ah. That is a real charge rate for NiMH, fast enough for a -dV termination and for a temperature-based termination, and it is the reason a fence energizer pack can be fully charged in a day after a week of cloud. The controller is an MPPT or a PWM buck with a 14.0-14.5 V float and a 15.0-15.5 V boost, a temperature sensor and a load output.

The charge algorithm is: bulk at the panel current until the pack reaches 14.4 V, then hold at 14.4 V until the current tapers or the temperature rises 5-8 C above ambient, then float at 13.8 V. A pack that is never fully charged, because the panel is too small or the load is always on, sulfates in a lead-acid sense; in NiMH it simply loses capacity over time through repeated partial cycles. A monthly boost to 14.5 V at a low current keeps the cells balanced.

The load output of the controller is as important as the charge. The energizer should run from the load terminals so that the controller can disconnect the load at a low-voltage cutoff of 10.0-10.5 V and reconnect at 12.0-12.5 V. That hysteresis keeps the pack from being cycled on the edge of its capacity, and the cutoff protects the cells from a deep discharge that would reverse the weakest cell in the 10S string.


| Charger item | Value | Note |
| --- | --- | --- |
| Panel | 25-40 W, 12 V nominal | sized on December |
| Peak charge current | 1.4-2.8 A | 0.12-0.23C on 12 Ah |
| Bulk voltage | 14.4 V | 1.44 V per cell |
| Boost voltage | 15.0-15.5 V | 1.50-1.55 V per cell |
| Float voltage | 13.8 V | 1.38 V per cell |
| Temperature compensation | -3 to -5 mV/C/cell | NTC on the cells |
| Low-voltage load cut | 10.0-10.5 V | reconnect at 12.0-12.5 V |
| Charge lockout | 0 C and 45 C | sensed on the cells |



## Sizing for one to three sunless days

The autonomy sum runs from the daily energy, the usable depth of discharge and the end-of-life capacity. For a 1 J unit at 35.5 Wh a day: a 10S F 12 Ah pack has 144 Wh, 70% usable is 100 Wh, and at 80% end-of-life capacity 80 Wh, which is 2.2 days at the end of life. A new pack gives 2.8 days. A 10S F 13 Ah pack gives 3.0 days new and 2.4 days at end of life. The 4/3A pack gives 0.9 days new: one cloudy day and the energizer stops.

The panel then has to replace the daily energy in the average day of the worst month. A 25 W panel in a December at 3.0 peak sun hours gives 52 Wh, a margin of 16 Wh a day; a 40 W panel gives 84 Wh, a margin of 48 Wh. The 25 W panel recovers a 2.2-day drawdown in about three sunny days, the 40 W panel in one. Where the site can see three sunless days, the 40 W panel and the F 12 Ah pack are the minimum; where it can see a week, the pack goes to two strings or the load is reduced by lengthening the interval.

The table runs five pack and panel combinations through the same December and three-sunless-day assumptions.


| Pack | Energy | Usable at 70% DoD | Days at 35.5 Wh/day | Panel for 3 sunless days | Verdict |
| --- | --- | --- | --- | --- | --- |
| 10S 4/3A 4 Ah | 48 Wh | 34 Wh | 0.9 days | 40 W, still marginal | sunny site only |
| 10S D 10 Ah | 120 Wh | 84 Wh | 2.4 days | 40 W | 1 J, warm site |
| 10S F 12 Ah | 144 Wh | 100 Wh | 2.8 days | 40 W | recommended |
| 10S F 13 Ah | 156 Wh | 109 Wh | 3.1 days | 40-50 W | cold site |
| 2 x 10S F 12 Ah | 288 Wh | 202 Wh | 5.7 days | 60 W | 1-2 J heavy |



## Pack construction: 10S blocks, fusing and the high-current path

A 10S F 12 Ah pack is ten cells of 12 Ah in a string, usually built as two 5S blocks or a single 10S block with nickel tabs or a busbar plate. The welds carry 10 A pulses and 2-3 A average; a 0.2 x 8 mm nickel tab carries 10 A without heating; a 0.15 x 6 mm tab is marginal at 10 A and should be doubled. The pack is fused at 30 A with a blade fuse for the pulse, and the BMS or the protection board, if fitted, must not trip at 10 A.

The temperature sensor is the second critical part. Charge termination by temperature depends on the NTC being in good thermal contact with the cells, and the low-voltage cutoff depends on the controller seeing the true pack voltage, not the voltage after a diode drop. In a field enclosure the pack is strapped into a cradle, the NTC is taped and potted between two cells in the middle of the string, and the pack leads are 4-6 mm² with a keyed connector rated for 20 A.

Mechanically the pack has to survive the transport and the field. A 10S F pack weighs 2.5-3 kg and sits in a steel or ABS enclosure that is carried to the fence line; the cells are held with end plates and straps, not foam alone, and the terminals are covered. A pack that rattles in transport works its tabs, and a tab that has cracked lifts the resistance of the string on the 10 A pulse, which is the failure the resistance budget is there to prevent.


| Construction item | Choice | Effect |
| --- | --- | --- |
| String | 10S, 2 x 5S blocks | 12 V nominal |
| Cell connection | 0.2 x 8 mm nickel tabs or busbar | carries 10 A pulses |
| Fuse | 30 A blade | 5-10 mΩ, protects the cable |
| Protection | no BMS trip at 10 A | the controller cuts the load |
| Temperature sense | NTC between centre cells | charge termination and lockout |
| Leads | 4-6 mm², keyed 20 A connector | under 10 mΩ |
| Mechanical | end plates and straps | no tab fatigue in transport |



## The chemistry boundary

Sealed NiMH fits the 0.2-1 J fence energizer because the pack is 10S of AA to F cells, the charge rate from a 25-40 W panel is 0.1-0.2C and the cycle count is shallow: at 70% depth of discharge the pack sees 30-60 cycles a year and 600-1,000 cycles in its life. The low-voltage cutoff, the temperature lockout and the charge termination are the three controls that keep it inside its comfortable range.

Above 2 J the daily energy rises to 62-72 Wh and above, the charge current rises, and the string becomes two F packs in parallel; at that point LiFePO4, with 2,000-4,000 cycles, a flat discharge curve and a higher charge efficiency, is the better engineering. AGM lead-acid still wins on first cost in warm climates where the battery is replaced every three to four years; it loses on weight, maintenance and cycle life.

The decision table gives the boundary in the terms a designer uses: daily energy, pulse current and site climate.


| Criterion | Sealed NiMH | LiFePO4 | AGM |
| --- | --- | --- | --- |
| Daily energy | 5-40 Wh/day | any | any |
| Pulse current | up to 10 A on F cells | any | any |
| Charge rate | 0.1-0.2C from a 25-40 W panel | 0.2-0.5C | 0.1-0.2C |
| Cycle life at 70% DoD | 600-1,000 | 2,000-4,000 | 200-400 |
| Cold discharge | -20 C, 70-75% capacity | -20 C, 70-80% | -20 C, 50-60% |
| Maintenance | none | needs balancing BMS | water and corrosion |
| Best fit | 0.2-1 J solar energizer | 2-5 J, long autonomy | warm, low-cost site |

## Syndication and live links

- Canonical Ueeshop article: https://weijiangpower.com/news/selecting-sizing-nimh-packs-solar-fence-energizers-10s-12v-architecture-high-rate-cells-inrush-margin-cold-charging-panel-budget
- GitHub note: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH67-S12B.md
- Series index: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH67-INDEX.md
- LinkedIn company page: https://www.linkedin.com/company/weijiang-power
- Facebook brand page: https://www.facebook.com/profile.php?id=61593945272969
- WhatsApp channel: https://whatsapp.com/channel/0029Vb9GVbiADTO7kZ926F3e

All currents, energies and runtimes are design values. Verify the actual stored pulse energy, pulse interval, transformer efficiency and local winter solar yield before production.

