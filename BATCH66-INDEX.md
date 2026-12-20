# BATCH66 — Solar NiMH Power for Video Doorbells, Barrier Gates and Wireless PIR Alarms

Nine linked technical notes on three solar perimeter loads — the solar wireless video doorbell (S07), the solar barrier gate (S08) and the solar wireless PIR alarm (S09) — each covered in three layers: load profile, selection and design, test and certification.

| Code | Product | Layer | Paper | Canonical article | GitHub note |
| --- | --- | --- | --- | --- | --- |
| S07A | Solar Wireless Video Doorbell | Load profile | What a Solar Wireless Video Doorbell Demands from a NiMH Pack: Standby, Wake, Video Stream, Night IR, Two-Way Talk and Chime Relay | https://weijiangpower.com/news/solar-wireless-video-doorbell-nimh-load-profile-standby-wake-video-stream-night-ir-two-way-talk-chime-relay | https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH66-S07A.md |
| S07B | Solar Wireless Video Doorbell | Selection and design | Selecting and Sizing NiMH Packs for Solar Wireless Video Doorbells: 3S 18650 or 4S AA, Pulse Sag, Low Self-Discharge Cells, Cold Charging and Panel Budget | https://weijiangpower.com/news/selecting-sizing-nimh-packs-solar-wireless-video-doorbells-3s-18650-4s-aa-pulse-sag-low-self-discharge-cold-charging-panel-budget | https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH66-S07B.md |
| S07C | Solar Wireless Video Doorbell | Test and certification | Testing and Certifying NiMH Packs for Solar Wireless Video Doorbells: IEC 62133-1, IEC 61951-2, EN 62368-1, RED, EN 300 328, IP65 and Cycle Life | https://weijiangpower.com/news/testing-certifying-nimh-packs-solar-wireless-video-doorbells-iec-62133-1-iec-61951-2-en-62368-1-red-en-300-328-ip65-cycle-life | https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH66-S07C.md |
| S08A | Solar Barrier Gate | Load profile | What a Solar Barrier Gate Demands from a NiMH Pack: Motor Inrush, Duty Cycle, Standby Controller, Loop Detector and Night Safety | https://weijiangpower.com/news/solar-barrier-gate-nimh-load-profile-motor-inrush-duty-cycle-standby-controller-loop-detector-night-safety | https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH66-S08A.md |
| S08B | Solar Barrier Gate | Selection and design | Selecting and Sizing NiMH Packs for Solar Barrier Gates: 10S and 20S Architecture, High-Rate Cells, Inrush Margin, Cold Charging and Panel Budget | https://weijiangpower.com/news/selecting-sizing-nimh-packs-solar-barrier-gates-10s-20s-high-rate-cells-inrush-margin-cold-charging-panel-budget | https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH66-S08B.md |
| S08C | Solar Barrier Gate | Test and certification | Testing and Certifying NiMH Packs for Solar Barrier Gates: EN 60335-2-103, EN 12453, EN 61000-6-2, IEC 62133-1, IEC 61951-2 and Cycle Durability | https://weijiangpower.com/news/testing-certifying-nimh-packs-solar-barrier-gates-en-60335-2-103-en-12453-en-61000-6-2-iec-62133-1-iec-61951-2-cycle-durability | https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH66-S08C.md |
| S09A | Solar Wireless PIR Alarm | Load profile | What a Solar Wireless PIR Alarm Demands from a NiMH Pack: Sleep Current, Wake Burst, 868 MHz Transmit and Cold-Night Margin | https://weijiangpower.com/news/solar-wireless-pir-alarm-nimh-load-profile-sleep-current-wake-burst-868-mhz-transmit-cold-night-margin | https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH66-S09A.md |
| S09B | Solar Wireless PIR Alarm | Selection and design | Selecting and Sizing NiMH Packs for Solar Wireless PIR Alarms: 3S AA or 3S 18650, Low Self-Discharge Cells, Cold Charging and a Ten-Year Sizing Approach | https://weijiangpower.com/news/selecting-sizing-nimh-packs-solar-wireless-pir-alarms-3s-aa-3s-18650-low-self-discharge-cold-charging-ten-year-sizing | https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH66-S09B.md |
| S09C | Solar Wireless PIR Alarm | Test and certification | Testing and Certifying NiMH Packs for Solar Wireless PIR Alarms: EN 50131-2-2, EN 300 220, RED, IEC 62133-1 and the Long-Standby Life Test | https://weijiangpower.com/news/testing-certifying-nimh-packs-solar-wireless-pir-alarms-en-50131-2-2-en-300-220-red-iec-62133-1-long-standby-life-test | https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH66-S09C.md |

## S07 · Solar wireless video doorbell

- Sleep current 0.15–0.35 mA; a 10 s wake event costs 0.7–1.0 mAh; night IR roughly doubles the event energy; an active porch settles at 40–52 mAh/day.
- Pack choices: 3S 18650 against 4S AA. Internal-resistance budget 100–150 mΩ so a 600 mA transmit burst sags 55–75 mV; LSD cells; 0.1–0.3C charge; 0–45 °C charging window.
- Standards route: RED / EN 300 328, EN 301 489-1/-17, EN 62311 / EN 62479, EN 62368-1, IEC 62133-1:2026, IEC 61951-2, IP65 / IK08, 90-day soak.

## S08 · Solar barrier gate

- Motor inrush 8–12 A for 0.3–0.6 s, running 1.5–3 A, 0.08–0.12 Wh per cycle; standby controller plus loop detector 12–29 Wh/day; a 100-cycle site lands at 25–45 Wh/day; 20S 12 Ah = 288 Wh.
- Cell choices D/F; 20S F pack internal resistance 160–230 mΩ; −20 °C sag 2.6–3.4 V; 150–200 W panel with MPPT; substring monitoring.
- Standards route: EN 60335-2-103, EN 12453:2017 / EN 12604, EN 61000-6-2 / -6-4, 20,000-cycle durability.

## S09 · Solar wireless PIR alarm

- Sleep current 5–25 µA; one event 0.001–0.002 mAh; self-discharge dominates at 8–12 mAh/day; 868 MHz transmit three bursts of 40 ms; −20 °C terminal voltage 3.16 V; a 0.5 W panel yields 35–60 mAh/day in winter.
- Cells: 3S AA, 3S 18650 or 4/3A LSD; 0.5–1 W panel with clamp plus timer; 0 °C charge lockout; ten-year sizing.
- Standards route: EN 50131-2-2, EN 50130-5 grade IV, EN 300 220 (868.0–868.6 MHz, 25 mW, 1% duty), IEC 62133-1, long standby life test with 90-day autumn/winter soak and −20 °C cold start.

## Why this series exists

These three products fail in the field for different reasons. A doorbell dies from too many night-IR wakes on a small panel. A barrier gate dies from an inrush that sags a pack already cold and at 20% state of charge. A PIR alarm dies from a self-discharge current nobody calculates because the radio only draws for 120 ms a day.

The three-layer structure keeps the load profile, the pack selection and the evidence chain separate, so a designer can challenge one layer without losing the other two.

## Related reading

- Solar active infrared beam barrier load profile: https://weijiangpower.com/news/solar-active-infrared-beam-barrier-nimh-load-profile-emitter-duty-receiver-agc-dew-heater-supervision-night-energy
- Solar motion security light load profile: https://weijiangpower.com/news/solar-motion-security-light-nimh-load-profile-armed-standby-pir-trigger-boost-burst-dim-mode-dawn-recharge
- Solar perimeter siren load profile: https://weijiangpower.com/news/solar-perimeter-siren-strobe-nimh-load-profile-standby-siren-burst-strobe-pulse-self-test
- Solar security camera load profile: https://weijiangpower.com/news/solar-security-camera-nimh-load-profile-pir-sleep-wake-ir-radio-cloud-upload
- All industry news: https://weijiangpower.com/news
