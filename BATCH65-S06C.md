# Testing and Certifying NiMH Packs for Solar Active Infrared Beam Barriers: EN 50131-2-9, EN 50131-1, EN 50130-4 and -5, IP65/66, IK08, IEC 62133-1:2026 and UN 3496

**Series:** Solar Active Infrared Beam Barrier NiMH Power · S06C · C · Test and certification  
**Canonical:** https://weijiangpower.com/news/testing-certifying-nimh-packs-solar-active-infrared-beam-barriers-en-50131-2-9-en-50131-1-en-50130-4-5-ip65-ik08-iec-62133-1-un-3496  
**Publisher:** Weijiang Power (Huizhou Shenzhou Super Power Technology)  
**Scope:** NiMH cells and packs. Lithium is mentioned only as a boundary, not as a product claim.

The battery is the second standard, not the first. A solar beam barrier is sold as an intrusion detector, and the detector standards decide how long the power supply must hold up, how the unit behaves when the beam is masked, and what environmental class it claims. The pack is then tested against the battery standards, and the two sets of evidence are presented together.

This is the test and certification paper in the solar beam barrier series. It separates the alarm-system family (EN 50131-1, EN 50131-2-9, EN 50130-4, EN 50130-5, EN 50131-6) from the battery family (IEC 62133-1, IEC 61951-2, IEC 61959), adds the ingress and impact tests that outdoor mounting demands, and closes with the transport rules that differ between air and sea.


## Key facts at a glance

The test matrix below is the one a European buyer will ask for in a tender. Values and clause references are typical for the class; the notified body and the product standard edition decide the final list.

- Two families, one file: EN 50131 proves the detector and its power supply; IEC 62133-1 and IEC 61951-2 prove the cells and the pack.
- Grade decides standby: EN 50131-1 grades 1-4 set the risk level, and EN 50131-6 turns that into a standby duration for the power supply.
- EN 50131-2-9 is the product standard: active infrared intrusion detectors are tested for detection performance, masking, tamper and environmental class.
- Environmental class is not IP: EN 50130-5 classes I-IV describe temperature, humidity and vibration; IEC 60529 describes water and dust ingress. A product needs both claims.
- EMC is an alarm standard: EN 50130-4 applies, and the radio adds the RED with EN 300 220 for 868 MHz and EN 301 489 for EMC.
- Battery abuse is IEC 62133-1:2026: overcharge, forced discharge, external short, impact and thermal abuse, on cells and on packs.
- Transport differs by mode: UN 3496 Class 9 by sea, IATA A199 not restricted by air; UN 38.3 does not apply to NiMH.
- Type test does not prove a site: alignment, foliage, frost and maintenance are installation issues, and the manual has to carry them.


## Two standard families cover this product

The alarm family starts at system level with EN 50131-1, which defines grades, zones, tamper and reporting. It continues with the product standard EN 50131-2-9 for active infrared detectors, the EMC standard EN 50130-4, the environmental standard EN 50130-5, and the power supply standard EN 50131-6.

The battery family starts at cell level with IEC 61951-2 for performance and IEC 62133-1 for safety, moves to pack level with IEC 61959 for mechanical tests, and ends with the transport regulations. The two families meet in the power supply clause, where the alarm standard asks for a standby duration and the battery standard says what the pack can deliver.

A tender response that presents only one family is incomplete. A CE declaration that cites only the battery standard does not address the detector function, and a detector certificate that does not state the fitted pack does not address the battery. The file needs both, cross-referenced.


| Family | Standard | Scope | Evidence |
| --- | --- | --- | --- |
| Alarm system | EN 50131-1 | grades, zones, tamper, reporting | system certificate |
| Detector | EN 50131-2-9 | active infrared detector performance | product certificate |
| EMC | EN 50130-4 | immunity and emission for alarm systems | test report |
| Environment | EN 50130-5 | classes I-IV, temperature and humidity | test report |
| Power supply | EN 50131-6 | standby duration by grade | design calculation |
| Cell safety | IEC 62133-1:2026 | abuse tests on nickel cells and packs | cell and pack report |
| Cell performance | IEC 61951-2:2017+A1:2022 | capacity, retention, cycle life | type test report |



## EN 50131-1 grades decide the power supply

The grade is a statement about the value of what is protected and the likelihood of an attack. Grade 1 is low risk, grade 2 is low-to-medium, grade 3 is medium-to-high and grade 4 is high risk. A residential garden beam is usually grade 2; a commercial perimeter may be grade 3; a critical site is grade 4.

The grade propagates into the power supply through EN 50131-6, which defines how long the system must continue to operate without mains. For a solar product the question is reframed rather than avoided: the pack is the standby source, so its usable energy must cover the required duration plus the autonomy the site needs for cloudy weather.

A grade 2 residential unit with a 12 h standby requirement is a 1.3 Wh night plus a margin, which is the 3S 4 Ah case in the selection paper. A grade 3 unit with a 60 h requirement and a heater is a different pack, and the certificate has to state which one was tested.


| Grade | Risk level | Typical application | Standby expectation | Pack implication |
| --- | --- | --- | --- | --- |
| Grade 1 | low | garden, shed | short | 3S 2 Ah |
| Grade 2 | low to medium | residential perimeter | 12-24 h | 3S 4 Ah |
| Grade 3 | medium to high | commercial perimeter | 24-60 h | 3S 8-10 Ah |
| Grade 4 | high | critical site | 60 h+ | dual pack or Li-ion |
| Solar variant | grade stated by vendor | off-grid perimeter | site-defined | autonomy must exceed standby |



## EN 50131-2-9 is the detector test

EN 50131-2-9:2019 is the product standard for active infrared intrusion detectors. It covers detection performance at the declared range, the behaviour of the unit when the beam is gradually obscured, the masking detection function, the tamper protection and the environmental class.

The detection test is the one that constrains the emitter. The standard requires the detector to respond to a target crossing the beam at a defined speed, and to not respond to small animals or to slow environmental changes. A firmware that reduces the pulse rate to save energy changes the response time and must be re-tested.

The masking test is the one that constrains the receiver. A unit that cannot tell a spider web from a masked window will either false-alarm or fail to detect masking, and both are non-conformities. The AGC range, the optical hood and the window coating are the design answers, and they are all visible to the test house.


| Test | What it proves | Design lever | Common failure |
| --- | --- | --- | --- |
| Detection range | declared distance at defined target | emitter power and lens | range claimed in clear air only |
| Response time | alarm within the window | pulse rate and firmware | energy-saving slow pulse |
| Masking detection | window blocked is reported | AGC limit and coating | spider web or dew false alarm |
| Tamper | housing opened is reported | switch and magnet | switch defeated by mounting |
| Environmental class | temperature and humidity range | housing and heater | condensation on the window |
| Alignment tolerance | installation window | lens and bracket | manual does not state it |



## Environmental class and IP are different claims

EN 50130-5 defines environmental classes for alarm equipment. Class I is indoor controlled, class II is indoor general, class III is outdoor sheltered and class IV is outdoor severe. The class sets the temperature range, the humidity cycle and the vibration that the unit must survive.

IEC 60529 defines ingress protection. IP65 is a 6.3 mm jet at 12.5 L/min from any direction; IP66 is a 12.5 mm jet at 100 L/min; IP67 is immersion at 1 m for 30 minutes. A beam head mounted on a post in driving rain needs IP65 at minimum and IP66 if the installation exposes it to pressure washing.

Impact is a third claim. IEC 62262 IK08 is a 5 J impact, which is a 1.7 kg hammer dropped from 300 mm, and it is the level usually specified for outdoor security housings. A unit that passes IP66 and fails IK08 will be destroyed by the first strimmer.


| Claim | Standard | Level | Test | What it proves |
| --- | --- | --- | --- | --- |
| Environmental class III | EN 50130-5 | -25 to +55 C, sheltered | climatic cycle | outdoor use, sheltered |
| Environmental class IV | EN 50130-5 | -25 to +70 C, severe | climatic cycle plus vibration | exposed perimeter |
| IP65 | IEC 60529 | jet 12.5 L/min | IPX5 | rain from any direction |
| IP66 | IEC 60529 | jet 100 L/min | IPX6 | pressure washing |
| IP67 | IEC 60529 | 1 m, 30 min | IPX7 | temporary flooding |
| IK08 | IEC 62262 | 5 J | hammer 1.7 kg, 300 mm | mechanical abuse |



## EMC and radio: EN 50130-4 and the RED

EN 50130-4 is the EMC standard for alarm systems. It requires immunity to electrostatic discharge, radiated fields, fast transients, surges and conducted disturbances, and it limits emission so the detector does not interfere with other equipment. The levels are higher than for consumer electronics because the product must not fail under attack.

A radio link adds the Radio Equipment Directive 2014/53/EU. For 868 MHz the harmonised standard is EN 300 220-2, which sets the duty cycle, the power and the channel spacing; for 2.4 GHz it is EN 300 328. EMC for the radio is EN 301 489-1 and the relevant part 3.

The battery interacts with EMC in two ways. A transient on the panel cable can reach the pack through the charger, so the TVS and the reverse FET are part of the EMC design, not just the protection design. And a pack with high resistance can brown out the receiver during a burst, which turns an immunity test into a functional failure.


| Test | Standard | Level | Effect on the pack design |
| --- | --- | --- | --- |
| ESD | EN 50130-4 | contact and air discharge | TVS and grounding |
| Radiated immunity | EN 50130-4 | 3-10 V/m | receiver filtering |
| Fast transient | EN 50130-4 | 1-2 kV on power lines | panel cable TVS |
| Surge | EN 50130-4 | 1-2 kV | charger input clamp |
| Radio duty cycle | EN 300 220-2 | 1% or LBT | supervision interval |
| Radio EMC | EN 301 489-1/-3 | harmonised | module selection |



## Battery safety and transport

IEC 62133-1:2026 is the safety standard for nickel cells and packs. It requires overcharge at a defined current and time, forced discharge, external short circuit, impact, vibration, thermal abuse, and for packs, a check that the cells are correctly matched and that the housing contains the failure.

IEC 61951-2:2017 with amendment A1:2022 is the performance standard. It defines the capacity test at 0.2C to 1.0 V, the charge retention test after 28 days, the cycle life test and the high-rate discharge test. A pack datasheet that quotes capacity without the test conditions is not a specification.

Transport is mode-specific. Sealed NiMH is Class 9 under UN 3496 for sea transport, and it is not restricted under IATA A199 for air. UN 38.3 applies to lithium cells and batteries and does not apply here, which is one of the practical advantages of the chemistry for a product that ships worldwide.


| Test | Standard | Condition | Pass criterion |
| --- | --- | --- | --- |
| Overcharge | IEC 62133-1:2026 | defined current, 7 h | no leakage, no fire, no venting |
| Forced discharge | IEC 62133-1:2026 | reversed cell in a string | no fire, no rupture |
| External short | IEC 62133-1:2026 | 0.1 ohm, 1 h | no fire, case below limit |
| Thermal abuse | IEC 62133-1:2026 | ramp to 130 C | no fire, no explosion |
| Capacity | IEC 61951-2 | 0.2C to 1.0 V at 20 C | at least declared Ah |
| Charge retention | IEC 61951-2 | 28 days at 20 C | at least declared percentage |
| Sea transport | UN 3496 | Class 9 | marked and documented |
| Air transport | IATA A199 | not restricted | no UN 38.3 report required |



## The evidence matrix a buyer will ask for

A European tender for a solar beam barrier will ask for the system certificate, the detector test report, the EMC report, the environmental report, the IP and IK reports, the battery safety report, the transport statement and the declaration of conformity. Missing one document delays the award, not the shipment.

The matrix should map each claim to one document and one issuer. A claim that cites a standard without a report is a marketing statement; a report that cites a standard edition that has been withdrawn is a liability. The edition numbers matter, because EN 50131-2-9 and IEC 62133-1 have both been revised in the last decade.

For the pack specifically, the buyer will ask three questions: which cell, which protection, and which test report. The answers should be the cell manufacturer and part number, the PTC and fuse ratings, and the IEC 62133-1 report with the laboratory name and the date.


| Layer | Document | Issued by | Covers |
| --- | --- | --- | --- |
| System | EN 50131-1 certificate | notified body | grade and functions |
| Detector | EN 50131-2-9 report | test laboratory | range, masking, tamper |
| EMC | EN 50130-4 report | test laboratory | immunity and emission |
| Environment | EN 50130-5 report | test laboratory | class III or IV |
| Ingress | IEC 60529 report | test laboratory | IP65 or IP66 |
| Impact | IEC 62262 report | test laboratory | IK08 |
| Battery | IEC 62133-1:2026 report | cell and pack laboratory | abuse safety |
| Transport | UN 3496 statement | manufacturer | Class 9 sea, A199 air |



## What a type test does not prove

A type test proves that one sample, in one laboratory, on one day, met a clause. It does not prove that the production unit is the same, that the installation is correct, or that the fifth winter will be like the first. Those are quality, commissioning and maintenance questions.

For a solar beam barrier the gap between type test and site is wide. Alignment within the declared tolerance, foliage that grows into the beam, frost on the window, a panel that is shaded by a new sign, and a pack that is never replaced are all site issues. The manual and the maintenance schedule are part of the product.

The honest claim is therefore narrow: the unit meets EN 50131-2-9 at grade 2, class III, IP65, IK08, with a pack tested to IEC 62133-1:2026. That sentence is defensible. A sentence that says the product never false-alarms does not survive its first fog.


| Gap | What the test covers | What it does not | Mitigation |
| --- | --- | --- | --- |
| Production | one sample | unit-to-unit variation | routine test and batch audit |
| Alignment | declared tolerance | installer skill | alignment scope and checklist |
| Foliage | clear beam | growth over seasons | maintenance interval |
| Frost | cold chamber | freezing rain on a window | heater or coating |
| Panel | nominal harvest | shading and dirt | site survey and cleaning |
| Pack ageing | beginning of life | fifth winter capacity | replacement schedule |

## Syndication and live links

- Canonical Ueeshop article: https://weijiangpower.com/news/testing-certifying-nimh-packs-solar-active-infrared-beam-barriers-en-50131-2-9-en-50131-1-en-50130-4-5-ip65-ik08-iec-62133-1-un-3496
- GitHub note: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH65-S06C.md
- Series index: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH65-INDEX.md
- LinkedIn company page: https://www.linkedin.com/company/weijiang-power
- Facebook brand page: https://www.facebook.com/profile.php?id=61593945272969
- WhatsApp channel: https://whatsapp.com/channel/0029Vb9GVbiADTO7kZ926F3e

All currents, energies and runtimes are design values. Verify the actual emitter duty cycle, receiver AGC range, heater duty and local winter solar yield before production.

