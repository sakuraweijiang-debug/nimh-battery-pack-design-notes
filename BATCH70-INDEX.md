# BATCH70 — Solar NiMH Power for 4G PTZ Cameras, Smart Deadbolts and 24 GHz Radar Detectors

Nine linked technical notes on three solar security loads — the solar 4G PTZ security camera (S17), the solar smart deadbolt (S18) and the solar 24 GHz millimeter-wave radar detector (S19) — each covered in three layers: load profile, selection and design, test and certification.

| Code | Product | Layer | Paper | Canonical article | GitHub note |
| --- | --- | --- | --- | --- | --- |
| S17A | Solar 4G PTZ Security Camera | Load profile | What a Solar 4G PTZ Security Camera Demands from a NiMH Pack: PIR Sleep, LTE Wake and Pan-Tilt Bursts | https://weijiangpower.com/news/solar-4g-ptz-camera-nimh-pack-pir-sleep-lte-wake-pan-tilt-bursts | https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH70-S17A.md |
| S17B | Solar 4G PTZ Security Camera | Selection and design | Selecting a NiMH Pack for a Solar 4G PTZ Security Camera: 6S vs 2S, Cold Capacity and Peak Current | https://weijiangpower.com/news/solar-4g-ptz-camera-nimh-pack-selection-6s-2s-cold-peak-current | https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH70-S17B.md |
| S17C | Solar 4G PTZ Security Camera | Test and certification | Testing a Solar 4G PTZ Camera NiMH Pack: IEC 62133-1, UN 3496, EMC and Outdoor Soak | https://weijiangpower.com/news/solar-4g-ptz-camera-nimh-pack-testing-iec-62133-un3496-outdoor-soak | https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH70-S17C.md |
| S18A | Solar Smart Deadbolt | Load profile | What a Solar Smart Deadbolt Demands from a NiMH Pack: Sleep Current, Motor Pulse and Lock Events | https://weijiangpower.com/news/solar-smart-deadbolt-nimh-pack-sleep-current-motor-pulse-lock-events | https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH70-S18A.md |
| S18B | Solar Smart Deadbolt | Selection and design | Selecting NiMH Cells for a Solar Smart Deadbolt: 4S AA, Low Self-Discharge and Cold Torque | https://weijiangpower.com/news/solar-smart-deadbolt-nimh-cells-4s-aa-low-self-discharge-cold-torque | https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH70-S18B.md |
| S18C | Solar Smart Deadbolt | Test and certification | Testing a Solar Smart Deadbolt NiMH Pack: EN 14846, IEC 62133-1, UN 3496 and Field Cycling | https://weijiangpower.com/news/solar-smart-deadbolt-nimh-pack-testing-en-14846-iec-62133-un3496 | https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH70-S18C.md |
| S19A | Solar 24 GHz Radar Detector | Load profile | What a Solar Millimeter-Wave Radar Detector Demands from a NiMH Pack: Pulsed RF, False-Alarm Control and Standby | https://weijiangpower.com/news/solar-mmwave-radar-detector-nimh-pack-pulsed-rf-standby | https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH70-S19A.md |
| S19B | Solar 24 GHz Radar Detector | Selection and design | Selecting a NiMH Pack for a Solar 24 GHz Radar Detector: 3S2P, Low-Self-Discharge and Cold Operation | https://weijiangpower.com/news/solar-24ghz-radar-detector-nimh-pack-3s2p-cold-operation | https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH70-S19B.md |
| S19C | Solar 24 GHz Radar Detector | Test and certification | Testing a Solar Radar Detector NiMH Pack: EN 50131-2-4, ETSI EMC, IEC 62133-1 and UN 3496 | https://weijiangpower.com/news/solar-radar-detector-nimh-pack-testing-en-50131-etsi-iec-62133 | https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH70-S19C.md |

## S17 · Solar 4G PTZ security camera

- A 6S 4.5 Ah NiMH pack is analysed against PIR standby, LTE attach and streaming, IR illumination, dual-axis motor inrush and cold derating; the selection paper compares 6S versus 2S, AA versus 18650 and low-self-discharge cells; the test paper maps IEC 62133-1, UN 3496, radio/EMC, environmental ingress, cold pulse and an outdoor soak.
- Verify PIR standby current, LTE wake peaks, motor inrush and December panel yield on the target camera before freezing the pack.

## S18 · Solar smart deadbolt

- A 4S 2.5 Ah low-self-discharge NiMH pack is analysed against sleep current, 6 V motor pulse, BLE wake, cold torque and solar yield; selection covers 4S versus 5S, AA low-self-discharge versus 18650, capacity matching and internal resistance; testing covers EN 14846 lock endurance, IEC 62133-1, UN 3496, EMC, IP65 and cold motor pulses.
- Verify sleep current, motor pulse, cold torque and winter yield on the production lock before release.

## S19 · Solar 24 GHz radar detector

- A 3S2P 5.0 Ah NiMH pack is analysed against radar duty cycle, RF transmit bursts, siren pulses, self-discharge, winter yield and false-alarm immunity; selection covers 3S2P versus 2S or 4S, parallel-string matching, cold capacity, charger design and radome integration; testing covers EN 50131-2-4, ETSI EN 300 440 and EN 301 489, IEC 62133-1, UN 3496, climate, ingress and production checks.
- Verify radar duty cycle, false-alarm rate, cold capacity and winter yield on the production detector before release.

## Related reading

- Solar wireless smoke alarm load profile: https://weijiangpower.com/news/solar-wireless-smoke-alarm-nimh-load-profile-standby-polling-alarm-sounder-868-mhz-interconnect-self-discharge-cold-night-margin
- Solar driveway alarm load profile: https://weijiangpower.com/news/solar-driveway-alarm-nimh-load-profile-pir-sleep-detection-wake-433-868-mhz-transmit-vehicle-events-cold-night-margin
- Solar wireless PIR alarm load profile: https://weijiangpower.com/news/solar-wireless-pir-alarm-nimh-load-profile-sleep-current-wake-burst-868-mhz-transmit-cold-night-margin
- Solar perimeter siren and strobe load profile: https://weijiangpower.com/news/solar-perimeter-siren-strobe-nimh-load-profile-standby-siren-burst-strobe-pulse-self-test
- Solar security camera load profile: https://weijiangpower.com/news/solar-security-camera-nimh-load-profile-pir-sleep-wake-ir-radio-cloud-upload
- All industry news: https://weijiangpower.com/news
