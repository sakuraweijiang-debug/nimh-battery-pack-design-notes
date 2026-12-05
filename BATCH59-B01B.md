# Selecting and Sizing NiMH Packs for Solar-Powered Beehive Monitors: 3S Architectures, Panel Matching, Cold Derating and Condensation-Safe Charging

**Canonical:** https://weijiangpower.com/news/selecting-sizing-nimh-packs-solar-beehive-monitors-3s-panel-matching-cold-derating-condensation-charging  
**Author:** Jorgen Zhu, Weijiang Power  
**Batch:** BATCH59 / B01B  
**GitHub:** https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH59-B01B.md

> A step-by-step selection guide for NiMH packs in solar hive scales: load budget, 3S versus 6S, worst-week sizing, low-self-discharge cells, charge termination and sealed enclosure practice.

## Read in 15 languages

- [English](https://weijiangpower.com/news/selecting-sizing-nimh-packs-solar-beehive-monitors-3s-panel-matching-cold-derating-condensation-charging)
- [Deutsch](https://de.weijiangpower.com/news/selecting-sizing-nimh-packs-solar-beehive-monitors-3s-panel-matching-cold-derating-condensation-charging)
- [Français](https://fr.weijiangpower.com/news/selecting-sizing-nimh-packs-solar-beehive-monitors-3s-panel-matching-cold-derating-condensation-charging)
- [Español](https://es.weijiangpower.com/news/selecting-sizing-nimh-packs-solar-beehive-monitors-3s-panel-matching-cold-derating-condensation-charging)
- [Italiano](https://it.weijiangpower.com/news/selecting-sizing-nimh-packs-solar-beehive-monitors-3s-panel-matching-cold-derating-condensation-charging)
- [Português](https://pt.weijiangpower.com/news/selecting-sizing-nimh-packs-solar-beehive-monitors-3s-panel-matching-cold-derating-condensation-charging)
- [Русский](https://ru.weijiangpower.com/news/selecting-sizing-nimh-packs-solar-beehive-monitors-3s-panel-matching-cold-derating-condensation-charging)
- [Polski](https://pl.weijiangpower.com/news/selecting-sizing-nimh-packs-solar-beehive-monitors-3s-panel-matching-cold-derating-condensation-charging)
- [繁體中文](https://zh-tw.weijiangpower.com/news/selecting-sizing-nimh-packs-solar-beehive-monitors-3s-panel-matching-cold-derating-condensation-charging)
- [日本語](https://jp.weijiangpower.com/news/selecting-sizing-nimh-packs-solar-beehive-monitors-3s-panel-matching-cold-derating-condensation-charging)
- [한국어](https://ko.weijiangpower.com/news/selecting-sizing-nimh-packs-solar-beehive-monitors-3s-panel-matching-cold-derating-condensation-charging)
- [Tiếng Việt](https://vi.weijiangpower.com/news/selecting-sizing-nimh-packs-solar-beehive-monitors-3s-panel-matching-cold-derating-condensation-charging)
- [العربية](https://ar.weijiangpower.com/news/selecting-sizing-nimh-packs-solar-beehive-monitors-3s-panel-matching-cold-derating-condensation-charging)
- [ไทย](https://th.weijiangpower.com/news/selecting-sizing-nimh-packs-solar-beehive-monitors-3s-panel-matching-cold-derating-condensation-charging)
- [Bahasa Melayu](https://ms.weijiangpower.com/news/selecting-sizing-nimh-packs-solar-beehive-monitors-3s-panel-matching-cold-derating-condensation-charging)

---

![Cover: selecting NiMH packs for solar beehive monitors](https://ueeshop.ly200-cdn.com/u_file/UPBC/UPBC192/2612/06/photo/b01b.jpg)

**The wrong way to size a hive-scale pack is to pick a 2 Ah cell because the last product used one.** The right way is to write the load budget, choose the voltage architecture, size for the worst week rather than the average day, then design charging and sealing around the fact that the pack will spend most of its life at partial state of charge in a humid box.

This paper is the selection and design half of the series. It uses the load profile from Paper A and turns it into a pack specification that a battery supplier and an enclosure engineer can both build against.

## Key facts at a glance

These are the design values that decide the pack; they are typical figures, not catalogue maxima.

* **Start with average current.** A 15-minute node at 5.98 mAh/day averages 0.249 mA, with 80 mA bursts. The pack must supply the burst, but the energy is set by the average.
* **3S is the default for a 3.3 V radio.** Three NiMH cells give 3.0–4.35 V, enough headroom for a 3.3 V buck or LDO and simple to charge from a 5–6 V panel.
* **Worst-week energy is small.** Seven days at 5.98 mAh/day is 42 mAh; a 2 Ah pack has 48 times that, so panel failure for a week is not the sizing case. Self-discharge and cold are.
* **Low-self-discharge cells change the answer.** At 1%/month a 2 Ah pack loses 0.67 mAh/day; a standard cell at 3%/month loses 2 mAh/day, which is a third of the entire load.
* **Charge below 0 °C is not allowed.** The charger must read a cell-mounted NTC and stop, even if the enclosure is warm from the sun.
* **The enclosure is part of the pack.** IP66, a protected vent, a separate cell compartment and a strain-relieved cable are not accessories; they decide whether the pack reaches its cycle life.

## Step 1: write the load budget in charge per day

Convert every load to milliampere-hours per day. A current that lasts seconds still counts; a current that lasts hours dominates. Use the measured sleep current of the whole node, including the regulator and the pull-ups, not the MCU datasheet alone.

Add 20% for ageing, temperature and measurement tolerance. Then add self-discharge separately, because it is a property of the cell, not of the load.

| Budget line | Value | Basis |
| --- | --- | --- |
| Average load current | 0.249 mA | 5.98 mAh/day ÷ 24 h |
| Peak transmit current | 80 mA | LoRaWAN +14 dBm, 1.5 s |
| Daily load | 5.98 mAh | Paper A, 15-minute reports |
| Seven-day load | 41.9 mAh | Worst-week energy |
| Design margin | 20% | Ageing and tolerance |
| Design daily load | 7.18 mAh | 5.98 × 1.20 |

![Animated bar chart: service life for 1 Ah, 2 Ah, 2.5 Ah and 5 Ah packs](https://ueeshop.ly200-cdn.com/u_file/UPBC/UPBC192/2612/06/photo/b01b1.gif)

## Step 2: choose 3S, 6S or 10S

The radio and sensor rail decide the configuration. A 3.3 V LoRaWAN module can run from 3S directly through a low-dropout regulator, but the dropout must be checked at 3.0 V end-of-discharge. A 5 V sensor bus or a cellular modem needs a boost or a 6S pack.

Higher series counts reduce current for the same power, but they also multiply the effect of cell imbalance and make low-cost charging harder. For a hive node, 3S is the sweet spot; 6S is for a 5 V bus; 10S is for a 12 V gateway or a heated enclosure.

| Configuration | Voltage window | Typical use | Charge source | Trade-off |
| --- | --- | --- | --- | --- |
| 3S | 3.0–4.35 V | 3.3 V LoRaWAN node | 5–6 V panel, buck | Best simplicity; LDO dropout at cold end |
| 6S | 6.0–8.7 V | 5 V sensor bus or LTE modem | 9–12 V panel, buck | More cells, balance needed |
| 10S | 10.0–14.5 V | 12 V gateway or heater control | 18 V panel, buck | High cell count, BMS complexity |
| 3S 2P | 3.0–4.35 V | 5 Ah node, longer service | 5–6 V panel, buck | Same voltage, double capacity |

## Step 3: size for the worst week, not the average day

The hive node is not a traction battery. It does not need a 7-day autonomy pack in the sense of a telecom site; a 2 Ah pack already holds 48 days of load. The sizing case is the winter week when the panel is snow-covered, the temperature is −15 °C and the pack is already at 40% state of charge.

Use the worst-week load, derate capacity for the expected cell temperature, and subtract self-discharge for the same period. If the result is below 20% state of charge, increase capacity or panel size; do not rely on a low-voltage cutoff to protect the data.

| Scenario | Load/week | Usable capacity at temperature | End SOC | Action |
| --- | --- | --- | --- | --- |
| Summer, 25 °C | 42 mAh | 1,600 mAh | 97% | None |
| Cloudy week, 10 °C | 42 mAh | 1,520 mAh | 97% | None |
| Winter week, −10 °C | 42 mAh | 1,280 mAh | 97% | Check charge inhibit |
| Snow-covered panel, −20 °C | 42 mAh | 1,040 mAh | 96% | Clear panel or add 2 Ah |
| Two winter weeks, −20 °C | 84 mAh | 1,040 mAh | 92% | Panel clearing plan |

## Step 4: select a low-self-discharge cell

A hive scale may sit at 30–60% state of charge for months. In that condition, self-discharge is not a datasheet footnote; it is a continuous load. Low-self-discharge NiMH cells use a modified negative electrode and a more stable separator to hold charge at about 1% per month instead of 2–3%.

Choose the cell by capacity, self-discharge, cycle life and temperature range together. A 2.5 Ah AA with 1%/month is usually better than a 2.7 Ah AA with 3%/month, because the extra 200 mAh is consumed by self-discharge in a few months.

| Cell class | Typical capacity | Self-discharge | Cycle life | Best use |
| --- | --- | --- | --- | --- |
| AAA LSD | 0.8–1.0 Ah | 1%/month | 500–800 | Compact 3S node |
| AA LSD | 2.0–2.2 Ah | 1%/month | 500–1,000 | Standard 3S node |
| AA high-capacity | 2.5–2.7 Ah | 2–3%/month | 300–500 | Frequent cycling, not standby |
| D LSD | 5 Ah | 1%/month | 500–1,000 | Long service, larger enclosure |
| 2P AA LSD | 4–5 Ah | 1%/month | 500–1,000 | Service interval without D cell |

![Animated diagram: 3S cell string and cold-capacity derating](https://ueeshop.ly200-cdn.com/u_file/UPBC/UPBC192/2612/06/photo/b01b2.gif)

## Step 5: design charging for 0–45 °C

NiMH charging is not a constant-voltage job. A solar controller that simply holds 4.35 V will overcharge the pack on a sunny day and undercharge it in winter. Use a proper NiMH charger with a temperature sensor, a timer and a negative-delta-V or dT/dt termination.

The charge source must also survive a panel that can deliver more current than the pack wants. A 2 W panel at 6 V is about 330 mA, or 0.17C for a 2 Ah pack; that is acceptable for a fast charge, but the controller must fold back when the cell temperature rises.

| Stage | Voltage per cell | Current | Termination | Temperature |
| --- | --- | --- | --- | --- |
| Bulk | 1.0–1.4 V | 0.1–0.3C | Timer or voltage | 0–45 °C |
| Fast | 1.45 V | 0.3C max | −ΔV 5–10 mV/cell | 10–40 °C |
| Top-off | 1.45 V | 0.05C | dT/dt 0.5 °C/min | 10–40 °C |
| Trickle | 1.38–1.40 V | 0.03–0.05C | Timer | 0–45 °C |
| Storage | 1.32 V | — | — | −20–35 °C |

## Step 6: seal, vent and strain-relieve

The pack is usually mounted in the same enclosure as the radio, or in a compartment under the hive stand. Both see water, dust, propolis and insects. A gasket that is compressed too far takes a permanent set; a cable gland that is not strain-relieved pulls on the cell tabs.

Design the enclosure as a system: IP66 body, protected vent, EPDM gasket at 25–30% compression, gold-plated connector, and a cable loop that drips away from the gland. Put the cells in a separate compartment so a vented cell cannot coat the radio.

| Element | Requirement | Verification |
| --- | --- | --- |
| Enclosure | IP66, UV-stabilised, UL94 V-0 | IEC 60529 jet test |
| Pressure vent | ≥1 kPa equalisation, liquid-tight | Immersion and cycling |
| Gasket | EPDM, 25–30% compression | Compression set, 70 °C |
| Connector | Gold-plated, keyed, IP67 mated | Mating cycle and salt mist |
| Strain relief | 50 N pull, 1,000 flex cycles | Pull and bend test |
| Cell compartment | Separate from PCB, vented | Leak and creepage check |

## Step 7: worked example for a 40-hive apiary

Forty scale nodes report every 15 minutes, plus one LoRaWAN gateway with an LTE backhaul. Each node uses a 3S 2 Ah low-self-discharge pack and a 2 W panel. The gateway uses a 12 V 7 Ah pack and a 10 W panel.

The node packs store 288 Wh in total; the annual node load is about 307 Wh, so the array harvests far more than the load even in a poor year. The real maintenance item is not energy; it is panel cleaning, connector inspection and a pack check before the second winter.

| Item | Value | Basis |
| --- | --- | --- |
| Scale nodes | 40 | One per monitored hive |
| Node pack | 3S 2 Ah LSD | 6 AA cells per pack |
| Total node energy | 288 Wh | 40 × 7.2 Wh |
| Node panels | 40 × 2 W | 80 W total |
| Gateway | 1 × 12 V 7 Ah + 10 W panel | Continuous receive and LTE |
| Annual node load | 307 Wh | 40 × 0.021 Wh/day × 365 |
| Service interval | 18–24 months | Pack check, panel clean |

Series · Solar-Powered Beehive Monitoring Power‹ Previous:  [Beehive Monitor Load Profiles](https://weijiangpower.com/news/solar-beehive-monitoring-node-battery-loads-load-cells-lorawan-reports-sleep-current-winter-condensation)
Next:  [Testing Beehive Monitor Packs](https://weijiangpower.com/news/testing-certifying-nimh-packs-beehive-monitoring-nodes-iec-62133-1-iec-61951-2-ip66-emc-un-3496) ›Related Reading

* [Cold-Weather NiMH: Keeping Charge and Cranking Power When Temperatures Drop](https://weijiangpower.com/news/cold-weather-nimh-keeping-charge-and-cranking-power-when-temperatures-drop)
* [Low Self-Discharge (LSD) NiMH: The Technology Behind 12-Month Shelf Life](https://weijiangpower.com/news/low-self-discharge-lsd-nimh-the-technology-behind-12-month-shelf-life)
* [IP Ratings for Battery Packs: What IP65, IP67 and IP68 Really Mean](https://weijiangpower.com/news/ip-ratings-for-battery-packs-what-ip65-ip67-and-ip68-really-mean)

[All Industry News](/news)
 · 
[Weijiang NiMH Product Range](https://weijiangpower.com/products)

---

## About Weijiang Power

Weijiang Power manufactures custom NiMH battery packs and supplies NiMH cells for industrial IoT, medical, consumer and OEM applications. Li-ion is offered as pack assembly only; we do not manufacture Li-ion cells.

- Website: https://weijiangpower.com
- Contact: https://weijiangpower.com/contact
- LinkedIn: https://www.linkedin.com/company/weijiang-power/
- GitHub archive: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes

---

## Syndication and live links

- Ueeshop (English original, with 15 language links): https://weijiangpower.com/news/selecting-sizing-nimh-packs-solar-beehive-monitors-3s-panel-matching-cold-derating-condensation-charging
- Blogger full-text mirror: https://weijiangpower-nimh.blogspot.com/2026/12/selecting-and-sizing-nimh-packs-for_0674577593.html
- GitHub note (this file): https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH59-B01B.md
- Threads post: https://www.threads.com/@zhuzhaogen08/post/DglDwKKmPMo
- Threads reply with this note's GitHub link: https://www.threads.com/@zhuzhaogen08/post/DglG787mEjF
- Pinterest pin: https://www.pinterest.com/pin/222224562859167640/
- LinkedIn company page: https://www.linkedin.com/company/weijiang-power
- WhatsApp Channel: https://whatsapp.com/channel/0029Vb9GVbiADTO7kZ926F3e
- Facebook brand page: https://www.facebook.com/61593945272969

Reddit note: a matching post was submitted to r/batteries but Reddit's filter removed it immediately; no public Reddit link is claimed for this paper.
