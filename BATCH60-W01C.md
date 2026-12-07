# Testing and Certifying NiMH Packs for Trail Cameras

**Series:** Solar Trail Camera NiMH Power · W01C  
**Canonical:** https://weijiangpower.com/news/testing-certifying-nimh-packs-trail-cameras-iec-62133-1-iec-61951-2-ip66-emc-vibration-un-3496  
**Publisher:** Weijiang Power (Huizhou Shenzhou Super Power Technology)  
**Scope:** NiMH cells and packs; lithium is mentioned only as an honest boundary, not as a product claim.

A trail-camera pack is sold into a product that will be strapped to a tree, opened by a hunter or researcher, and forgotten for a season. The evidence package has to prove more than cell capacity: it has to show that the pack survives charging at low temperature, vibration from transport and wind, humid housings, radio interference and air shipment.

This paper separates the evidence layers that are often mixed together in a supplier datasheet. IEC 62133-1 is safety, IEC 61951-2 is performance, IEC 60529 is ingress, EN 55032/55035 and the radio standards are EMC, and UN 3496/A199 is transport. A pack can pass one and fail another.


## Key facts at a glance

These are the design values that decide the pack; they are typical figures, not catalogue maxima.

- IEC 62133-1 is the safety baseline. It covers nickel cells and batteries, including charging at low and high temperature, overcharge, forced discharge, external short circuit, impact, vibration, crush, thermal abuse and drop.
- IEC 61951-2 is performance, not safety. It defines rated capacity, high-rate discharge, charge retention, cycle life and internal resistance for NiMH cells.
- IP66 is not a battery test. It is an enclosure test to IEC 60529; the pack must be tested as installed, with glands, vents and connectors in place.
- EMC is a system test. EN 55032/55035 and the radio standards apply to the camera, not to a bare pack. A pre-certified module can still fail when it sits next to a switching charger or a long IR LED cable.
- UN 3496 is the sea-transport entry. For air, NiMH batteries are normally “not restricted” under IATA Special Provision A199 when short circuit and unintentional activation are prevented.
- Production evidence is part of certification. A type test on three samples does not prove a thousand packs; 100% open-circuit voltage, impedance and traceability do.


## What “certified” means for a trail-camera pack

A supplier may say a pack is “IEC 62133 certified” when only the cell has a certificate. That is not the same as a pack certificate. The cell certificate covers the cell design; the pack certificate covers the assembled pack, including tabs, welds, PCM, insulation and enclosure.

Build an evidence matrix before asking for quotes. It forces the supplier to state which layer each report covers and prevents a cell report from being presented as a system approval.


| Evidence layer | Standard | Applies to | Output |
| --- | --- | --- | --- |
| Cell safety | IEC 62133-1 | Cell | CB report or accredited test report |
| Pack safety | IEC 62133-1 | Assembled pack | Pack test report |
| Performance | IEC 61951-2 | Cell | Capacity, retention, cycle life |
| Ingress | IEC 60529 | Enclosure as installed | IP66 or IP67 report |
| Environmental | IEC 60068-2 series | Camera and pack | Cold, heat, damp heat, vibration |
| EMC and radio | EN 55032/55035, radio standard | Camera with pack | EMC and radio test report |
| Transport | UN 3496 / A199 | Pack or equipment | Shipping statement |



## Cell and pack safety: IEC 62133-1

The safety tests are designed around foreseeable abuse, not normal operation. Low-temperature charging is critical for an outdoor camera: a charger that wakes at −5 °C and pushes current into a cold cell can cause permanent damage in NiMH and unacceptable voltage behaviour in the camera.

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

Performance testing tells the designer whether the pack will meet the service interval. Rated capacity at 0.2C is the headline, but charge retention and cycle life at partial state of charge are more relevant to a solar trail camera.

Ask for capacity at 0.2C and at the actual average discharge current, charge retention after 28 days, cycle life at 50% depth of discharge, and internal resistance at 1 kHz. A cell that wins on nominal capacity can lose on retention.


| Parameter | Test basis | Why it matters | Target for trail camera |
| --- | --- | --- | --- |
| Rated capacity | 0.2C discharge | Baseline energy | ≥2.5 Ah for AA |
| High-rate discharge | 1C or 2C | IR flash sag | Low impedance |
| Charge retention | 28 days at 20 °C | Standby loss | ≥80% for LSD |
| Cycle life | 50% DoD | Service interval | ≥500 cycles |
| Internal resistance | 1 kHz AC | Cold and pulse performance | Matched within 5% |
| Overdischarge | 0.2C to 1.0 V | Deep discharge tolerance | No reversal |
| Storage | 40 °C, 3 months | Warehouse and transport | Capacity recovery ≥90% |



## Ingress and condensation: IP66 and IP67

IP66 is a jet test: dust-tight and protected against powerful water jets. IP67 adds temporary immersion. A tree-mounted camera needs IP66; a camera that can sit in a puddle needs IP67. Neither rating addresses internal condensation, which is driven by breathing and temperature cycling.

Test the pack as installed. A bare pack with a shrink sleeve may pass IP67, but the cable gland, vent and connector are the actual weak points. Put the complete camera in the chamber, not a dummy enclosure.


| Check | Method | Pass criterion | Common failure |
| --- | --- | --- | --- |
| Dust | IEC 60529 IP6X | No ingress | Gasket compression set |
| Water jet | IPX6, 12.5 mm nozzle | No harmful ingress | Connector seal |
| Immersion | IPX7, 1 m, 30 min | No harmful ingress | Gland threads |
| Condensation cycling | −10 to +40 °C, 90% RH | No water on live parts | Vent blocked |
| Pressure equalisation | 1 kPa ramp | No gasket deformation | Rigid sealed box |
| Salt mist | IEC 60068-2-52 | No terminal corrosion | Mixed metals |



## Environmental: cold, heat, damp heat and vibration

The camera must survive cold, heat, damp heat, temperature cycling and vibration. The pack is part of that system: a cold soak that passes at the cell level can fail at the camera level if the low-voltage cutoff trips during an IR flash.

Vibration is not only a transport issue. A camera strapped to a tree in wind sees continuous small movement, and a camera on an ATV or a fence post sees shock. Test the pack with the actual spring contacts, battery door and cable in place.


| Test | Standard | Condition | What it proves |
| --- | --- | --- | --- |
| Cold | IEC 60068-2-1 | −20 °C, 16 h | Capacity and IR flash |
| Dry heat | IEC 60068-2-2 | +60 °C, 16 h | Cell and enclosure |
| Damp heat | IEC 60068-2-30 | 40 °C, 93% RH, 21 days | Insulation and corrosion |
| Temperature cycling | IEC 60068-2-14 | −20/+60 °C, 5 cycles | Solder and gasket fatigue |
| Vibration | IEC 60068-2-6 | 10–55 Hz, 2 h/axis | Tab and connector retention |
| Shock | IEC 60068-2-27 | 500 m/s², 11 ms | Battery door and contacts |
| Free fall | IEC 60068-2-31 | 1 m, 6 faces | Pack retention |



## EMC and radio: the camera, not just the pack

The camera must meet the regional EMC and radio rules. A 2.4 GHz Wi-Fi/Bluetooth model uses EN 300 328 and EN 301 489-1/-17 in Europe; a cellular model uses the applicable LTE band and EN 301 489-1/-52. In the United States, FCC Part 15 covers unintentional and intentional radiators, with Part 22/24/27 for cellular.

EMC is a host-level test. A pre-certified radio module can still fail when it is placed next to a switching charger, a long IR LED cable or a PIR front-end. Test the complete camera with the pack installed and the IR flash active.


| Test | Standard | Condition | What it proves |
| --- | --- | --- | --- |
| Emissions | EN 55032 Class B | Radiated and conducted | No interference to nearby receivers |
| Immunity | EN 55035 | ESD, surge, RF fields | No reset or corrupted files |
| 2.4 GHz radio | EN 300 328 | Wi-Fi/Bluetooth band | Power, spectrum, duty cycle |
| Radio EMC | EN 301 489-1/-17 | 2.4 GHz host | No interference or susceptibility |
| Cellular radio | EN 301 489-1/-52 | LTE bands | Transmit and immunity |
| FCC | Part 15 B / 15.247 | US market | Unintentional and intentional radiator |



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
| Open-circuit voltage | 100% | 7.2–8.0 V for 6S | Serial-linked CSV |
| Impedance | 100% | Within ±10% of baseline | Serial-linked CSV |
| Capacity | Sample, 1/lot | ≥95% of rated | Test report |
| Charge retention | Sample, quarterly | ≥80% after 28 days | Test report |
| IP66 | Sample, 1/lot | No ingress | Photo and report |
| Label and UID | 100% | Legible, traceable | Production log |
| Evidence package | Per model | Complete and current | Controlled folder |

## Syndication and live links

- Canonical Ueeshop article: https://weijiangpower.com/news/testing-certifying-nimh-packs-trail-cameras-iec-62133-1-iec-61951-2-ip66-emc-vibration-un-3496
- GitHub note: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH60-W01C.md
- Blogger: pending
- LinkedIn company page: https://www.linkedin.com/company/weijiang-power
- Facebook brand page: https://www.facebook.com/61593945272969
- WhatsApp channel: https://whatsapp.com/channel/0029Vb9GVbiADTO7kZ926F3e
- Pinterest board: NiMH Battery Design Notes
- Reddit: pending
- Full series index: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH60-INDEX.md

All capacities are design values. Verify the actual camera load profile, charge temperature and enclosure ingress before production.

