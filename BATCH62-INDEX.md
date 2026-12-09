# BATCH62 — Solar NiMH Power for Security, Gates and Access Control

Nine linked technical notes across three outdoor solar loads, each covered in three layers: load profile, selection and design, test and certification.

| Code | Product | Layer | Paper | Canonical article | GitHub note |
| --- | --- | --- | --- | --- | --- |
| S01A | Solar Security Cameras | Load profile | What a Solar Security Camera Demands from a NiMH Pack: PIR Sleep, Wake, IR, Radio and Cloud Upload Loads | https://weijiangpower.com/news/solar-security-camera-nimh-load-profile-pir-sleep-wake-ir-radio-cloud-upload | https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH62-S01A.md |
| S01B | Solar Security Cameras | Selection and design | Selecting and Sizing NiMH Packs for Solar Security Cameras: 3S and 6S AA, 12 V Architecture, Cold Charging and Solar Budget | https://weijiangpower.com/news/selecting-sizing-nimh-packs-solar-security-cameras-3s-6s-aa-12v-cold-charging-solar-budget | https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH62-S01B.md |
| S01C | Solar Security Cameras | Test and certification | Testing and Certifying NiMH Packs for Solar Security Cameras: IEC 62133-1, IEC 61951-2, IEC 62676, IP66, EMC and UN 3496 | https://weijiangpower.com/news/testing-certifying-nimh-packs-solar-security-cameras-iec-62133-1-iec-61951-2-iec-62676-ip66-emc-un-3496 | https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH62-S01C.md |
| S02A | Solar Gate Openers | Load profile | What a Solar Gate Opener Demands from a NiMH Pack: Standby, Motor Starts, Lock Release and Safety-Edge Loads | https://weijiangpower.com/news/solar-gate-opener-nimh-load-profile-standby-motor-start-lock-release-safety-edge | https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH62-S02A.md |
| S02B | Solar Gate Openers | Selection and design | Selecting and Sizing NiMH Packs for Solar Gate Openers: 10S and 20S, 12 V and 24 V, Cycle Budget and Cold Weather | https://weijiangpower.com/news/selecting-sizing-nimh-packs-solar-gate-openers-10s-20s-12v-24v-cycle-budget-cold-weather | https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH62-S02B.md |
| S02C | Solar Gate Openers | Test and certification | Testing and Certifying NiMH Packs for Solar Gate Openers: IEC 62133-1, IEC 61951-2, IEC 60335-2-103, EN 12453, UL 325 and UN 3496 | https://weijiangpower.com/news/testing-certifying-nimh-packs-solar-gate-openers-iec-62133-1-iec-61951-2-iec-60335-2-103-en-12453-ul-325-un-3496 | https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH62-S02C.md |
| S03A | Solar Access Control | Load profile | What a Solar Access-Control Pedestal Demands from a NiMH Pack: Standby, Reader Pulses, Door Strikes and Night Display | https://weijiangpower.com/news/solar-access-control-pedestal-nimh-load-profile-standby-reader-pulses-door-strike-night-display | https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH62-S03A.md |
| S03B | Solar Access Control | Selection and design | Selecting and Sizing NiMH Packs for Solar Access Control: 10S 12 V, 20S 24 V, Strike Inrush and Solar Autonomy | https://weijiangpower.com/news/selecting-sizing-nimh-packs-solar-access-control-10s-12v-20s-24v-strike-inrush-solar-autonomy | https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH62-S03B.md |
| S03C | Solar Access Control | Test and certification | Testing and Certifying NiMH Packs for Solar Access Control: IEC 62133-1, IEC 61951-2, IEC 60839-11-1, IP65, EMC and UN 3496 | https://weijiangpower.com/news/testing-certifying-nimh-packs-solar-access-control-iec-62133-1-iec-61951-2-iec-60839-11-1-ip65-emc-un-3496 | https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH62-S03C.md |

## Why this series exists

A solar security camera, a solar gate opener and a solar access-control pedestal look alike at the panel level but draw completely different current profiles. One is event-driven and sleeps at tens of milliwatts; one has a large motor start and a standby radio; one is a 24/7 reader load with lock inrush and night display. The three-layer structure keeps the energy calculation, the pack selection and the evidence chain separate, so a designer can challenge one layer without losing the other two.

## Reusable design numbers

- Security camera: sleep 0.04–0.8 W; IR 1–3 W; 4G transmit 0.3–0.8 A at 12 V; daily energy 10–45 Wh; typical packs 3S/6S AA.
- Gate opener: standby 10–100 mA; one 24 V, 5 A, 40 s cycle ≈ 1.33 Wh; 20 cycles/day plus standby and accessories ≈ 55–100 Wh/day; packs 12 V 7–33 Ah.
- Access control: standby 80 mA at 24 V; working 300 mA; 12 V 0.8 A lock pulse; 30–80 Wh/day; suggested 45 W panel and 2×12 V 15 Ah.
- NiMH charging window: 0–45 °C; do not charge below 0 °C. Discharge at −20 °C retains roughly 65–75% of rated capacity.
- Transport: UN 3496 for NiMH; IATA A199 for air; UN 38.3 belongs to lithium, not NiMH.

## Related reading

- Solar trail camera load profile: https://weijiangpower.com/news/solar-trail-camera-battery-load-profile-pir-sleep-image-capture-ir-flash-cellular-upload-cold-condensation
- Cold-weather NiMH: https://weijiangpower.com/news/cold-weather-nimh-keeping-charge-and-cranking-power-when-temperatures-drop
- IP ratings for battery packs: https://weijiangpower.com/news/ip-ratings-for-battery-packs-what-ip65-ip67-and-ip68-really-mean
- All industry news: https://weijiangpower.com/news
