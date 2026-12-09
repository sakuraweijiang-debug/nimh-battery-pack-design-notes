# Selecting and Sizing NiMH Packs for Solar Security Cameras: 3S and 6S AA, 12 V Architecture, Cold Charging and Solar Budget

**Series:** Solar Security Cameras NiMH Power · S01B · B · Selection and design  
**Canonical:** https://weijiangpower.com/news/selecting-sizing-nimh-packs-solar-security-cameras-3s-6s-aa-12v-cold-charging-solar-budget  
**Publisher:** Weijiang Power (Huizhou Shenzhou Super Power Technology)  
**Scope:** NiMH cells and packs. Lithium is mentioned only as a boundary, not as a product claim.

The camera load profile is the input; the pack is the answer. Once the daily watt-hours, peak current and autonomy days are known, the selection problem becomes a sequence of choices: system voltage, cell count, cell size, usable capacity, charge control and thermal placement. Each choice narrows the next one, and a bad choice at the start is expensive to fix later.

This paper is the selection and design paper in the solar security camera series. It works through 3S, 6S and 10S architectures, AA versus high-capacity NiMH cells, the difference between nameplate and usable capacity, and the solar budget that keeps the camera alive through a cloudy week. The third paper covers testing and certification.


## Key facts at a glance

The examples use a 12 Wh/day event-driven camera and a 24 Wh/day busy camera. Adjust the numbers to the actual load audit; the method stays the same.

- 3S is a 3.6 V pack: it needs a boost converter for a 5 V camera and is best for small, low-power sensors, not for 12 V cameras.
- 6S is a 7.2 V pack: it can feed a 5 V buck regulator with headroom and is a good match for 10–20 Wh/day cameras.
- 10S is a 12 V pack: it matches the camera's native input and avoids a boost stage, at the cost of more cells and a larger pack.
- AA versus 18650-size NiMH: AA is easy to source and service; high-capacity 18650-size NiMH gives more energy per volume but fewer suppliers and different tab designs.
- Usable capacity is not nameplate: apply depth of discharge, temperature, ageing and cutoff margin; a 0.8 × 0.9 × 0.9 chain leaves about 65% of the label.
- Charge rate: 0.1–0.3C is a practical solar range; faster charging needs better thermal control and a more sophisticated termination.
- Cold charging: block charge below 0 °C unless the cell and charger are specifically qualified; discharge can continue with derating.
- Panel margin: use the worst-month peak-sun hours and 70–80% system efficiency, not the datasheet panel rating.


## Start with the system voltage, not the cell count

The camera's input voltage decides the architecture. A 5 V camera with a USB-C input can run from a 3S pack through a boost converter, but the boost input current is high and the converter loss is real. A 12 V camera with a 9–14 V input is a natural 10S load. A 6S pack at 7.2 V can feed a 5 V buck regulator with enough headroom for the regulator to stay in regulation at end of discharge.

The pack voltage also sets the current for a given power. A 12 Wh/day load at 12 V averages 1 Wh per hour, or 83 mA; the same load at 3.6 V averages 278 mA. Higher current means more I²R loss in cables, connectors and protection FETs. For a camera with a 1 A radio peak, a 3S pack is a much harder electrical environment than a 10S pack.

The practical rule is: match the camera's native input where possible, and use a boost or buck stage only when the mechanical package demands it. Every conversion stage costs 5–15% efficiency and adds a failure mode. The pack should not be the reason the camera needs a new regulator.


| Architecture | Nominal voltage | Typical camera input | Best use |
| --- | --- | --- | --- |
| 3S | 3.6 V | 5 V boost | Small sensor cameras below 8 Wh/day |
| 6S | 7.2 V | 5 V buck or 7.4 V native | 10–20 Wh/day event cameras |
| 10S | 12.0 V | 12 V native | 12 V cameras and 4G models |
| 12S | 14.4 V | 12 V native with headroom | High-peak 4G cameras |
| 2P6S | 7.2 V, double capacity | 5 V buck | Long autonomy in a small cell size |



## 3S, 6S and 10S have different failure modes

A 3S pack is electrically simple but current-heavy. The boost converter must operate down to 3.0 V at end of discharge, which means the input current at 10 W is 3.3 A plus losses. The pack, wires and connector must be sized for that, and the protection board must not trip on the boost startup surge. The cell balance also matters: three cells in series with no balancing can drift over hundreds of cycles.

A 6S pack sits in the middle. It can use a buck converter for 5 V, so the input current is roughly half of the 3S case. It also has enough voltage to run a 5 V rail without a boost, which removes a failure mode. The downside is that six cells in series need a matching and balancing strategy, and the pack is larger than a 3S pack of the same energy.

A 10S pack is the natural 12 V choice. The current is the lowest of the three, the camera can run directly from the pack, and the pack can use the same 12 V charger architecture as the solar controller. The cost is cell count, weight and the need for a 10-cell balance harness. For a 24 Wh/day camera, the 10S pack is often the most robust option despite its size.


| Parameter | 3S | 6S | 10S |
| --- | --- | --- | --- |
| Nominal voltage | 3.6 V | 7.2 V | 12.0 V |
| Cells for 10 Wh | 3 × 0.93 Ah | 6 × 0.46 Ah | 10 × 0.28 Ah |
| Current for 10 W | 2.8 A | 1.4 A | 0.83 A |
| Converter | Boost | Buck or direct | Direct |
| Balance need | 3 cells | 6 cells | 10 cells |
| Typical use | Small sensor | Event camera | 12 V camera |



## AA versus high-capacity NiMH: choose the service model first

AA NiMH is the most serviceable format. Cells are available from multiple suppliers, field replacement is simple, and the pack can be designed around standard holders or spot-welded tabs. The trade-off is energy density: a good AA cell is around 2,000–2,700 mAh, while an 18650-size NiMH cell can be 3,500–4,500 mAh in a similar footprint. For a camera that needs 30–50 Wh, the 18650-size cell saves volume.

The service model matters as much as the energy. A sealed, spot-welded pack is more reliable in vibration and humidity, but it cannot be repaired in the field. A holder-based AA pack is easy to replace but adds contact resistance and can corrode in a coastal installation. The enclosure, gasket and connector are part of the battery design, not an afterthought.

For a first product, AA cells in a sealed pack with a serviceable connector are a good compromise. For a high-volume camera with a fixed enclosure, high-capacity 18650-size NiMH cells and a welded pack give a better energy density. The decision should be made with the mechanical team, not by the battery supplier alone.


| Cell format | Typical capacity | Pack service | Best for |
| --- | --- | --- | --- |
| AA NiMH | 2,000–2,700 mAh | Holder or welded | Serviceable, multi-source |
| AAA NiMH | 800–1,100 mAh | Welded | Very small cameras |
| 18650-size NiMH | 3,500–4,500 mAh | Welded | High energy in a fixed pack |
| Sub-C NiMH | 2,500–4,000 mAh | Welded | High current, larger tools |
| Prismatic NiMH | 1,000–3,000 mAh | Welded | Thin enclosures |



## Usable capacity is a chain of derating factors

The nameplate capacity is measured at a low discharge rate at 20 °C. The camera does not operate at that condition. A practical design applies four factors: depth of discharge, temperature, ageing and cutoff margin. A 0.80 DoD, 0.90 temperature, 0.90 ageing and 0.95 cutoff margin multiply to 0.616, so a 10 Ah pack delivers about 6.2 Ah usable. That is the number to compare with the daily load.

The depth of discharge should be chosen for cycle life, not for maximum runtime. A solar camera may cycle every day, so 80% DoD is a reasonable upper bound for a pack that should last several years. If the site has long cloudy periods, a larger pack at 50–60% DoD will last longer and recover faster. The cost is size and weight.

The cutoff margin is often ignored. The camera's low-voltage cutoff may be 10.5 V for a 12 V system, while the pack's protection board cuts at 10.0 V. The usable energy between those two points is not available to the camera. The pack designer should measure the camera's actual cutoff and set the protection board below it, not above it.


| Derating factor | Typical value | Why | Effect on 10 Ah |
| --- | --- | --- | --- |
| Depth of discharge | 0.80 | Cycle life | 8.0 Ah |
| Temperature | 0.90 at 0 °C | Capacity and resistance | 7.2 Ah |
| Ageing | 0.90 at end of life | Capacity fade | 6.5 Ah |
| Cutoff margin | 0.95 | Camera and protection | 6.2 Ah |
| Combined | 0.616 | — | 6.2 Ah usable |



## Charge control: −ΔV, dT/dt or timer, not a fixed voltage

NiMH is not charged like lead-acid or lithium. A constant-voltage source will overcharge a NiMH pack and dry it out. The charger must detect the end of charge by a voltage drop (−ΔV), a temperature rise (dT/dt), a absolute temperature limit, or a timer as a backup. A solar controller that only regulates the panel to a fixed output voltage is not a NiMH charger.

The charge rate should be high enough to mix the electrolyte and get a clean −ΔV signal, but low enough to avoid heating. A 0.1–0.3C rate is a practical range for a solar camera. At 0.05C the −ΔV signal is weak and a timer may be the only reliable termination; at 0.5C the pack heats up and the solar panel may not sustain the current anyway.

Temperature sensing is mandatory. The charger should measure the cell or pack temperature, not the PCB, and should stop charge below 0 °C and above 45 °C. A pack with a thermistor and a charger that reads it is a system; a pack without a thermistor is a liability in an outdoor product.


| Charge method | Typical rate | Strength | Risk |
| --- | --- | --- | --- |
| −ΔV | 0.1–0.5C | Direct end-of-charge signal | False peak at low rate or cold |
| dT/dt | 0.2–0.5C | Catches overcharge heat | Needs good thermal contact |
| Absolute temperature | Any | Safety backstop | Does not detect full charge |
| Timer | 0.05–0.2C | Simple and predictable | Overcharge if capacity varies |
| Trickle | 0.01–0.03C | Maintains full pack | Ages cells if continuous |



## Solar budget: panel, controller and cable losses

The panel must replace the daily load plus the charging losses. A 12 Wh/day camera with a 7.2 V pack needs about 12 Wh into the battery, plus 10–15% charging loss, so about 14 Wh from the panel. At 4 peak-sun hours and 75% system efficiency, that is 4.7 W delivered, or a 5–6 W nameplate panel. A 10 W panel gives margin for clouds and dirt.

The controller matters as much as the panel. A PWM controller is cheap but loses the difference between the panel's maximum power voltage and the battery voltage. An MPPT controller can recover 10–25% more energy in cold or cloudy conditions, but it adds cost and a failure mode. For a 10–20 W panel, the gain may not justify the complexity; for a 40–60 W panel, it usually does.

Cable loss is the quiet killer. A 5 W panel at 18 V and 0.28 A can use thin cable, but a 30 W panel at 18 V and 1.7 A needs a larger conductor. A 0.5 V drop in a 12 V system is 4% of the voltage and 4% of the power. The cable should be sized for the worst-case current, not the average.


| Loss element | Typical loss | Design action |
| --- | --- | --- |
| Panel temperature | 5–12% | Ventilate the back of the panel |
| Dust and shading | 5–20% | Access for cleaning; no shade |
| Controller | 5–15% | Use MPPT above 30 W |
| Cable | 1–5% | Size for peak current |
| Charging | 8–15% | Use a proper NiMH charger |
| Total | 25–45% | Size the panel on delivered Wh |



## Thermal placement and enclosure design

The pack should not sit against the image sensor, the radio or the black outer cover. Those are the three hottest surfaces in a solar camera. A pack placed behind the solar panel may be shaded but also heat-soaked; a pack placed in the lower housing may be cooler but exposed to water. The best location is usually a ventilated compartment separated from the electronics by an air gap or a thermal pad.

Condensation is a bigger risk than rain. A sealed enclosure that breathes with temperature cycles can pull moisture through the cable gland and condense it on the cells. A breathable membrane, a desiccant pocket and a proper gasket are part of the pack specification. The pack should be tested for damp heat and temperature cycling, not just IP66.

The mechanical design should also allow cell swelling. NiMH cells can grow slightly over life, especially if overcharged. A holder with a spring contact tolerates that; a tight welded pack with no clearance can put stress on the tabs. Leave 0.5–1 mm of clearance per cell and avoid potting the pack in a rigid resin.


| Thermal risk | Location | Mitigation |
| --- | --- | --- |
| Solar gain | Behind the panel | Air gap and reflective shield |
| Radio heat | Next to the 4G module | Separate compartment |
| Charger heat | Near the controller | Thermal pad to the case |
| Condensation | Lower housing | Membrane vent and desiccant |
| Cell swelling | Welded pack | 0.5–1 mm clearance per cell |



## A selection checklist for the first prototype

The first prototype should prove three things: the pack can deliver the peak current without dropping below the camera's cutoff, the charger can terminate reliably at the expected solar current, and the pack can survive a week of bad weather without going flat. If any of those fails, the product is not ready for a field trial, regardless of the capacity calculation.

The checklist below is deliberately short. It is the minimum set of decisions that must be fixed before a custom pack is quoted. The next paper covers the tests that prove those decisions, including IEC 62133-1, IEC 61951-2, IP and UN 3496.


| Decision | Option A | Option B | Recommended for 12 Wh/day |
| --- | --- | --- | --- |
| System voltage | 6S 7.2 V | 10S 12 V | 6S for 5 V camera; 10S for 12 V |
| Cell format | AA | 18650-size | AA for serviceability |
| Capacity | 2.5 Ah | 4.0 Ah | 2.5 Ah × 2P or 4.0 Ah |
| Charge rate | 0.1C | 0.3C | 0.2C |
| Termination | −ΔV | dT/dt | −ΔV plus temperature |
| Autonomy | 2 days | 3 days | 3 days |
| Enclosure | Sealed | Vented | Sealed with membrane |

## Syndication and live links

- Canonical Ueeshop article: https://weijiangpower.com/news/selecting-sizing-nimh-packs-solar-security-cameras-3s-6s-aa-12v-cold-charging-solar-budget
- GitHub note: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH62-S01B.md
- Series index: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH62-INDEX.md
- LinkedIn company page: https://www.linkedin.com/company/weijiang-power
- Facebook brand page: https://www.facebook.com/profile.php?id=61593945272969
- WhatsApp channel: https://whatsapp.com/channel/0029Vb9GVbiADTO7kZ926F3e

All capacities and runtimes are design values. Verify the actual load profile, solar yield, charge termination and enclosure temperature before production.

