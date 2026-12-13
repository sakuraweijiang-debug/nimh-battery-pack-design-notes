# BATCH64 — Solar NiMH Power for Motion Security Lights

Three linked technical notes on one outdoor security load — the solar motion security light — covered in three layers: load profile, selection and design, test and certification.

| Code | Product | Layer | Paper | Canonical article | GitHub note |
| --- | --- | --- | --- | --- | --- |
| S05A | Solar Motion Security Light | Load profile | What a Solar Motion Security Light Demands from a NiMH Pack: Armed Standby, PIR Trigger, Boost Burst, Dim Mode and Dawn Recharge | https://weijiangpower.com/news/solar-motion-security-light-nimh-load-profile-armed-standby-pir-trigger-boost-burst-dim-mode-dawn-recharge | https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH64-S05A.md |
| S05B | Solar Motion Security Light | Selection and design | Selecting and Sizing NiMH Packs for Solar Motion Security Lights: 3S 3.6 V, 4S 4.8 V, 6 V 4xAA, Pulse Current, Cold Charging and Panel Budget | https://weijiangpower.com/news/selecting-sizing-nimh-packs-solar-motion-security-lights-3s-4s-6v-4xaa-pulse-current-cold-charging-panel-budget | https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH64-S05B.md |
| S05C | Solar Motion Security Light | Test and certification | Testing and Certifying NiMH Packs for Solar Motion Security Lights: IEC 60598-1, IEC 60598-2-5, IP65/66, IK08, EN 62471, IEC 62133-1:2026, IEC 61951-2 and UN 3496 | https://weijiangpower.com/news/testing-certifying-nimh-packs-solar-motion-security-lights-iec-60598-1-iec-60598-2-5-ip65-ik08-en-62471-iec-62133-1-iec-61951-2-un-3496 | https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH64-S05C.md |

## Why this series exists

A solar motion light is a charger that occasionally becomes a floodlight. It holds its pack near full charge for weeks, spends most of its energy in a dim mode that runs for hours, and then asks for a 3–6 A boost burst when the PIR triggers. Sizing it from the LED wattage alone produces a pack that stores enough energy but sags below the driver lockout on the first cold trigger.

The three-layer structure keeps the energy calculation, the pack selection and the evidence chain separate, so a designer can challenge one layer without losing the other two.

## Reusable design numbers

- Armed standby: 0.2–1.5 mA at 3.6 V, or 0.02–0.13 Wh/day.
- Boost input for a 15 W LED: 4.7 A at 3.6 V, 5.7 A at 3.0 V, 3.5 A at 4.8 V (88% efficiency).
- Dim mode is the energy driver: 10% of 15 W for 5 h is 7.5 Wh; twelve 40 s triggers are 2.0 Wh.
- Typical daily load: 9.5 Wh; eco setting about 6 Wh; high dim setting above 20 Wh.
- 3S voltage window: 4.35 V full, 3.60 V nominal, 3.00 V cutoff.
- Pack resistance: 3S 2 Ah AA 75–120 mΩ; 3S 5 Ah AA 45–66 mΩ; 4S 4 Ah AA 60–88 mΩ.
- Charge acceptance: 0.15C on 5 Ah is 0.75 A, or 2.7 W at 3.6 V; the panel is rarely the limit.
- Cold: do not charge below 0 °C; at −20 °C expect 65–75% of rated capacity and 2–3× resistance.
- Transport: UN 3496 for NiMH at sea; IATA A199 for air; UN 38.3 belongs to lithium, not NiMH.

## Related reading

- Solar perimeter siren load profile: https://weijiangpower.com/news/solar-perimeter-siren-strobe-nimh-load-profile-standby-siren-burst-strobe-pulse-self-test
- Solar security camera load profile: https://weijiangpower.com/news/solar-security-camera-nimh-load-profile-pir-sleep-wake-ir-radio-cloud-upload
- Solar gate opener selection: https://weijiangpower.com/news/selecting-sizing-nimh-packs-solar-gate-openers-10s-20s-12v-24v-cycle-budget-cold-weather
- All industry news: https://weijiangpower.com/news
