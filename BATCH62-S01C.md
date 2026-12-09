# Testing and Certifying NiMH Packs for Solar Security Cameras: IEC 62133-1, IEC 61951-2, IEC 62676, IP66, EMC and UN 3496

**Series:** Solar Security Cameras NiMH Power · S01C · C · Test and certification  
**Canonical:** https://weijiangpower.com/news/testing-certifying-nimh-packs-solar-security-cameras-iec-62133-1-iec-61951-2-iec-62676-ip66-emc-un-3496  
**Publisher:** Weijiang Power (Huizhou Shenzhou Super Power Technology)  
**Scope:** NiMH cells and packs. Lithium is mentioned only as a boundary, not as a product claim.

A solar camera pack is tested at three levels: the cell, the pack and the product. The cell has its own safety and performance standards. The pack adds protection, charging, connectors and enclosure. The camera adds imaging, radio, software and the installation instructions that tell the user how to mount the panel. A certificate at one level does not automatically cover the next.

This paper is the test and certification paper in the solar security camera series. It lays out the standards that actually apply, the samples and evidence a test house will ask for, and the failure modes that are specific to a solar camera: reverse current from the panel, hot enclosure, cold charging and a radio that transmits while the pack is near cutoff.


## Key facts at a glance

The exact standard editions and national deviations must be confirmed with the destination market and the test laboratory. The table below is a planning matrix, not a substitute for a scope review.

- Cell safety: IEC 62133-1 is the nickel-system safety standard for portable sealed cells and batteries.
- Cell performance: IEC 61951-2 covers designation, dimensions, discharge, charge retention, storage and endurance for NiMH cells.
- Video surveillance: IEC 62676-1-1 and IEC 62676-2-1 define video surveillance system requirements and IP interoperability; they do not replace the camera's safety standard.
- Product safety: IEC 62368-1 is the usual audio/video and IT equipment safety standard for the camera and its power supply.
- Ingress: IEC 60529 defines IP66 and IP67; the camera's mounting and cable gland often decide the result more than the pack.
- EMC and radio: EN 301 489-1/-17, EN 300 328 or EN 301 893, and EN 62311 are typical for a Wi-Fi or 4G camera in the EU.
- Transport: NiMH batteries are UN 3496; IATA Special Provision A199 applies to air transport when the cells are prepared to prevent short circuit and dangerous heat.
- Pack-level evidence: the test house will want the cell certificate, the pack BMS schematic, the charger specification and the enclosure drawing, not just a sample.


## The cell, the pack and the camera are three different scopes

A cell certificate proves that the cell design passed the cell tests. It does not prove that the pack is safe, because the pack adds series connections, a protection board, a connector, a housing and a charger. A pack certificate proves the pack design, but it does not prove that the camera's firmware respects the pack's limits or that the solar panel can back-feed the pack.

The camera certificate proves the product, but it usually relies on the pack's own evidence for the battery. The test house will ask for the cell specification, the pack assembly drawing, the protection board schematic, the charger current and voltage, and the thermal test data. A missing document at this stage is more expensive than a failed test, because it stops the project while the supplier rebuilds the file.

The practical plan is to build the evidence chain from the cell up. Start with a cell that has a current IEC 62133-1 certificate and IEC 61951-2 data. Then design the pack so the protection board, wiring and housing are documented. Then test the camera with the pack in the worst-case thermal and radio states. Each level should reference the one below it.


| Level | Main standards | Evidence | Owner |
| --- | --- | --- | --- |
| Cell | IEC 62133-1, IEC 61951-2 | Cell certificate, test report, datasheet | Cell maker |
| Pack | IEC 62133-1, UN 3496 | Pack test report, BMS schematic, assembly drawing | Pack maker |
| Camera | IEC 62368-1, IEC 62676, EMC | Product safety, EMC, radio, IP reports | Camera maker |
| System | Installation and thermal | Field trial, thermal log, fault tree | Brand owner |



## IEC 62133-1: what the pack test actually stresses

IEC 62133-1 covers mechanical, thermal and electrical abuse of nickel-system cells and batteries. The exact test list depends on the edition and the cell type, but the themes are consistent: external short circuit, impact, drop, thermal abuse, overcharge, forced discharge and, for batteries, protection against reverse polarity and abnormal charging.

For a solar camera pack, the most relevant tests are overcharge, external short circuit and thermal abuse. Overcharge is relevant because the solar panel can continue to supply current after the charger has terminated. External short circuit is relevant because the camera cable and connector are exposed to water and vibration. Thermal abuse is relevant because the black enclosure can reach high temperature in summer.

The pack should be tested with its production protection board, not a laboratory substitute. The test house needs to see the actual FET, fuse, thermistor and firmware behaviour. If the protection board is potted, provide X-rays or a cross-section. If the firmware controls the charge FET, provide the source code or a functional description and the worst-case state machine.


| Test theme | Typical abuse | Camera-specific concern | Design response |
| --- | --- | --- | --- |
| External short circuit | Output terminals shorted | Water in the connector | Fused output and sealed connector |
| Overcharge | Continued charge after full | Solar panel cannot be switched off | Independent charge FET and timer |
| Forced discharge | Cell driven below 0 V | Pack imbalance | Low-voltage cutoff and balancing |
| Thermal abuse | High ambient | Black enclosure in summer | Thermal barrier and vent |
| Drop and impact | Installation drop | Heavy pack in a plastic housing | Cell retention and potting |



## IEC 61951-2: performance data that the camera team should request

IEC 61951-2 defines the electrical and mechanical tests for NiMH cells: discharge at 20 °C and 0 °C, charge retention, storage, cycle endurance and charge acceptance at high temperature. The camera team does not need every raw data point, but it does need the discharge curve at the actual load, the capacity retention after storage, and the cycle life at the expected depth of discharge.

The datasheet capacity is usually measured at 0.2C to 1.0 V per cell at 20 °C. The camera may discharge at 0.05C to 0.2C, which gives a slightly higher capacity, or at 0.5C, which gives a lower capacity. The end-of-discharge voltage also matters: a camera that cuts off at 1.0 V per cell leaves more energy unused than one that cuts off at 1.1 V per cell.

The charge-retention test is important for a solar camera that may sit in a warehouse for months before installation. A low-self-discharge cell retains most of its charge after 12 months; a standard cell may lose 20–30%. The camera's first-installation procedure should include a full charge before the panel is connected, especially if the pack has been stored for a long time.


| Data item | Test condition | What to ask for | Why |
| --- | --- | --- | --- |
| Discharge at 20 °C | 0.2C to 1.0 V | Curve, not just capacity | Matches camera load |
| Discharge at 0 °C | 0.2C to 1.0 V | Capacity and curve | Cold installation |
| Charge retention | 28 days or 12 months | Retained capacity | Warehouse and shelf life |
| Cycle endurance | IEC profile | Capacity at 500 cycles | Daily cycling |
| Storage | 20 °C and 45 °C | Recovery capacity | Hot warehouse |
| High-temp charge | +55 °C | Acceptance | Roof installation |



## IEC 62676 and the camera-level tests

IEC 62676 is the video surveillance system standard. IEC 62676-1-1 covers system requirements, and IEC 62676-2-1 covers IP interoperability. These are not battery tests, but they matter because the camera's recording and streaming behaviour sets the load profile. A camera that claims 4K but drops to 1080p on battery may pass the image test and still fail the energy budget.

The camera-level test plan should include a 72-hour run with the production pack, the production panel and the worst-case radio condition. The test should log pack voltage, current, temperature and event count. A lab bench test at 25 °C with a bench supply will not reveal the cold-morning voltage sag or the hot-afternoon charge termination.

The test should also cover the low-voltage shutdown and recovery. If the pack cuts off at 10.0 V and the camera restarts at 11.0 V, the system may oscillate when the panel is weak. A proper hysteresis and a low-power sleep mode are part of the product design, not just the battery protection.


| Camera test | Condition | Pass criterion | Evidence |
| --- | --- | --- | --- |
| 72-hour run | Production pack and panel | No unexpected shutdown | Voltage/current log |
| Cold morning | −10 °C | Camera starts and records | Cold chamber log |
| Hot afternoon | +55 °C enclosure | Charge terminates safely | Temperature log |
| Weak 4G | RSRP −110 dBm | Upload completes or retries | Radio log |
| Low-voltage recovery | Pack at cutoff | No oscillation | Hysteresis test |



## IP66, condensation and the cable gland

IP66 is dust-tight and protected against powerful water jets. It is not a guarantee against condensation. A sealed camera that heats during the day and cools at night can pull moisture through a cable gland or a poor gasket and condense it on the pack. The result is corrosion, leakage current and eventually a short circuit.

The pack enclosure should be tested as installed, with the cable gland, the connector and the antenna in place. A bare pack in a chamber is not enough. The test should include thermal cycling between −10 °C and +55 °C with humidity, followed by an insulation resistance check. A breathable membrane can equalise pressure without letting liquid water in.

The connector is often the weakest point. A USB-C or M8 connector that is rated IP67 on its own may not be IP66 when mated with a cable that is not rated the same. The production test should include a water spray on the mated connector, not just the bare receptacle.


| Ingress path | Risk | Test | Mitigation |
| --- | --- | --- | --- |
| Cable gland | Water tracking | IP66 jet on mated cable | Gland torque and seal |
| USB-C port | Pooling water | IP66 with cover closed | Drain path and gasket |
| Antenna base | Capillary ingress | Thermal cycling | Sealed base and O-ring |
| Housing joint | Gasket compression | Pressure and spray | Torque-controlled screws |
| Breathable vent | Liquid water | Jet from all directions | ePTFE membrane |



## EMC, radio and RF exposure

A camera with a Wi-Fi or 4G radio must meet the EMC and radio spectrum requirements of the destination market. In the EU, EN 301 489-1 and EN 301 489-17 cover EMC for radio equipment, EN 300 328 covers 2.4 GHz wideband transmission, EN 301 893 covers 5 GHz, and EN 62311 covers RF exposure. A 4G camera adds the LTE bands and the applicable SAR or exposure assessment.

The battery pack is part of the EMC environment. The protection board, the charger and the cable can radiate or conduct noise. A pack with a long unshielded cable can act as an antenna and fail the radiated emissions test even if the camera alone passed. The test should be run with the production cable length and routing.

The radio also creates a battery test condition. Transmit bursts can drop the pack voltage, and the camera may reset or reduce power. The EMC test should be combined with a battery voltage log so that a reset is not misdiagnosed as an EMC failure. If the reset disappears with a bench supply, the pack or cable is the cause.


| Test | Scope | Typical standard | Battery interaction |
| --- | --- | --- | --- |
| Radiated emissions | Camera and pack | EN 55032 / CISPR 32 | Cable and protection board |
| Radiated immunity | Camera and pack | EN 55035 / IEC 61000-4-3 | Reset during transmit |
| ESD | Enclosure and connector | IEC 61000-4-2 | Protection board survival |
| 2.4 GHz radio | Wi-Fi module | EN 300 328 | Transmit current |
| 5 GHz radio | Wi-Fi module | EN 301 893 | Transmit current |
| RF exposure | Antenna and user | EN 62311 | Mounting distance |



## UN 3496 and air transport of NiMH packs

Nickel-metal hydride batteries are classified under UN 3496 for transport. They are not lithium batteries and do not use UN 38.3, but they still need to be prepared so that the terminals cannot short and the pack cannot activate during transport. IATA Special Provision A199 provides relief for NiMH batteries and battery-powered equipment that do not have a dangerous evolution of heat, provided the short-circuit and activation risks are controlled.

The practical requirements are simple: insulate the terminals, pack the batteries so they cannot move, protect the connector, and declare the correct UN number and packing instruction. A pack with a built-in protection board still needs terminal protection, because the board does not protect the external connector from a short.

The test house or freight forwarder will ask for a UN 3496 test summary or the applicable transport document. The pack maker should provide the cell specification, the pack rating, the Wh or Ah content, and the safety data sheet. A pack that is shipped as part of the camera may fall under a different packing instruction than a spare pack, so the shipment configuration must be stated.


| Transport item | Requirement | Evidence |
| --- | --- | --- |
| UN number | UN 3496 | Shipping paper |
| Terminal protection | Insulated or recessed | Photo and drawing |
| Packaging | No movement, no activation | Drop and vibration test |
| State of charge | Manufacturer recommendation | SOP |
| Documentation | Safety data sheet and test summary | Supplier file |
| Air transport | IATA A199 conditions | Forwarder checklist |



## A certification plan that fits a product schedule

The certification plan should start before the mechanical design is frozen. The cell choice sets the safety evidence, the pack shape sets the drop and thermal tests, and the enclosure sets the IP and EMC tests. If the plan starts after the tooling is cut, every change is a new tool.

A realistic sequence is: cell selection and certificate review, pack prototype and pre-scan, camera integration and 72-hour run, then formal safety, EMC, radio and IP tests. The pre-scan is not a substitute for the formal test, but it catches the expensive problems early. A pre-scan of radiated emissions and a thermal chamber run are the two highest-value early tests.

The final dossier should include the cell certificate, the pack test report, the BMS schematic, the charger specification, the enclosure drawing, the IP report, the EMC and radio reports, the UN 3496 documents and the installation manual. A customer audit will ask for the same file, so build it once and keep it current.


| Phase | Activity | Output | Gate |
| --- | --- | --- | --- |
| Concept | Cell certificate review | Approved cell list | Cell has IEC 62133-1 |
| Prototype | Pack pre-scan | Thermal and EMC data | No critical hotspot |
| Integration | 72-hour camera run | Voltage/current log | No unexpected shutdown |
| Formal | Safety and EMC tests | Reports | All clauses pass |
| Production | Routine test | 100% hi-pot and OCV | Traceability |
| Shipment | UN 3496 documents | Shipping file | Forwarder accepts |

## Syndication and live links

- Canonical Ueeshop article: https://weijiangpower.com/news/testing-certifying-nimh-packs-solar-security-cameras-iec-62133-1-iec-61951-2-iec-62676-ip66-emc-un-3496
- GitHub note: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH62-S01C.md
- Series index: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH62-INDEX.md
- LinkedIn company page: https://www.linkedin.com/company/weijiang-power
- Facebook brand page: https://www.facebook.com/profile.php?id=61593945272969
- WhatsApp channel: https://whatsapp.com/channel/0029Vb9GVbiADTO7kZ926F3e

All capacities and runtimes are design values. Verify the actual load profile, solar yield, charge termination and enclosure temperature before production.

