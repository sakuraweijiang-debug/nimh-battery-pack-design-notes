# Testing a Solar Radar Detector NiMH Pack: EN 50131-2-4, ETSI EMC, IEC 62133-1 and UN 3496

**Series:** Solar 24 GHz Radar Detector NiMH Power · S19C · C · Test and certification  
**Canonical:** https://weijiangpower.com/news/solar-radar-detector-nimh-pack-testing-en-50131-etsi-iec-62133  
**Publisher:** Weijiang Power (Huizhou Shenzhou Super Power Technology)  
**Scope:** NiMH cells and packs. Lithium is mentioned only as a boundary, not as a product claim.

A radar detector is a security product, so its tests are judged by detection performance as well as battery safety. A pack that holds voltage but lets the radar threshold drift, or a charger that injects noise into the 3.3 V rail, can cause missed detections or false alarms. The test plan must therefore combine IEC 62133-1 and UN 3496 for the battery, EN 50131-2-4 for the microwave detector, ETSI standards for the 24 GHz and 868 MHz radios, and a long outdoor soak.

The exact test route depends on the market, the detector grade, the radar module and the radio power. The standards below are the common starting points; confirm editions, grades and any national deviations with an accredited laboratory before final certification.


## Key facts at a glance

Typical pre-compliance tests for a solar 24 GHz radar detector with a 3S2P 5.0 Ah NiMH pack; confirm exact scope with the laboratory.

- Product: solar 24 GHz radar detector, 3S2P AA NiMH 3.6 V 5.0 Ah, 3.3 V radar rail, 868 MHz alarm link, siren.
- Detector standard: EN 50131-2-4 for microwave detectors; EN 50130-4 EMC and EN 50130-5 environmental where the alarm-system route applies.
- Power supply: EN 50131-6 where the detector is part of an alarm system; confirm with the alarm panel manufacturer.
- Radar radio: ETSI EN 300 440 for short-range devices in the 24 GHz band; EN 301 489-3 for EMC.
- 868 MHz link: EN 300 220 and EN 301 489-1/-3 as applicable.
- Battery safety: IEC 62133-1 and UN 3496; product safety: EN 62368-1.
- Ingress: IP65 radome and enclosure; UV, damp heat and optional salt mist.
- Field validation: 30-day outdoor soak, 14-day false-alarm test, cold walk test at -10 C and a 28-day self-discharge check.


## Build the test chain around the alarm function

The evidence chain starts with the radar module and the NiMH pack. The module supplier provides the EN 300 440 radio report and the operating temperature data. The pack maker provides IEC 62133-1 and UN 3496. The detector maker then tests the complete unit for EN 50131-2-4 detection, EN 50130-4 immunity and EN 50130-5 environmental performance, plus the 868 MHz alarm link. A radar module certificate does not cover the antenna in the completed radome, so the full product must be tested.

Write the test plan around the product's claims: detection range, walking speed, mounting height, temperature range and false-alarm performance. If the product is sold as a standalone detector rather than part of a certified alarm system, the EN 50131-2-4 test may still be the most useful performance benchmark, but the grade and compliance route must be confirmed with the laboratory. Do not claim a grade or standard without a report that covers the exact model and enclosure.


| Layer | Test or document | Sample | Owner | Output |
| --- | --- | --- | --- | --- |
| Radar module | EN 300 440 report and datasheet | Module lot | Module supplier | Radio report |
| Pack | IEC 62133-1, UN 3496 | 3 packs | Pack maker | Safety and transport documents |
| Detector | EN 50131-2-4 detection and masking | 3 complete units | Test lab | Performance report |
| Alarm system | EN 50130-4, EN 50130-5, EN 50131-6 if claimed | Complete unit with panel | Test lab | EMC and environmental reports |
| 868 MHz link | EN 300 220, EN 301 489-3 | 2 complete units | Test lab | Radio and EMC reports |
| Field | 30-day soak and false-alarm trial | 3 units | Product team | Field log |



## Battery safety, transport and pack construction

IEC 62133-1 tests the NiMH pack under external short circuit, overcharge, forced discharge, crushing, impact and mechanical stress. The pack's protection board, fuse, connector and NTC must be part of the test sample. A common weak point is the siren current: a 350 mA burst can reset a lightly protected pack or heat a small fuse. Verify that the protection circuit supports the peak and that the charger cannot overcharge a pack left on the panel in bright sun.

UN 3496 applies to the nickel-metal hydride battery in transport. Provide the test summary, safety data sheet and declaration for the exact pack, and confirm whether the pack ships installed in the detector or as a spare. The shipping configuration must protect the connector against short circuit. A small fuse inside the pack is preferable to relying on the connector cap alone.


| Test | Sample | Pre-check | Acceptance | Record |
| --- | --- | --- | --- | --- |
| External short circuit | Complete 3S2P pack | Fuse and MOSFET rating | No rupture or fire | Current trace and photos |
| Overcharge | Pack with solar charger | dV, dT/dt and timer | Charge terminates; no venting | Voltage and temperature |
| Siren burst | Pack in detector | Peak current and fuse | No reset; voltage above 3.3 V rail dropout | Waveform |
| Vibration | Pack in enclosure | Parallel busbar and connector | No continuity loss | Capacity before and after |
| Transport | Pack and carton | Short-circuit protection | UN 3496 documentation complete | Test summary and declaration |



## Radar performance: EN 50131-2-4

EN 50131-2-4 covers microwave detectors used in intrusion and hold-up alarm systems. The test programme includes detection performance for a standardized moving target at defined speeds and mounting heights, coverage pattern, masking detection and resistance to environmental influences. The detector must be tested through its radome and mounted in the orientation used in the field; a bare module test is not enough.

The most important pre-compliance measurements are detection range, walking and crawling target response, gap frequency in the coverage pattern and false-alarm behavior. Set the radar threshold at a level that gives a reliable detection margin without making the detector sensitive to rain or foliage. Test at 25 C and -10 C, and test with the solar charger active and the 868 MHz transmitter pulsing. If the detector has a selectable sensitivity, test the highest and lowest settings and label the default.


| Test | Condition | Measurement | Target | Notes |
| --- | --- | --- | --- | --- |
| Walking target detection | 1.0-2.0 m/s, specified height | Detection probability over 20 passes | At least 95 percent | Test through radome |
| Crawling target | 0.3-0.5 m/s where claimed | Detection probability | As claimed | Confirm standard speed |
| Coverage pattern | Grid at specified range | Gaps and boundary | No unexpected blind zone | Record mounting height |
| Masking | Radome covered or obstructed | Masking detection | Alarm per standard | Test with representative material |
| False alarm | Rain, wind, foliage | Alarm count over 24 h | No spurious alarm in test | Record environmental conditions |



## Radio and EMC: 24 GHz and 868 MHz together

The 24 GHz radar is a short-range device. ETSI EN 300 440 covers the radio parameters and EN 301 489-3 covers EMC for short-range devices; the 868 MHz link uses EN 300 220 and the relevant EMC parts. The two radios operate at very different frequencies but share a small enclosure, a ground plane and a power supply. The radar's pulsed 28 mA current and the 868 MHz transmit burst can modulate the supply and couple into each other if the layout is careless.

Run pre-scans with all combinations: radar on and radio idle, radar off and radio transmitting, both active and siren on. Check spurious emissions, receiver blocking and the detector's own false alarms during an 868 MHz transmit burst. Keep the 24 GHz antenna and the 868 MHz antenna separated, use a shielded power supply or a clean LDO for the radar and keep the siren current loop away from the radar analog ground. If the detector uses an external antenna, verify the installed cable loss and do not exceed the permitted EIRP.


| Test | Configuration | Key measurement | Pass criterion |
| --- | --- | --- | --- |
| 24 GHz radio | EN 300 440 | Frequency, power, duty cycle, spurious | Within EN 300 440 limits |
| 868 MHz link | EN 300 220 | Power, bandwidth, duty cycle | Within EN 300 220 limits |
| EMC emissions | All radios and siren active | 30 MHz-6 GHz scan | Below EN 301 489 limits |
| Immunity | ESD, RF field, burst | Reset, false alarm, detected target | No unsafe or persistent false alarm |
| Coexistence | 868 MHz TX while radar active | Detection threshold and false alarm | No missed target; no spurious alarm |



## Climatic and ingress testing

The radome is the detector's window and its weakest environmental point. Test IP65 after thermal cycling and after UV exposure. Condensation inside the radome changes the dielectric constant and can produce a false target or reduce range. A breathable vent membrane away from the beam helps equalize pressure, but it must not let water enter. If the detector is mounted in a coastal area, add salt mist and inspect the antenna feed and connector.

Temperature tests should cover -20 C to 60 C storage, -10 C operation and a solar-loading test with the radome in direct sun. At -10 C confirm detection range and target speed with the aged pack. At high temperature confirm that the radar module does not drift outside its specified band and that the charger pauses above 45 C. The pole mount, radome and cable gland should be tested for wind and vibration; a loose radome that moves in the wind creates Doppler false alarms.


| Test | Condition | Sample | Pass criterion | Observation |
| --- | --- | --- | --- | --- |
| IP65 | Dust and water jet | Complete detector | No water inside radome | After thermal cycle |
| Cold operation | -10 C, 12 h soak | Complete detector and aged pack | Detection range and alarm link meet spec | Walk test at cold |
| High temperature | 60 C storage and 45 C operating | Complete detector | No drift; charge pauses above 45 C | Radar frequency and current |
| Damp heat | 40 C, 90 percent RH, 48 h | Complete detector | No condensation fault | Inspect radome |
| Salt mist | 5 percent NaCl, 48 h | Coastal variant | No corrosion or range loss | Check antenna and connector |



## False-alarm field trial and outdoor soak

A 14-day field trial at the intended height and angle is the only way to learn whether passing cars, trees, rain or the solar panel cause false alarms. Mount the detector in its final radome, with the solar panel in its final position and the alarm panel or gateway connected. Log every alarm with time, radar signal strength, confirmed target count and environmental data. Compare the log with a camera or site notes to classify each event.

The 30-day outdoor soak runs alongside the false-alarm trial. Log pack voltage, radar duty current, charge current, solar yield and temperature. After the soak, inspect the radome for condensation, the cable for UV cracking and the pack for swelling. Bring the pack back to the lab and repeat a capacity and cold-pulse check. A detector that reports every walk test but also alarms at every passing car is not ready, regardless of its battery result.


| Field metric | Logging | Pass criterion | Action if failed |
| --- | --- | --- | --- |
| False alarms | Every event with radar signal | No more than 1 per 7 days | Adjust threshold or confirmation logic |
| Walk-test detection | Weekly at far edge | 100 percent of 10 passes | Check radome alignment |
| Pack voltage | Daily and during siren | Above 3.3 V rail dropout | Add bulk capacitor or lower siren current |
| Solar yield | Daily | Recovers full charge after 7 cloudy days | Move panel or reduce duty |
| Radome condition | Weekly | No condensation or cracks | Improve vent or seal |
| Pack condition | End of soak | No swelling; capacity above 80 percent | Review cell lot |



## Evidence package and release gate

The release package should connect every claim to a document: IEC 62133-1 and UN 3496 for the pack, EN 300 440 for the 24 GHz module, EN 300 220 for the 868 MHz link, EN 301 489 EMC reports, EN 50131-2-4 detection data if that route is claimed, IP65 and climatic reports, and the 30-day field log. A report for a similar module or a different radome does not close the gate; the sample in the report must match the production BOM and enclosure.

Review the evidence in a single table with sample serial numbers, firmware version, laboratory name and report date. Open items should have an owner and a due date. If the detector is sold as part of an alarm system, confirm with the panel manufacturer which EN 50131 series reports are needed for the complete system and whether the detector can be used with that panel. A missing declaration is usually easier to fix before tooling than after the first shipment.


| Evidence item | Sample covered | Required for | Release rule |
| --- | --- | --- | --- |
| IEC 62133-1 and UN 3496 | Exact 3S2P pack | Battery safety and transport | Required before shipment |
| EN 300 440 and EN 301 489-3 | 24 GHz module in radome | Radar radio and EMC | Required for target markets |
| EN 300 220 and EN 301 489-1 | 868 MHz link | Alarm radio | Required if fitted |
| EN 50131-2-4 | Complete detector | Detection performance claim | Required if claimed |
| IP65 and climate | Complete detector | Outdoor rating | Required before pilot |
| Field log | Three production-equivalent units | False-alarm and battery validation | Required before mass production |



## Production end-of-line test

Every detector should have an automatic end-of-line test that exercises the radar and the alarm link. The test fixture should power the unit from the pack, measure sleep current, enable the radar at 10 percent duty, check the average current, trigger a target with a moving reflector or a specified test transmitter, verify the 868 MHz alarm transmission and sound the siren. Record the results against the serial number.

The test limits should come from the qualification samples. A sleep current below 0.15 mA, average radar current below 3.2 mA, radar detection on a moving target, alarm radio transmission and siren current within specification are practical gates. A unit that draws 5 mA in sleep will still pass a bench walk test but will fail in a shaded field. The end-of-line test is the last chance to catch a high-leakage board or a missing radar duty-cycle setting.


| End-of-line check | Method | Limit | Sampling |
| --- | --- | --- | --- |
| Sleep current | Pack ammeter, radar disabled | Below 0.15 mA | 100 percent |
| Radar average current | 10 s integration at 10 percent duty | Below 3.2 mA at 3.3 V | 100 percent |
| Moving target detection | Fixture with moving reflector | Detected within 2 s | 100 percent |
| 868 MHz alarm | Receive at test gateway | Correct message and ID | 100 percent |
| Siren | Current probe | 350 mA plus or minus 15 percent | 100 percent |
| NTC | Read resistance | Within 5 percent of 10 kOhm at 25 C | 100 percent |

## Syndication and live links

- Canonical Ueeshop article: https://weijiangpower.com/news/solar-radar-detector-nimh-pack-testing-en-50131-etsi-iec-62133
- GitHub note: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH70-S19C.md
- Series index: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH70-INDEX.md
- LinkedIn company page: https://www.linkedin.com/company/weijiang-power
- Telegram channel: https://t.me/weijiangpower
- WhatsApp channel: https://whatsapp.com/channel/0029Vb9GVbiADTO7kZ926F3e

All currents, energies and runtimes are design values. Verify the actual radar duty cycle, RF transmit bursts, siren pulse load, false-alarm rate, cold capacity and local winter solar yield before production.

