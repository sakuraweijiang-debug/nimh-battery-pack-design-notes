# Testing and Certifying NiMH Packs for Solar Gate Openers: IEC 62133-1, IEC 61951-2, IEC 60335-2-103, EN 12453, UL 325 and UN 3496

**Series:** Solar Gate Openers NiMH Power · S02C · C · Test and certification  
**Canonical:** https://weijiangpower.com/news/testing-certifying-nimh-packs-solar-gate-openers-iec-62133-1-iec-61951-2-iec-60335-2-103-en-12453-ul-325-un-3496  
**Publisher:** Weijiang Power (Huizhou Shenzhou Super Power Technology)  
**Scope:** NiMH cells and packs. Lithium is mentioned only as a boundary, not as a product claim.

A gate opener is a safety product before it is a battery product. The battery must not only store energy; it must fail in a way that leaves the gate safe, and it must keep the entrapment protection alive long enough to stop or reverse the gate. That is why the test plan starts with the operator standards, not with the cell datasheet.

This paper is the test and certification paper in the solar gate opener series. It maps the standards that apply to the operator, the pack and the installation, and it explains the evidence a test house, a notified body or a North American authority will ask for.


## Key facts at a glance

The exact editions, national deviations and scope boundaries must be confirmed with the destination market and the test laboratory. The matrix below is a planning tool, not a legal opinion.

- Operator safety: IEC 60335-2-103:2023 covers electric drives for gates, doors and windows, including DC and battery-operated drives.
- Installation safety: EN 12453:2017+A1:2021 covers safety in use of power-operated doors and gates; EN 12604:2017 covers mechanical aspects.
- North America: UL 325 covers door, drapery, gate, louver and window operators and systems.
- Safety devices: EN 12978:2003+A1:2009 covers safety devices for power-operated doors and gates.
- Cell safety: IEC 62133-1 for nickel systems; IEC 61951-2 for NiMH performance.
- EMC: EN 55032 / EN 55035 or the applicable generic standard; the operator's radio and control board are part of the test.
- Transport: NiMH is UN 3496; IATA A199 applies to air transport with terminal protection and no dangerous heat.
- Pack evidence: cell certificate, BMS schematic, charger specification, thermal test, IP test and installation manual.


## The operator standards define the safety functions

IEC 60335-2-103:2023 is the product safety standard for electric drives for gates, doors and windows. It covers the electrical and thermal safety of the drive, the battery-operated drive, the enclosure and the instructions. It also covers the hazards associated with the movement of the driven part, but the installation safety requirements are supplemented by EN 12453 and EN 12604 in Europe.

EN 12453:2017+A1:2021 is the safety-in-use standard for power-operated doors and gates. It defines the risk assessment, the safety distances, the force limits and the verification methods. EN 12604:2017 covers the mechanical aspects of the gate and the operator, including the strength, the guide rails and the fixing points.

The battery pack is part of the drive's power system. The test house will ask how the pack behaves when the operator reverses, when the motor stalls, when the lock is energized and when the battery is at end of discharge. The pack must not disable the safety functions before the operator reaches a safe state.


| Standard | Scope | Battery interaction | Evidence |
| --- | --- | --- | --- |
| IEC 60335-2-103:2023 | Drive safety | Battery and charger | Safety report |
| EN 12453:2017+A1:2021 | Safety in use | Force and reverse | Test report |
| EN 12604:2017 | Mechanical | Gate and operator | Design file |
| EN 12978:2003+A1:2009 | Safety devices | Photo eyes and edges | Device certificate |
| UL 325 | North America operators | Entrapment protection | UL report |



## UL 325 and the North American entrapment rules

UL 325 is the North American standard for door, drapery, gate, louver and window operators and systems. It defines the classes of operation, the entrapment protection requirements and the test methods. A residential gate operator typically needs a primary entrapment protection device and a secondary means, depending on the class and the installation.

The battery pack affects the UL 325 test in two ways. First, the operator must complete its safety function when the battery is at the low end of its operating range. Second, the charging system must not create a hazard when the battery is fully charged or when the charger fails. The test house will ask for the battery specification, the charger and the low-voltage cutoff.

A North American launch should not assume that an IEC report is accepted. UL 325 is a separate standard with separate marking and follow-up service. The pack may also need a UL 2054 or UL 62133-1 evaluation, depending on the authority having jurisdiction and the pack construction.


| UL 325 topic | What it covers | Battery test | Design note |
| --- | --- | --- | --- |
| Operator class | Residential, commercial, industrial | Duty cycle | Match the class |
| Entrapment protection | Primary and secondary | Function at low battery | Keep safety alive |
| Low-voltage operation | End of battery | Gate must stop or reverse | Cutoff margin |
| Charger failure | Overcharge | Pack must not ignite | Independent protection |
| Marking | Labels and instructions | Battery rating | Nameplate |



## IEC 62133-1 and the pack abuse tests

IEC 62133-1 covers the safety of nickel-system cells and batteries. The pack test includes external short circuit, overcharge, forced discharge, thermal abuse and mechanical abuse. The exact sample size and test sequence depend on the edition and the cell type, but the principle is the same: the pack must not fire, vent violently or explode.

A gate pack is a high-current pack, so the external short-circuit test is more severe than for a small camera pack. The protection board must interrupt the current before the cells overheat. The test should be run with the production cable and connector, because a short at the connector is the most likely field fault.

The overcharge test is also important because the solar panel can continue to supply current after the charger has terminated. The pack should have an independent charge FET, a temperature limit and a timer. A single-fault charger that relies only on the microcontroller is not enough for a safety-critical product.


| Test | Abuse | Pass criterion | Design response |
| --- | --- | --- | --- |
| External short | Output shorted | No fire, no explosion | Fuse and FET |
| Overcharge | Continued charge | No fire, no vent | Independent cutoff |
| Forced discharge | Cell reversed | No fire, no leakage | Low-voltage cutoff |
| Thermal abuse | High temperature | No fire | Thermal barrier |
| Drop | Pack dropped | No short, no leakage | Cell retention |



## IEC 61951-2 and the performance evidence

IEC 61951-2 provides the performance data that the operator designer needs: discharge at 20 °C and 0 °C, charge retention, storage, cycle endurance and high-temperature charge acceptance. The gate designer should request the discharge curve at the actual start current, not just the 0.2C capacity.

The cycle life test should be run at the expected depth of discharge. A gate pack that cycles 20 times a day but only discharges 10% per day will last much longer than a pack that is deep-cycled every day. The datasheet cycle life at 100% DoD is a conservative number; the actual life at 10–20% DoD may be several times higher.

The storage test matters for a product that may sit in a warehouse or a dealer's shelf. A NiMH pack stored at 45 °C for a year may lose a significant part of its capacity. The installation manual should require a full charge before commissioning, and the pack should be shipped at a partial state of charge.


| Data item | Condition | Use in design | Acceptance |
| --- | --- | --- | --- |
| Discharge at 20 °C | 0.2C | Capacity baseline | ≥ rated |
| Discharge at 0 °C | 0.2C | Cold autonomy | ≥ 85% |
| Discharge at 5C | Peak | Start current | Voltage above cutoff |
| Charge retention | 28 days | Shelf life | ≥ 80% |
| Cycle life | 100% DoD | Warranty | ≥ 500 |
| Storage | 45 °C, 1 year | Warehouse | Recovery ≥ 80% |



## EMC, radio and the battery cable

A gate operator with a radio receiver, a keypad or a cellular intercom must meet the EMC and radio requirements of the destination market. In Europe, EN 55032 and EN 55035 are the common emission and immunity standards for multimedia equipment; EN 301 489-1 and the applicable radio part cover the radio equipment. In North America, FCC Part 15 applies.

The battery cable is part of the antenna system. A long unshielded cable from the pack to the operator can radiate the motor's switching noise or pick up the radio's signal. The cable should be twisted, shielded if necessary, and routed away from the antenna. The pack's protection board should have a clean ground reference.

The EMC test should be run with the production pack, cable length and routing. A bench supply with short leads will not reveal the problem. If the operator resets during the radio transmit test, the battery cable or the pack's protection board is the likely cause, not the radio module.


| Test | Standard | Scope | Battery interaction |
| --- | --- | --- | --- |
| Radiated emissions | EN 55032 / FCC 15 | Operator and cable | Motor noise |
| Radiated immunity | EN 55035 / IEC 61000-4-3 | Operator | Reset during transmit |
| ESD | IEC 61000-4-2 | Enclosure and keypad | Protection board |
| Radio | EN 300 220 / EN 300 328 | Remote and receiver | Transmit current |
| Surge | IEC 61000-4-5 | Power and cable | Pack protection |



## IP rating, condensation and installation

An outdoor gate operator is exposed to rain, dust, insects and condensation. The pack enclosure should be tested as installed, with the cable glands, the connector and the antenna in place. A bare pack in a chamber is not enough. The IP test should include a thermal cycling sequence, because condensation is often the real failure mode.

The installation manual should specify the mounting height, the drain path, the cable gland torque and the minimum bend radius. A pack that is mounted upside down with a drain hole at the top will fill with water. A pack that is mounted in a closed metal box in direct sun will overheat. The manual is part of the safety file.

The pack should be serviceable by a trained technician. A 20S pack is not a user-replaceable item. The connector should be keyed, the terminals should be recessed, and the pack should have a clear label with the voltage, capacity, chemistry and warning text.


| Installation item | Requirement | Test | Risk |
| --- | --- | --- | --- |
| Mounting | Upright, drain at bottom | Spray | Water pooling |
| Cable gland | Correct torque | IP66 | Water tracking |
| Connector | Keyed and recessed | Probe | Reverse polarity |
| Label | Voltage, capacity, chemistry | Visual | Misconnection |
| Service | Trained technician | Procedure | Electric shock |



## UN 3496 and shipment of gate packs

NiMH gate packs are UN 3496. They are not lithium batteries, but they are still subject to transport requirements for short circuit, packaging and documentation. A 20S 15 Ah pack is a large battery; the freight forwarder will ask for the UN number, the packing instruction, the safety data sheet and the test summary.

The pack should be shipped at a partial state of charge, with the terminals protected and the connector capped. The packaging should prevent movement and protect the pack from impact. A wooden crate with foam is common for a heavy pack; a cardboard box is not enough.

The transport test should include a drop and a vibration check. A pack that passes the electrical tests but fails the drop test can still leak or short in transit. The pack maker should provide a transport report and a packing drawing.


| Transport item | Requirement | Evidence |
| --- | --- | --- |
| UN number | UN 3496 | Shipping paper |
| Packing instruction | Applicable to the pack size | Forwarder confirmation |
| Terminal protection | Insulated | Photo |
| State of charge | Partial | SOP |
| Drop and vibration | No damage | Test report |
| Documentation | SDS and test summary | Supplier file |



## A certification plan for a gate product

The certification plan should start with the operator standards, then the pack, then the installation. A gate is a system; a pack certificate alone does not make the product safe. The plan should include a pre-assessment of the entrapment protection, a battery low-voltage test, an EMC pre-scan and a thermal chamber run before the formal tests.

The formal sequence is usually: operator safety to IEC 60335-2-103, installation safety to EN 12453 and EN 12604, EMC and radio, pack safety to IEC 62133-1 and transport to UN 3496. For North America, add UL 325 and the applicable battery evaluation. The test house should review the scope before the samples are built.

The final dossier should be organized by standard, with a cross-reference table from each clause to the evidence. A customer audit or a notified body will ask for the same structure. Build it once and keep it with the production file.


| Phase | Activity | Output | Gate |
| --- | --- | --- | --- |
| Concept | Standard mapping | Applicable standards list | Scope confirmed |
| Design | Risk assessment | Hazard and safety functions | EN 12453 |
| Prototype | Pre-scan | EMC and thermal data | No critical issue |
| Formal | Operator and pack tests | Reports | All clauses pass |
| Production | Routine test | Hi-pot, function, OCV | Traceability |
| Shipment | UN 3496 file | Transport documents | Forwarder accepts |

## Syndication and live links

- Canonical Ueeshop article: https://weijiangpower.com/news/testing-certifying-nimh-packs-solar-gate-openers-iec-62133-1-iec-61951-2-iec-60335-2-103-en-12453-ul-325-un-3496
- GitHub note: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH62-S02C.md
- Series index: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH62-INDEX.md
- LinkedIn company page: https://www.linkedin.com/company/weijiang-power
- Facebook brand page: https://www.facebook.com/profile.php?id=61593945272969
- WhatsApp channel: https://whatsapp.com/channel/0029Vb9GVbiADTO7kZ926F3e

All capacities and runtimes are design values. Verify the actual load profile, solar yield, charge termination and enclosure temperature before production.

