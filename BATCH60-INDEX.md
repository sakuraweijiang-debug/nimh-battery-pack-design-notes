# BATCH60 — Solar Trail Camera NiMH Power

Three linked technical notes on the power architecture of solar-powered trail cameras.

| Code | Paper | Canonical article | GitHub note |
| --- | --- | --- | --- |
| W01A | Load profile: PIR sleep, image capture, IR flash, LTE upload, cold condensation | https://weijiangpower.com/news/solar-trail-camera-battery-load-profile-pir-sleep-image-capture-ir-flash-cellular-upload-cold-condensation | https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH60-W01A.md |
| W01B | Selecting and sizing 6S/8S NiMH packs, panel matching, charge control | https://weijiangpower.com/news/selecting-sizing-nimh-packs-solar-trail-cameras-6s-8s-panel-matching-cold-derating-charge-control | https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH60-W01B.md |
| W01C | Testing and certifying: IEC 62133-1, IEC 61951-2, IP66, EMC, UN 3496 | https://weijiangpower.com/news/testing-certifying-nimh-packs-trail-cameras-iec-62133-1-iec-61951-2-ip66-emc-vibration-un-3496 | https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH60-W01C.md |

## Why this series exists

A trail camera is a sleep-dominated node with three bursts: a microamp PIR standby, a 1.5–2 A IR flash, and a cellular modem that can dominate the daily energy budget. The series separates the jobs NiMH does well from the jobs where lithium AA or a heated lithium pack is the honest choice.

## Reusable design numbers

- PIR standby: 218 µA, or 5.23 mAh/day.
- Normal trail load: 53.7 mAh/day at 7.2 V, about 0.387 Wh/day.
- IR flash: 1.8 A for 1.5 s, 0.75 mAh per night event.
- LTE upload: 400 mA for 25 s, 2.78 mAh per upload.
- 6S 2.5 Ah pack: 18 Wh, about 37 days on nameplate.
- Winter panel: 3 W at 1.5 peak-sun hours and 70% efficiency gives 3.15 Wh/day.
- Cold capacity: about 65% at −20 °C; charge is blocked below 0 °C.

## Related reading

- Solar-powered beehive monitoring node: https://weijiangpower.com/news/solar-beehive-monitoring-node-battery-loads-load-cells-lorawan-reports-sleep-current-winter-condensation
- Cold-weather NiMH: https://weijiangpower.com/news/cold-weather-nimh-keeping-charge-and-cranking-power-when-temperatures-drop
- IP ratings for battery packs: https://weijiangpower.com/news/ip-ratings-for-battery-packs-what-ip65-ip67-and-ip68-really-mean
