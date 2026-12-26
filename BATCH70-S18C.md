# Testing a Solar Smart Deadbolt NiMH Pack: EN 14846, IEC 62133-1, UN 3496 and Field Cycling

**Series:** Solar Smart Deadbolt NiMH Power · S18C · C · Test and certification  
**Canonical:** https://weijiangpower.com/news/solar-smart-deadbolt-nimh-pack-testing-en-14846-iec-62133-un3496  
**Publisher:** Weijiang Power (Huizhou Shenzhou Super Power Technology)  
**Scope:** NiMH cells and packs. Lithium is mentioned only as a boundary, not as a product claim.

A smart deadbolt is both a building-hardware product and an electrical product. Its lock mechanism must pass endurance and torque requirements, its radio must meet EMC and spectrum rules, and its NiMH pack must survive safety, transport, cold and cycling tests. A pack that performs well on a battery analyzer can still fail when it has to drive a cold gearbox through 100,000 lock cycles.

This paper sets out a test matrix that connects the cell, pack, lock and complete product. It is written for pre-compliance and supplier qualification; the final test plan and applicable standards should be confirmed with an accredited laboratory for the destination market.


## Key facts at a glance

Typical tests for a solar smart deadbolt with a 4S 2.5 Ah NiMH pack; editions and scope must be confirmed with the laboratory.

- Product: solar smart deadbolt, 4S1P AA NiMH 4.8 V 2.5 Ah, 6 V boost motor, BLE or keypad wake.
- Lock standard: EN 14846 for electromechanically operated locks; EN 12209 where mechanical hardware performance applies.
- Battery safety: IEC 62133-1 for the nickel system; UN 3496 for transport.
- Radio and EMC: EN 300 328 if 2.4 GHz BLE or Wi-Fi is used; EN 301 489-1 and EN 301 489-17; EN 61000-6-1 and EN 61000-6-3 for generic immunity and emission where appropriate.
- Product safety: EN 62368-1; ingress IP65 for the exterior keypad and IP54 or better for the interior pack bay.
- Environmental: -20 to 60 C storage, -10 C unlock, damp heat, salt mist if coastal, button or keypad wear.
- Endurance: 100,000 lock cycles, 20,000 motor pulses, 1,000 cold pulses, 1,000 solar-charge interruptions.
- Production end-of-line: sleep current, 1 unlock current waveform, boost voltage, NTC reading and radio RSSI.


## Map the product tests to the evidence chain

The test plan starts with the cell report and moves upward. IEC 62133-1 and UN 3496 cover the cell and pack; EN 14846 covers the lock mechanism; EN 300 328 and EN 301 489 cover the radio and EMC; EN 62368-1 covers electrical safety; and an IP test covers the enclosure. A complete product cannot be released on the strength of a cell report alone, and a pack cannot be certified from a lock endurance test alone.

Write the evidence chain into the project schedule. If the cell is changed after lock endurance has started, the pack safety, cold pulse and cycle-life tests must be repeated. If the gearbox or grease is changed, the cold unlock and endurance results are invalid. Put the cell model, pack drawing, gear train and firmware version in the test record so the link between samples is visible.


| Layer | Test or document | Sample | Owner | Output |
| --- | --- | --- | --- | --- |
| Cell | IEC 62133-1, UN 3496, datasheet | Supplier cells | Cell supplier | Report and test summary |
| Pack | NTC, protection, pack safety | 3 packs | Pack maker | Pack report |
| Lock mechanism | EN 14846 endurance and torque | Complete lock | Lock team | Lock test report |
| Radio and EMC | EN 300 328, EN 301 489-1/-17 | 2 complete locks | Test lab | Radio and EMC reports |
| Electrical safety | EN 62368-1 | Complete lock and charger | Test lab | Safety report |
| Field | Cold pulses, 60-day door soak | 4 locks | Product team | Field log and photos |



## Pack safety and transport: IEC 62133-1 and UN 3496

IEC 62133-1 tests the nickel system under external short circuit, overcharge, forced discharge, crushing, impact, thermal abuse and mechanical stress. The pack adds a protection circuit, welded tabs, a connector, an NTC and a sealed enclosure. Test the finished pack with its charger and protection board, not just the cell. For a lock, the most relevant fault is a motor stall that holds the boost at its current limit; verify that the protection board and firmware cut off before the cells overheat or the tabs fatigue.

For transport, confirm the UN 3496 classification for the exact pack and shipping configuration. If the pack is installed in the lock, the equipment must protect it against external short circuit. If spare packs ship separately, they need their own protection and labeling. Keep the UN 3496 test summary, safety data sheet, declaration and package test together; a carrier may ask for any of them at booking.


| Test | Sample | Pre-check | Pass criterion | Record |
| --- | --- | --- | --- | --- |
| External short circuit | Complete pack | Fuse and protection FET rating | No fire, no rupture; safe case | Current trace and photos |
| Overcharge | Pack with solar charger | Termination and NTC | No venting; charge stops | Voltage, current and temperature |
| Stall current | Pack in lock | Boost current limit | Cutoff within 0.3 s | Motor current waveform |
| Vibration | Pack in lock | Tab and connector strain relief | No continuity loss | Before and after capacity |
| Transport | Pack and carton | Short-circuit protection | UN 3496 evidence complete | Test summary and declaration |



## Lock endurance: EN 14846 and the real duty cycle

EN 14846 covers electromechanically operated locks and striking plates, including endurance, torque, security and environmental categories. The exact classification depends on the lock's intended use and grade, so the test plan must identify the target category before sampling. A 100,000-cycle endurance run is a common benchmark for a residential deadbolt, but the duty cycle matters: a lock tested at 25 C with a perfect alignment does not represent a misaligned door in winter.

Add a preconditioning step that includes 500 cycles with 1-2 mm of door misalignment, 200 cold cycles at -10 C and 100 cycles at low state of charge. Record motor current, stroke time, pack voltage and any retry. A lock that completes the nominal cycles but needs two attempts every cold morning is a field failure; the test should classify a retry as a failed cycle.


| Test | Cycles | Condition | Measurement | Acceptance |
| --- | --- | --- | --- | --- |
| Nominal endurance | 100,000 | 25 C, aligned | Stroke time, current, pack voltage | No mechanical failure; stable stroke |
| Misalignment | 500 | 1-2 mm offset | Retries and stall events | At most one retry per 100 cycles |
| Cold unlock | 1,000 | -10 C chamber | Pack voltage and motor current | No reset; stroke below 2 s |
| Low SoC | 200 | 30 percent state of charge | Boost input and stall | No low-voltage reset |
| Cycle with solar charge | 1,000 | Charge paused during unlock | Pack and panel current | No charger fault |



## Cold pulse and battery life

The cold pulse test is the bridge between the cell data and the lock. Soak a fresh pack and an aged pack at -10 C for at least 12 hours, then run 20 unlock cycles from 60 percent state of charge. Measure the voltage at the boost input, not at the pack terminals, and capture the first 100 ms of motor start. The boost should not enter hiccup mode and the MCU should not reset.

Battery life should be tested in a way that reflects solar charging. A full-depth 500-cycle test is less relevant than 300 shallow cycles between 30 and 70 percent state of charge, with a 30-day rest at 25 C every 50 cycles. Measure capacity and AC impedance at each checkpoint. At the end, inspect the pack for tab corrosion, NTC bond, electrolyte leakage and connector wear. A pack that reaches 80 percent capacity with sound mechanics is a better result than one that has a few extra mAh but a loose weld.


| Test | Condition | Sample | Endpoint | Acceptance |
| --- | --- | --- | --- | --- |
| Cold pulse | -10 C, 60 percent SoC | 2 fresh, 2 aged packs | 20 unlocks | Boost input above 3.8 V; no reset |
| Aged cold pulse | -10 C after 300 shallow cycles | 2 packs | 20 unlocks | Still completes stroke |
| Shallow cycling | 30-70 percent SoC | 4 packs | 300 cycles | At least 80 percent capacity |
| Storage | 45 C, 30 days | 2 packs | One check | No swelling; at least 80 percent capacity |
| Self-discharge | 28 days at 25 C | 2 packs | One check | Loss no more than 8 percent |



## Radio, EMC and electrical safety

If the lock uses 2.4 GHz BLE, EN 300 328 and EN 301 489-1/-17 are the usual European route. The highest emission risk is the 6 V boost and motor commutation, which can interfere with the BLE receiver or the keypad. Run a pre-scan with the motor at 50 percent and 100 percent PWM, with the solar charger active and with the radio transmitting. Test both the exterior keypad and the interior escutcheon installed on a metal door, because the door changes antenna performance.

EN 62368-1 covers the electrical safety of the lock and its charger. The energy source is a 12 Wh NiMH pack, but the 2.0 A stall and the solar panel's open-circuit voltage still need fault analysis. Check the panel connector for reverse polarity, the battery connector for keyed orientation, and the charger for a single-fault short that could overheat the pack. If the lock is installed on a fire door, confirm the door’s fire rating and the lock’s compliance before modifying the door.


| Test | Configuration | Key measurement | Pass criterion |
| --- | --- | --- | --- |
| BLE radiated power | On metal door | EIRP and receiver sensitivity | Within EN 300 328 limits; RSSI target met |
| EMC emissions | Motor PWM and solar charging | 30 MHz-6 GHz scan | Below EN 301 489 limits |
| ESD | Keypad and exterior metal | Contact and air discharge | No reset or lock movement |
| Boost fault | Output short and open | Input current and temperature | No fire; safe shutdown |
| Charger reverse polarity | Panel leads reversed | Current and voltage | No damage |



## Ingress, corrosion and mechanical abuse

The exterior keypad or fingerprint reader is exposed to rain, dust and cleaning chemicals. IP65 is a reasonable minimum; the interior pack bay can be IP54 if the door is protected. Test the exterior assembly after thermal cycling and after 50 keypad cover cycles. A seal that passes a new sample but leaks after UV aging is a common field failure. If the product is sold in coastal areas, add a salt-mist test and inspect the battery contacts and connector plating.

Mechanical abuse includes door slam, pry attempts and cable pull. The solar cable should survive a 100 N pull and 10,000 door cycles without pinching. The battery pack should remain connected after a 1 m drop onto a hard surface, with no cell reversal or tab fracture. If the lock has a manual key override, test it while the motor is stalled; the override must not back-drive the gearbox and damage the motor.


| Test | Condition | Sample | Acceptance | Observation |
| --- | --- | --- | --- | --- |
| IP65 exterior | Dust and water jet | Complete exterior unit | No water on PCB or battery | After thermal cycle |
| Damp heat | 40 C, 90 percent RH, 48 h | Complete lock | No condensation fault | Inspect connector |
| Salt mist | 5 percent NaCl, 48 h | Coastal variant | No contact corrosion | Check keypad and connector |
| Cable pull | 100 N, 1 min | Solar cable | No damage or latch release | Strain relief stays |
| Door slam | 1 m drop and slam fixture | Pack in lock | No disconnect or cell reversal | Capacity check after |



## Field soak on a real door

A 60-day soak on a real exterior door in the worst season is the final integration test. Log pack voltage, sleep current, unlock count, motor current, retries, charge current and panel yield. Include at least 10 days of shade and a cold spell if possible. The lock should stay online, open on the first attempt, maintain a healthy state of charge and show no water ingress. Inspect the solar cable, gasket and pack after the soak.

The field log should distinguish a successful unlock from a retry caused by low pack voltage. A lock that opens after a second attempt is not passing; it is hiding a voltage sag. Add an event flag for motor cutoff, boost hiccup, MCU reset and BLE reconnect. When the soak ends, bring the pack back to the lab and repeat a cold pulse and capacity check. The field history is then linked to the lab result.


| Metric | Logging | Pass criterion | Action if failed |
| --- | --- | --- | --- |
| First-attempt unlock | Every event | At least 99.5 percent | Inspect voltage sag and alignment |
| Pack voltage | Every unlock and daily | Above low-voltage cutoff | Increase cell impedance margin |
| Retries | Every event | No more than 1 per 200 unlocks | Check gearbox and pack |
| Solar recharge | Daily | Full charge within 3 days after 10 shaded days | Move panel or reduce sleep |
| Water ingress | Weekly and after rain | None | Re-seal cable and keypad |
| Pack condition | End of soak | No corrosion, NTC bonded | Change pack design |



## Production end-of-line test

Every production lock should see a short electrical test before packing. At minimum, measure sleep current, run one lock and one unlock, capture the motor current waveform, verify the boost output, read the NTC and confirm BLE RSSI at one meter. The test should be automatic and should store the result against the serial number. A pack that has a high-resistance weld or a missing NTC can pass a simple functional test but fail in winter; the pulse waveform catches it.

The end-of-line limits should be derived from the qualification samples. Set the sleep current limit at 0.05 mA, the motor peak at 1.5 A from the pack, the boost output at 6.0 V plus or minus 5 percent and the cold-room sample limit separately. Do not tighten the test so much that normal cell variation causes false rejects, but do reject any unit with a waveform that shows a double step, a missing pulse or a voltage dip below the boost minimum.


| End-of-line check | Method | Limit | Sampling |
| --- | --- | --- | --- |
| Sleep current | Pack ammeter, 30 s | Below 0.05 mA | 100 percent |
| Unlock/lock cycle | Automatic fixture | One successful cycle of each | 100 percent |
| Motor current waveform | Current probe | Peak below 1.5 A; no double step | 100 percent |
| Boost output | DMM at motor connector | 6.0 V plus or minus 5 percent | 100 percent |
| NTC | Read resistance | Within 5 percent of 10 kOhm at 25 C | 100 percent |
| BLE RSSI | One-meter test | Above threshold set at qualification | 100 percent |

## Syndication and live links

- Canonical Ueeshop article: https://weijiangpower.com/news/solar-smart-deadbolt-nimh-pack-testing-en-14846-iec-62133-un3496
- GitHub note: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH70-S18C.md
- Series index: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH70-INDEX.md
- LinkedIn company page: https://www.linkedin.com/company/weijiang-power
- Telegram channel: https://t.me/weijiangpower
- WhatsApp channel: https://whatsapp.com/channel/0029Vb9GVbiADTO7kZ926F3e

All currents, energies and runtimes are design values. Verify the actual sleep current, 6 V motor pulse, BLE wake energy, cold torque and local winter solar yield on the production lock before release.

