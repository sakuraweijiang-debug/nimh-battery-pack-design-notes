# BATCH63 — Solar NiMH Power for Perimeter Sirens and Strobes

Three linked technical notes on one outdoor security load — the solar perimeter siren and strobe — covered in three layers: load profile, selection and design, test and certification.

| Code | Product | Layer | Paper | Canonical article | GitHub note |
| --- | --- | --- | --- | --- | --- |
| S04A | Solar Perimeter Siren and Strobe | Load profile | What a Solar Perimeter Siren and Strobe Demand from a NiMH Pack: Standby, Siren Burst, Strobe Pulse and Self-Test Loads | https://weijiangpower.com/news/solar-perimeter-siren-strobe-nimh-load-profile-standby-siren-burst-strobe-pulse-self-test | https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH63-S04A.md |
| S04B | Solar Perimeter Siren and Strobe | Selection and design | Selecting and Sizing NiMH Packs for Solar Perimeter Sirens and Strobes: 10S 12 V, 20S 24 V, Pulse Current, Cold Charging and Solar Budget | https://weijiangpower.com/news/selecting-sizing-nimh-packs-solar-perimeter-sirens-strobes-10s-20s-pulse-current-cold-charging-solar-budget | https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH63-S04B.md |
| S04C | Solar Perimeter Siren and Strobe | Test and certification | Testing and Certifying NiMH Packs for Solar Perimeter Sirens and Strobes: IEC 62133-1:2026, IEC 61951-2, EN 50131-4, IP65, EMC and UN 3496 | https://weijiangpower.com/news/testing-certifying-nimh-packs-solar-perimeter-sirens-strobes-iec-62133-1-iec-61951-2-en-50131-4-ip65-emc-un-3496 | https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH63-S04C.md |

## Why this series exists

A perimeter siren is not a continuous load. It waits at tens of milliamps, then pulls a short, high pulse for the siren horn, a second pulse train for the strobe, and a self-test burst once a day. That profile is almost the opposite of a camera or a gate opener: the average is small, the peak is large, and the pack must hold voltage through both without being oversized for a solar budget that is often only 10–20 Wh/day.

The three-layer structure keeps the energy calculation, the pack selection and the evidence chain separate, so a designer can challenge one layer without losing the other two.

## Reusable design numbers

- Standby: 10–60 mA at 12 V, or 2.9–17.3 Wh/day.
- Piezo siren: 0.2–0.6 A; electromagnetic siren: 0.8–2.0 A.
- Xenon strobe: 1–3 A average during flash; LED strobe: 0.15–0.6 A.
- Daily self-test: 0.5–1.5 A for 5–30 s.
- Typical daily energy: 7–10.5 Wh; keep the average below 10 Wh/day and the peak below 3 A for minutes.
- 10S voltage window: 14.0 V full, 12.0 V nominal, 10.0 V cutoff.
- 10S pack internal resistance: 2.5 Ah 200–350 mΩ; 5 Ah 120–220 mΩ; 7 Ah 80–150 mΩ; 10 Ah 60–110 mΩ.
- Cold: do not charge below 0 °C; at −20 °C expect 65–75% of rated capacity.
- Transport: UN 3496 for NiMH; IATA A199 for air; UN 38.3 belongs to lithium, not NiMH.

## Related reading

- Solar security camera load profile: https://weijiangpower.com/news/solar-security-camera-nimh-load-profile-pir-sleep-wake-ir-radio-cloud-upload
- Solar gate opener selection: https://weijiangpower.com/news/selecting-sizing-nimh-packs-solar-gate-openers-10s-20s-12v-24v-cycle-budget-cold-weather
- Solar access control selection: https://weijiangpower.com/news/selecting-sizing-nimh-packs-solar-access-control-10s-12v-20s-24v-strike-inrush-solar-autonomy
- All industry news: https://weijiangpower.com/news
