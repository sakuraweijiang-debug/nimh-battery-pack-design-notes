# BATCH61 — DECT Cordless Handset NiMH Power

Three linked technical notes on the battery side of DECT cordless handsets.

| Code | Paper | Canonical article | GitHub note |
| --- | --- | --- | --- |
| W02A | Load profile: paging sleep, TDMA talk bursts, backlight, ringing, cradle heat | https://weijiangpower.com/news/dect-cordless-handset-battery-load-profile-standby-paging-talk-bursts-backlight-ringing-charging-dock-heat | https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH61-W02A.md |
| W02B | Selecting and sizing 2S AAA/AA NiMH packs, low self-discharge, charge control | https://weijiangpower.com/news/selecting-sizing-nimh-packs-dect-cordless-handsets-2s-aaa-aa-low-self-discharge-charge-control-cradle-thermal-design | https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH61-W02B.md |
| W02C | Testing and certifying: IEC 62133-1, IEC 61951-2, EN 301 406, EMC, drop, UN 3496 | https://weijiangpower.com/news/testing-certifying-nimh-packs-dect-cordless-handsets-iec-62133-1-iec-61951-2-en-301-406-emc-drop-un-3496 | https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH61-W02C.md |

## Why this series exists

A DECT handset is a low-average, high-peak load that lives on a charging cradle. It sleeps in paging windows, transmits in one of 24 time slots, and then spends the night in a warm plastic well. The series separates the energy question (mAh/day) from the peak question (contact and protection) and from the thermal question (cradle life).

## Reusable design numbers

- DECT frame: 10 ms, 24 slots, 1.152 Mbit/s gross; one uplink slot = 4.17% transmit duty.
- Transmit burst: 100–200 mA at 2.4 V; talk average: 35–50 mA.
- Standby paging: 0.5–1.0 mA average at a 640 ms wake interval, about 16.8 mAh/day at 0.7 mA.
- Daily load example: 34.6 mAh/day with 10 min talk and 20 min backlight.
- 2S AAA 700 mAh: 1.68 Wh; usable 454 mAh after 0.80 × 0.90 × 0.90 factors.
- 2S AA 1000 mAh: 2.40 Wh; 2S AA 1300 mAh: 3.12 Wh.
- Charge: 0.15–0.25C fast, 0.02–0.05C trickle, −ΔV 5–10 mV/cell plus dT/dt and a safety timer.
- Cold capacity: about 90% at 0 °C, 80% at −10 °C, 65% at −20 °C.

## Related reading

- Solar trail camera load profile: https://weijiangpower.com/news/solar-trail-camera-battery-load-profile-pir-sleep-image-capture-ir-flash-cellular-upload-cold-condensation
- Cold-weather NiMH: https://weijiangpower.com/news/cold-weather-nimh-keeping-charge-and-cranking-power-when-temperatures-drop
- IP ratings for battery packs: https://weijiangpower.com/news/ip-ratings-for-battery-packs-what-ip65-ip67-and-ip68-really-mean
