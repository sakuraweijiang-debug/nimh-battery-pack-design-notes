# BATCH69 — 2026 Christmas Solar String Lights: NiMH Pack Load, Selection and Certification

Three linked technical notes on the NiMH pack behind a 2026 Christmas solar string light: what the light demands, how to select the pack, and how to test it before the season starts.

| Code | Layer | Paper | Canonical article | GitHub note |
| --- | --- | --- | --- | --- |
| X26A | Load profile | 2026 Christmas Solar String Lights Load Profile: Eight-Hour Nights, Cloudy Weeks and the NiMH Pack Behind the Glow | https://weijiangpower.com/news/2026-christmas-solar-string-lights-load-profile-nimh | https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH69-X26A.md |
| X26B | Selection and design | 2026 Christmas Solar String Lights NiMH Pack Selection: 3S AA, Low-Self-Discharge Cells and the Cold-Charging Window | https://weijiangpower.com/news/2026-christmas-solar-string-lights-nimh-pack-selection | https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH69-X26B.md |
| X26C | Test and certification | 2026 Christmas Solar String Lights Testing and Certification: The 12-Day Outdoor Soak Before the Season Starts | https://weijiangpower.com/news/2026-christmas-solar-string-lights-testing-certification | https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH69-X26C.md |

## X26A · What a 2026 Christmas solar string light demands

- A 100 LED string in steady mode draws about 100 mA, or 800 mAh over an 8-hour night; 200 and 300 LED strings scale to roughly 1.8 Ah and 2.6 Ah per night. Flashing and fade modes reduce the average through PWM, but peak current still sets the controller and boost rating.
- The pack is a 3S NiMH string at 3.6 V with a 3–6 W panel. December panel yield, controller and boost standby, and cold-weather capacity turn the nightly charge into a required pack capacity.
- Cloudy weeks are the real sizing event: the pack must carry several low-yield days without deep discharge, and the charge controller must prevent overcharge and reverse current.

## X26B · Selecting the NiMH pack

- 1S, 2S and 3S are compared against the controller input window. A 100 LED steady string maps to 3S2P AA 4.0 Ah (0.9 Ah/night); a 300 LED steady string maps to 3S4P AA 8.0 Ah (2.6 Ah/night).
- Low-self-discharge AA cells are preferred for seasonal storage and winter autonomy. Cold charging is the safety boundary: inhibit or limit charge below 0 °C, and design the enclosure, connector, NTC and protection to match the controller box.
- The supplier checklist covers cell grade, matched capacity, pack resistance, weld and wrap quality, IP sealing, UN 3496 transport documents and a pre-season sample sign-off.

## X26C · Testing and certification

- Standards map: EN 60598-2-20 with EN 60598-1 for the lighting chain, EN 62471 photobiological safety, EN 55015 / EN 61547 EMC, IEC 62133-1:2017 for NiMH cell and pack safety, and UN 3496 transport.
- The 12-day outdoor soak runs rain, frost, dark weeks and charge/discharge cycles to catch failures a bench test misses; lot release checks capacity, self-discharge, appearance, protection and transport file.
- Transport and labelling are part of the product: UN 38.3 test summary for the cell, UN 3496 declaration and packing, and a shipping file ready before the first container.

## Why this series exists

Christmas solar string lights look like decoration and behave like an off-grid power system. The panel has one short winter day to collect energy and the controller has eight to ten hours to spend it. A pack that is sized only on a sunny bench test fails in a cloudy Christmas week; a pack that is charged below 0 °C can be damaged before the season starts.

The three-layer structure keeps the load ledger, the pack selection and the evidence chain separate, so a designer can challenge one layer without losing the other two.

## Related reading

- Solar wireless smoke alarm load profile: https://weijiangpower.com/news/solar-wireless-smoke-alarm-nimh-load-profile-standby-polling-alarm-sounder-868-mhz-interconnect-self-discharge-cold-night-margin
- Solar driveway alarm load profile: https://weijiangpower.com/news/solar-driveway-alarm-nimh-load-profile-pir-sleep-detection-wake-433-868-mhz-transmit-vehicle-events-cold-night-margin
- Solar wireless PIR alarm load profile: https://weijiangpower.com/news/solar-wireless-pir-alarm-nimh-load-profile-sleep-current-wake-burst-868-mhz-transmit-cold-night-margin
- All industry news: https://weijiangpower.com/news
