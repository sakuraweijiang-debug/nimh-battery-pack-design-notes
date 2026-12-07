# Selecting and Sizing NiMH Packs for Solar Trail Cameras

**Series:** Solar Trail Camera NiMH Power · W01B  
**Canonical:** https://weijiangpower.com/news/selecting-sizing-nimh-packs-solar-trail-cameras-6s-8s-panel-matching-cold-derating-charge-control  
**Publisher:** Weijiang Power (Huizhou Shenzhou Super Power Technology)  
**Scope:** NiMH cells and packs; lithium is mentioned only as an honest boundary, not as a product claim.

The wrong way to size a trail-camera pack is to copy the 8×AA alkaline tray and assume rechargeable cells will behave the same. The right way is to write the load budget, choose the voltage architecture, size for the worst week rather than the average day, then design charging and sealing around a camera that will spend most of its life at partial state of charge in a humid box.

This paper is the selection and design half of the series. It uses the load profile from Paper A and turns it into a pack specification that a battery supplier and a camera enclosure engineer can both build against.


## Key facts at a glance

These are the design values that decide the pack; they are typical figures, not catalogue maxima.

- Start with average current. A normal trail camera at 53.7 mAh/day averages 2.24 mA, with 1.8 A IR flashes and 400 mA modem bursts. The pack must supply the burst; the energy is set by the average.
- 6S is the default for a 7.2 V camera. Six NiMH cells give 6.0–8.7 V, enough headroom for a 5 V rail and simple to charge from a 9–12 V panel.
- 8S is for a 9.6 V camera or a longer service interval. Eight cells give 8.0–11.6 V and 33% more energy for the same Ah, at the cost of more cells and stricter balance.
- Worst-week energy is small. Seven days at 53.7 mAh/day is 376 mAh; a 2.5 Ah pack has 6.6 times that, so a cloudy week is not the sizing case. Cold, self-discharge and panel snow are.
- Low-self-discharge cells change the answer. At 1%/month a 2.5 Ah pack loses 0.83 mAh/day; a standard cell at 3%/month loses 2.5 mAh/day, which is nearly 5% of the entire load.
- Charge below 0 °C is not allowed. The charger must read a cell-mounted NTC and stop, even if the camera housing is warm in the sun.
- The enclosure is part of the pack. IP66, a protected vent, a separate cell bay and a strain-relieved cable are not accessories; they decide whether the pack reaches its cycle life.


## Step 1: write the load budget in charge per day

Convert every load to milliampere-hours per day. A current that lasts seconds still counts; a current that lasts hours dominates. Use the measured stop current of the whole camera, including the PIR, regulator and pull-ups, not the MCU datasheet alone.

Add 20% for ageing, temperature and measurement tolerance. Then add self-discharge separately, because it is a property of the cell, not of the load.


| Budget line | Value | Basis |
| --- | --- | --- |
| Average load current | 2.24 mA | 53.7 mAh/day ÷ 24 h |
| Peak IR flash current | 1.8 A | 12 LEDs, 1.5 s |
| Peak modem current | 400 mA | LTE attach and upload |
| Daily load | 53.7 mAh | Paper A, normal trail |
| Seven-day load | 376 mAh | Worst-week energy |
| Design margin | 20% | Ageing and tolerance |
| Design daily load | 64.4 mAh | 53.7 × 1.20 |



## Step 2: choose 6S, 8S or 12S

The camera's input rail decides the configuration. A 5 V camera can run from 6S through a buck converter; a 9 V camera is happiest on 8S; a 12 V camera or a heated housing needs 12S. Higher series counts reduce current for the same power, but they multiply the effect of cell imbalance and make low-cost charging harder.

For a trail camera, 6S is the sweet spot for a 7.2 V pack, and 8S is the sweet spot for a 9.6 V pack. 12S is for a 12 V system or a heated enclosure, not for a standard AA tray.


| Configuration | Voltage window | Typical camera | Charge source | Trade-off |
| --- | --- | --- | --- | --- |
| 6S | 6.0–8.7 V | 5 V camera, 7.2 V pack | 9–12 V panel, buck | Best simplicity; LDO dropout at cold end |
| 8S | 8.0–11.6 V | 9 V camera, 9.6 V pack | 12–18 V panel, buck | More energy, balance needed |
| 12S | 12.0–17.4 V | 12 V camera or heated housing | 18–24 V panel, buck | High cell count, BMS complexity |
| 6S 2P | 6.0–8.7 V | 7.2 V camera, longer service | 9–12 V panel, buck | Same voltage, double capacity |



## Step 3: size for the worst week, not the average day

A trail camera does not need a telecom-grade seven-day autonomy pack; a 2.5 Ah pack already holds 46 days of normal load. The sizing case is the winter week when the panel is snow-covered, the temperature is −15 °C and the pack is already at 40% state of charge.

Use the worst-week load, derate capacity for the expected cell temperature, and subtract self-discharge for the same period. If the result is below 20% state of charge, increase capacity or panel size; do not rely on a low-voltage cutoff to protect the images.


| Scenario | Load/week | Usable capacity at temperature | End SOC | Action |
| --- | --- | --- | --- | --- |
| Summer, 25 °C | 376 mAh | 2,000 mAh | 81% | None |
| Cloudy week, 10 °C | 376 mAh | 1,900 mAh | 80% | None |
| Winter week, −10 °C | 376 mAh | 1,600 mAh | 76% | Check charge inhibit |
| Snow-covered panel, −20 °C | 376 mAh | 1,300 mAh | 71% | Clear panel or add 2.5 Ah |
| Two winter weeks, −20 °C | 752 mAh | 1,300 mAh | 42% | Panel clearing plan |



## Step 4: match the panel to winter, not summer

A 5 W panel looks generous in July and marginal in January. Use the winter peak-sun hours for the installation latitude, derate for glass, angle, dirt and snow, and compare the result with the design daily load. The panel does not have to replace the full pack; it has to replace the daily load plus a recovery margin.

A 3 W panel at 1.5 winter peak-sun hours and 70% system efficiency delivers about 3.15 Wh/day, or 437 mAh/day at 7.2 V. That is more than six times the normal trail-camera load. The real reason to go larger is snow, shade and ageing, not the average energy.


| Panel | Summer 4.5 h | Winter 1.5 h | Derated winter | Days to recover one bad week |
| --- | --- | --- | --- | --- |
| 2 W | 9.0 Wh | 3.0 Wh | 2.1 Wh | 1.6 days |
| 3 W | 13.5 Wh | 4.5 Wh | 3.15 Wh | 1.0 day |
| 5 W | 22.5 Wh | 7.5 Wh | 5.25 Wh | 0.6 day |
| 10 W | 45.0 Wh | 15.0 Wh | 10.5 Wh | 0.3 day |



## Step 5: select low-self-discharge cells and balance the pack

A trail camera may sit at 30–60% state of charge for months. In that condition, self-discharge is not a datasheet footnote; it is a continuous load. Low-self-discharge NiMH cells use a modified negative electrode and a more stable separator to hold charge at about 1% per month instead of 2–3%.

Choose the cell by capacity, self-discharge, cycle life and temperature range together. Match cells by impedance and capacity before welding, and use a pack PCM that balances or at least monitors the series string. A 2.5 Ah AA with 1%/month is usually better than a 2.7 Ah AA with 3%/month, because the extra 200 mAh is consumed by self-discharge in a few months.


| Cell class | Typical capacity | Self-discharge | Cycle life | Best use |
| --- | --- | --- | --- | --- |
| AAA LSD | 0.8–1.0 Ah | 1%/month | 500–800 | Compact 6S camera |
| AA LSD | 2.0–2.2 Ah | 1%/month | 500–1,000 | Standard 6S/8S camera |
| AA high-capacity | 2.5–2.7 Ah | 2–3%/month | 300–500 | Frequent cycling, not standby |
| AA LSD 2.5 Ah | 2.5 Ah | 1%/month | 500–1,000 | Long service, standard tray |
| 2P AA LSD | 4–5 Ah | 1%/month | 500–1,000 | Service interval without changing voltage |



## Step 6: charge control for 0–45 °C

NiMH charging is not a constant-voltage job. A solar controller that simply holds 8.7 V will overcharge a 6S pack on a sunny day and undercharge it in winter. Use a proper NiMH charger with a temperature sensor, a timer and a negative-delta-V or dT/dt termination.

The charge source must also survive a panel that can deliver more current than the pack wants. A 3 W panel at 12 V is about 250 mA, or 0.1C for a 2.5 Ah pack; that is acceptable for a slow charge, but the controller must fold back when the cell temperature rises.


| Stage | Voltage per cell | Current | Termination | Temperature |
| --- | --- | --- | --- | --- |
| Bulk | 1.0–1.4 V | 0.1–0.3C | Timer or voltage | 0–45 °C |
| Fast | 1.45 V | 0.3C max | −ΔV 5–10 mV/cell | 10–40 °C |
| Top-off | 1.45 V | 0.05C | dT/dt 0.5 °C/min | 10–40 °C |
| Trickle | 1.38–1.40 V | 0.03–0.05C | Timer | 0–45 °C |
| Storage | 1.32 V | — | — | −20–35 °C |



## Step 7: seal, vent and strain-relieve the camera body

The pack is usually mounted in the same housing as the camera, or in a battery bay on the back. Both see water, dust, mud and insects. A gasket that is compressed too far takes a permanent set; a cable gland that is not strain-relieved pulls on the cell tabs.

Design the enclosure as a system: IP66 body, protected vent, EPDM gasket at 25–30% compression, gold-plated connector, and a cable loop that drips away from the gland. Put the cells in a separate bay so a vented cell cannot coat the image sensor.


| Element | Requirement | Verification |
| --- | --- | --- |
| Enclosure | IP66, UV-stabilised, UL94 V-0 | IEC 60529 jet test |
| Pressure vent | ≥1 kPa equalisation, liquid-tight | Immersion and cycling |
| Gasket | EPDM, 25–30% compression | Compression set, 70 °C |
| Connector | Gold-plated, keyed, IP67 mated | Mating cycle and salt mist |
| Strain relief | 50 N pull, 1,000 flex cycles | Pull and bend test |
| Cell bay | Separate from PCB, vented | Leak and creepage check |



## Step 8: worked example for a 40-camera deployment

Forty cellular trail cameras report ten uploads a day each, with a normal trail load of 53.7 mAh/day. Each camera uses a 6S 2.5 Ah low-self-discharge pack and a 3 W panel. The packs store 720 Wh in total; the annual load is about 5.65 kWh, so the array harvests far more than the load even in a poor year.

The real maintenance item is not energy; it is panel cleaning, gasket inspection, desiccant replacement and a pack check before the second winter. A 40-camera deployment should plan a site visit every six months, not a battery replacement every month.


| Item | Value | Basis |
| --- | --- | --- |
| Cameras | 40 | One per station |
| Pack | 6S 2.5 Ah LSD | 6 AA cells per pack |
| Total pack energy | 720 Wh | 40 × 18 Wh |
| Panels | 40 × 3 W | 120 W total |
| Annual load | 5.65 kWh | 40 × 0.387 Wh/day × 365 |
| Winter harvest | 46 kWh | 40 × 3.15 Wh/day × 365 |
| Service interval | 6 months | Panel clean, gasket and desiccant check |

## Syndication and live links

- Canonical Ueeshop article: https://weijiangpower.com/news/selecting-sizing-nimh-packs-solar-trail-cameras-6s-8s-panel-matching-cold-derating-charge-control
- GitHub note: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH60-W01B.md
- Blogger: pending
- LinkedIn company page: https://www.linkedin.com/company/weijiang-power
- Facebook brand page: https://www.facebook.com/61593945272969
- WhatsApp channel: https://whatsapp.com/channel/0029Vb9GVbiADTO7kZ926F3e
- Pinterest board: NiMH Battery Design Notes
- Reddit: pending
- Full series index: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH60-INDEX.md

All capacities are design values. Verify the actual camera load profile, charge temperature and enclosure ingress before production.

