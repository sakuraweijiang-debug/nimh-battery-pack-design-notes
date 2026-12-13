# Testing and Certifying NiMH Packs for Solar Motion Security Lights: IEC 60598-1, IEC 60598-2-5, IP65/66, IK08, EN 62471, IEC 62133-1:2026, IEC 61951-2 and UN 3496

**Series:** Solar Motion Security Light NiMH Power · S05C · C · Test and certification  
**Canonical:** https://weijiangpower.com/news/testing-certifying-nimh-packs-solar-motion-security-lights-iec-60598-1-iec-60598-2-5-ip65-ik08-en-62471-iec-62133-1-iec-61951-2-un-3496  
**Publisher:** Weijiang Power (Huizhou Shenzhou Super Power Technology)  
**Scope:** NiMH cells and packs. Lithium is mentioned only as a boundary, not as a product claim.

A solar motion security light carries two certificates, and they are examined by two different people. The luminaire certificate covers the LED, the driver, the ingress protection and the photobiological safety. The battery certificate covers the cell and pack safety, the performance rating and the transport classification. A product that passes one and fails the other cannot ship.

This is the testing and certification paper in the solar motion security light series. It maps the standards to the physical parts of the product, identifies the tests that fail first in a sealed outdoor housing, and describes the evidence pack that should accompany each shipment.


## Key facts at a glance

The test list below is written for a 5–20 W outdoor LED floodlight with an integrated NiMH pack and a PIR. It is a design and procurement checklist, not a substitute for the accredited laboratory's test plan.

- Two universes: IEC 60598-1 and IEC 60598-2-5 govern the luminaire; IEC 62133-1 and IEC 61951-2 govern the NiMH cell and pack. Both are needed.
- Floodlights have their own part: IEC 60598-2-5 is the particular standard for floodlights; IEC 60598-2-1 covers fixed general-purpose luminaires and does not replace it.
- Ingress is IP65 or IP66: IP65 protects against jets, IP66 against powerful jets; a PIR lens and a cable gland are the usual leak paths.
- Impact is IK08: 5 J at the weakest point, usually the lens or the housing corner, not the centre.
- Photobiological safety: EN 62471 and IEC 62471-7 classify the LED as RG0 or RG1; a 15 W floodlight at 1 m is usually RG1, not RG0.
- Battery safety: IEC 62133-1:2026 replaced the 2017 edition in March 2026 and adds revised abuse and overcharge sequences.
- Performance: IEC 61951-2:2017+AMD1:2022 defines capacity, cycle life and charge retention for NiMH cells.
- Transport: NiMH is UN 3496 for sea (IMDG Class 9) and IATA A199 'Not Restricted' for air; UN 38.3 does not apply.


## Two standards universes, one product

The luminaire universe starts at IEC 60598-1, the general requirements for luminaires, and continues in IEC 60598-2-5 for floodlights. It covers electrical construction, creepage and clearance, earthing, thermal behaviour, ingress protection, insulation resistance and endurance. The battery is treated as a component inside the luminaire, and its failure modes are assessed as part of the enclosure.

The battery universe starts at IEC 62133-1 for sealed nickel systems and continues in IEC 61951-2 for performance. It covers cell and pack abuse: overcharge, forced discharge, external short circuit, impact, vibration, temperature cycling, and in the 2026 edition revised overcharge and thermal abuse sequences. The pack is also a transport item under UN 3496.

The two universes meet at three points: the temperature inside the enclosure, the charge current the luminaire's controller applies, and the fault condition where a driver or a PIR shorts the pack. A test plan that treats them separately will miss exactly those interfaces.


| Document | Scope | Applies to | Who tests it |
| --- | --- | --- | --- |
| IEC 60598-1 | General luminaire safety | Whole fixture | Luminaire lab |
| IEC 60598-2-5 | Floodlights | LED floodlight head | Luminaire lab |
| IEC 60529 | Ingress protection | Housing, PIR lens, glands | Luminaire lab |
| IEC 62262 | Impact protection | Lens and housing | Luminaire lab |
| EN 62471 / IEC 62471-7 | Photobiological safety | LED output | Optical lab |
| IEC 62133-1:2026 | Secondary cell and pack safety | NiMH cell and pack | Battery lab |
| IEC 61951-2 | NiMH performance | Cell and pack | Battery lab |
| UN 3496 / IATA A199 | Transport | Packed product | Carrier or shipper |



## IEC 60598-2-5: the clauses that decide a floodlight

IEC 60598-2-5 adds floodlight-specific requirements to the general standard: adjustment and aiming, mounting, thermal endurance of the housing, and protection against water entry in the installed orientation. A solar floodlight is usually mounted tilted, so the test orientation must match the installation angle, not the shipping angle.

The thermal test is the one that fails first. A 15 W LED in a sealed die-cast housing reaches 60–75°C at the LED board and 50–60°C at the pack. The standard sets limits on the temperature of the housing and of the components, and a NiMH pack that is held at 60°C at high state of charge will show capacity loss in the endurance test even if it passes the safety test.

Construction clauses matter for the PIR window: the lens is a plastic part that must pass the glow-wire and flammability requirements, and the gasket must survive the thermal cycles without hardening. A lens that cracks after 200 thermal cycles is an IP failure, not a cosmetic one.


| Clause area | What is checked | Typical failure in a solar light | Design fix |
| --- | --- | --- | --- |
| Adjustment | Locking of the aiming angle | Head droops after 6 months | Detent and stainless screw |
| Thermal | Housing and component temperatures | Pack above 60°C in summer | Thermal partition and vent |
| Ingress | IP65/66 in installed orientation | Water in PIR lens pocket | Drain channel and gasket |
| Insulation | Creepage and clearance | Boost output too close to SELV limit | Keep 3 mm slot |
| Endurance | Thermal cycling and switching | LED driver capacitor ageing | 105°C capacitors |
| Marking | Wattage, IP, IK, voltage | Missing IK or IP on label | Laser-mark the housing |



## Ingress and impact: IP65 or IP66, and IK08 at the weakest point

IP65 is tested with a 6.3 mm nozzle at 12.5 L/min for at least 3 minutes from any direction; IP66 uses a 12.5 mm nozzle at 100 L/min for at least 3 minutes. For a wall-mounted floodlight, the test must be repeated in the tilted installation position, because a horizontal test does not fill the PIR pocket.

The usual leak paths are the PIR lens joint, the cable gland, the battery door and the breather. A product with a battery door that the user opens to replace AA cells cannot rely on a single O-ring; it needs a double lip seal and a drainage path. A breather membrane is not a leak: it equalises pressure without passing water, and it prevents the gasket from being sucked in during a temperature drop.

IK08 is 5 J of impact, applied to the weakest point. For a floodlight that is the lens or the corner of the die-cast housing, not the centre of the front glass. Test at −10°C as well, because polycarbonate loses impact strength in the cold and a lens that survives at 25°C may crack at −10°C.


| Test | Condition | Acceptance | Common failure point |
| --- | --- | --- | --- |
| IPX5 | 6.3 mm, 12.5 L/min, 3 min | No harmful ingress | PIR lens gasket |
| IPX6 | 12.5 mm, 100 L/min, 3 min | No harmful ingress | Cable gland |
| IP6X | Dust chamber, 8 h | No dust inside | Battery door seal |
| IK08 | 5 J, 3 points | No live part access | Lens corner |
| IK08 at −10°C | 5 J after cold soak | No crack | Polycarbonate lens |
| Condensation | 10 cycles −10 to +50°C | No standing water | Breather missing |



## Photobiological safety: EN 62471 and the blue-light hazard

An LED floodlight is a bright source, and the standard that governs its optical safety is EN 62471, with IEC 62471-7 providing the luminaire-level method. The classification is RG0 (exempt), RG1 (low risk), RG2 (moderate risk) and RG3 (high risk). Most 10–20 W white floodlights at 1 m are RG1, not RG0, because the blue-light weighted radiance exceeds the RG0 limit at short exposure.

RG1 is acceptable for general lighting, but the label and the installation instructions must state the minimum distance. A product sold for wall mounting at 2.5 m is usually fine; a product sold for ground-level accent lighting may need RG0 or a diffuser. The test is performed at the maximum output and at the closest foreseeable viewing distance.

The PIR adds a second optical element: the Fresnel lens is transparent to visible light and can concentrate the LED output if the LED is mounted behind it. Keep the LED and the PIR on separate axes, and test the final assembly, not the bare LED module.


| Parameter | RG0 limit | RG1 range | Typical 15 W flood at 1 m | Action |
| --- | --- | --- | --- | --- |
| Blue-light hazard | Exempt | Low risk | RG1 | Label distance |
| Retinal thermal | Exempt | Low risk | RG1 | Avoid close stare |
| IR hazard | Exempt | Low risk | RG0 | None |
| UV hazard | Exempt | Low risk | RG0 | None |
| Class label | None | Warning | Distance note | Print on housing |
| Diffuser option | — | — | RG0 with opal lens | For accent products |



## Battery safety: IEC 62133-1:2026 and IEC 61951-2

IEC 62133-1 is the safety standard for sealed nickel cells and packs. The 2026 edition, published in March 2026, replaced the 2017 edition and revised the overcharge, forced-discharge and thermal-abuse sequences. A certificate to the 2017 edition is still valid until its expiry, but new designs should be tested to the 2026 edition.

The test list for a pack is short but severe: overcharge at 1C for 24 hours with a faulty charger, forced discharge through a reversed cell, external short circuit at 20°C and at 55°C, impact and crush, vibration and free fall, and thermal abuse from 20°C to 130°C at 5°C/min. A 3S pack with a PTC and a fuse will usually pass; a pack without a fuse may fail the short-circuit test.

IEC 61951-2 is the performance standard: capacity at 0.2C, high-rate discharge, charge retention after 28 days, cycle life to 80% of initial capacity, and the internal-resistance method. For a solar light the charge-retention test matters more than the cycle-life test, because the product sits at high state of charge for weeks.


| Test | Standard | Condition | Pass criterion | Typical failure |
| --- | --- | --- | --- | --- |
| Overcharge | IEC 62133-1:2026 | 1C, 24 h | No leakage, no fire | Missing voltage limit |
| Forced discharge | IEC 62133-1:2026 | 1C reverse through cell | No fire | No series fuse |
| External short | IEC 62133-1:2026 | 20°C and 55°C, 1 h | No fire, case <150°C | PTC too slow |
| Impact | IEC 62133-1:2026 | 15.8 mm bar, 610 g | No fire | Thin cell wall |
| Thermal abuse | IEC 62133-1:2026 | 5°C/min to 130°C | No fire | Separator shutdown |
| Capacity | IEC 61951-2 | 0.2C to 1.0 V | ≥95% rated | Formation incomplete |
| Retention | IEC 61951-2 | 28 days at 20°C | ≥80% | High self-discharge |
| Cycle life | IEC 61951-2 | to 80% capacity | ≥500 cycles | Electrolyte dry-out |



## Thermal and endurance: the test that fails first in a sealed housing

The thermal test is run at the maximum rated ambient, usually 40°C for a luminaire, with the product at full output and the charger active. In a sealed housing the internal air may be 25°C above ambient, so the pack sees 60–65°C. A NiMH pack at that temperature and 90% state of charge loses capacity faster than the datasheet cycle-life curve suggests.

The endurance test should include the real duty cycle: 5 hours of 10% dim, twelve 40-second bursts, and a charge cycle, repeated for 30 days at 40°C ambient. That is a harsher and more realistic test than a continuous full-power burn, because it exercises the charge-discharge boundary and the PTC repeatedly.

The second endurance item is the PIR. A quality PIR module is rated for 1000–5000 switching cycles, but the lens and the comparator can drift. Run 1000 trigger cycles at −10°C and at +50°C and check that the detection distance does not fall by more than 20%.


| Test | Condition | Duration | Measurement | Acceptance |
| --- | --- | --- | --- | --- |
| Thermal soak | 40°C ambient, full output | 4 h | Pack and housing temperature | Pack ≤60°C |
| Dim endurance | 10% for 5 h, 40°C | 30 days | Capacity at 0.2C | ≥90% initial |
| Burst endurance | 12 × 40 s per day | 30 days | Sag and PTC state | No trip |
| PIR cycling | 1000 triggers, −10°C | 5 days | Detection distance | ≥80% initial |
| PIR cycling | 1000 triggers, 50°C | 5 days | False trigger rate | ≤1 per night |
| Charge inhibit | −5°C chamber | 8 h | Charge current | ≤5 mA |



## EMC: the PIR front end and the boost converter are both noise sources

A boost converter running at 200–600 kHz is a broadband noise source, and a PIR front end with a 10 µA bias current is a sensitive receiver. The two share a housing, a ground plane and often a cable. CISPR 15 / EN 55015 sets the conducted and radiated emission limits for lighting equipment, and EN 61547 sets the immunity requirements.

The usual fixes are a shielded inductor, a snubber across the switch node, a ferrite bead in the PIR supply, and a ground plane that keeps the PIR return away from the LED return. A product that passes emissions with a resistive load may fail with the LED because the LED cable acts as an antenna; test with the final cable length.

Immunity includes ESD, burst, surge and radiated fields. A PIR light is often installed on a metal wall near a gate motor, so a 4 kV contact discharge and a 2 kV surge on the panel input are realistic. After each immunity test the product must not false-trigger, latch on, or lose its calibration.


| Test | Standard | Level | Effect to check | Acceptance |
| --- | --- | --- | --- | --- |
| Conducted emission | CISPR 15 / EN 55015 | Mains and DC ports | Quasi-peak and average | Below limit |
| Radiated emission | CISPR 15 / EN 55015 | 3 m or 10 m | 30–300 MHz | Below limit |
| ESD | EN 61547 / IEC 61000-4-2 | 4 kV contact, 8 kV air | PIR false trigger | No malfunction |
| Radiated immunity | IEC 61000-4-3 | 3 V/m | Dim level drift | Within 5% |
| EFT burst | IEC 61000-4-4 | 2 kV | MCU reset | No reset |
| Surge | IEC 61000-4-5 | 2 kV panel input | Driver damage | No damage |



## Transport classification and the evidence pack

NiMH cells and packs are classified under UN 3496 for sea transport: Class 9, IMDG special provisions 117 and 963, and no lithium battery marking. For air transport IATA A199 applies and the entry is 'Not Restricted'; the air waybill must not carry UN 3496 as a dangerous goods entry. UN 38.3 does not apply because the cells are not lithium.

The evidence pack for a customer should contain: the luminaire test report to IEC 60598-1 and IEC 60598-2-5, the IP and IK reports, the EN 62471 classification, the IEC 62133-1:2026 cell and pack certificates, the IEC 61951-2 performance report, the UN 3496 transport statement, and the material declarations for RoHS and REACH. A solar light shipped to the EU also needs the CE declaration and the WEEE registration.

Keep the reports tied to the exact bill of materials. A change of cell supplier, gasket material or LED bin can invalidate a report, and the most common audit finding is a certificate that describes a product different from the one in the box. The BOM revision should appear on the report cover.

The sequence that avoids late surprises is: cell qualification first, then pack safety, then luminaire safety, then the combined thermal and ingress test, then transport. Cell qualification takes the longest because capacity, retention and cycle life run for weeks, so it must start before the housing design is frozen. Plan for one redesign cycle: in a sealed solar floodlight the first thermal result almost always shows the pack hotter than expected, and the fix changes the housing or the charge current.


| Item | Document | Who issues it | Validity | Audit risk |
| --- | --- | --- | --- | --- |
| Luminaire safety | IEC 60598-1 / 2-5 report | Accredited lab | 5 years typical | BOM change |
| Ingress and impact | IP65/66, IK08 report | Accredited lab | 5 years | Gasket change |
| Photobiological | EN 62471 / IEC 62471-7 | Optical lab | 5 years | LED bin change |
| Cell safety | IEC 62133-1:2026 | Battery lab | Per certificate | Cell supplier change |
| Performance | IEC 61951-2 | Battery lab | Per report | Formation change |
| Transport | UN 3496 statement, A199 | Shipper | Per shipment | Wrong UN number |
| Materials | RoHS, REACH, CE, WEEE | Supplier | Per directive | Missing SVHC |

## Syndication and live links

- Canonical Ueeshop article: https://weijiangpower.com/news/testing-certifying-nimh-packs-solar-motion-security-lights-iec-60598-1-iec-60598-2-5-ip65-ik08-en-62471-iec-62133-1-iec-61951-2-un-3496
- GitHub note: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH64-S05C.md
- Series index: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH64-INDEX.md
- LinkedIn company page: https://www.linkedin.com/company/weijiang-power
- Facebook brand page: https://www.facebook.com/profile.php?id=61593945272969
- WhatsApp channel: https://whatsapp.com/channel/0029Vb9GVbiADTO7kZ926F3e

All capacities and runtimes are design values. Verify the actual load profile, solar yield, charge termination and enclosure temperature before production.

