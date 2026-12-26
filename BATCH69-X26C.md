# 2026 Christmas Solar String Lights Testing and Certification: The 12-Day Outdoor Soak Before the Season Starts

**Series:** 2026 Christmas Solar String Lights NiMH Power · X26C · C · Test and certification  
**Canonical:** https://weijiangpower.com/news/2026-christmas-solar-string-lights-testing-certification  
**Publisher:** Weijiang Power (Huizhou Shenzhou Super Power Technology)  
**Scope:** NiMH cells and packs for solar string lights. Lithium is mentioned only as a boundary, not as a product claim.

Christmas solar string lights are seasonal, but their failures are not. A pack that passes a room-temperature capacity test can still fail after a week of rain, a freezing night and a hot shipping container. A controller that meets conducted-emission limits on a bench can still reset when the LEDs flash at -10 C. The test plan has to reproduce the season, not just the catalogue.

This is the test and certification paper of the 2026 Christmas solar string light series. It maps the standards that commonly apply to a solar LED string light with a NiMH pack, then sets out a practical 12-day outdoor soak and a cold-chamber check. It does not replace the notified-body or accredited-lab route; it is the pre-compliance and production-audit plan that prevents surprises at that step.


## Key facts at a glance

Standards and their editions change; the table below is a typical map for a low-voltage outdoor LED string light with a NiMH battery, not a legal opinion. Confirm the exact scope and current edition with your test lab for the destination market.

- EN 60598-2-20 covers lighting chains and is used with EN 60598-1; outdoor seasonal lighting chains are a typical scope.
- EN 62471 assesses photobiological safety of lamps and lamp systems, including blue-light hazard for white LEDs.
- EMC for lighting equipment typically uses EN 55015 (emissions), EN 61547 (immunity) and EN 61000-3-2 (harmonics) where applicable.
- IEC 62133-1:2017 is the safety standard for portable sealed nickel systems, including NiMH cells and batteries; IEC 62133-2 covers lithium.
- UN 3496 is the transport entry for nickel-metal hydride batteries; cells and packs need a UN 38.3-style test summary and proper packing.
- EU RoHS and the Batteries Regulation (EU) 2023/1542 apply alongside product safety and EMC requirements.
- A practical outdoor soak is 12 days: 8 rain/condensation cycles, 4 frost cycles, 8 dark nights and a daily runtime log.
- End-of-line testing should include 100% charge-discharge, OCV, current draw and a 1-hour LED burn-in on every unit.


## The standards map: what applies and why

A solar LED string light is a low-voltage lighting chain with an integrated battery and charger. In the European Union, the main product safety standard is EN 60598-2-20 for lighting chains, used together with EN 60598-1. The standard covers construction, wiring, protection against electric shock, thermal behaviour and mechanical strength. For an outdoor product, the enclosure and connections also need to meet the IP rating claimed on the label.

The NiMH pack is a portable sealed secondary battery. IEC 62133-1:2017 is the safety standard for nickel systems and is the right reference for NiMH cells and batteries; IEC 62133-2 is for lithium. The battery pack should be tested for external short circuit, overcharge, forced discharge and mechanical abuse as applicable. The cell manufacturer's UN 3496 test summary and the pack's transport documents are separate from the IEC 62133 report.

EMC and photobiological safety are often overlooked in cheap seasonal products. EN 55015 limits conducted and radiated disturbances from lighting equipment; EN 61547 covers immunity; EN 61000-3-2 limits harmonics for equipment above the relevant input current. EN 62471 covers photobiological safety, including blue-light hazard from white LEDs. If the product has a remote control, the radio module may need RED or FCC certification depending on the market.


| Area | Typical standard | What it covers | When to test |
| --- | --- | --- | --- |
| Lighting chain safety | EN 60598-2-20 with EN 60598-1 | construction, wiring, thermal, mechanical | design freeze and production |
| Photobiological | EN 62471 | blue-light and UV hazard | LED and diffuser selection |
| EMC emissions | EN 55015 | conducted and radiated disturbance | controller and LED driver |
| EMC immunity | EN 61547 | ESD, surge, burst, voltage dips | controller and panel input |
| NiMH battery safety | IEC 62133-1:2017 | cell and pack abuse tests | cell and pack qualification |
| Transport | UN 3496, UN 38.3 test summary | shipping declaration and packing | before first shipment |
| Hazardous substances | RoHS; EU Batteries Regulation 2023/1542 | restricted substances, labelling, due diligence | bill of materials review |



## Battery safety: IEC 62133-1 and the pack abuse tests

IEC 62133-1 tests a cell and a battery as a system. Typical tests include external short circuit, overcharge, forced discharge, mechanical shock, vibration, thermal abuse and incorrect installation. The purpose is to show that the cell does not vent, rupture or catch fire under foreseeable abuse. A NiMH cell is more tolerant than a lithium cell, but a 3S pack can still overheat if one cell is driven into reversal or if the pack is shorted through a thin wire.

For a Christmas string light, the most relevant tests are external short circuit, overcharge and forced discharge. The pack should have a fuse or PTC, and the controller should stop charging at the cell voltage limit. The test lab will ask for the pack construction, the cell datasheet, the protection components and the charge and discharge limits. A pack without a readable label and a protection schematic is likely to fail the documentation review before testing starts.

The pack should also be tested at the product level. A cold-chamber discharge at -10 C with the LEDs in flashing mode can reveal voltage sag and controller reset that a cell-level test misses. A 12-day outdoor soak can reveal water ingress and corrosion. Treat the IEC 62133 report as the safety baseline and the product-level tests as the field validation.


| Test | Typical condition | Sample size | Pass criterion |
| --- | --- | --- | --- |
| External short circuit | pack terminals shorted at 20 C | 5 cells or packs | no fire, no explosion, no leakage |
| Overcharge | charge at specified rate to 1.5x limit | 5 cells or packs | no fire, no rupture |
| Forced discharge | cell forced to 0 V or reverse | 5 cells | no fire, no leakage |
| Mechanical shock | 1500 g, 6 ms, 6 directions | 5 cells or packs | no fire, no explosion |
| Thermal abuse | 130 C oven | 5 cells | no fire within specified time |
| Pack over-discharge | 3S pack to 3.0 V under load | 3 packs | controller cut-off before cell reversal |



## Electrical and thermal performance: cycle life and cold

A Christmas product is charged and discharged every day for four to six weeks. A 45-day season at one cycle per day is only 45 cycles, but a product that is stored and topped up for a year may see 100-200 cycles. The cycle-life test should use the actual depth of discharge and temperature, not a 100% DoD room-temperature cycle. A 4.0 Ah pack cycled to 80% DoD at 20 C should retain at least 80% of its rated capacity after 500 cycles; at -10 C the capacity is lower but the cycle life should not collapse.

The cold test should include both discharge and charge. Discharge at -10 C with a 0.2C load and a flashing LED load; record voltage, runtime and controller reset. Charge at -10 C and confirm the controller inhibits charge; then warm the pack to +5 C and confirm charge resumes. The test should be run on at least three production-representative packs, not one hand-built sample.

Thermal testing in the enclosure is equally important. A sealed box in summer sun can reach 50-60 C. A 4.0 Ah pack at 55 C has a higher self-discharge rate and a shorter life. Run a 4-hour solar soak at 45 C ambient with the panel at 1000 W/m2 if the chamber allows, and record the cell temperature. If the cell exceeds 50 C, add ventilation, a light-coloured housing or a thermal barrier.


| Test | Condition | Duration | Measurement | Acceptance |
| --- | --- | --- | --- | --- |
| Cycle life | 80% DoD, 20 C, 0.2C | 500 cycles | capacity retention | >=80% of rated |
| Cold discharge | -10 C, 0.2C and flashing | to 3.0 V cut-off | runtime, voltage sag | >=70% of 25 C runtime |
| Cold charge inhibit | -10 C charge attempt | 2 h | charge current | no charge below 0 C |
| Thermal soak | 45 C ambient, 4 h | 4 h | cell and PCB temperature | cell <=50 C |
| Storage | 45 C, 28 days | 28 days | OCV, capacity, leakage | no leakage, capacity >=90% |
| Vibration | pack and enclosure | 2 h per axis | solder joints, connector | no open circuit or chattering |



## Outdoor and mechanical tests: IP, rain, frost and UV

The claimed IP rating must be tested on production-representative units, not on a prototype with extra sealant. For an outdoor Christmas string light, IP65 is a practical minimum for the controller and connectors; IP44 is acceptable for the LED string if the connectors are protected. Test rain at the specified flow rate and angle, then check for water inside the enclosure and around the cells. A drop of water on the PCB can cause leakage current and corrosion even if the product still works.

Frost and freeze-thaw cycles are more damaging than steady cold. Water enters a seal, freezes, expands and opens the seal further. A practical test is 4 freeze-thaw cycles: 4 hours at -15 C, 4 hours at +25 C, repeated. After the cycles, repeat the IP check and the insulation test. Also test the cable gland and the panel connector, which are the most common water entry points.

UV and aging matter for a product that is sold as outdoor. The housing, cable jacket and LED diffuser should be UV-stable. A 500-hour UV exposure test at 340 nm or a 1000-hour xenon-arc test can reveal yellowing and embrittlement. For a seasonal product, a shorter 250-hour screening test is reasonable, but the material data sheet should confirm UV stabilization. Avoid PVC cable jackets that become brittle in cold; use rubber or UV-stabilized TPE.


| Test | Method | Duration or cycles | Post-test check | Typical failure |
| --- | --- | --- | --- | --- |
| IP rain | IPX5 jet or IPX4 splash | 10 min per position | internal water, insulation | seal at cable gland |
| Freeze-thaw | -15 C to +25 C, 4 h each | 4 cycles | IP repeat, case cracks | seal hardening, connector crack |
| UV screening | UV-A 340 nm or xenon | 250-500 h | yellowing, brittleness | cheap ABS or PVC |
| Cable flex | bend at low temperature | 5000 cycles | conductor break, jacket crack | thin or PVC cable |
| Vibration | 10-55 Hz, 2 h per axis | 6 h | connector, solder joint | loose JST connector |
| Drop | 1 m drop on hard surface | 6 orientations | case, cell, LED | cracked housing, dislodged cell |



## EMC, photobiological and LED performance

The LED driver is a switching circuit and must meet EMC limits. EN 55015 covers conducted and radiated emissions; EN 61547 covers immunity. A boost converter with a fast edge and a long LED cable can radiate above the limit, especially around 30-230 MHz. A small ferrite bead, a shorter LED cable or a slower switching edge may be enough. Test with the full LED string connected, because the cable is part of the antenna.

EN 62471 assesses photobiological safety. White LEDs can have a blue-light hazard if the luminance is high, but a diffused Christmas string light is usually in the exempt or low-risk group. The test should be done on the final LED, diffuser and drive current, because increasing the current or removing the diffuser can change the result. Keep the test report with the product file so the label and the marketing claim match the tested configuration.

LED performance should be checked at the beginning and end of the soak. Measure total lumen output, colour temperature and power at the pack. A 10% drop in output after 12 days is a warning sign of thermal design or LED bin problems. Also check flicker: a camera looking at the LEDs should not show strong banding in steady mode. If it does, the PWM frequency is too low, typically below 200 Hz, or the boost loop is unstable.


| Test | Standard or method | Condition | Acceptance | Note |
| --- | --- | --- | --- | --- |
| Conducted emissions | EN 55015 | 150 kHz-30 MHz | below class B limit | test full LED string |
| Radiated emissions | EN 55015 | 30 MHz-1 GHz | below limit | cable layout matters |
| ESD immunity | EN 61547 | contact and air discharge | no reset or damage | test panel and connector |
| Photobiological | EN 62471 | final LED and diffuser | exempt or low risk | record drive current |
| Lumen maintenance | initial vs after soak | 12 days | >=90% initial | same camera and setup |
| Flicker | camera or photodiode | steady mode | no visible banding | PWM above 200 Hz |



## Transport and labelling: UN 3496 and the shipping file

NiMH batteries are class 9 dangerous goods for transport when shipped as stand-alone batteries or packs. UN 3496 is the entry for nickel-metal hydride batteries. The shipper needs a test summary, safety data sheet, packing certificate where applicable and compliant outer packaging. The exact requirements depend on the mode of transport, the size of the pack and whether the batteries are packed with equipment or contained in equipment. Confirm with the forwarder before the first shipment.

The pack label should show the model, voltage, capacity, cell chemistry, date code and polarity. The product label should show the input rating from the solar panel, the battery type, the manufacturer or importer and the warnings. For the EU, the Batteries Regulation requires battery labelling, removable battery provisions where applicable, and due diligence for supply chains. A seasonal product sold online also needs the responsible person and product safety information on the listing.

Keep the test file together: IEC 62133-1 report, UN 3496 test summary, EMC and EN 60598-2-20 reports, EN 62471 report, RoHS and battery declarations, and the production inspection records. A buyer or customs officer may ask for these years after the shipment. A single PDF index with file names and revision dates saves time and prevents a shipment from being held.


| Document | Who issues it | When needed | Keep for |
| --- | --- | --- | --- |
| IEC 62133-1 report | accredited test lab | design qualification | product life plus 5 years |
| UN 3496 test summary | cell or pack test lab | every battery shipment | product life plus 5 years |
| SDS | cell or pack supplier | every battery shipment | current revision |
| EN 60598-2-20 report | accredited test lab | EU market | product life plus 5 years |
| EMC and EN 62471 reports | accredited test lab | EU market | product life plus 5 years |
| RoHS and battery declaration | manufacturer | EU market | current revision |



## The 12-day outdoor soak protocol

The 12-day soak is a production-representative screen, not a substitute for accredited testing. Install three complete products outdoors on a test wall facing the worst available direction for winter sun. Log panel voltage, pack voltage, LED current and runtime every night. Each day, apply 30 minutes of water spray in the morning and check for water ingress. On four of the nights, move one unit to a -10 C freezer for 4 hours and return it to the outdoor wall for the evening run.

The daily log should record the start and end of the LED run, the average LED current, the pack voltage at dusk and dawn, the panel charge current at noon and the weather. Photograph each unit daily. After 12 days, open the enclosure and inspect for corrosion, water stains, cracked seals and discoloured cells. Measure capacity on a bench tester and compare it with the pre-soak capacity. A loss of more than 10% is a fail and should trigger a design review.

The soak should include at least one unit with a deliberately weakened panel (shaded to 50%) to simulate a bad installation. That unit will cycle the pack deeper and reveal over-discharge and charge-recovery problems. It should still recover when the shade is removed. A product that cannot recover from a deep discharge is not ready for a market where users mount the panel under an eaves or behind a tree.


| Day | Weather or chamber | Action | Key measurement | Pass criterion |
| --- | --- | --- | --- | --- |
| 1-3 | Outdoor, natural sun | install, baseline capacity | runtime, panel current | runtime within 10% of design |
| 4-5 | Rain spray 30 min/day | spray, inspect | internal water | no water on PCB or cells |
| 6 | Freezer -10 C, 4 h | cold discharge | runtime, voltage sag | >=70% of warm runtime |
| 7-8 | Outdoor, one unit shaded 50% | deep cycle | dawn voltage, recovery | no cut-off below 3.0 V |
| 9-10 | Freeze-thaw 2 cycles | seal check | case and connector cracks | no cracks or leaks |
| 11-12 | Outdoor, capacity retest | open, inspect, test | capacity retention | >=90% of pre-soak |



## Lot release and what to audit at the factory

Every production unit should have a 100% end-of-line test: charge, discharge, OCV, LED burn-in and a visual check. The burn-in should run for at least one hour in the brightest mode, because a weak boost stage or a cold solder joint may pass a short flash test and fail after ten minutes of heat. Record the test result by serial number or lot code so a field return can be traced.

Audit the incoming cells and the pack assembly. Check the cell lot, capacity and internal resistance sample, the nickel strip weld pull test, the NTC resistance at 25 C, the pack OCV and the label. Audit the charger and controller sample for the charge limit and the low-voltage cut-off. Keep the test records with the lot. A factory that cannot show a charge-limit test or an NTC check is not ready to make a winter product.

Weijiang Power supplies custom NiMH battery packs with matched cells, NTC thermistors, connector harnesses and UN 3496 transport documentation, and supports customers through the pack-level test plan described here. Contact Jorgen at +86 138 2991 8525 to arrange a sample pack and a joint test plan for your 2026 Christmas solar string light.


| Audit item | Sample or 100% | Record | Frequency |
| --- | --- | --- | --- |
| Cell OCV and capacity | sample per lot | capacity, IR, OCV | each cell lot |
| Spot-weld pull test | sample per shift | pull force, weld appearance | each shift |
| NTC resistance at 25 C | 100% | 10 kOhm +/-5% | each pack |
| Pack OCV and charge | 100% | voltage, charge current | each pack |
| LED burn-in, 1 h | 100% | current, pass/fail | each unit |
| Cold-chamber sample | 3 per lot | runtime at -10 C | each production lot |

## Syndication and live links

- Canonical Ueeshop article: https://weijiangpower.com/news/2026-christmas-solar-string-lights-testing-certification
- GitHub note: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH69-X26C.md
- Series index: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH69-X26-INDEX.md
- LinkedIn company page: https://www.linkedin.com/company/weijiang-power
- Telegram channel: https://t.me/weijiangpower
- WhatsApp channel: https://whatsapp.com/channel/0029Vb9GVbiADTO7kZ926F3e

All currents, energies and runtimes are design values. Verify the actual LED current, flashing duty, controller standby, panel yield and local winter temperature on the production sample before freezing a pack specification.

