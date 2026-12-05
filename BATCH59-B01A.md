# What a Solar-Powered Beehive Monitoring Node Demands from a Battery: Load Cells, LoRaWAN Reports, Winter Sleep Current and Condensation

**Canonical:** https://weijiangpower.com/news/solar-beehive-monitoring-node-battery-loads-load-cells-lorawan-reports-sleep-current-winter-condensation  
**Author:** Jorgen Zhu, Weijiang Power  
**Batch:** BATCH59 / B01A  
**GitHub:** https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH59-B01A.md

> A load-profile guide to NiMH packs in solar hive scales: load-cell and HX711 draw, LoRaWAN uplink bursts, deep-sleep current, winter capacity and condensation-safe enclosure design.

## Read in 15 languages

- [English](https://weijiangpower.com/news/solar-beehive-monitoring-node-battery-loads-load-cells-lorawan-reports-sleep-current-winter-condensation)
- [Deutsch](https://de.weijiangpower.com/news/solar-beehive-monitoring-node-battery-loads-load-cells-lorawan-reports-sleep-current-winter-condensation)
- [Français](https://fr.weijiangpower.com/news/solar-beehive-monitoring-node-battery-loads-load-cells-lorawan-reports-sleep-current-winter-condensation)
- [Español](https://es.weijiangpower.com/news/solar-beehive-monitoring-node-battery-loads-load-cells-lorawan-reports-sleep-current-winter-condensation)
- [Italiano](https://it.weijiangpower.com/news/solar-beehive-monitoring-node-battery-loads-load-cells-lorawan-reports-sleep-current-winter-condensation)
- [Português](https://pt.weijiangpower.com/news/solar-beehive-monitoring-node-battery-loads-load-cells-lorawan-reports-sleep-current-winter-condensation)
- [Русский](https://ru.weijiangpower.com/news/solar-beehive-monitoring-node-battery-loads-load-cells-lorawan-reports-sleep-current-winter-condensation)
- [Polski](https://pl.weijiangpower.com/news/solar-beehive-monitoring-node-battery-loads-load-cells-lorawan-reports-sleep-current-winter-condensation)
- [繁體中文](https://zh-tw.weijiangpower.com/news/solar-beehive-monitoring-node-battery-loads-load-cells-lorawan-reports-sleep-current-winter-condensation)
- [日本語](https://jp.weijiangpower.com/news/solar-beehive-monitoring-node-battery-loads-load-cells-lorawan-reports-sleep-current-winter-condensation)
- [한국어](https://ko.weijiangpower.com/news/solar-beehive-monitoring-node-battery-loads-load-cells-lorawan-reports-sleep-current-winter-condensation)
- [Tiếng Việt](https://vi.weijiangpower.com/news/solar-beehive-monitoring-node-battery-loads-load-cells-lorawan-reports-sleep-current-winter-condensation)
- [العربية](https://ar.weijiangpower.com/news/solar-beehive-monitoring-node-battery-loads-load-cells-lorawan-reports-sleep-current-winter-condensation)
- [ไทย](https://th.weijiangpower.com/news/solar-beehive-monitoring-node-battery-loads-load-cells-lorawan-reports-sleep-current-winter-condensation)
- [Bahasa Melayu](https://ms.weijiangpower.com/news/solar-beehive-monitoring-node-battery-loads-load-cells-lorawan-reports-sleep-current-winter-condensation)

---

![Cover: solar-powered beehive monitoring node battery load profile](https://ueeshop.ly200-cdn.com/u_file/UPBC/UPBC192/2612/06/photo/b01a.jpg)

**A solar hive scale looks like a fit-and-forget product, but its battery is asked to survive years of rain, frost, propolis and condensation on a load that is almost entirely sleep current.** The scale itself draws a few milliamps for two seconds; the radio draws tens of milliamps for one or two seconds; the rest of the day is microamps. The pack is sized by the worst week and by enclosure humidity, not by the average day.

This paper turns a four-load-cell hive scale with temperature, humidity and a LoRaWAN uplink into charge per day. It then separates the jobs a sealed NiMH pack can do from the jobs where a primary lithium cell or a heated lithium pack is the honest choice. All numbers are illustrative design values; replace them with a measured profile on the actual hive.

## Key facts at a glance

These are the design values that decide the pack; they are typical figures, not catalogue maxima.

* **Sleep current is the baseline, not the detail.** A node sleeping at 6 µA draws 0.144 mAh/day; at 25 µA it draws 0.60 mAh/day, four times as much, before any measurement or radio traffic.
* **The weigh cycle is short and moderately hungry.** Four 350 Ω load cells in a 2.5 V bridge draw about 1.8 mA, and the HX711 adds 1.6 mA. Two seconds at 96 weighings a day costs about 0.18 mAh.
* **The uplink dominates the active budget.** LoRaWAN at +14 dBm draws about 80 mA for 1.5 s; 96 reports a day cost 3.2 mAh, while four reports a day cost 0.13 mAh.
* **A 3S 2 Ah pack stores 7.2 Wh.** At 5.98 mAh/day and low-self-discharge cells it gives about 240 days; a 5 Ah pack gives about 600 days. That is a service interval, not a five-year sealed life.
* **Winter is a capacity and charging problem.** At −20 °C a NiMH cell delivers roughly 65% of its 25 °C capacity, and charging below 0 °C must be blocked.
* **Condensation kills more packs than cold.** A breathing enclosure can wet the PCB, connector and cell terminals long before the cells reach their cycle limit; IP66 plus a protected vent matters more than another 500 mAh.

## A hive monitor is a scale, a radio and a weather station

A hive monitoring product is not one load. A scale node under the brood box, an acoustic sensor inside the hive, a LoRaWAN gateway at the apiary edge and a handheld reader have different duty cycles and different enclosure conditions.

The scale node is the volume product: four load cells, a 24-bit ADC, a temperature/humidity sensor, an MCU and a LoRaWAN or BLE radio. The gateway is a fixed node with continuous receive and a cellular backhaul, so it belongs in a different power class.

| Device class | Typical sensors | Duty cycle | Energy per day | NiMH fit |
| --- | --- | --- | --- | --- |
| Hive scale node | 4 load cells, temperature, humidity, LoRaWAN | 2 s weigh every 15 min | 5–8 mAh | 3S 2–5 Ah, good |
| Scale plus acoustic node | Load cells, microphone or accelerometer, temperature | 1–2 s audio every hour | 8–12 mAh | 3S 5 Ah, good |
| Apiary gateway | LoRaWAN concentrator, LTE or Ethernet backhaul | Continuous receive | 3–8 Wh | 12 V 7–20 Ah backup only |
| Handheld reader | BLE, display, GPS | Minutes per visit | 50–100 mAh | 3S 1–2 Ah, good |

![Animated profile: sleep current, weigh cycle, LoRaWAN burst and daily charge](https://ueeshop.ly200-cdn.com/u_file/UPBC/UPBC192/2612/06/photo/b01a1.gif)

## The weigh cycle: four load cells and an HX711

A Langstroth hive full of honey can weigh 50–80 kg. Four 50 kg load cells give a 200 kg platform with a 2.5× margin, and a 3-point or 4-point arrangement keeps the centre of gravity from loading one corner. The cells are wired as a bridge; the excitation voltage and the bridge resistance set the current.

At 2.5 V excitation, four 350 Ω cells draw 2.5 V / 350 Ω = 7.1 mA total, or about 1.8 mA per cell in the parallel bridge. The HX711 adds 1.6 mA. A 10 Hz conversion for two seconds is enough for a stable reading after the hive settles.

| Stage | Current | Duration | Events/day | Charge/day |
| --- | --- | --- | --- | --- |
| Load-cell bridge, 4 × 350 Ω | 1.8 mA | 2 s | 96 | 0.096 mAh |
| HX711 ADC | 1.6 mA | 2 s | 96 | 0.085 mAh |
| MCU wake and processing | 20 mA | 4 s | 96 | 2.13 mAh |
| LoRaWAN TX, +14 dBm | 80 mA | 1.5 s | 96 | 3.20 mAh |
| LoRaWAN RX window | 12 mA | 1 s | 96 | 0.32 mAh |
| MCU, RTC and regulator sleep | 6 µA | 24 h | 1 | 0.144 mAh |
| Temperature/humidity sensor | 0.5 mA | 20 ms | 96 | 0.0003 mAh |
| Round-up and reserve | — | — | — | 0.01 mAh |
| Total | — | — | — | 5.98 mAh |

## The radio schedule sets the daily budget

The weigh cycle is cheap; the radio is not. A LoRaWAN uplink at +14 dBm is about 80 mA for 1.5 s, including preamble, TCXO start-up and ramp. Ninety-six uplinks a day cost 3.2 mAh, more than half of the total budget.

The useful design move is to separate the sample rate from the uplink rate. Weigh every 15 minutes for swarm and nectar-flow resolution, but transmit a summary every 30 minutes, hour or six hours. The beekeeper sees the trend; the pack sees far fewer radio bursts.

| Report interval | Uplinks/day | TX charge/day | Total load/day | 2 Ah LSD life | 5 Ah LSD life |
| --- | --- | --- | --- | --- | --- |
| 15 min | 96 | 3.20 mAh | 5.98 mAh | 241 days | 602 days |
| 30 min | 48 | 1.60 mAh | 4.38 mAh | 317 days | 792 days |
| 1 h | 24 | 0.80 mAh | 3.58 mAh | 386 days | 966 days |
| 6 h | 4 | 0.13 mAh | 2.91 mAh | 475 days | 1,188 days |
| Event only | 8 | 0.27 mAh | 3.05 mAh | 453 days | 1,133 days |

## Winter: the electronics are colder than the hive

The colony keeps the brood nest near 35 °C, but the scale electronics sit under the hive stand, in the lid or in a separate enclosure. That enclosure sees air temperature, wind and radiative loss to the sky. A pack that is warm at noon can be at −15 °C before dawn.

At −20 °C the cell delivers about 65% of its rated capacity and its internal resistance roughly doubles. The radio still needs its burst current, so the voltage sag is largest exactly when the pack is weakest. A 3S pack at 3.0 V end-of-discharge can fall below the radio's minimum during a cold transmit.

| Condition | Capacity | Internal resistance | Charge allowed | Design action |
| --- | --- | --- | --- | --- |
| 25 °C | 100% | 1.0× | Yes | Baseline |
| 0 °C | 90% | 1.2× | Limited; use NTC | Derate 10% |
| −10 °C | 80% | 1.5× | No | Derate 20%, limit TX power |
| −20 °C | 65% | 2.0× | No | Derate 35%, accept shorter reports |
| −30 °C | 45% | 3.0× | No | Primary lithium or heated pack |

![Animated voltage window: 3S NiMH from full charge to cutoff](https://ueeshop.ly200-cdn.com/u_file/UPBC/UPBC192/2612/06/photo/b01a2.gif)

## Condensation is a slow battery failure

A hive scale lives in a humid, sugar-rich, insect-rich environment. The enclosure breathes as the day warms and the night cools; moist air enters through cable glands, connector seals and the pressure-equalisation path. Water films bridge the PCB, increase self-discharge and corrode nickel tabs and cell terminals.

IP66 protects against dust and powerful water jets, but it does not stop internal condensation. A protected vent equalises pressure without letting liquid water in, and a conformal coat protects the PCB. The cell compartment should be separated from the electronics so that a leaking cell cannot attack the radio.

| Failure mode | Mechanism | Symptom | Design action |
| --- | --- | --- | --- |
| Water film on PCB | Breathing and temperature cycling | Leakage current, false readings | Conformal coat, protected vent |
| Connector corrosion | Capillary ingress at the gland | Rising contact resistance | Gold-plated contacts, sealant, strain relief |
| Cell terminal creep | Overcharge at high temperature | White or green deposits | Charge temperature limit, fuse, separate compartment |
| Desiccant saturation | Repeated day/night cycles | Fogging, no buffering | Replaceable cartridge, sized by enclosure volume |
| Enclosure pump | Pressure change during transport | Gasket deformation, ingress | Vent, compression-limited gasket, IP66 test |

## Autonomy arithmetic for 2 Ah and 5 Ah packs

A 3S 2 Ah pack has 7.2 Wh nominal and about 5.8 Wh usable at 80% depth of discharge. At 5.98 mAh/day it gives 267 days on nameplate; a standard cell loses about 2 mAh/day to self-discharge, cutting that to about 200 days. A low-self-discharge cell loses about 0.67 mAh/day and reaches about 241 days.

A 5 Ah low-self-discharge pack has 18 Wh nominal and 14.4 Wh usable. At the same load it reaches about 602 days. That is a realistic 18–24 month service interval, with a pack swap or a solar top-up before the second winter.

| Pack | Nominal energy | Usable at 80% DoD | Load at 15 min | LSD life | Standard life |
| --- | --- | --- | --- | --- | --- |
| 3S AAA 1 Ah | 3.6 Wh | 2.9 Wh | 5.98 mAh | 120 days | 100 days |
| 3S AA 2 Ah | 7.2 Wh | 5.8 Wh | 5.98 mAh | 241 days | 200 days |
| 3S AA 2.5 Ah | 9.0 Wh | 7.2 Wh | 5.98 mAh | 301 days | 251 days |
| 3S 2P AA 5 Ah | 18.0 Wh | 14.4 Wh | 5.98 mAh | 602 days | 501 days |
| 3S D 5 Ah | 18.0 Wh | 14.4 Wh | 5.98 mAh | 602 days | 501 days |

## Where NiMH fits and where it does not

NiMH is a good fit when the hive scale is reusable, the pack is accessible, and a 2–5 W solar panel can replace self-discharge and occasional winter deficit. It is also a good fit for a gateway backup where the pack is held near full and rarely deep-cycled.

NiMH is the wrong choice for a sealed five-year node with no service access, for a −30 °C site with no solar recovery, or for a product where the pack must survive years of complete neglect. In those cases a primary lithium cell is smaller, lighter and more predictable. A supplier who claims a rechargeable pack is always the answer is selling a chemistry, not a design.

| Application | NiMH fit | Reason | Recommended action |
| --- | --- | --- | --- |
| Reusable hive scale with service access | Excellent | Accessible, moderate load, 2–5 W solar | 3S 2–5 Ah LSD, removable pack |
| Solar-powered remote node | Good | Panel replaces self-discharge | 3S 2–5 Ah, 2–5 W panel, charge controller |
| Sealed five-year node | Poor | Self-discharge and service life | Primary lithium |
| Cellular gateway backup | Good, backup only | Float near full, shallow cycles | 12 V 7–20 Ah, temperature-limited |
| −30 °C winter site | Poor | Capacity and charge limit | Primary lithium or heated lithium pack |

Series · Solar-Powered Beehive Monitoring PowerNext:  [Selecting NiMH for Beehive Monitors](https://weijiangpower.com/news/selecting-sizing-nimh-packs-solar-beehive-monitors-3s-panel-matching-cold-derating-condensation-charging) ›Related Reading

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

- Ueeshop (English original, with 15 language links): https://weijiangpower.com/news/solar-beehive-monitoring-node-battery-loads-load-cells-lorawan-reports-sleep-current-winter-condensation
- Blogger full-text mirror: https://weijiangpower-nimh.blogspot.com/2026/12/what-solar-powered-beehive-monitoring.html
- GitHub note (this file): https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH59-B01A.md
- Threads post: https://www.threads.com/@zhuzhaogen08/post/DglDs9cGIje
- Threads reply with this note's GitHub link: https://www.threads.com/@zhuzhaogen08/post/DglGu1QGGQu
- Pinterest pin: https://www.pinterest.com/pin/222224562859167600/
- LinkedIn company page: https://www.linkedin.com/company/weijiang-power
- WhatsApp Channel: https://whatsapp.com/channel/0029Vb9GVbiADTO7kZ926F3e
- Facebook brand page: https://www.facebook.com/61593945272969

Reddit: a matching profile post was removed by Reddit's filter, but a technical comment with the load-profile math and this note's link is live in r/batteries: https://www.reddit.com/r/batteries/comments/1ybl8fl/comment/19tohl1kgzdwh/
