# BATCH67 — Solar NiMH Power for Wireless Smoke Alarms, Driveway Alarms and Fence Energizers

Nine linked technical notes on three solar loads — the solar wireless smoke alarm (S10), the solar driveway alarm (S11) and the solar fence energizer (S12) — each covered in three layers: load profile, selection and design, test and certification.

| Code | Product | Layer | Paper | Canonical article | GitHub note |
| --- | --- | --- | --- | --- | --- |
| S10A | Solar Wireless Smoke Alarm | Load profile | What a Solar Wireless Smoke Alarm Demands from a NiMH Pack: Standby Polling, Alarm Sounder, 868 MHz Interconnect, Self-Discharge and Cold-Night Margin | https://weijiangpower.com/news/solar-wireless-smoke-alarm-nimh-load-profile-standby-polling-alarm-sounder-868-mhz-interconnect-self-discharge-cold-night-margin | https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH67-S10A.md |
| S10B | Solar Wireless Smoke Alarm | Selection and design | Selecting and Sizing NiMH Packs for Solar Wireless Smoke Alarms: 3S AA or 9 V, Low Self-Discharge Cells, Trickle Charge Control, Cold Charging and Ten-Year Sizing | https://weijiangpower.com/news/selecting-sizing-nimh-packs-solar-wireless-smoke-alarms-3s-aa-9v-low-self-discharge-trickle-charge-cold-charging-ten-year-sizing | https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH67-S10B.md |
| S10C | Solar Wireless Smoke Alarm | Test and certification | Testing and Certifying NiMH Packs for Solar Wireless Smoke Alarms: EN 14604, EN 54-7, EN 54-25, EN 300 220, IEC 62133-1 and IEC 61951-2 | https://weijiangpower.com/news/testing-certifying-nimh-packs-solar-wireless-smoke-alarms-en-14604-en-54-7-en-54-25-en-300-220-iec-62133-1-iec-61951-2 | https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH67-S10C.md |
| S11A | Solar Driveway Alarm | Load profile | What a Solar Driveway Alarm Demands from a NiMH Pack: PIR Sleep, Detection Wake, 433/868 MHz Transmit, Vehicle Events and Cold-Night Margin | https://weijiangpower.com/news/solar-driveway-alarm-nimh-load-profile-pir-sleep-detection-wake-433-868-mhz-transmit-vehicle-events-cold-night-margin | https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH67-S11A.md |
| S11B | Solar Driveway Alarm | Selection and design | Selecting and Sizing NiMH Packs for Solar Driveway Alarms: 3S AA or 3S 18650, Low Self-Discharge Cells, Panel Matching, Charge Control and Cold Charging | https://weijiangpower.com/news/selecting-sizing-nimh-packs-solar-driveway-alarms-3s-aa-3s-18650-low-self-discharge-panel-matching-charge-control-cold-charging | https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH67-S11B.md |
| S11C | Solar Driveway Alarm | Test and certification | Testing and Certifying NiMH Packs for Solar Driveway Alarms: EN 50131-2-2, EN 300 220, EN 301 489, IEC 62133-1, IP65 and the Outdoor Walk Test | https://weijiangpower.com/news/testing-certifying-nimh-packs-solar-driveway-alarms-en-50131-2-2-en-300-220-en-301-489-iec-62133-1-ip65-outdoor-walk-test | https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH67-S11C.md |
| S12A | Solar Fence Energizer | Load profile | What a Solar Fence Energizer Demands from a NiMH Pack: Pulse Energy, the 1.2 s Pulse Interval, Standby Controller, LED Indicator and Cold-Night Margin | https://weijiangpower.com/news/solar-fence-energizer-nimh-load-profile-pulse-energy-pulse-interval-standby-controller-led-indicator-cold-night-margin | https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH67-S12A.md |
| S12B | Solar Fence Energizer | Selection and design | Selecting and Sizing NiMH Packs for Solar Fence Energizers: 10S 12 V Architecture, High-Rate Cells, Inrush Margin, Cold Charging and Panel Budget | https://weijiangpower.com/news/selecting-sizing-nimh-packs-solar-fence-energizers-10s-12v-architecture-high-rate-cells-inrush-margin-cold-charging-panel-budget | https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH67-S12B.md |
| S12C | Solar Fence Energizer | Test and certification | Testing and Certifying NiMH Packs for Solar Fence Energizers: IEC 60335-2-76, EN 61000-6-2, IEC 62133-1, IEC 61951-2, IP54 and the 90-Day Field Soak | https://weijiangpower.com/news/testing-certifying-nimh-packs-solar-fence-energizers-iec-60335-2-76-en-61000-6-2-iec-62133-1-iec-61951-2-ip54-90-day-field-soak | https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH67-S12C.md |

## S10 · Solar wireless smoke alarm

- Standby 25–45 µA (0.6–1.1 mAh/day); chamber 5–12 mA for 10–20 µs every 4–10 s; sounder 400–700 mA, 85–95 dB at 3 m, 10 min = 67–75 mAh; weekly self-test 1.1 mAh; daily budget 9.4 mAh/day (0.034 Wh); ten years ≈ 34 Ah ≈ 17 cycles of a 2.0 Ah pack.
- Cells: 3S AA LSD 2.0 Ah (7.2 Wh) or 3S 18650 2.5 Ah (9.0 Wh); charge clamp 1.45–1.50 V per cell; 0–45 °C charge window; 0.5 W panel yields 35–60 mAh/day in December; ten-year usable capacity 1,120 mAh = 119 days.
- Standards route: EN 14604, EN 54-7, EN 54-25, EN 300 220, EN 50130-4, IEC 62133-1:2026, IEC 61951-2, EN 60068-2-78, ISO 4892-2, 10-year life test.

## S11 · Solar driveway alarm

- PIR sleep 8–20 µA; detection wake 2–8 mA for 50–200 ms; 433 MHz 25–40 mA or 868 MHz 40–80 mA for 30–100 ms, 2–3 repeats; one event 0.002–0.003 mAh; a vehicle is two events; self-discharge dominates at 6.7–10 mAh/day; daily budget 8–12 mAh/day.
- Cells: 3S AA LSD 2.0 Ah (7.2 Wh, 180–250 mΩ) or 3S 18650 2.5 Ah (9.0 Wh, 60–120 mΩ); 0.5–1 W panel; welded tabs, not a spring holder; charge lockout below 0 °C; 124 sunless days at 70% DoD.
- Standards route: EN 50131-2-2, EN 300 220, EN 301 489-1/-3, IEC 62133-1, IEC 61951-2, IP65, IK08, the outdoor walk test and a 90-day soak.

## S12 · Solar fence energizer

- A 1.0 J output pulse draws 1.5–1.8 J from the pack at 55–65% charging efficiency; a 1.2 s interval is 72,000 pulses a day; pulse train 33.3 Wh/day; standby 1.2–2.9 Wh/day; total 32–40 Wh/day; capacitor inrush 6–10 A for 5–20 ms.
- Cells: 10S F 12 Ah (144 Wh, 60–90 mΩ) covers 2.8 sunless days at 35.5 Wh/day; 10S 4/3A 4 Ah is only 0.9 days; charge 0.1–0.2C from a 25–40 W panel; 10S = 12 V.
- Standards route: IEC 60335-2-76 output limits and fault tests, EN 61000-6-2 / -6-4, IEC 62133-1, IEC 61951-2, IP54, UN 3496, 90-day field soak.

## Why this series exists

These three products fail in the field for different reasons. A solar smoke alarm dies from a ten-year standby budget that was never added up, and from a siren burst that sags a cold pack. A driveway alarm dies from a self-discharge current nobody calculates because the radio only draws for a tenth of a second. A fence energizer dies from a capacitor inrush that pulls a 10S string below the controller dropout on a freezing morning.

The three-layer structure keeps the load profile, the pack selection and the evidence chain separate, so a designer can challenge one layer without losing the other two.

## Related reading

- Solar wireless PIR alarm load profile: https://weijiangpower.com/news/solar-wireless-pir-alarm-nimh-load-profile-sleep-current-wake-burst-868-mhz-transmit-cold-night-margin
- Solar active infrared beam barrier load profile: https://weijiangpower.com/news/solar-active-infrared-beam-barrier-nimh-load-profile-emitter-duty-receiver-agc-dew-heater-supervision-night-energy
- Solar perimeter siren load profile: https://weijiangpower.com/news/solar-perimeter-siren-strobe-nimh-load-profile-standby-siren-burst-strobe-pulse-self-test
- Solar security camera load profile: https://weijiangpower.com/news/solar-security-camera-nimh-load-profile-pir-sleep-wake-ir-radio-cloud-upload
- All industry news: https://weijiangpower.com/news
