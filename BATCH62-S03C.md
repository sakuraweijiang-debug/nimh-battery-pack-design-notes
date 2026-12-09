# Testing and Certifying NiMH Packs for Solar Access Control: IEC 62133-1, IEC 61951-2, IEC 60839-11-1, IP65, EMC and UN 3496

**Series:** Solar Access Control NiMH Power · S03C · C · Test and certification  
**Canonical:** https://weijiangpower.com/news/testing-certifying-nimh-packs-solar-access-control-iec-62133-1-iec-61951-2-iec-60839-11-1-ip65-emc-un-3496  
**Publisher:** Weijiang Power (Huizhou Shenzhou Super Power Technology)  
**Scope:** NiMH cells and packs. Lithium is mentioned only as a boundary, not as a product claim.

Access control is a security system, and its battery is part of the security function. If the pack fails, the door may fail open, the reader may stop authenticating, or the controller may lose its audit log. The test plan must therefore cover the pack, the controller and the system behaviour when the battery is low, cold or disconnected.

This paper is the test and certification paper in the solar access-control series. It maps the standards that apply to the system, the pack and the installation, and it explains the evidence a test house or a security consultant will ask for.


## Key facts at a glance

The exact editions, national deviations and scope boundaries must be confirmed with the destination market and the test laboratory. The matrix is a planning tool, not a legal opinion.

- System standard: IEC 60839-11-1:2013 specifies minimum functionality, performance and test methods for electronic access control systems and components.
- Environmental and EMC: IEC 62599-1 and IEC 62599-2 provide environmental and EMC test methods for alarm and security systems.
- Product safety: IEC 62368-1 is the usual safety standard for the controller, intercom and power supply.
- Cell safety: IEC 62133-1 for nickel systems; IEC 61951-2 for NiMH performance.
- Ingress: IEC 60529 defines IP65; the pedestal's cable glands and gaskets decide the result.
- RFID and radio: EN 300 330 for low-frequency/13.56 MHz RFID, EN 300 328 for 2.4 GHz, EN 301 489 for EMC.
- Transport: NiMH is UN 3496; IATA A199 applies to air transport with terminal protection.
- System evidence: access logs, low-battery behaviour and fail-safe/fail-secure mode must be tested, not just the cell.


## System standards and component standards are different scopes

IEC 60839-11-1 defines the functionality and performance of an electronic access control system. It covers the access point interface, identification, logging, duress signalling, overriding, self-protection and communication. It does not cover the lock actuator itself; that is covered by other standards. The battery is part of the power supply and must be assessed as part of the system.

A pack certificate does not prove that the access control system meets IEC 60839-11-1. The system test must show that a valid card opens the door, an invalid card is rejected, the event is logged and the door remains secure when the battery is low. The pack's low-voltage disconnect must be coordinated with the controller's behaviour.

The test house will ask for the system architecture, the access point diagram, the reader and lock specifications, the controller firmware version and the battery specification. A missing interface document is a common reason for a test delay.


| Level | Standard | Scope | Evidence |
| --- | --- | --- | --- |
| System | IEC 60839-11-1 | Access control functions | System test report |
| Environment | IEC 62599-1 | Temperature, humidity, vibration | Environmental report |
| EMC | IEC 62599-2 | Immunity | EMC report |
| Product safety | IEC 62368-1 | Controller and power | Safety report |
| Pack | IEC 62133-1, IEC 61951-2 | Cell and pack | Pack report |



## IEC 60839-11-1: functions that depend on the battery

The standard defines security grades and the functions associated with each grade. A higher grade may require additional authentication, tamper detection, duress signalling and audit logging. Each of those functions depends on the controller staying alive, which depends on the battery.

The battery test should cover the low-battery state, the battery-disconnected state and the battery-recovery state. The controller should log a low-battery event before it shuts down, and it should not lose the access log when the pack is disconnected. A controller with a volatile log and no supercapacitor will fail this test.

The fail-safe/fail-secure behaviour must also be tested. A fail-safe strike releases when power is lost; a fail-secure lock stays locked. The site's life-safety plan decides which is acceptable. The battery pack cannot make that decision, but it must support the chosen behaviour for the specified autonomy.


| Function | Battery dependency | Test | Pass criterion |
| --- | --- | --- | --- |
| Card authentication | Controller alive | Low battery | Valid card accepted |
| Audit log | Non-volatile memory | Power loss | Log preserved |
| Duress signal | Radio and controller | Low battery | Signal sent |
| Fail-safe release | Strike power | Power loss | Door releases |
| Fail-secure lock | Lock power | Power loss | Door stays locked |
| Tamper detection | Controller alive | Case open | Alarm logged |



## IEC 62599-1 and IEC 62599-2: environmental and EMC

IEC 62599-1 defines environmental test methods for alarm and security systems. It covers temperature, humidity, vibration, shock and corrosion. An outdoor pedestal should be tested at the upper and lower temperature limits, with humidity and thermal cycling, and with the production gasket and cable glands.

IEC 62599-2 defines EMC immunity requirements for alarm and security systems. The pedestal must not false-alarm, lose a card read or reset when a radio, a motor or an ESD event occurs. The battery cable and the reader cable are part of the antenna system, so the test should use the production cable length and routing.

The EMC test should be combined with a battery voltage log. If the controller resets during an immunity test, the cause may be a voltage sag rather than an EMC failure. A bulk capacitor at the controller input and a short, twisted battery cable are the usual fixes.


| Test | Standard | Scope | Battery interaction |
| --- | --- | --- | --- |
| Temperature | IEC 62599-1 | −20 to +55 °C | Capacity and charge |
| Humidity | IEC 62599-1 | Damp heat | Condensation |
| Vibration | IEC 62599-1 | Transport and door slam | Pack retention |
| Immunity | IEC 62599-2 | RF, ESD, surge | Reset and false read |
| Emissions | EN 55032 | Radiated and conducted | Cable routing |



## IEC 62368-1 and the power architecture

IEC 62368-1 is the safety standard for audio/video, information and communication technology equipment. It covers the controller, the intercom, the power supply and the battery charging circuit. The standard uses a hazard-based approach: energy sources, safeguards and compliance criteria.

The battery pack is an energy source. The test house will ask for the pack's maximum voltage, short-circuit current, protection board rating and thermal behaviour. A pack with a 5 A protection board and a 2 A strike is a different hazard than a pack with a 30 A board and a 15 A motor. The enclosure and the connector must be rated for the fault current.

The charger is also part of the safety assessment. A charger that can overcharge the pack, or a solar controller that can back-feed the pack, is a single fault that must be considered. The pack should have an independent protection board, and the charger should have a temperature limit.


| Hazard | Source | Safeguard | Evidence |
| --- | --- | --- | --- |
| Electric shock | Battery voltage | Insulation and enclosure | Hi-pot |
| Energy | Short-circuit current | Fuse and protection FET | Fault test |
| Thermal | Overcharge | Temperature and timer | Thermal test |
| Fire | Cell abuse | Cell certificate and pack design | IEC 62133-1 |
| Mechanical | Heavy pack | Retention and enclosure | Drop test |



## IP65, condensation and the pedestal housing

IP65 is dust-tight and protected against water jets. It is not a guarantee against condensation. A pedestal that heats in the sun and cools at night can pull moisture through the cable glands and condense it on the pack. The result is corrosion, leakage current and a short circuit.

The IP test should be run with the production gasket, cable glands, connector and antenna. A bare pack in a chamber is not enough. The test should include a thermal cycling sequence and an insulation resistance check after the spray. A breathable membrane can equalise pressure without letting liquid water in.

The housing should have a drain path at the lowest point and a drip loop on the cables. The pack should be mounted above the drain, not in the water path. The gasket should be compressed by a torque-controlled screw, not by a snap fit.


| Ingress path | Risk | Test | Mitigation |
| --- | --- | --- | --- |
| Cable gland | Water tracking | IP65 jet | Correct torque |
| Housing joint | Gasket compression | Spray | Torque screws |
| Connector | Pooling | Spray with cap | Drain path |
| Antenna | Capillary | Thermal cycling | O-ring |
| Vent | Liquid water | Jet | ePTFE membrane |



## RFID, radio and EMC

A 13.56 MHz RFID reader must meet EN 300 330 for the radio spectrum and EN 301 489-1/-3 for EMC. A 2.4 GHz Wi-Fi or Bluetooth module must meet EN 300 328 and EN 301 489-1/-17. A 4G module adds the LTE bands and the applicable RF exposure assessment.

The battery pack can affect the RFID field. A large metal pack or a close-mounted battery can detune the reader antenna and reduce the read range. The antenna should be placed away from the pack, and the pack should not be used as a ground plane. The test should measure the read range with the production pack and housing.

The radio and the reader should be tested together. A card read during a Wi-Fi transmit burst can fail if the pack voltage sags or the ground is noisy. The test should log the read success rate during simultaneous radio activity.


| Test | Standard | Scope | Battery interaction |
| --- | --- | --- | --- |
| RFID 13.56 MHz | EN 300 330 | Field strength and range | Antenna detuning |
| Wi-Fi 2.4 GHz | EN 300 328 | Transmit power | Current pulse |
| EMC | EN 301 489 | Immunity and emissions | Cable routing |
| RF exposure | EN 62311 | Distance | Mounting |
| ESD | IEC 61000-4-2 | Touch points | Protection board |



## UN 3496 and shipment

NiMH batteries are UN 3496. The pack must be shipped with terminal protection, secure packaging and the correct documents. A 20S 12 Ah pack is a large battery; the freight forwarder will ask for the UN number, the packing instruction and the safety data sheet.

The pack should be shipped at a partial state of charge, with the connector capped. The packaging should prevent movement and protect the pack from impact. A wooden crate with foam is common for a heavy pack; a cardboard box is not enough.

The transport test should include a drop and a vibration check. A pack that passes the electrical tests but fails the drop test can still leak or short in transit. The pack maker should provide a transport report and a packing drawing.


| Transport item | Requirement | Evidence |
| --- | --- | --- |
| UN number | UN 3496 | Shipping paper |
| Packing instruction | Applicable to the pack size | Forwarder confirmation |
| Terminal protection | Insulated | Photo |
| State of charge | Partial | SOP |
| Drop and vibration | No damage | Test report |
| Documentation | SDS and test summary | Supplier file |



## A certification plan for an access-control product

The certification plan should start with the system standard, then the environmental and EMC tests, then the product safety and the pack. A pedestal is a system; a pack certificate alone does not make the product secure or safe.

A realistic sequence is: system requirements and risk assessment, prototype and pre-scan, environmental and EMC tests, product safety, pack safety and transport. The pre-scan should include a low-battery functional test and a strike inrush test, because those are the two failures that are most often missed.

The final dossier should include the system architecture, the access point diagram, the reader and lock specifications, the controller firmware version, the battery specification, the pack test report, the environmental and EMC reports, the IP report and the UN 3496 documents.


| Phase | Activity | Output | Gate |
| --- | --- | --- | --- |
| Concept | System requirements | Access point diagram | Scope confirmed |
| Design | Risk assessment | Hazard and security functions | IEC 60839-11-1 |
| Prototype | Pre-scan | Low-battery and EMC data | No critical issue |
| Formal | System and pack tests | Reports | All clauses pass |
| Production | Routine test | Hi-pot and function | Traceability |
| Shipment | UN 3496 file | Transport documents | Forwarder accepts |

## Syndication and live links

- Canonical Ueeshop article: https://weijiangpower.com/news/testing-certifying-nimh-packs-solar-access-control-iec-62133-1-iec-61951-2-iec-60839-11-1-ip65-emc-un-3496
- GitHub note: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH62-S03C.md
- Series index: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH62-INDEX.md
- LinkedIn company page: https://www.linkedin.com/company/weijiang-power
- Facebook brand page: https://www.facebook.com/profile.php?id=61593945272969
- WhatsApp channel: https://whatsapp.com/channel/0029Vb9GVbiADTO7kZ926F3e

All capacities and runtimes are design values. Verify the actual load profile, solar yield, charge termination and enclosure temperature before production.

