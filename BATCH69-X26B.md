# 2026 Christmas Solar String Lights NiMH Pack Selection: 3S AA, Low-Self-Discharge Cells and the Cold-Charging Window

**Series:** 2026 Christmas Solar String Lights NiMH Power · X26B · B · Selection and design  
**Canonical:** https://weijiangpower.com/news/2026-christmas-solar-string-lights-nimh-pack-selection  
**Publisher:** Weijiang Power (Huizhou Shenzhou Super Power Technology)  
**Scope:** NiMH cells and packs for solar string lights. Lithium is mentioned only as a boundary, not as a product claim.

Pack selection starts after the load profile, not before it. A Christmas solar string light needs a pack that fits the controller box, accepts the panel's charge current, survives a cold night and still has capacity after eleven months in a warehouse. Those four requirements point to different cells and different pack constructions, and the cheapest AA cell usually fails at least one of them.

This is the selection paper of the 2026 Christmas solar string light series. It compares 1S, 2S and 3S packs, low-self-discharge and standard NiMH, capacity and winter derating, cold-charging protection and the mechanical details that decide whether the product survives a rainy December. The third paper covers testing and certification.


## Key facts at a glance

The comparisons below use representative AA NiMH cells and a 3.6 V solar string light controller. Values are design guidance, not a specification of every cell on the market.

- A 3S NiMH pack has 3.6 V nominal, 4.2-4.35 V full charge and about 3.0 V cut-off; it suits a 4.2 V LED boost with lower input current than a 2S pack.
- A 2S pack at 2.4 V needs about 1.5 times the input current for the same LED power and is common only in low-cost 50-100 LED sets.
- Low-self-discharge NiMH loses about 2-3% per month at 20 C; standard NiMH can lose 15-20% per month and needs a top-up charge before the season.
- A 3S2P AA pack at 4.0 Ah uses six cells; a 3S3P at 6.0 Ah uses nine; a 3S4P at 8.0 Ah uses twelve. The box and weight grow with the count.
- NiMH charge acceptance falls sharply below 0 C; a pack thermistor and a charger inhibit are required for outdoor winter products.
- Pack internal resistance rises at -10 C, so peak LED current in flashing modes must be tested cold, not only at room temperature.
- A 10 kOhm B3950 NTC bonded to the cell stack is a practical low-cost temperature sensor for a solar controller.
- An IP65 controller box with a breathable vent, UV-stable plastic and a serviceable battery compartment balances water protection and heat.


## From load profile to pack requirements

The load profile gives three numbers: nightly charge, peak current and operating temperature. For a 100 LED steady string, nightly charge is about 0.9 Ah and peak current is 0.13 A. For a 200 LED string, nightly charge is about 1.8 Ah and peak current is 0.25 A. These are modest currents for an AA pack, so the selection is driven by capacity, cold performance and self-discharge rather than by high-rate capability.

The panel gives a charge current. A 5 W panel into a 3.6 V pack can deliver up to 1.2 A in bright sun, but in December it usually delivers 0.1-0.4 A. A PWM charger with a 0.1C-0.2C charge rate is gentle and efficient; a fast-charge algorithm is unnecessary and can be harmful if the pack is cold. The pack should accept the panel's current without excessive heating and should have a charge limit set for the cell chemistry.

The enclosure gives the size and wiring constraints. A 3S2P AA pack is about 50 x 45 x 30 mm plus wiring and a thermistor; a 3S4P pack is roughly twice the footprint. The connector must survive outdoor temperature cycling and be keyed so the pack cannot be plugged in reverse. The pack should be removable for service, or at least have a serviceable fuse and thermistor.


| Product | Nightly charge | Peak current | Pack voltage | Typical pack |
| --- | --- | --- | --- | --- |
| 50 LED, steady | 0.4-0.5 Ah | 0.06-0.08 A | 2.4 V or 3.6 V | 2S1P or 3S1P AA 2.0 Ah |
| 100 LED, steady | 0.9 Ah | 0.13 A | 3.6 V | 3S2P AA 4.0 Ah |
| 100 LED, slow fade | 0.65 Ah | 0.11 A | 3.6 V | 3S2P AA 3.0-4.0 Ah |
| 200 LED, steady | 1.8 Ah | 0.25 A | 3.6 V | 3S3P AA 6.0 Ah |
| 300 LED, steady | 2.6 Ah | 0.36 A | 3.6 V | 3S4P AA 8.0 Ah or larger |



## 1S, 2S or 3S: choosing the pack voltage

A single NiMH cell is 1.2 V nominal. A white LED needs about 3.0 V, so a 1S pack requires a boost ratio of 3.5:1 or more. That is workable for a 20-50 LED string at 30-80 mA, but the input current is high, the boost efficiency is lower and the wire drop matters. A 1S pack is also harder to protect against over-discharge because the controller must stop at 0.9-1.0 V per cell under load.

A 2S pack at 2.4 V is the classic low-cost solar string light choice. It uses two AA cells, costs less than a 3S pack and matches a 3 V LED string through a simple boost or a resistor. But for 200-300 LEDs, the input current for the same LED power is 1.5 times the 3S current, and the lower pack voltage makes the boost stage work harder. A 2S pack is fine for a 50-100 LED cheap product; it is not the best choice for a larger or longer-running product.

A 3S pack at 3.6 V is the clean choice for 100-300 LED solar string lights. The pack voltage is close to the LED rail, the boost ratio is only 1.1-1.3:1, the input current is lower and the controller can use a simpler high-efficiency boost. The trade-off is three cells in series, which needs a proper charge limit and cell matching so the weakest cell does not reverse during deep discharge. Use matched cells from the same lot, and a pack supplier who tests the string voltage under load.


| Pack | Nominal | Full charge | Cut-off | Best fit | Main trade-off |
| --- | --- | --- | --- | --- | --- |
| 1S | 1.2 V | 1.45 V | 0.9-1.0 V | 20-50 LEDs | high boost ratio, high input current |
| 2S | 2.4 V | 2.9 V | 1.8-2.0 V | 50-100 LEDs | 1.5x input current versus 3S |
| 3S | 3.6 V | 4.35 V | 3.0 V | 100-300 LEDs | needs matched cells and 3S charge limit |
| 4S | 4.8 V | 5.8 V | 4.0 V | larger strings or 12 V rail | more cells, higher cost, controller overhead |



## Low-self-discharge or standard NiMH

A Christmas product may be manufactured in summer, sit in a distributor warehouse through autumn and be installed in December. Standard NiMH loses 15-20% of its charge per month at 20 C, so a pack charged in June could be flat by December. Low-self-discharge (LSD) NiMH, often sold as ready-to-use, loses about 2-3% per month and retains 70-80% after a year. For a seasonal product that may not see a charge before installation, LSD cells are the default choice.

LSD cells have slightly lower initial capacity than the best standard cells in the same size, but the difference in a solar product is small compared with the self-discharge advantage. A 2.0 Ah LSD AA versus a 2.3 Ah standard AA: after six months without charge, the LSD cell may hold 1.7-1.8 Ah while the standard cell holds 1.0-1.2 Ah. The solar panel will top up the pack in use, but a product that starts the season partially charged is more likely to survive a cloudy week.

The cell's low-temperature performance and cycle life also matter. Ask the supplier for the discharge curve at 0 C and -10 C, not just the 25 C capacity. Ask for the cycle-life test at the intended depth of discharge, and for the storage test at 45 C. A cell that passes 500 cycles at room temperature but loses 20% capacity after a month at 45 C is not suitable for a sealed outdoor controller box.


| Cell type | Self-discharge per month | Retention after 6 months | Cold capacity at -10 C | Fit for Christmas solar |
| --- | --- | --- | --- | --- |
| Standard NiMH AA 2.3 Ah | 15-20% | 35-55% | 65-75% | needs pre-season charge |
| LSD NiMH AA 2.0 Ah | 2-3% | 80-90% | 75-85% | recommended |
| LSD NiMH AA 2.4 Ah | 2-3% | 80-90% | 70-80% | recommended for larger strings |
| Li-ion 18650 | 1-2% | <50% at -10 C | 50-65% | needs heating and different safety case |



## Capacity, winter derating and aging

Nameplate capacity is measured at 25 C and a low discharge rate. In a Christmas product the pack may be at 0 C to -10 C and discharged at 0.1-0.2C, which is not severe for current but does reduce usable capacity. Apply a cold factor of 0.85 at 0 C and 0.75 at -10 C, then an aging factor of 0.9 at end of season, and size the pack from the derated capacity. A 4.0 Ah pack becomes 2.7 Ah usable at -10 C after aging, not 4.0 Ah.

The depth-of-discharge limit is a design choice. Limiting to 80% depth protects cycle life and gives a reserve for a cloudy night; limiting to 100% gets more runtime from the same cells but shortens life and increases the chance of cell reversal in a mismatched 3S string. For a seasonal product that is charged and discharged perhaps 40-60 times per year, 80% depth is a good compromise and should be stated in the specification.

Over-discharge protection must be at the pack or controller level. A 3S pack should cut off at 3.0 V under load, not at 2.4 V. The controller should also have a low-voltage warning or a dimming step before cut-off, so the lights fade rather than switch off abruptly. If the product uses a boost converter, check that the boost does not keep drawing current after the controller's cut-off; a load switch or a boost enable pin is needed.


| Condition | Capacity factor | Usable from 4.0 Ah | Design note |
| --- | --- | --- | --- |
| 25 C, new | 1.00 | 4.0 Ah | datasheet reference |
| 0 C, new | 0.90 | 3.6 Ah | typical winter night |
| -10 C, new | 0.75 | 3.0 Ah | cold snap |
| -10 C, aged 10% | 0.68 | 2.7 Ah | end-of-season planning |
| 25 C, end of season | 0.90 | 3.6 Ah | cycle aging at 80% DoD |



## The cold-charging window

NiMH cells can discharge at low temperature, but charging below 0 C is not safe at normal charge rates. The negative electrode can absorb hydrogen and oxygen recombination is slow, so internal pressure rises. A solar controller must inhibit charging when the pack is below 0 C, or reduce the charge current to a very low trickle if the cell datasheet explicitly permits it. In practice, the simplest safe rule is: no charge below 0 C, resume at +3 C.

The controller needs a temperature sensor on the pack. A 10 kOhm B3950 NTC bonded to the side of the cell stack with thermally conductive tape or adhesive is a low-cost solution. The controller reads the NTC voltage through an ADC and compares it with a table. If the pack is inside a sealed box, the NTC should be on the cells, not on the PCB, because the PCB and the cells can be several degrees apart.

The charger should also limit the charge time and use a -dV or temperature-rise termination. A PWM solar charger with a fixed 1.45 V/cell limit is simple but can overcharge a warm pack in strong sun. A better design uses a 1.45 V/cell limit with a timer or a temperature-compensated limit (about -3 mV/C per cell). The pack supplier should provide the charge limit and the temperature coefficients, and the controller firmware should use them.


| Pack temperature | Charge action | Discharge action | Sensor |
| --- | --- | --- | --- |
| Below -10 C | inhibit | possible with derating | NTC on cells |
| -10 to 0 C | inhibit | derate runtime 25-40% | NTC on cells |
| 0 to +45 C | normal charge, 1.45-1.50 V/cell | normal | NTC on cells |
| +45 to +60 C | reduce current or inhibit | normal with ventilation | NTC on cells |
| Above +60 C | inhibit | fault or dim | NTC on cells |



## Mechanical, IP and connector details

The battery box is part of the battery system. It must keep rain and snow out, allow pressure equalisation, avoid trapping heat and protect the pack from vibration. An IP65 enclosure with a gasket and a breathable vent is a good target; IP67 is better against temporary immersion but can be harder to vent. Avoid a completely sealed box without a vent, because temperature cycling will draw moisture in through the cable glands and the pack will corrode.

The pack should be fixed so it cannot move. Use a foam pad or a moulded bracket, and route the wires with a strain relief. The connector should be keyed, latched and rated for the outdoor temperature range. A JST-style connector is common for the pack-to-controller link, but a small automotive or M8 waterproof connector is more robust for a product that will be installed outdoors and left for a month.

The wire gauge should be chosen for voltage drop at peak current. For a 200 LED string at 0.25 A and a 1 m round-trip cable, 24 AWG copper has about 0.17 V drop, which is 4.7% of a 3.6 V pack; 22 AWG halves that. Use 22-24 AWG for the pack leads and 20-22 AWG for the panel cable. Keep the pack leads short and twisted where possible, and fuse the pack with a resettable PTC or a one-time fuse rated for the wire.


| Item | Recommended | Watch for | Why |
| --- | --- | --- | --- |
| Enclosure | IP65, UV-stable, vented | sealed box with condensation | water and heat balance |
| NTC | 10 kOhm B3950 on cell stack | sensor on PCB only | true cell temperature |
| Connector | keyed, latched, -20 to +60 C | loose JST, reverse plug | outdoor reliability |
| Wire | 22-24 AWG, strain relief | thin leads, sharp edges | voltage drop and abrasion |
| Fuse | PTC or 3-5 A fuse | no protection | short-circuit safety |
| Mounting | foam pad or moulded bracket | loose cells in box | vibration and cell denting |



## Protection, matching and pack construction

A 3S NiMH pack does not need the complex BMS of a lithium pack, but it does need cell matching, a charge limit, an over-discharge cut-off and a thermal sensor. The cells should come from the same lot and be matched for capacity within 2-3% and internal resistance within 10%. A weak cell in a 3S string will be driven into reversal at the end of discharge, which can cause gas generation and leakage.

The pack construction should use spot-welded nickel strips, not soldered cells. Soldering heat can damage the seal and increase self-discharge. The strips should be sized for the peak current, and the pack should be wrapped in heat-shrink with a flame-retardant rating. Leave the NTC in good thermal contact with the cells and route its leads away from the power leads. Label the pack with capacity, voltage, date code and polarity.

For a seasonal product, consider a serviceable design: a pack connector inside a screwed cover rather than a potted pack. The user or installer can replace the pack after several seasons, and the manufacturer can inspect returned packs for field failures. If the pack must be potted, use a low-exotherm, thermally conductive compound and leave a service loop in the wires.


| Construction item | Good practice | Risk if skipped | Inspection |
| --- | --- | --- | --- |
| Cell matching | same lot, capacity within 2-3% | cell reversal, early capacity loss | capacity and IR test |
| Connection | spot-welded nickel strip | solder heat, high resistance | pull test and IR check |
| Insulation | flame-retardant heat shrink | short circuit, abrasion | visual and hi-pot where applicable |
| NTC | bonded to cell stack | late or missed charge inhibit | temperature reading check |
| Label | capacity, voltage, date code, polarity | wrong replacement, assembly error | label audit |
| Pack test | 100% charge-discharge and OCV | weak pack reaches customer | end-of-line log |



## Supplier checklist for a Christmas solar string light pack

A good pack supplier should ask for the load profile, the panel and charger details, the enclosure drawing and the target market. The supplier should propose a cell, a pack configuration, a thermistor, a connector and a charge scheme, and should state the assumptions behind the runtime estimate. A quote that gives only a price per Ah without asking about the charger is not a design proposal.

Ask for the cell datasheet, the pack drawing, the NTC curve, the wire and connector specification, the charge and discharge limits, the cycle-life test report and the UN 3496 transport documents. For a 2026 Christmas program, request samples in time for a 12-day outdoor soak and a cold-chamber test before the production order. The test plan in the third paper of this series covers the soak and the cold test.

Weijiang Power manufactures custom NiMH packs for solar lighting and industrial devices, with matched AA, AAA and sub-C cells, NTC options, connector harnesses and UN 3496 documentation. Contact Jorgen at +86 138 2991 8525 with your LED count, panel size and runtime target, and we will return a pack selection with the cold-charging and discharge assumptions made explicit.


| Supplier question | Expected answer | Red flag |
| --- | --- | --- |
| What cell and lot? | model, capacity, LSD/standard, lot traceability | no cell datasheet |
| What is the charge limit? | voltage per cell, temperature compensation, C rate | no temperature limit |
| What is the pack drawing? | dimensions, wire, connector, NTC position | sketch only, no tolerances |
| What testing is included? | 100% OCV and capacity, sample cycle life | no end-of-line test |
| What transport documents? | UN 3496 test summary, SDS, packing certificate | no battery shipping papers |
| What is the lead time? | sample and production dates stated | vague promise without capacity check |

## Syndication and live links

- Canonical Ueeshop article: https://weijiangpower.com/news/2026-christmas-solar-string-lights-nimh-pack-selection
- GitHub note: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH69-X26B.md
- Series index: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH69-X26-INDEX.md
- LinkedIn company page: https://www.linkedin.com/company/weijiang-power
- Telegram channel: https://t.me/weijiangpower
- WhatsApp channel: https://whatsapp.com/channel/0029Vb9GVbiADTO7kZ926F3e

All currents, energies and runtimes are design values. Verify the actual LED current, flashing duty, controller standby, panel yield and local winter temperature on the production sample before freezing a pack specification.

