# Testing a Solar 4G PTZ Camera NiMH Pack: IEC 62133-1, UN 3496, EMC and Outdoor Soak

**Series:** Solar 4G PTZ Security Camera NiMH Power · S17C · C · Test and certification  
**Canonical:** https://weijiangpower.com/news/solar-4g-ptz-camera-nimh-pack-testing-iec-62133-un3496-outdoor-soak  
**Publisher:** Weijiang Power (Huizhou Shenzhou Super Power Technology)  
**Scope:** NiMH cells and packs. Lithium is mentioned only as a boundary, not as a product claim.

Testing a solar 4G PTZ camera is not one test but a chain of evidence. The cell report supports the pack safety report; the pack report supports the camera's electrical and transport claims; the camera must then pass radio, EMC and environmental tests as a complete product. A gap at any link can turn a good prototype into a delayed launch. This paper lays out a pre-compliance plan that a small engineering team can execute before paying an accredited laboratory.

Applicable standards depend on the destination market, the cellular module, the power level, the enclosure and the installation. The standards named here are the usual starting points for a solar 4G PTZ camera; confirm editions and scope with the laboratory and the module vendor before final submission.


## Key facts at a glance

Typical standards and test targets for a solar 4G PTZ camera; exact editions and country deviations must be confirmed with the market and laboratory.

- Pack under test: 6S1P AA NiMH, 7.2 V, 4.5 Ah, 32.4 Wh, matched cells, bonded NTC, NiMH charge controller.
- Cell and pack safety: IEC 62133-1 (nickel systems) and IEC 61951-2 performance guidance where applicable.
- Transport: UN 3496 for nickel-metal hydride batteries, with the test summary and shipping package check.
- Radio: ETSI EN 301 908 series for LTE, EN 300 328 if 2.4 GHz Wi-Fi is fitted, EN 301 489-1 and -52 for EMC.
- Product safety: EN 62368-1 for audio/video and IT equipment; EN 62471 for IR or visible light sources.
- Environmental: IP66 for outdoor camera and connectors; UV, salt mist and vibration appropriate to the mounting.
- Field validation: 72 h load trace, 30-day outdoor soak in winter, 20-cycle cold pulse and a 300-cycle pack retention test.
- Acceptance: no reset during peak load, no charge below 0 C, no swelling or electrolyte leakage, and no loss of sealing after thermal cycling.


## Build the evidence chain before booking a lab

The first step is to map each claim to a document. The cell supplier provides IEC 62133-1 and UN 3496 evidence for the exact cell model. The pack maker then adds pack-level tests with the protection circuit, NTC, connector and enclosure. The camera maker tests the complete unit for radio, EMC, safety, ingress and functional performance. A certificate for a similar cell or for a lithium battery is not a substitute for the NiMH cell actually used.

A pre-compliance folder should contain the bill of materials, cell datasheet, pack drawing, charger schematic, protection settings, firmware sleep-mode evidence and a sample trace of the peak load. Laboratories can test faster when the product is documented; more importantly, the team discovers gaps in-house while changes are still cheap.


| Evidence layer | Document or test | Owner | What it supports |
| --- | --- | --- | --- |
| Cell | IEC 62133-1 cell report, UN 3496 summary | Cell supplier | Safe cell chemistry and transport |
| Pack | Pack drawing, NTC, protection, pack safety report | Pack maker | Battery assembly safety |
| Camera electrical | Load trace, sleep current, converter margin | Camera team | Battery and converter sizing |
| Camera radio and EMC | EN 301 908, EN 300 328 if used, EN 301 489 | Test lab | Market access and cellular performance |
| Product safety | EN 62368-1, EN 62471 | Test lab | Electrical and optical safety |
| Outdoor | IP66, UV, salt mist, thermal cycling | Test lab | Field reliability |



## Cell and pack safety: IEC 62133-1

IEC 62133-1 covers secondary cells and batteries containing alkaline or other non-acid electrolytes, Part 1 for nickel systems. The test categories include external short circuit, overcharge, forced discharge, crushing, impact, thermal abuse, mechanical shock and vibration, with additional pack considerations for overcharge and over-discharge protection. The exact sample count and preconditioning depend on the edition and on whether the pack is a single cell or a multi-cell battery.

A common pre-compliance mistake is to test only the cell and assume the pack inherits the result. The pack adds a protection circuit, welded tabs, a connector, a fuse, an NTC and an enclosure; each can alter fault behavior. Test the complete pack in its intended orientation and with the intended charger, and verify that the protection MOSFETs can interrupt the short-circuit current without welding shut.


| Test area | Typical sample | Pre-check | Evidence to keep |
| --- | --- | --- | --- |
| External short circuit | Full pack | Measure fault current and fuse let-through | Voltage and current trace |
| Overcharge | Pack with charger | Verify -dV, dT/dt, timer and temperature cut-off | Charger log and cell temperature |
| Forced discharge | Cell or pack | Confirm cell reversal margin | Discharge curve and visual check |
| Crush and impact | Cell and pack | Check welding and separator integrity | Photos and post-test capacity |
| Mechanical shock and vibration | Pack in enclosure | Verify NTC and tab integrity | Continuity and capacity after test |



## Transport and shipping: UN 3496

Nickel-metal hydride batteries are classified under UN 3496 for transport. The precise entry and packaging requirements depend on the battery type, whether it is packed with equipment or contained in equipment, and the mode of transport. The supplier should provide a UN 3496 test summary for the exact cell, and the camera maker should confirm that the pack is protected against external short circuit and that the shipping carton meets the applicable packing instructions.

Do not assume that a NiMH pack is automatically "non-hazardous" or that an air carrier will accept it without documentation. For a small camera, the pack may be installed in the equipment or packed separately; each configuration has a different declaration. Keep the test summary, safety data sheet, battery declaration and package drop test together, because a forwarder may ask for all four.


| Shipping configuration | Pack status | Required check | Owner |
| --- | --- | --- | --- |
| Pack installed in camera | Protected against short circuit | UN 3496 summary and declaration | Camera maker and forwarder |
| Pack packed with camera | Separate or bagged | Packing instruction and drop test | Pack maker |
| Spare battery | Individual protection | Label, declaration and carrier acceptance | Logistics team |
| Prototype by air | Small quantity | Carrier pre-approval | Project lead |



## Radio, EMC and product safety

The cellular module determines the radio compliance route. An LTE module typically requires ETSI EN 301 908-1 and the applicable part for the operating bands, plus EN 301 489-1 and EN 301 489-52 for EMC. If the camera also has 2.4 GHz Wi-Fi, add EN 300 328; if it has a 24 GHz radar for presence detection, the applicable short-range device standard is different. A pre-certified module still needs correct antenna matching, supply decoupling and a clean ground plane in the host product.

Product safety for a camera and its power adapter is commonly assessed to EN 62368-1. The IR LED array and any visible spotlight raise optical safety questions under EN 62471, especially if the user can stand close to the illuminator. The 12 W solar panel is a separate component; check its insulation, connector polarity, reverse-current protection and UV rating as part of the system.


| Function | Typical standard | Pre-compliance check | Failure mode to watch |
| --- | --- | --- | --- |
| LTE radio | EN 301 908-1 and applicable parts | Antenna tuning, SAR if body-worn, TX power | Desensitization by buck converter noise |
| EMC | EN 301 489-1, EN 301 489-52 | Radiated emissions during LTE attach and PTZ | Motor brush noise and camera clock harmonics |
| Wi-Fi, optional | EN 300 328 | Coexistence with LTE | 2.4 GHz antenna coupling |
| Product safety | EN 62368-1 | 49 V or less, but check energy source and enclosure | Battery short circuit and charger fault |
| Light safety | EN 62471 | IR illuminator irradiance at 200 mm | Unenclosed IR LED or pulse drive |



## Environmental and ingress testing

An outdoor camera is sold on its ability to survive weather, so IP66 is a minimum for dust and powerful water jets. Test the complete unit after thermal cycling and after the cable gland or connector has been mated several times; a seal that passes a new sample may fail after the polymer has aged. If the camera is installed near the sea, add a salt-mist test to the qualification plan.

Solar loading is another environmental load. A black enclosure in full sun can heat the NiMH pack above 45 C, where charge must pause. Add a thermocouple to the cell body and run a solar-soak test with the panel connected. If the pack reaches the charge cut-off, the product still works, but the energy budget must account for the lost charging hours. UV exposure also checks the panel, cable jacket and mounting clips.


| Test | Condition | Sample | Pass criterion | Notes |
| --- | --- | --- | --- | --- |
| IP66 | Water jet and dust | Complete camera with connectors | No water ingress at optics or PCB | Test after thermal cycle |
| Thermal cycle | -20 to 60 C, 10 cycles | Camera and pack | No condensation fault; NTC stable | Monitor charge inhibit |
| Solar soak | 1000 W/m2 for 4 h | Black enclosure | Pack below 45 C or charge pauses | Record cell and PCB temperature |
| Salt mist | 5 percent NaCl, 48 h | External metal and connector | No corrosion or contact resistance change | For coastal installations |
| Vibration and drop | Transport profile | Pack and camera | No tab crack; NTC remains bonded | Inspect after capacity test |



## Cold pulse and cycle life

The most valuable test for this camera is a cold pulse sequence. Soak a fresh and an aged 6S pack at -10 C for 12 hours, then trigger an LTE attach, IR array and simultaneous pan-tilt start. Record pack voltage, modem current and motor current. The camera must not reset, the motor must not stall and the converter must not enter hiccup mode. Repeat at -20 C if the product claims operation there; otherwise state the lower limit clearly in the datasheet.

Cycle life is usually quoted at 25 C and 0.2-0.5 C. A solar camera cycles shallowly and spends most of its life at partial state of charge, which can be gentler than a full daily cycle but still causes capacity fade. A 300-cycle test at 50 percent depth of discharge with a monthly rest is more representative than 500 full cycles. Measure capacity, internal resistance and self-discharge every 50 cycles.


| Test | Condition | Duration or cycles | Measurement | Pass criterion |
| --- | --- | --- | --- | --- |
| Cold LTE attach | -10 C, 12 h soak | 20 starts | Pack voltage and reset counter | No reset; above converter cut-off |
| Cold motor start | -10 C | 50 starts | Peak current and rotation | No stall; ramp works |
| Partial cycle life | 30-70 percent SoC | 300 cycles | Capacity and DC resistance | At least 80 percent initial capacity |
| Self-discharge after life | 28 days at 25 C | One check | Retained capacity | Loss no more than 8 percent |
| Storage simulation | 45 C, 30 days | One check | Capacity and swelling | No swelling; at least 80 percent capacity |



## Outdoor soak and field data

A 30-day outdoor soak in the target season closes the gap between bench and field. Mount the camera in the intended orientation, with the panel at the installation angle, and log pack voltage, charge current, event count, cloud keep-alive success and LTE reset events. Include at least one week of poor weather; a December deployment at a northern site is more informative than a sunny September test.

The acceptance criteria should be functional, not just electrical. A camera that remains online, records every event, recovers its full charge after two overcast days and shows no condensation is ready for a pilot. Inspect the pack after the soak for tab corrosion, NTC bond integrity and connector fretting. Take photos and keep the raw CSV so the result can be used in customer or certification discussions.


| Field metric | Logged value | Pass criterion | Review frequency |
| --- | --- | --- | --- |
| Pack voltage | One-second sample | Never below low-voltage cut-off | Daily |
| Charge current | One-minute average | No charge below 0 C | Daily |
| LTE resets | Event counter | Zero in 30 days | Daily |
| Cloud success | Event log | At least 99 percent | Weekly |
| Condensation | Visual inspection | None | After rain and at end |
| Pack inspection | Tabs, NTC, connector | No corrosion or looseness | End of soak |



## Sample matrix and release gate

A practical sample matrix uses three fresh packs for safety, two aged packs for cold and cycle tests, two complete cameras for EMC and radio, and two cameras for the outdoor soak. Keep one uncycled pack as a reference. Label every sample with cell lot, pack date, firmware version and charger setting; a test result without traceability cannot support a release claim.

Release should require a signed evidence table, not a verbal confirmation. The table lists each standard, the sample tested, the result, the test house and the report number. Open items are allowed, but they must have an owner and a date. A camera that has passed every bench test but has no cold pulse data is not ready for a winter launch; a camera with good field data but a missing UN 3496 summary is not ready to ship.


| Gate | Evidence required | Sample count | Decision if missing |
| --- | --- | --- | --- |
| Cell safety | IEC 62133-1 report for exact cell | Supplier report | Do not select the cell |
| Pack safety | Pack report or full pre-compliance data | 3 fresh packs | Hold pilot build |
| Transport | UN 3496 summary and declaration | 1 pack lot | Do not book air freight |
| Radio and EMC | EN 301 908, EN 301 489, Wi-Fi if fitted | 2 cameras | Hold market release |
| Cold pulse | Oscilloscope data at -10 C, aged pack | 2 packs | Hold winter claim |
| Outdoor soak | 30-day log and photos | 2 cameras | Hold mass production |

## Syndication and live links

- Canonical Ueeshop article: https://weijiangpower.com/news/solar-4g-ptz-camera-nimh-pack-testing-iec-62133-un3496-outdoor-soak
- GitHub note: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH70-S17C.md
- Series index: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH70-INDEX.md
- LinkedIn company page: https://www.linkedin.com/company/weijiang-power
- Telegram channel: https://t.me/weijiangpower
- WhatsApp channel: https://whatsapp.com/channel/0029Vb9GVbiADTO7kZ926F3e

All currents, energies and runtimes are design values. Verify the actual PIR standby current, LTE attach and streaming peaks, dual-axis motor inrush, cold capacity and local December solar yield on the production sample before release.

