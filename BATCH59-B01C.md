# Testing and Certifying NiMH Packs for Beehive Monitoring Nodes: IEC 62133-1, IEC 61951-2, IP66, EMC and UN 3496

**Canonical:** https://weijiangpower.com/news/testing-certifying-nimh-packs-beehive-monitoring-nodes-iec-62133-1-iec-61951-2-ip66-emc-un-3496  
**Author:** Jorgen Zhu, Weijiang Power  
**Batch:** BATCH59 / B01C  
**GitHub:** https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH59-B01C.md

> A test-plan guide for NiMH hive-monitor packs: cell and pack safety, performance, IP66/67 ingress, damp heat, radio EMC, transport evidence and a production audit trail.

## Read in 15 languages

- [English](https://weijiangpower.com/news/testing-certifying-nimh-packs-beehive-monitoring-nodes-iec-62133-1-iec-61951-2-ip66-emc-un-3496)
- [Deutsch](https://de.weijiangpower.com/news/testing-certifying-nimh-packs-beehive-monitoring-nodes-iec-62133-1-iec-61951-2-ip66-emc-un-3496)
- [Français](https://fr.weijiangpower.com/news/testing-certifying-nimh-packs-beehive-monitoring-nodes-iec-62133-1-iec-61951-2-ip66-emc-un-3496)
- [Español](https://es.weijiangpower.com/news/testing-certifying-nimh-packs-beehive-monitoring-nodes-iec-62133-1-iec-61951-2-ip66-emc-un-3496)
- [Italiano](https://it.weijiangpower.com/news/testing-certifying-nimh-packs-beehive-monitoring-nodes-iec-62133-1-iec-61951-2-ip66-emc-un-3496)
- [Português](https://pt.weijiangpower.com/news/testing-certifying-nimh-packs-beehive-monitoring-nodes-iec-62133-1-iec-61951-2-ip66-emc-un-3496)
- [Русский](https://ru.weijiangpower.com/news/testing-certifying-nimh-packs-beehive-monitoring-nodes-iec-62133-1-iec-61951-2-ip66-emc-un-3496)
- [Polski](https://pl.weijiangpower.com/news/testing-certifying-nimh-packs-beehive-monitoring-nodes-iec-62133-1-iec-61951-2-ip66-emc-un-3496)
- [繁體中文](https://zh-tw.weijiangpower.com/news/testing-certifying-nimh-packs-beehive-monitoring-nodes-iec-62133-1-iec-61951-2-ip66-emc-un-3496)
- [日本語](https://jp.weijiangpower.com/news/testing-certifying-nimh-packs-beehive-monitoring-nodes-iec-62133-1-iec-61951-2-ip66-emc-un-3496)
- [한국어](https://ko.weijiangpower.com/news/testing-certifying-nimh-packs-beehive-monitoring-nodes-iec-62133-1-iec-61951-2-ip66-emc-un-3496)
- [Tiếng Việt](https://vi.weijiangpower.com/news/testing-certifying-nimh-packs-beehive-monitoring-nodes-iec-62133-1-iec-61951-2-ip66-emc-un-3496)
- [العربية](https://ar.weijiangpower.com/news/testing-certifying-nimh-packs-beehive-monitoring-nodes-iec-62133-1-iec-61951-2-ip66-emc-un-3496)
- [ไทย](https://th.weijiangpower.com/news/testing-certifying-nimh-packs-beehive-monitoring-nodes-iec-62133-1-iec-61951-2-ip66-emc-un-3496)
- [Bahasa Melayu](https://ms.weijiangpower.com/news/testing-certifying-nimh-packs-beehive-monitoring-nodes-iec-62133-1-iec-61951-2-ip66-emc-un-3496)

---

![Cover: testing NiMH packs for beehive monitoring nodes](https://ueeshop.ly200-cdn.com/u_file/UPBC/UPBC192/2612/06/photo/b01c.jpg)

**A hive-monitor pack is sold into a product that will be opened by a beekeeper, mounted outdoors and forgotten for a year.** The evidence package has to prove more than cell capacity: it has to show that the pack survives charging at low temperature, vibration from transport, humid enclosures, radio interference and air shipment.

This paper separates the evidence layers that are often mixed together in a supplier datasheet. IEC 62133-1 is safety, IEC 61951-2 is performance, IEC 60529 is ingress, EN 300 220 and EN 301 489-3 are radio and EMC, and UN 3496/A199 is transport. A pack can pass one and fail another.

## Key facts at a glance

These are the design values that decide the pack; they are typical figures, not catalogue maxima.

* **IEC 62133-1 is the safety baseline.** It covers nickel cells and batteries, including charging at low and high temperature, overcharge, forced discharge, external short circuit, impact, vibration, crush, thermal abuse and drop.
* **IEC 61951-2 is performance, not safety.** It defines rated capacity, high-rate discharge, charge retention, cycle life and internal resistance for NiMH cells.
* **IP66 is not a battery test.** It is an enclosure test to IEC 60529; the pack must be tested as installed, with glands, vents and connectors in place.
* **Radio and EMC are system tests.** EN 300 220 covers the LoRa transmitter; EN 301 489-3 covers EMC of the host. A bare pack has no radio, so the test belongs to the node.
* **UN 3496 is the sea-transport entry.** For air, NiMH batteries are normally “not restricted” under IATA Special Provision A199 when short circuit and unintentional activation are prevented.
* **Production evidence is part of certification.** A type test on three samples does not prove a thousand packs; 100% open-circuit voltage, impedance and traceability do.

## What “certified” means for a hive-monitor pack

A supplier may say a pack is “IEC 62133 certified” when only the cell has a certificate. That is not the same as a pack certificate. The cell certificate covers the cell design; the pack certificate covers the assembled pack, including tabs, welds, PCM, insulation and enclosure.

Build an evidence matrix before asking for quotes. It forces the supplier to state which layer each report covers and prevents a cell report from being presented as a system approval.

| Evidence layer | Standard | Applies to | Output |
| --- | --- | --- | --- |
| Cell safety | IEC 62133-1 | Cell | CB report or accredited test report |
| Pack safety | IEC 62133-1 | Assembled pack | Pack test report |
| Performance | IEC 61951-2 | Cell | Capacity, retention, cycle life |
| Ingress | IEC 60529 | Enclosure as installed | IP66 or IP67 report |
| Radio | EN 300 220 | LoRa module or node | Radio test report |
| EMC | EN 301 489-3 | Host with radio | EMC test report |
| Transport | UN 3496 / A199 | Pack or equipment | Shipping statement |

![Animated test sequence: safety, performance, IP66, EMC and transport](https://ueeshop.ly200-cdn.com/u_file/UPBC/UPBC192/2612/06/photo/b01c1.gif)

## Cell and pack safety: IEC 62133-1

The safety tests are designed around foreseeable abuse, not normal operation. Low-temperature charging is critical for an outdoor hive node: a charger that wakes at −5 °C and pushes current into a cold cell can cause lithium plating in a lithium cell and permanent damage in NiMH.

The pack tests repeat the cell tests with the PCM, tabs and enclosure in place. A pack can pass a cell short-circuit test and fail the pack test because a tab overheats or a PCM trace is too thin.

| Test | Condition | What it catches | Design lesson |
| --- | --- | --- | --- |
| Low-temperature charging | Charge at 0 °C or below | Cold charging damage | NTC inhibit below 0 °C |
| High-temperature charging | Charge at 45 °C | Overcharge and venting | Temperature fold-back |
| Overcharge | High current beyond termination | PCM failure, cell venting | Independent safety timer |
| Forced discharge | Cell driven below 0 V | Reverse polarity damage | Series string protection |
| External short circuit | Low-resistance short | Tab and trace heating | Fuse, thickness, spacing |
| Impact and crush | Mechanical abuse | Internal short | Cell holder and potting |
| Vibration | Transport and wind | Weld fatigue | Tab strain relief |
| Thermal abuse | High temperature exposure | Venting, propagation | Cell spacing and enclosure |

## Performance: IEC 61951-2

Performance testing tells the designer whether the pack will meet the service interval. Rated capacity at 0.2C is the headline, but charge retention and cycle life at partial state of charge are more relevant to a solar hive node.

Ask for capacity at 0.2C and at the actual average discharge current, charge retention after 28 days, cycle life at 50% depth of discharge, and internal resistance at 1 kHz. A cell that wins on nominal capacity can lose on retention.

| Parameter | Test basis | Why it matters | Target for hive node |
| --- | --- | --- | --- |
| Rated capacity | 0.2C discharge | Baseline energy | ≥2.0 Ah for AA |
| High-rate discharge | 1C or 2C | Radio burst sag | Low impedance |
| Charge retention | 28 days at 20 °C | Standby loss | ≥80% for LSD |
| Cycle life | 50% DoD | Service interval | ≥500 cycles |
| Internal resistance | 1 kHz AC | Cold and pulse performance | Matched within 5% |
| Overdischarge | 0.2C to 1.0 V | Deep discharge tolerance | No reversal |
| Storage | 40 °C, 3 months | Warehouse and transport | Capacity recovery ≥90% |

## Ingress and condensation: IP66 and IP67

IP66 is a jet test: dust-tight and protected against powerful water jets. IP67 adds temporary immersion. A hive scale on a stand needs IP66; a node that can sit in a puddle needs IP67. Neither rating addresses internal condensation, which is driven by breathing and temperature cycling.

Test the pack as installed. A bare pack with a shrink sleeve may pass IP67, but the cable gland, vent and connector are the actual weak points. Put the complete node in the chamber, not a dummy enclosure.

| Check | Method | Pass criterion | Common failure |
| --- | --- | --- | --- |
| Dust | IEC 60529 IP6X | No ingress | Gasket compression set |
| Water jet | IPX6, 12.5 mm nozzle | No harmful ingress | Connector seal |
| Immersion | IPX7, 1 m, 30 min | No harmful ingress | Gland threads |
| Condensation cycling | −10 to +40 °C, 90% RH | No water on live parts | Vent blocked |
| Pressure equalisation | 1 kPa ramp | No gasket deformation | Rigid sealed box |
| Salt mist | IEC 60068-2-52 | No terminal corrosion | Mixed metals |

![Animated evidence chain: cell, pack, enclosure, radio and shipment](https://ueeshop.ly200-cdn.com/u_file/UPBC/UPBC192/2612/06/photo/b01c2.gif)

## Environmental and EMC: the node, not just the pack

The node must survive cold, heat, damp heat, temperature cycling and vibration. The radio must meet the regional standard: EN 300 220 for 868 MHz in Europe, FCC Part 15.247 or 15.249 for 915 MHz in the United States, and the corresponding national rules elsewhere.

EMC is a host-level test. A LoRa module with a pre-certified radio can still fail when it is placed next to a switching charger, a load-cell bridge or a long cable. Test the complete node with the pack installed.

| Test | Standard | Condition | What it proves |
| --- | --- | --- | --- |
| Cold | IEC 60068-2-1 | −20 °C, 16 h | Capacity and display |
| Dry heat | IEC 60068-2-2 | +60 °C, 16 h | Cell and enclosure |
| Damp heat | IEC 60068-2-30 | 40 °C, 93% RH, 21 days | Insulation and corrosion |
| Temperature cycling | IEC 60068-2-14 | −20/+60 °C, 5 cycles | Solder and gasket fatigue |
| Vibration | IEC 60068-2-6 | 10–55 Hz, 2 h/axis | Tab and connector retention |
| Radio | EN 300 220 | 868 MHz band | Transmit power and spectrum |
| EMC | EN 301 489-3 | Radiated and conducted | No interference or susceptibility |

## Transport: UN 3496 and A199

UN 3496 is the UN entry for nickel-metal hydride batteries. In sea transport it is a Class 9 entry, and IMDG Special Provision 963 provides relief for small quantities. In air transport, NiMH batteries are normally “not restricted” under IATA Special Provision A199, provided exposed terminals are protected and the device cannot be unintentionally activated.

The common documentation error is to put UN 3496 on an air waybill as if it were a fully regulated Class 9 shipment. A199 is the correct route for air; UN 3496 belongs to the sea mode. The pack datasheet should state both, with the short-circuit and activation controls.

| Mode | Entry | Condition | Documentation |
| --- | --- | --- | --- |
| Sea | UN 3496, Class 9 | IMDG SP 963; <100 kg relief | Dangerous goods note if required |
| Air | A199, not restricted | Terminals protected, no activation | “Not Restricted, A199” on AWB |
| Road | ADR not regulated | Short-circuit protection | Standard commercial invoice |
| Rail | RID not regulated | Short-circuit protection | Standard consignment note |
| Postal | Check carrier | Many carriers accept NiMH | Carrier declaration |

## Production test plan and evidence package

A type test is a design approval, not a production guarantee. Every pack should get an open-circuit voltage and impedance check, a visual inspection of tabs and insulation, and a unique serial number that links to the cell lot and the test record.

Sample-based capacity and ingress tests catch process drift. Keep the evidence package in one folder: cell specification, IEC 62133-1 report, IEC 61951-2 report, IP report, EMC report, transport statement, and the production test log.

| Item | Frequency | Acceptance | Record |
| --- | --- | --- | --- |
| Open-circuit voltage | 100% | 3.6–4.0 V for 3S | Serial-linked CSV |
| Impedance | 100% | Within ±10% of baseline | Serial-linked CSV |
| Capacity | Sample, 1/lot | ≥95% of rated | Test report |
| Charge retention | Sample, quarterly | ≥80% after 28 days | Test report |
| IP66 | Sample, 1/lot | No ingress | Photo and report |
| Label and UID | 100% | Legible, traceable | Production log |
| Evidence package | Per model | Complete and current | Controlled folder |

Series · Solar-Powered Beehive Monitoring Power‹ Previous:  [Selecting NiMH for Beehive Monitors](https://weijiangpower.com/news/selecting-sizing-nimh-packs-solar-beehive-monitors-3s-panel-matching-cold-derating-condensation-charging)Related Reading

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

- Ueeshop (English original, with 15 language links): https://weijiangpower.com/news/testing-certifying-nimh-packs-beehive-monitoring-nodes-iec-62133-1-iec-61951-2-ip66-emc-un-3496
- Blogger full-text mirror: https://weijiangpower-nimh.blogspot.com/2026/12/testing-and-certifying-nimh-packs-for_0883156983.html
- GitHub note (this file): https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH59-B01C.md
- Threads post: https://www.threads.com/@zhuzhaogen08/post/DglDy4bGPso
- Threads reply with this note's GitHub link: https://www.threads.com/@zhuzhaogen08/post/DglG-nGmKLG
- Pinterest pin: https://www.pinterest.com/pin/222224562859167674/
- LinkedIn company page: https://www.linkedin.com/company/weijiang-power
- WhatsApp Channel: https://whatsapp.com/channel/0029Vb9GVbiADTO7kZ926F3e
- Facebook brand page: https://www.facebook.com/61593945272969

Reddit note: a matching post was submitted to r/batteries but Reddit's filter removed it immediately; no public Reddit link is claimed for this paper.
