# Testing and Certifying NiMH Packs for Solar Perimeter Sirens and Strobes: IEC 62133-1:2026, IEC 61951-2, EN 50131-4, IP65, EMC and UN 3496

**Series:** Solar Perimeter Sirens and Strobes NiMH Power · S04C · C · Test and certification  
**Canonical:** https://weijiangpower.com/news/testing-certifying-nimh-packs-solar-perimeter-sirens-strobes-iec-62133-1-iec-61951-2-en-50131-4-ip65-emc-un-3496  
**Publisher:** Weijiang Power (Huizhou Shenzhou Super Power Technology)  
**Scope:** NiMH cells and packs. Lithium is mentioned only as a boundary, not as a product claim.

A battery certificate does not certify the siren, and a siren certificate does not certify the battery. The buyer needs a chain of evidence that connects the cell, the pack, the warning device, the installation and the shipment. Each layer has its own standard, its own sample size and its own failure mode.

This is the test and certification paper in the solar perimeter siren series. It maps the current standards, the tests that matter for a NiMH siren pack and the documents a serious supplier should provide. It also explains the transport rules that are most often misquoted: UN 3496 is a sea transport entry, while air transport uses IATA Special Provision A199 and the words “Not Restricted”.


## Key facts at a glance

The standards below are the ones a European or international buyer is most likely to request. Editions change; confirm the current edition with the test laboratory before freezing a test plan.

- Cell and pack safety: IEC 62133-1:2026 is the current edition for sealed nickel systems; it replaces the 2017 edition and should be the target for new designs.
- Performance: IEC 61951-2:2017+AMD1:2022 defines designation, dimensions, electrical performance and cycle life for portable sealed NiMH cells and batteries.
- Warning device: EN 50131-4:2019 covers grades, acoustic output, tamper, environmental class, EMC susceptibility and self-test for intruder and hold-up warning devices.
- Acoustic minimum: EN 50131-4:2019 Table 3 sets a 100 dB(A) mean and 95 dB(A) individual minimum at 1 m for external warning devices, and 80/75 dB(A) for internal devices.
- EMC: EN 50130-4:2011+A1:2014 is the immunity standard for alarm system components; emissions are usually tested to EN 61000-6-3 or EN 55032.
- Environment: EN 50130-5:2011 defines environmental classes I–IV; an outdoor siren is normally class IV, with IP65 or better from IEC 60529.
- Transport by sea: UN 3496, Batteries, nickel-metal hydride, Class 9, with IMDG Special Provisions 117 and 963.
- Transport by air: NiMH batteries are “Not Restricted” under IATA Special Provision A199 when short circuits and unintentional activation are prevented; do not put UN 3496 on the air waybill.


## Five evidence layers, five different questions

A cell safety certificate answers a cell-level question: does the cell survive abuse without fire, explosion or leakage? A pack safety certificate answers a pack-level question: does the assembled pack, with its tabs, wiring, protection and enclosure, survive the same abuse? A siren certificate answers a system question: does the warning device meet the acoustic, tamper and functional requirements of EN 50131-4?

The installation and transport layers are separate again. IP65 is a test of the enclosure, not the pack. UN 3496 and A199 are transport rules, not product certifications. A buyer who asks for “a UN 3496 certificate” is usually asking for a transport summary, not a battery safety certificate.

The table below is the map. Each row has a different standard, a different sample and a different output document. A complete submission package should show all five layers, with the model numbers and serial ranges clearly linked.


| Layer | Question answered | Main standard | Output |
| --- | --- | --- | --- |
| Cell safety | Is the cell safe under abuse? | IEC 62133-1:2026 | Cell test report |
| Pack safety | Is the assembled pack safe? | IEC 62133-1:2026 | Pack test report |
| Performance | Does the pack meet its ratings? | IEC 61951-2:2017+A1:2022 | Performance report |
| Warning device | Does the siren meet the product standard? | EN 50131-4:2019 | Product certificate or test report |
| Installation | Does the enclosure survive the environment? | EN 50130-5:2011, IEC 60529 | IP and environmental report |
| Transport | Can the pack be shipped? | UN 3496, IMDG, IATA A199 | Transport statement and SDS |



## IEC 62133-1:2026: the safety tests that matter for a siren pack

IEC 62133-1:2026 is the second edition of the nickel-system safety standard. It covers intended use and reasonably foreseeable misuse, and it separates cell tests from battery tests. The cell tests include charging at high and low temperature, external short circuit, free fall, mechanical shock, vibration, thermal abuse, crush, low pressure and overcharge. The battery tests include vibration, shock, external short circuit, overcharge and forced discharge.

For a solar siren pack, the most relevant tests are overcharge at high temperature, external short circuit, vibration and mechanical shock. The pack sits in a hot enclosure, it is connected to a charger that may fail, and it is mounted on a wall or pole that can vibrate. A pack that passes the room-temperature tests but fails the 45°C overcharge test is not suitable for an outdoor enclosure.

The 2026 edition is new. A certificate to the 2017 edition may still be accepted during the transition, but a new design should test to 2026. Ask the laboratory which edition is on the report, and ask the supplier for the actual test report, not only a certificate cover page. The report should show the cell model, the pack model, the test conditions and the pass/fail criteria.


| Test family | Cell or pack | Typical stress | Siren-specific concern |
| --- | --- | --- | --- |
| High-temperature charge | Cell | 45°C, upper charge voltage | Hot enclosure and charger fault |
| Low-temperature charge | Cell | 0°C or below | Cold morning charging |
| External short circuit | Cell and pack | Low-resistance short | PTC and wiring |
| Free fall / mechanical shock | Cell and pack | Drop and shock | Installation handling |
| Vibration | Cell and pack | Transport and mounting | Tab and connector fatigue |
| Thermal abuse | Cell | High temperature | Fire resistance of enclosure |
| Crush | Cell | Mechanical crush | Tamper and impact |
| Overcharge | Cell and pack | Continued charge | Charger failure |
| Forced discharge | Cell and pack | Reverse polarity | String imbalance |



## IEC 61951-2: performance is not the same as safety

IEC 61951-2:2017+AMD1:2022 is the performance standard for portable sealed NiMH cells and batteries. It defines designation, dimensions, discharge performance at 20°C and at high and low temperature, charge retention, cycle life and internal resistance. It is the standard that tells the buyer whether the 7 Ah label is real at 0.2C and whether the pack will still deliver 80% of its rated capacity after 500 cycles.

A solar siren pack is a shallow-cycle application. It may cycle only 50–100 times per year, but it sits at high state of charge for long periods. That is a different stress from a daily deep-cycle application. The cycle-life test in IEC 61951-2 is still useful, but the buyer should also ask for storage and charge-retention data at 40°C and 60°C.

The performance report should state the discharge rate, the cut-off voltage, the temperature and the number of cells tested. A capacity number without those conditions is not comparable. For a siren pack, the most useful data are the 1C and 0.2C discharge curves at 20°C, the 0.2C curve at −20°C and the internal resistance at 1 kHz.


| Parameter | Typical test | What to ask for | Why it matters |
| --- | --- | --- | --- |
| Rated capacity | 0.2C discharge to 1.0 V/cell | Ah at 20°C | Nameplate validity |
| High-rate capacity | 1C discharge | Ah and voltage curve | Siren burst |
| Low-temperature | 0.2C at −20°C | Percentage of 20°C capacity | Winter autonomy |
| Charge retention | 28 days at 20°C | Remaining capacity | Storage and self-discharge |
| Cycle life | Charge/discharge cycles | Cycles to 80% capacity | Service life |
| Internal resistance | 1 kHz AC or DC pulse | mΩ per cell and per pack | Voltage sag |
| Storage | 40°C and 60°C | Capacity loss and recovery | Hot enclosure |
| Mechanical | Vibration, shock, drop | Pass/fail and visual | Installation durability |



## EN 50131-4: the siren is the product, the pack is a component

EN 50131-4:2019 is the European product standard for warning devices in intruder and hold-up systems. It defines four grades that correspond to the security grades of EN 50131-1, four environmental classes from EN 50130-5, acoustic output, tamper protection, self-test, electrical requirements and marking. A self-powered warning device is classified by its recharge characteristics, so the battery and charger are part of the product assessment.

The acoustic requirement is the one most often quoted. For an external warning device, Table 3 sets a minimum mean output of 100 dB(A) and a minimum individual output of 95 dB(A) at 1 m from the mounting surface, measured at 30° intervals. For an internal device, the figures are 80 dB(A) mean and 75 dB(A) individual. The test must be carried out at the minimum and maximum rated supply voltage.

This is why the pack voltage window matters for certification. A siren that meets 100 dB(A) at 14 V but only 96 dB(A) at 10 V may fail the minimum-voltage test. The pack, the siren driver and the horn must be designed as a system. The battery test report alone cannot prove acoustic compliance.


| EN 50131-4 clause | Subject | What the pack supplier must know | Evidence |
| --- | --- | --- | --- |
| 5.1.2 | Acoustic output | Minimum voltage under load | Sound-level test at min/max voltage |
| 5.1.3 | Timing | Siren duration and cut-off | Functional test |
| 5.2 | Tamper | Lid and wall tamper current | Tamper test |
| 5.3 | Environmental | Class III or IV temperature | EN 50130-5 report |
| 5.4 | EMC susceptibility | Operating conditions during EMC | EN 50130-4 report |
| 5.6.3 | Self-powered device | Recharge type and capacity | Battery and charger data |
| 5.7 | Self-test | Load test and reporting | Functional test |
| 5.8 | Marking | Battery replacement and polarity | Label and manual |



## EMC: the siren must not false-alarm, reset or lose its trigger

EN 50130-4:2011+A1:2014 is the immunity standard for alarm system components. It covers electrostatic discharge, radiated RF fields, electrical fast transients, surge, conducted RF, voltage dips and short interruptions, and power-frequency magnetic fields. The siren must continue to function, or fail in a defined safe state, during and after each test.

A NiMH pack is not usually the source of an EMC failure, but it can be part of the path. A long battery cable can act as an antenna, a poorly routed charger lead can couple noise into the receiver, and a protection MOSFET can latch up during a surge. The pack's wiring, connectors and enclosure grounding should be part of the EMC test setup, not an afterthought.

The emissions side is usually tested to EN 61000-6-3 or EN 55032. A switching charger or LED strobe boost converter can fail the conducted emissions limit if the input filter is inadequate. The battery pack itself is a low-impedance source that can suppress some noise, but it cannot fix a badly designed converter. Test the complete product with the production pack and charger.


| Test | Standard | Typical level | Siren-specific failure mode |
| --- | --- | --- | --- |
| ESD | EN 61000-4-2 | Contact ±4 kV, air ±8 kV | Receiver reset or tamper false trigger |
| Radiated RF | EN 61000-4-3 | 3–10 V/m | Audio noise or receiver desense |
| EFT | EN 61000-4-4 | ±1–2 kV | Charger or MCU reset |
| Surge | EN 61000-4-5 | ±1–2 kV | Protection MOSFET failure |
| Conducted RF | EN 61000-4-6 | 3–10 V | Cable-coupled noise |
| Voltage dip | EN 61000-4-11 | Short interruption | Siren drop-out |
| Magnetic field | EN 61000-4-8 | 30 A/m | Tamper sensor false trigger |



## Environment: IP65 is necessary but not sufficient

IP65 means dust-tight and protected against water jets. It does not mean corrosion-resistant, UV-resistant or condensation-free. An outdoor siren also needs the environmental tests of EN 50130-5:2011 class IV: dry heat, cold, damp heat, temperature change, water ingress, salt mist and solar radiation. The exact severities depend on the class and the product standard.

The battery compartment is the hardest part. A sealed enclosure that passes IP65 at room temperature can leak when the temperature drops and the internal pressure falls. A breather vent can solve the pressure problem, but the vent itself must be waterproof and mounted where it cannot fill with water. A gasket that is compressed by a plastic lid can creep over time and lose its seal.

The pack should be tested in the enclosure, not on the bench. A pack that passes IP65 alone may fail when the cable gland is added, when the lid is screwed down, or when the enclosure is sprayed from the actual mounting angle. The test should include the production cable, connector, gasket and breather.


| Test | Standard | Class IV example | What it catches |
| --- | --- | --- | --- |
| Dry heat | EN 50130-5 | High ambient, operating | Charger thermal drift |
| Cold | EN 50130-5 | Low ambient, operating | Siren driver and pack sag |
| Damp heat | EN 50130-5 | Cyclic humidity | Condensation and leakage |
| Water ingress | IEC 60529 | IP65 jet test | Gasket and gland leaks |
| Salt mist | EN 50130-5 | Cyclic salt mist | Terminal and screw corrosion |
| Solar radiation | EN 50130-5 | Simulated sun | Enclosure temperature rise |
| Vibration | EN 50130-5 | Transport and mounting | Tab and connector fatigue |
| Impact | EN 50130-5 | Mechanical impact | Cracked lid or pack damage |



## Transport: UN 3496 by sea, A199 by air, and the mistake in between

UN 3496 is the UN entry for “Batteries, nickel-metal hydride”. In sea transport it is regulated under the IMDG Code as Class 9, with Special Provisions 117 and 963. The IMDG rules exempt button cells and cells or batteries packed with or contained in equipment, and they apply a 100 kg gross mass threshold to other NiMH batteries. The shipper must prepare the dangerous goods declaration when the threshold is exceeded.

Air transport is different. NiMH batteries are “Not Restricted” under IATA Special Provision A199, provided the batteries are prepared to prevent short circuits and unintentional activation. The air waybill, when used, must include the words “Not Restricted” and the Special Provision number A199. UN 3496 is not used as a UN number in air transport and should not be put on the air waybill.

This is the mistake that causes the most delays. A forwarder sees “UN 3496” on a battery document and asks for a Class 9 declaration, labels and UN specification packaging that the shipment does not need. A correct transport statement separates the sea and air cases, states the UN number and class for sea, states A199 and “Not Restricted” for air, and shows how the terminals are protected and the device is prevented from activating.


| Mode | Rule | Classification | Documentation | Packaging |
| --- | --- | --- | --- | --- |
| Sea | IMDG Code | UN 3496, Class 9 | Dangerous goods declaration above 100 kg | SP 117 and 963 |
| Air | IATA DGR | Not Restricted, A199 | AWB wording “Not Restricted, A199” | Prevent short and activation |
| Road, EU | ADR | Usually not regulated | Transport statement | Prevent short and activation |
| Road, US | 49 CFR | Dry battery provisions | Shipping paper as applicable | Prevent short and activation |
| Postal | National rules | Varies | Check carrier | Terminals protected |



## The test matrix, sample plan and the failures that repeat

A practical qualification plan starts with the cell certificate, then the pack safety tests, then the siren product tests, then the environmental and transport checks. The sample size depends on the laboratory and the standard, but a typical plan uses 5–10 cells for the cell tests, 3–5 packs for the pack tests, 3 siren units for the product tests and 1–2 units for the environmental tests. Do not reuse a unit that has been through a destructive test.

The failures that repeat in solar siren packs are predictable. Overcharge at high temperature causes venting or capacity loss. A PTC that trips during the siren burst causes a false “battery empty” report. A gasket that creeps causes water ingress after a few months. A charger that misses the −ΔV termination causes overcharge in warm weather. A pack that is not matched causes one cell to reverse during deep discharge. A transport statement that quotes UN 3496 for air causes a shipment hold.

The fix is not a single test. It is a design review that connects the load profile, the pack specification and the test plan. If the siren draws 3 A, the PTC must be selected for 3 A, not 2 A. If the enclosure reaches 60°C, the charger must stop above 45°C. If the site has 14 cloudy days, the pack must be sized for 14 days, not 7. The test plan should prove those decisions, not just tick the standards.


| Evidence item | Typical sample | Destructive? | Output | Common failure |
| --- | --- | --- | --- | --- |
| Cell safety | 5–10 cells | Yes | IEC 62133-1 report | Venting at high-temperature overcharge |
| Pack safety | 3–5 packs | Yes | IEC 62133-1 pack report | Tab or PTC failure |
| Performance | 3–5 packs | Partly | IEC 61951-2 report | Capacity below label at 1C |
| Acoustic | 3 sirens | No | EN 50131-4 report | Low output at minimum voltage |
| EMC | 1–2 sirens | No | EN 50130-4 report | Receiver reset or audio noise |
| IP and environment | 1–2 sirens | Partly | EN 50130-5 and IP report | Gasket or breather leak |
| Transport | 1 pack | No | Transport statement and SDS | Wrong UN number for air |

## Syndication and live links

- Canonical Ueeshop article: https://weijiangpower.com/news/testing-certifying-nimh-packs-solar-perimeter-sirens-strobes-iec-62133-1-iec-61951-2-en-50131-4-ip65-emc-un-3496
- GitHub note: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH63-S04C.md
- Series index: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH63-INDEX.md
- LinkedIn company page: https://www.linkedin.com/company/weijiang-power
- Facebook brand page: https://www.facebook.com/profile.php?id=61593945272969
- WhatsApp channel: https://whatsapp.com/channel/0029Vb9GVbiADTO7kZ926F3e

All capacities and runtimes are design values. Verify the actual load profile, solar yield, charge termination and enclosure temperature before production.

