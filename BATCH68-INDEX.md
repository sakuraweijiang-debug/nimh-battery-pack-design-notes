# BATCH68 — Solar NiMH Power for Gas Alarms, Door/Window Contacts, Emergency Call Boxes and Wireless Repeaters

Twelve linked technical notes on four solar alarm-cluster loads — the solar LPG and CO gas alarm (S13), the solar door and window contact sensor (S14), the solar emergency call box (S15) and the solar wireless alarm repeater (S16) — each covered in three layers: load profile, selection and design, test and certification.

| Code | Product | Layer | Paper | Canonical article | GitHub note |
| --- | --- | --- | --- | --- | --- |
| S13A | Solar LPG and CO Gas Alarm | Load profile | Solar LPG and CO Gas Alarm Load Profile: Pulsed Sensors, Siren Bursts and a Valve That Wants Amps, Not Ampere-Hours | https://weijiangpower.com/news/solar-lpg-co-gas-alarm-load-profile-sensor-power | https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH68-S13A.md |
| S13B | Solar LPG and CO Gas Alarm | Selection and design | Solar LPG and CO Gas Alarm Pack Selection: 3S AA NiMH, a Terminated Charge Controller and a Rail That Survives the Valve Inrush | https://weijiangpower.com/news/solar-lpg-co-gas-alarm-nimh-pack-selection-design | https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH68-S13B.md |
| S13C | Solar LPG and CO Gas Alarm | Test and certification | Solar LPG and CO Gas Alarm Test and Certification Route: EN 50291-1, EN 50194-1, EN 50270 and the Battery Evidence They Ask For | https://weijiangpower.com/news/solar-lpg-co-gas-alarm-testing-certification-en-50291-en-50194 | https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH68-S13C.md |
| S14A | Solar Door and Window Contact Sensor | Load profile | Solar Door and Window Contact Sensor Load Profile: A Sensor That Lives in Sleep and a Battery Sized by Its Own Self-Discharge | https://weijiangpower.com/news/solar-door-window-contact-sensor-load-profile-standby | https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH68-S14A.md |
| S14B | Solar Door and Window Contact Sensor | Selection and design | Solar Door and Window Contact Sensor Pack Selection: 2S or 3S AAA NiMH, a Nanowatt Charger and a Gap That Closes at -25 °C | https://weijiangpower.com/news/solar-door-window-contact-sensor-nimh-pack-selection | https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH68-S14B.md |
| S14C | Solar Door and Window Contact Sensor | Test and certification | Solar Door and Window Contact Sensor Test and Certification Route: EN 50131-2-6, EN 50131-1, EN 300 220 and a Battery That Has to Prove Ten Years in the Cold | https://weijiangpower.com/news/solar-door-window-contact-sensor-testing-certification-en-50131-2-6 | https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH68-S14C.md |
| S15A | Solar Emergency Call Box | Load profile | Solar Emergency Call Box Load Profile: A Cellular Radio That Waits, a Three-Minute Call and a Beacon That Has to Be Seen | https://weijiangpower.com/news/solar-emergency-call-box-load-profile-cellular-standby | https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH68-S15A.md |
| S15B | Solar Emergency Call Box | Selection and design | Solar Emergency Call Box Pack Selection: 10S NiMH Against 12.8 V LiFePO4, String Balance, Sag at 1.2 A and a 20 W Panel | https://weijiangpower.com/news/solar-emergency-call-box-nimh-10s-vs-lifepo4-pack-design | https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH68-S15B.md |
| S15C | Solar Emergency Call Box | Test and certification | Solar Emergency Call Box Test and Certification Route: EN 50136, EN 50518, EN 50130-5, IP66 and IK10 With a 10S NiMH Pack on the Other End of the Call | https://weijiangpower.com/news/solar-emergency-call-box-testing-certification-en-50136-en-50518 | https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH68-S15C.md |
| S16A | Solar Wireless Alarm Repeater | Load profile | Solar Wireless Alarm Repeater Load Profile: Listening for 3% of the Time and Talking for 0.01% | https://weijiangpower.com/news/solar-wireless-alarm-repeater-load-profile-listening-duty | https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH68-S16A.md |
| S16B | Solar Wireless Alarm Repeater | Selection and design | Solar Wireless Alarm Repeater Pack Selection: 3S AA NiMH, a 5 µA Regulator and a Charger That Never Floats the String | https://weijiangpower.com/news/solar-wireless-alarm-repeater-nimh-pack-selection-design | https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH68-S16B.md |
| S16C | Solar Wireless Alarm Repeater | Test and certification | Solar Wireless Alarm Repeater Test and Certification Route: EN 300 220 Duty Cycle, EN 50131-1 Latency, IP65 and a Quiescent Current That Has to Be Measured Twice | https://weijiangpower.com/news/solar-wireless-alarm-repeater-testing-certification-en-300-220-en-50131 | https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH68-S16C.md |

## S13 · Solar LPG and CO gas alarm

- Pulsed metal-oxide LPG sensor: 85–100 mAh/day at 3.6 V, of which 85–90 mAh is heater current; a continuously heated pellistor would be about 1,600 mAh/day, roughly 18 times more. Electrochemical CO cell: 50–100 nA per ppm, under 0.1 mAh/day for the potentiostat.
- Siren event: 550 mA for 10 minutes is 92 mAh, the largest single charge item. Latching valve pulse: 6 V, 0.7 A for 2 s is 2.5 mAh at 3.6 V, but the boost input sees about 2.2 A — a current problem, not an energy problem.
- Standards route: EN 50291-1 (CO), EN 50194-1 (LPG), EN 50270 (EMC), IEC 62133-1, IEC 61951-2, plus the valve-inrush and cold-siren tests.

## S14 · Solar door and window contact sensor

- Reed sampling: 30 µs excitation pulses at 10 Hz draw under 0.01 µA average; MCU sleep 1–2 µA; an 868 MHz event burst of 40 mA for 30 ms ×3 is about 1 µAh. Self-discharge at 3% a month on a 1.0 Ah pack is about 1 mAh a day — 10–20 times the entire event load, so the battery is sized by its own self-discharge.
- Magnet gap: 15–25 mm on plastic and aluminium frames, 8–12 mm on steel frames because steel shunts the flux; a 2S or 3S AAA NiMH pack with a nanowatt-class charger and a charge gap that closes at −25 °C.
- Standards route: EN 50131-2-6, EN 50131-1:2020 system grades, EN 300 220, EN 50130-5 Class IV (−25 °C to 70 °C), IEC 62133-1, IEC 61951-2, ten-year cold life evidence.

## S15 · Solar emergency call box

- LTE Cat-1 standby with eDRX: about 5 mA at 3.8 V, 38–45 mAh/day at 12 V; a three-minute voice call with 3 W speaker and 2 W beacon is about 28 mAh at 12 V; transmit peak 2 A at 3.8 V, equal to 0.7–0.8 A at 12 V.
- 10S NiMH 4.5 Ah (54 Wh, 0.4–0.6 Ω) gives about 40 days of Cat-1 standby with one daily call; 10S D 10 Ah (120 Wh) gives 90–130 days. LiFePO4 12.8 V 8 Ah is the honest choice only when a camera or 4G router is added. Panel 15–25 W at 12 V.
- Standards route: EN 50136, EN 50518, EN 50130-4/-5, IEC 62368-1, IP65/IP66, IK10, EN 301 908, IEC 62133-1.

## S16 · Solar wireless alarm repeater

- Continuous reception at 12 mA is 288 mAh/day; preamble sampling at 30 ms on / 1 s period cuts it to 0.36 mA average, 8.6 mAh/day. A relayed frame (40 mA at +10 dBm for 40 ms) is 0.44 µAh; 100 frames a day is 0.044 mAh.
- 3S AA NiMH: a 50 µA quiescent regulator would add 1.2 mAh/day, so a low-Iq regulator and a charger that never floats the string are mandatory; self-discharge at 3%/month on 2.0 Ah is 2 mAh/day, about a sixth of the listening budget.
- Standards route: EN 300 220 duty cycle in 868.0–868.6 MHz is 1%; EN 50131-1 latency; EN 50130-4/-5; IP65; IEC 62133-1.

## Why this series exists

The four products look like a single alarm cluster but they fail for four different reasons. A solar gas alarm dies when someone adds a continuously heated pellistor to a budget written for a pulsed one, or when the 2 A valve inrush browns out the rail on a cold morning. A door contact dies from a battery nobody sized correctly because its self-discharge is ten times its event load. An emergency call box dies from 2 A LTE transmit peaks that a small pack cannot hold above the module's brownout threshold. A repeater dies from a 50 µA regulator that quietly spends more than the radio it powers.

The three-layer structure keeps the load profile, the pack selection and the evidence chain separate, so a designer can challenge one layer without losing the other two.

## Related reading

- Solar wireless smoke alarm load profile: https://weijiangpower.com/news/solar-wireless-smoke-alarm-nimh-load-profile-standby-polling-alarm-sounder-868-mhz-interconnect-self-discharge-cold-night-margin
- Solar driveway alarm load profile: https://weijiangpower.com/news/solar-driveway-alarm-nimh-load-profile-pir-sleep-detection-wake-433-868-mhz-transmit-vehicle-events-cold-night-margin
- Solar wireless PIR alarm load profile: https://weijiangpower.com/news/solar-wireless-pir-alarm-nimh-load-profile-sleep-current-wake-burst-868-mhz-transmit-cold-night-margin
- Solar perimeter siren and strobe load profile: https://weijiangpower.com/news/solar-perimeter-siren-strobe-nimh-load-profile-standby-siren-burst-strobe-pulse-self-test
- Solar security camera load profile: https://weijiangpower.com/news/solar-security-camera-nimh-load-profile-pir-sleep-wake-ir-radio-cloud-upload
- All industry news: https://weijiangpower.com/news
