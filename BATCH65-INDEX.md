# BATCH65 — Solar NiMH Power for Active Infrared Beam Barriers

Three linked technical notes on one perimeter load — the solar active infrared beam barrier — covered in three layers: load profile, selection and design, test and certification.

| Code | Product | Layer | Paper | Canonical article | GitHub note |
| --- | --- | --- | --- | --- | --- |
| S06A | Solar Active Infrared Beam Barrier | Load profile | What a Solar Active Infrared Beam Barrier Demands from a NiMH Pack: Emitter Duty Cycle, Receiver AGC, Dew Heater, Supervision and Night Energy | https://weijiangpower.com/news/solar-active-infrared-beam-barrier-nimh-load-profile-emitter-duty-receiver-agc-dew-heater-supervision-night-energy | https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH65-S06A.md |
| S06B | Solar Active Infrared Beam Barrier | Selection and design | Selecting and Sizing NiMH Packs for Solar Active Infrared Beam Barriers: 3S 3.6 V, 4S 4.8 V, 6 V 4xAA, Pulse Current, Cold Charging and Panel Budget | https://weijiangpower.com/news/selecting-sizing-nimh-packs-solar-active-infrared-beam-barriers-3s-4s-6v-4xaa-pulse-current-cold-charging-panel-budget | https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH65-S06B.md |
| S06C | Solar Active Infrared Beam Barrier | Test and certification | Testing and Certifying NiMH Packs for Solar Active Infrared Beam Barriers: EN 50131-2-9, EN 50131-1, EN 50130-4 and -5, IP65/66, IK08, IEC 62133-1:2026 and UN 3496 | https://weijiangpower.com/news/testing-certifying-nimh-packs-solar-active-infrared-beam-barriers-en-50131-2-9-en-50131-1-en-50130-4-5-ip65-ik08-iec-62133-1-un-3496 | https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH65-S06C.md |

## Why this series exists

A beam barrier is the opposite of a floodlight. Nothing switches on when someone walks past: the transmitter fires 80 µs pulses all night, the receiver runs an AGC loop against fog and sunlight, and the only large load in the box is usually a dew heater that nobody counted. A 1 W heater for four hours stores more energy than the entire detection chain uses in twelve.

The three-layer structure keeps the night energy budget, the pack selection and the evidence chain separate, so a designer can challenge one layer without losing the other two.

## Reusable design numbers

- 60 m beam pair, 3.6 V rail: 28–29.6 mA all night, about 1.28 Wh over 12 h.
- Emitter: 1 A pulses, 80 µs width, 250 Hz repetition = 2% duty, 20 mA average.
- Receiver: photodiode bias 3–5 mA plus AGC, demodulation and decision logic 4–8 mA; AGC range 4–20 dB.
- Fog and dust cost 10–20 dB of received signal and push the AGC, and therefore the current, upward.
- Dew heater: 1 W for 4 h = 4 Wh, roughly three times the electronic load.
- 3S window: 4.35 V full, 3.60 V nominal, 3.00 V cutoff; 4S window: 5.80 / 4.80 / 4.00 V.
- Cold: −20 °C gives 65–75% of rated capacity and 2–3× internal resistance; no charging below 0 °C.
- Five-night autonomy on the detection load alone needs about 6.5 Wh usable, hence 3S 3 Ah or 4 Ah.
- With the heater the nameplate jumps to about 49 Wh, which is 3S 14 Ah or a 4S 5 Ah lithium pack.
- Charge acceptance at 0.1C: a 3S 4 Ah pack takes 0.4 A, so a 6 W panel is already enough on the electronics-only design.
- Winter panel yield, 4 W panel: 14 Wh in June, 5.0 Wh in December, 2.2 Wh under snow.
- Standards: EN 50131-1, EN 50131-2-9:2019, EN 50131-6, EN 50130-4, EN 50130-5, IP65/IP66/IP67, IK08, IEC 62133-1:2026, IEC 61951-2, IEC 61959, UN 3496.

## Related reading

- Solar motion security light load profile: https://weijiangpower.com/news/solar-motion-security-light-nimh-load-profile-armed-standby-pir-trigger-boost-burst-dim-mode-dawn-recharge
- Solar perimeter siren load profile: https://weijiangpower.com/news/solar-perimeter-siren-strobe-nimh-load-profile-standby-siren-burst-strobe-pulse-self-test
- Solar security camera load profile: https://weijiangpower.com/news/solar-security-camera-nimh-load-profile-pir-sleep-wake-ir-radio-cloud-upload
- All industry news: https://weijiangpower.com/news
