# Testing and Certifying NiMH Packs for DECT Cordless Handsets

**Series:** DECT Cordless Handset NiMH Power · W02C  
**Canonical:** https://weijiangpower.com/news/testing-certifying-nimh-packs-dect-cordless-handsets-iec-62133-1-iec-61951-2-en-301-406-emc-drop-un-3496  
**Publisher:** Weijiang Power (Huizhou Shenzhou Super Power Technology)  
**Scope:** NiMH cells and packs; lithium is mentioned only as an honest boundary, not as a product claim.

A DECT handset battery is certified three times over: as a battery, as part of a radio device, and as a shipment. The battery standard proves that the cell and pack are safe under abuse. The device standards prove that the radio, charger and cradle are safe and electromagnetically compatible. The transport rules prove that the pack can be shipped by air, sea or road without being declared dangerous goods in the wrong way.

Confusing these three layers is the most common certification mistake in the DECT category. A supplier may hold an IEC 62133-1 certificate and still ship a handset that fails EN 301 406; a handset may pass EN 301 406 and still be shipped with a battery that lacks UN 3496 evidence. This paper separates the layers and gives the test matrix a buyer should ask for.


## Key facts at a glance

The scope column is the key: a certificate is only evidence for the standard and the construction it names. A cell certificate does not automatically cover a pack, and a pack certificate does not cover the handset.

- Battery safety: IEC 62133-1 is the safety standard for sealed nickel-metal hydride cells and batteries; the pack certificate should name the cell model and the pack construction.
- Battery performance: IEC 61951-2 covers capacity, high-rate discharge, charge retention, cycle life and mechanical abuse for NiMH cells.
- Radio: EN 301 406 is the harmonised standard for DECT under the Radio Equipment Directive; EN 300 175 describes the air interface.
- EMC: EN 301 489-6 is the EMC standard for DECT equipment; EN 55032 and EN 55035 are the generic emissions and immunity standards often used alongside it.
- Safety of the device: EN 62368-1 covers the handset, cradle and charger; the battery is assessed as a component within that evaluation.
- Transport: NiMH batteries are UN 3496, Class 9, and are often shipped under IATA A199 when the conditions are met; the test summary and labels must match the mode of transport.


## Three different questions: device, battery and transport

The first question is whether the handset is safe to use. That is a device-level question, answered by EN 62368-1, EN 301 406 and EN 301 489-6, with the battery evaluated as a component. The second is whether the battery itself is safe under abuse. That is answered by IEC 62133-1. The third is whether the battery can be transported. That is answered by UN 3496 and the applicable packing instruction.

A single test report rarely covers all three. A battery certificate may be issued to the cell manufacturer, not to the pack assembler. A device test report may use a representative battery, not the production battery. The buyer should check the scope, the model names and the construction details, not just the logo on the certificate.

The table below is the map. Use it to build a document request list before the first production run, not after the customer asks for the file.


| Layer | Main standard | What it answers | Who usually holds it |
| --- | --- | --- | --- |
| Battery safety | IEC 62133-1 | Cell and pack abuse safety | Cell maker and pack assembler |
| Battery performance | IEC 61951-2 | Capacity, retention, cycle life | Cell maker |
| Radio | EN 301 406 / EN 300 175 | DECT air interface and radio | Handset maker |
| EMC | EN 301 489-6, EN 55032/55035 | Emissions and immunity | Handset maker |
| Device safety | EN 62368-1 | Handset, cradle and charger | Handset maker |
| Transport | UN 3496, IATA A199 | Shipping classification | Shipper and pack assembler |



## Safety: the IEC 62133-1 test matrix

IEC 62133-1 treats NiMH cells and batteries separately. For cells, the tests include continuous low-rate charging, abuse by overcharge, forced discharge, external short circuit, impact, crush, vibration, heating, temperature cycling and low pressure. For batteries, the tests include overcharge, over-discharge, external short circuit and, where applicable, protection against reverse polarity.

The exact test list depends on the edition and on whether the battery is a component or a stand-alone battery. The 2017 edition is the basis most buyers still reference; a newer edition may add or clarify requirements. The certificate should state the edition and the test laboratory's accreditation.

For a DECT pack, the most relevant tests are overcharge at the specified charge rate, external short circuit and temperature cycling. The pack is small and the cradle is a controlled charger, so the overcharge test should be run at the charger's maximum current, not at a generic 1C.


| Test | Cell or pack | Typical condition | DECT relevance |
| --- | --- | --- | --- |
| Continuous low-rate charge | Cell | 0.1C, 28 days | Cradle trickle |
| Overcharge | Cell and pack | High rate to 1.5× capacity | Charge controller failure |
| Forced discharge | Cell | Reverse polarity | Cell reversal in a 2S string |
| External short circuit | Cell and pack | ≤ 0.1 Ω, 1 h | Contact or pocket short |
| Impact / crush | Cell | Drop weight or crush force | Handset dropped |
| Vibration | Cell | 10–55 Hz sweep | Transport and daily handling |
| Temperature cycling | Cell | −20 to +60 °C | Cradle and outdoor use |
| Low pressure | Cell | 11.6 kPa | Air transport |



## Performance: IEC 61951-2

IEC 61951-2 is the performance standard for NiMH cells. It defines the rated capacity at a specified discharge rate, the high-rate discharge performance, charge retention after storage, cycle life and mechanical abuse. It does not replace IEC 62133-1; a cell can pass one and fail the other because the tests have different purposes.

For a DECT handset, the most useful clauses are the 0.2C capacity, the 1C high-rate discharge and the charge-retention test. The 0.2C capacity tells the designer whether the nameplate is honest. The 1C test shows whether the cell can deliver the transmit burst at end of life. The retention test shows how the pack behaves on a shelf.

Ask for the test report, not just the certificate. The report should show the discharge curve, the cut-off voltage and the temperature. A capacity number without those conditions is not comparable across suppliers.


| Parameter | Typical test condition | What to look for |
| --- | --- | --- |
| Rated capacity | 0.2C discharge to 1.0 V per cell | ≥ nameplate, measured at 20 °C |
| High-rate discharge | 1C to 1.0 V per cell | ≥ 85–90% of 0.2C capacity |
| Charge retention | 28 days at 20 °C, then 0.2C | ≥ 70–80% for standard, higher for LSD |
| Cycle life | 0.2C charge/discharge, 500 cycles | ≥ 80% of initial capacity |
| Internal resistance | AC 1 kHz | Stable after cycling |
| Mechanical abuse | Vibration and shock | No leakage, no short, no rupture |



## Charging system and cradle safety

EN 62368-1 evaluates the handset, cradle and charger as a system. The battery is a component, but the charging circuit is not: a fault in the charge controller can overcharge the pack, and a fault in the cradle can expose the user to mains voltage. The evaluation should include the charger's isolation, the cradle's contact spacing and the battery's temperature control.

The charge-control method is part of the safety case. A −ΔV termination with a backup timer and a temperature window is more defensible than a timer alone. If the charger is a simple constant-current source with a fixed timer, the pack must be able to tolerate the worst-case overcharge without venting or leaking.

The cradle's thermal design is also a safety issue, not only a life issue. A pack that reaches 60 °C in a closed well may pass a single overcharge test but fail the temperature-cycling test after ageing. The test house should measure the cell temperature during the worst-case charge, not the ambient temperature.


| Item | Standard / clause | Evidence to request |
| --- | --- | --- |
| Charger isolation | EN 62368-1 | Insulation and dielectric test |
| Charge termination | EN 62368-1 / battery datasheet | −ΔV, dT/dt, timer settings |
| Temperature control | EN 62368-1 | Thermistor placement and calibration |
| Cradle contacts | EN 62368-1 | Spacing, finger probe, strain relief |
| Worst-case charge | IEC 62133-1 | Cell temperature record |
| Ageing | IEC 61951-2 | Capacity and resistance after cycling |



## Radio and EMC: EN 301 406 and EN 301 489-6

EN 301 406 is the harmonised standard for DECT under the Radio Equipment Directive. It covers the transmitter's frequency, power, spectrum mask and receiver performance. The battery does not change the radio performance directly, but it does change the supply voltage and the ground reference, especially at the end of discharge when the pack voltage is lowest.

EN 301 489-6 is the EMC standard for DECT equipment. It covers emissions from the handset and cradle and immunity to external fields. A poorly routed battery lead can act as an antenna and push emissions over the limit; a pack with a long, unshielded wire is a common cause of radiated-emission failures.

The practical lesson is to test the production pack, not a laboratory substitute. The pack's wire length, tab orientation and shield connection are part of the EMC set-up. If the pack changes, the EMC test may need to be repeated, even if the cell is identical.


| Test | Standard | Battery-related risk |
| --- | --- | --- |
| Transmitter power and spectrum | EN 301 406 | Low pack voltage at end of discharge |
| Receiver sensitivity | EN 301 406 | Supply noise from the charge pump |
| Radiated emissions | EN 301 489-6 / EN 55032 | Battery lead acting as an antenna |
| Immunity | EN 301 489-6 / EN 55035 | Reset or audio disturbance during field exposure |
| ESD | EN 301 489-6 | Discharge through the charge contacts |



## Mechanical: drop, vibration and contact retention

A DECT handset is dropped from a table, knocked off a cradle and carried in a pocket. The pack must survive those events without losing contact or developing an internal short. IEC 60068-2-31 is a common drop-test reference; IEC 61959 covers mechanical tests for sealed secondary cells; the handset maker's own drop specification is usually the controlling document.

The test should be run with the production pack, in the production handset, on all six faces and edges. A pack that passes a bare-cell drop test can still fail because the pack wrapper opens or the connector walks out. Contact resistance should be measured before and after the drop sequence.

Vibration is a slower version of the same problem. A pack that is not restrained can rub through its insulation against a plastic rib. The fix is a small piece of foam or a locating tab, not a thicker wrapper. The test should include a visual inspection for chafing, not only an electrical check.


| Test | Reference | Pass criterion |
| --- | --- | --- |
| Drop, all faces | IEC 60068-2-31 / handset spec | No rupture, no leakage, no contact loss |
| Vibration | IEC 61959 | No loose parts, no chafing, stable voltage |
| Contact retention | Handset spec | No interruption during transmit burst |
| Pack wrapper | Visual | No sharp edge, no exposed tab |
| Thermistor bond | Pull test | Stays attached after drop |



## Transport: UN 3496 and IATA A199

Nickel-metal hydride batteries are classified as UN 3496, Class 9, for transport. The applicable packing instruction depends on the mode and on the size of the cells and batteries. IATA A199 is the special provision that can exempt certain NiMH batteries from the fully regulated dangerous-goods regime when the conditions are met, including the state of charge, packaging and documentation.

The shipper needs a test summary that matches the actual pack. A cell test summary does not automatically cover a pack with a different construction. The label, the packing instruction and the transport document should all reference the same UN number and the same battery description.

For air shipments, check the state of charge and the short-circuit protection. For sea shipments, check the packing group and the moisture protection. For road shipments, check the local implementation of ADR or the applicable national rule. The battery is not the same as a lithium-ion pack, and the paperwork should not copy a lithium template.


| Document | What it should contain | Common mistake |
| --- | --- | --- |
| UN 3496 test summary | Cell and pack description, test list | Using a cell-only summary for a pack |
| IATA A199 declaration | Battery type, Wh or mAh, packing | Copying a lithium-ion template |
| Shipping label | UN number, proper shipping name | Missing Class 9 label when required |
| Packing instruction | P196 or the applicable instruction | Wrong instruction for the mode |
| State of charge | As required by the carrier | No record of charge condition |



## Production audit trail: what a buyer should receive

Certification is a snapshot; production is a stream. The buyer should receive a batch record that ties the certificate to the actual shipment: cell lot, pack lot, formation data, open-circuit voltage, impedance, capacity sample and a visual inspection record. Without that trail, a certificate is only a claim about a prototype.

For a DECT pack, the critical production tests are open-circuit voltage after formation, impedance at 1 kHz, a short charge/discharge check and a contact-resistance check. A 100% OCV test catches cell mismatch; a sample capacity test catches formation problems; a contact-resistance check catches weld and connector defects.

The final deliverable is a document pack, not a single certificate. It should include the IEC 62133-1 certificate, the IEC 61951-2 report, the UN 3496 test summary, the EN 301 406/EN 301 489-6 reports for the handset, the charger safety report and the batch record. That is what a serious OEM buyer will ask for, and it is what separates a component supplier from a battery partner.


| Record | Frequency | Purpose |
| --- | --- | --- |
| Cell lot traceability | Every batch | Links certificate to cells |
| Formation and OCV | 100% | Catches mismatch and soft cells |
| Impedance | 100% or AQL | Catches weld and contact defects |
| Capacity sample | Per lot | Confirms formation and capacity |
| Contact resistance | Per lot | Confirms pack assembly |
| Visual inspection | 100% | Catches wrapper, tab and label defects |
| Retention sample | Periodic | Confirms shelf behaviour |

## Syndication and live links

- Canonical Ueeshop article: https://weijiangpower.com/news/testing-certifying-nimh-packs-dect-cordless-handsets-iec-62133-1-iec-61951-2-en-301-406-emc-drop-un-3496
- GitHub note: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH61-W02C.md
- Blogger: pending
- LinkedIn company page: https://www.linkedin.com/company/weijiang-power
- Facebook brand page: https://www.facebook.com/61593945272969
- WhatsApp channel: https://whatsapp.com/channel/0029Vb9GVbiADTO7kZ926F3e
- Pinterest board: NiMH Battery Design Notes
- Reddit: pending
- Full series index: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH61-INDEX.md

All capacities are design values. Verify the actual handset load profile, cradle temperature and charge termination before production.

