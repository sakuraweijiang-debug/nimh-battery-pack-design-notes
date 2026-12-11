# Selecting and Sizing NiMH Packs for Solar Perimeter Sirens and Strobes: 10S 12 V, 20S 24 V, Pulse Current, Cold Charging and Solar Budget

**Series:** Solar Perimeter Sirens and Strobes NiMH Power · S04B · B · Selection and design  
**Canonical:** https://weijiangpower.com/news/selecting-sizing-nimh-packs-solar-perimeter-sirens-strobes-10s-20s-pulse-current-cold-charging-solar-budget  
**Publisher:** Weijiang Power (Huizhou Shenzhou Super Power Technology)  
**Scope:** NiMH cells and packs. Lithium is mentioned only as a boundary, not as a product claim.

The pack specification starts with the voltage window and the pulse current, not with the amp-hour label. A 12 V siren that draws 2 A for 30 seconds needs a pack that can hold 11 V under that load at the end of a cloudy week. A 7 Ah pack and a 2.5 Ah pack can both store enough energy; only one of them may have low enough resistance to deliver the burst.

This is the selection and design paper in the solar perimeter siren series. It uses the load profile from the first paper and converts it into a 10S 12 V or 20S 24 V pack specification. The third paper covers the tests and certifications that prove the finished pack and product.


## Key facts at a glance

Design centres for a sealed NiMH pack in an outdoor warning device. The exact values depend on cell size, temperature, cycle life target and the siren's minimum operating voltage.

- 10S is the default for 12 V: 10 cells in series give 12.0 V nominal, 14.0 V at full charge and 10.0 V at 1.0 V/cell cutoff.
- 20S is the default for 24 V: 20 cells give 24.0 V nominal, 28.0 V full and 20.0 V cutoff, with half the current for the same power.
- Pulse resistance matters more than capacity: a 2 A siren burst on a 250 mΩ pack drops 0.5 V; on a 100 mΩ pack it drops 0.2 V.
- Use 70% depth of discharge for autonomy: 80% is possible occasionally, but a solar siren that sits at 80% depth every cloudy week will lose capacity early.
- Charge at 0.05–0.15C: a 7 Ah pack wants 0.35–1.0 A; a 2.5 Ah pack wants 0.12–0.38 A. A 20 W panel can exceed that without a controller limit.
- No charging below 0°C: most sealed NiMH cells specify 0–45°C charge. Below 0°C, the charger must stop or reduce current, even if the siren can discharge to −20°C.
- Cold capacity is lower: at −20°C a NiMH pack may deliver 65–75% of its 20°C capacity, and its internal resistance may double or triple.
- Protection must ride through the pulse: a PTC or fuse that trips at 2 A will disconnect the siren in a real alarm. Select the trip current for the simultaneous siren plus strobe peak, not the average.


## Start with the voltage window, not the amp-hour label

A 12 V siren is not a precise 12 V load. It may operate from 9 V to 15 V, but its sound output and driver stability change across that range. A 10S NiMH pack starts at 14.0 V, sits near 12.0 V for most of its discharge and ends at 10.0 V. The siren sees the whole window, and the pack must stay above the siren's minimum voltage under load.

A 24 V siren has the same issue at 20S: 28.0 V full, 24.0 V nominal, 20.0 V cutoff. The 24 V architecture halves the current for the same power, which reduces cable drop and connector heating. It also doubles the cell count, so cell matching and assembly cost rise. The choice is a system trade, not a preference.

The voltage window also sets the charger's output. A 10S pack needs a charge voltage around 14.2–14.6 V at 20°C, with temperature compensation. A 20S pack needs 28.4–29.2 V. If the charger is a simple fixed-voltage supply, it will overcharge the pack in summer and undercharge it in winter. Use a charger with a proper NiMH profile, not a lead-acid float setting.


| Architecture | Nominal | Full charge | Cutoff | Typical use | Trade |
| --- | --- | --- | --- | --- | --- |
| 10S | 12.0 V | 14.0 V | 10.0 V | 12 V siren, 1–3 A pulse | Low cell count, higher current |
| 20S | 24.0 V | 28.0 V | 20.0 V | 24 V siren, 0.5–1.5 A pulse | Lower current, more cells |
| 30S | 36.0 V | 42.0 V | 30.0 V | 36 V siren or long cable runs | Higher voltage safety and BMS |
| 10S + boost | 12.0 V | 14.0 V | 10.0 V | 18–24 V LED strobe | Boost losses and input current |
| 20S + buck | 24.0 V | 28.0 V | 20.0 V | 12 V siren from a 24 V pack | Buck losses and EMI |



## Peak current sets the cell size, the fuse and the wiring

A siren and strobe can draw 2–5 A for a few seconds. The pack's internal resistance is the sum of the cells, the spot welds, the nickel strip, the connector and the PTC. A 10S pack of 7 Ah D cells may have 80–150 mΩ; a 10S pack of 2.5 Ah AA cells may have 200–350 mΩ. At 3 A, the difference is 0.24–0.45 V versus 0.6–1.05 V.

The PTC is often the weak point. A PTC rated 3 A may trip at 5–6 A after a few seconds, but its resistance rises sharply near the trip point. A siren that draws 2.5 A plus a strobe that draws 1.5 A can push a 3 A PTC into a high-resistance state, and the siren will fade or drop out. Select the PTC for the simultaneous peak with margin, or use a fuse and a MOSFET for active protection.

The wiring and connector are part of the pack. A 0.5 mm² wire has about 39 mΩ per metre; a 1.0 mm² wire has about 20 mΩ per metre. A 1 m loop of 0.5 mm² wire adds 78 mΩ, which is as much as a small cell string. Use short, thick leads and a connector rated for the peak current, not the average.


| Pack size | Typical cell | Pack resistance | Sag at 2 A | Sag at 4 A | Best use |
| --- | --- | --- | --- | --- | --- |
| 10S 2.5 Ah | AA | 200–350 mΩ | 0.40–0.70 V | 0.80–1.40 V | Light siren, short cable |
| 10S 5 Ah | AA or SC | 120–220 mΩ | 0.24–0.44 V | 0.48–0.88 V | General 12 V siren |
| 10S 7 Ah | D | 80–150 mΩ | 0.16–0.30 V | 0.32–0.60 V | 12 V siren with xenon |
| 10S 10 Ah | D | 60–110 mΩ | 0.12–0.22 V | 0.24–0.44 V | Cold or high-power site |
| 20S 2.5 Ah | AA | 400–700 mΩ | 0.80–1.40 V | 1.60–2.80 V | 24 V siren, low current |
| 20S 5 Ah | AA or SC | 240–440 mΩ | 0.48–0.88 V | 0.96–1.76 V | 24 V siren with strobe |



## Capacity, autonomy and depth of discharge

Autonomy is the number of cloudy days the pack must cover. A residential siren may be specified for 5–7 days; a commercial site may ask for 10–14 days. The calculation is simple: daily energy multiplied by autonomy days, divided by usable depth of discharge. A 7 Wh/day load with 7 days and 70% depth needs 70 Wh nameplate.

A 10S 7 Ah pack is 84 Wh nameplate (12 V × 7 Ah), so it gives 59 Wh usable at 70% depth, or 8.4 days at 7 Wh/day. A 10S 10 Ah pack is 120 Wh, or 84 Wh usable, or 12 days. The larger pack also has lower resistance, which improves the pulse behaviour. The cost is size, weight and charge current.

Do not size on the nameplate alone. A pack that has been sitting at 40°C for a year may have lost 15–20% of its capacity, and a pack at −20°C may deliver only 65–75% of its rated capacity. Apply an aging factor of 0.8 and a cold factor of 0.7 for a winter design case. The resulting pack may be one size larger than the room-temperature calculation suggests.


| Load | Autonomy | Depth | Nameplate needed | Closest standard pack |
| --- | --- | --- | --- | --- |
| 5 Wh/day | 5 days | 70% | 36 Wh | 10S 4 Ah (48 Wh) |
| 7 Wh/day | 7 days | 70% | 70 Wh | 10S 7 Ah (84 Wh) |
| 9 Wh/day | 7 days | 70% | 90 Wh | 10S 10 Ah (120 Wh) |
| 12 Wh/day | 7 days | 70% | 120 Wh | 10S 10 Ah marginal |
| 6 Wh/day | 7 days | 70% | 60 Wh | 20S 2.5 Ah (60 Wh) |
| 9 Wh/day | 7 days | 70% | 90 Wh | 20S 4 Ah (96 Wh) |



## Charge control from a small solar panel

A 10 W panel at 12 V delivers about 0.55 A at its maximum power point. For a 7 Ah pack that is 0.08C, a comfortable charge rate. For a 2.5 Ah pack it is 0.22C, which is above the 0.1–0.15C comfort zone and may heat the cells. The controller must limit the charge current or the panel must be smaller.

A PWM controller is cheap but it pulls the panel down to the battery voltage, so a 10 W panel may deliver only 6–7 W. An MPPT controller can extract more, but its own consumption and cost may not be justified for a 10 W array. For a 20–30 W array, MPPT becomes more attractive, especially in winter when the panel voltage is low.

The charge profile for NiMH is not a simple float. A good controller charges at a limited current, terminates on a voltage or temperature rise, and then applies a trickle or intermittent charge. Continuous trickle charging at 0.02–0.05C is acceptable for many sealed NiMH cells, but it shortens life at high temperature. In a sealed outdoor enclosure, temperature compensation is not optional.


| Panel | 12 V charge current | C-rate for 7 Ah | C-rate for 2.5 Ah | Controller note |
| --- | --- | --- | --- | --- |
| 5 W | 0.25–0.30 A | 0.04C | 0.10–0.12C | PWM is adequate |
| 10 W | 0.50–0.60 A | 0.07–0.09C | 0.20–0.24C | Limit current for 2.5 Ah |
| 20 W | 1.0–1.2 A | 0.14–0.17C | 0.40–0.48C | MPPT or current limit |
| 30 W | 1.5–1.8 A | 0.21–0.26C | 0.60–0.72C | Current limit is mandatory |



## Cold charging and the hot enclosure are the two thermal traps

NiMH cells accept charge poorly near 0°C. The oxygen recombination reaction that handles overcharge slows down, pressure rises, and the cell can vent. Most cell datasheets specify 0–45°C for charge and −20–60°C for discharge. A solar siren in a cold climate must either stop charging below 0°C or heat the pack before charging.

The hot side is just as important. A dark outdoor enclosure in summer can reach 60–70°C, and a pack that is charged at that temperature ages quickly. The charge termination method may also fail: the voltage drop that signals full charge is smaller at high temperature, and a simple −ΔV charger can miss it. Use a temperature sensor on the pack and a charger that reduces or stops charge above 45°C.

The enclosure design can do a lot. A white or light-grey lid, a shaded mounting position, a ventilated battery compartment and a thermal gap between the pack and the siren driver all reduce the pack temperature. A breather vent equalises pressure without letting water in, but it must be rated for the IP class and installed where it cannot fill with water.


| Condition | Pack temperature | Charge action | Discharge action | Design note |
| --- | --- | --- | --- | --- |
| Cold | Below 0°C | Stop or reduce to <0.05C | Allowed to −20°C | Heater or charge inhibit |
| Cool | 0–10°C | Reduce current | Capacity 80–90% | Temperature compensation |
| Normal | 10–30°C | Full charge profile | Full capacity | Design centre |
| Warm | 30–45°C | Reduce charge, terminate carefully | Full capacity | Ventilation |
| Hot | Above 45°C | Stop charge | Derate if possible | Shade and thermal gap |



## Protection, wiring and enclosure must survive the pulse and the weather

The protection chain has four jobs: prevent overcharge, prevent over-discharge, prevent short circuit and survive the siren pulse. A simple PTC plus a fuse is cheap, but the PTC's resistance and trip behaviour can interfere with the pulse. A MOSFET-based protection board with a current-limit threshold above the siren peak is more predictable, but it adds quiescent current and cost.

The low-voltage disconnect should be set at 1.0 V/cell, not at the siren's minimum voltage. If the pack disconnects at 10.0 V and the siren needs 9.0 V, the siren will still work at the end of the discharge, but the pack will have no reserve for a cold snap. A disconnect at 10.5 V (1.05 V/cell) leaves more margin and extends cycle life, at the cost of some capacity.

The enclosure must pass IP65 and the mechanical tests in the product standard. The gasket, cable gland, breather and lid hinge are the usual leak points. The pack should be mounted so that it cannot move, and the leads should be strain-relieved so that a vibration test does not pull the tabs. A pack that passes the electrical tests but fails the vibration test is not a finished design.


| Protection item | Typical setting | Must coordinate with | Failure if wrong |
| --- | --- | --- | --- |
| PTC or fuse | 1.5–2× pulse peak | Siren + strobe inrush | Nuisance trip or no protection |
| Over-discharge cutoff | 1.0–1.05 V/cell | Siren minimum voltage | Siren drops out or cells over-discharge |
| Overcharge cutoff | Temperature and −ΔV | Charge current and ambient | Venting or short life |
| Reverse polarity | Series MOSFET or diode | Charge connector | Charger damage |
| Cable and connector | Rated for pulse peak | 1–3 m loop | Voltage sag and heating |
| Gasket and breather | IP65 or better | Enclosure and cable gland | Water ingress and corrosion |



## A worked 12 V and 24 V sizing example

A 12 V residential siren uses 7 Wh/day, needs 7 days of autonomy and uses a 10S pack. At 70% depth, the nameplate requirement is 70 Wh. A 10S 7 Ah pack is 84 Wh, which gives 8.4 days. The pulse is 2.5 A for 30 s; the pack resistance is 120 mΩ, so the sag is 0.3 V. At 11.5 V open-circuit, the siren sees 11.2 V, which is comfortably above its 10 V cutoff.

A 24 V commercial siren uses 6 Wh/day, needs 7 days and uses a 20S pack. At 70% depth, the nameplate requirement is 60 Wh. A 20S 2.5 Ah pack is 60 Wh, exactly at the limit, so choose 20S 4 Ah (96 Wh) for margin. The pulse is 1.2 A; the pack resistance is 500 mΩ, so the sag is 0.6 V. At 22 V open-circuit, the siren sees 21.4 V, above its 20 V cutoff.

The 24 V example shows why the amp-hour label is not enough. The 2.5 Ah pack meets the energy calculation but has no margin for aging, cold or a longer cable. The 4 Ah pack costs more but delivers the pulse with less sag and gives 11 days of autonomy. In a commercial installation, that margin is usually worth the cost.


| Parameter | 12 V example | 24 V example | Check |
| --- | --- | --- | --- |
| Daily energy | 7 Wh/day | 6 Wh/day | From load profile |
| Autonomy | 7 days | 7 days | Site requirement |
| Depth of discharge | 70% | 70% | Cycle life target |
| Nameplate required | 70 Wh | 60 Wh | Energy / depth |
| Selected pack | 10S 7 Ah, 84 Wh | 20S 4 Ah, 96 Wh | Standard size |
| Pulse current | 2.5 A | 1.2 A | Siren + strobe |
| Pack resistance | 120 mΩ | 500 mΩ | Cell and assembly |
| Sag at pulse | 0.30 V | 0.60 V | I × R |
| Voltage at siren | 11.2 V | 21.4 V | Above cutoff |



## Selection checklist and the data to put in an RFQ

A good RFQ does not ask for “a 12 V NiMH pack”. It gives the siren's voltage window, the simultaneous peak current, the daily energy, the autonomy, the charge source, the temperature range, the enclosure class and the certification target. The pack supplier can then propose a cell size, a string configuration and a protection scheme that meet the real load.

The checklist below is the minimum. If the customer cannot provide the pulse current, measure it with a current probe and a recording oscilloscope. If the customer cannot provide the daily energy, use the load profile method in the first paper. A pack selected from an average current alone will be either oversized or unreliable.


| RFQ item | What to specify | Why it matters |
| --- | --- | --- |
| Voltage window | Nominal, full, cutoff, siren minimum | Sets 10S vs 20S and low-voltage disconnect |
| Pulse current | Simultaneous siren + strobe, duration | Sets cell size, PTC and wiring |
| Daily energy | Wh/day at 12 V or 24 V | Sets capacity and solar panel |
| Autonomy | Cloudy days required | Sets nameplate Wh |
| Charge source | Panel W, controller type, max current | Sets C-rate and charge profile |
| Temperature | Operating and storage range | Sets charge inhibit and derating |
| Enclosure | IP class, material, mounting | Sets breather and thermal design |
| Certification | IEC 62133-1, IEC 61951-2, EN 50131-4, UN 3496 | Sets test plan and documentation |

## Syndication and live links

- Canonical Ueeshop article: https://weijiangpower.com/news/selecting-sizing-nimh-packs-solar-perimeter-sirens-strobes-10s-20s-pulse-current-cold-charging-solar-budget
- GitHub note: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH63-S04B.md
- Series index: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH63-INDEX.md
- LinkedIn company page: https://www.linkedin.com/company/weijiang-power
- Facebook brand page: https://www.facebook.com/profile.php?id=61593945272969
- WhatsApp channel: https://whatsapp.com/channel/0029Vb9GVbiADTO7kZ926F3e

All capacities and runtimes are design values. Verify the actual load profile, solar yield, charge termination and enclosure temperature before production.

