# What a Solar Access-Control Pedestal Demands from a NiMH Pack: Standby, Reader Pulses, Door Strikes and Night Display

**Series:** Solar Access Control NiMH Power · S03A · A · Load profile and principles  
**Canonical:** https://weijiangpower.com/news/solar-access-control-pedestal-nimh-load-profile-standby-reader-pulses-door-strike-night-display  
**Publisher:** Weijiang Power (Huizhou Shenzhou Super Power Technology)  
**Scope:** NiMH cells and packs. Lithium is mentioned only as a boundary, not as a product claim.

An access-control pedestal is a small computer that must never sleep completely. It waits for a card, a keypad code, a phone call or a gate command. It keeps a reader alive, a camera ready and a network connection registered. Then, for a few seconds, it fires a door strike or a gate relay. The battery sees a continuous low load and a short, sharp pulse.

This is the load-profile paper in the solar access-control series. It quantifies standby, reader, keypad, camera, display, strike and lock loads, and it shows why a pedestal that looks like a 2 W device can still need a 45 W solar panel and a 15 Ah battery.


## Key facts at a glance

Typical values for an outdoor pedestal with a 12 V or 24 V controller, RFID/keypad reader, IP camera or video intercom and a door strike. Confirm against the actual device datasheets and the site's call rate.

- Standby is the dominant load: an IP intercom with keypad and proximity reader can draw 80 mA at 24 V, or 1.9 W and 46 Wh/day.
- Reader pulses are short: a 13.56 MHz reader may draw 100–300 mA for 50–200 ms during a card read; the energy is small, but the pulse can disturb a weak pack.
- Door strike is a pulse: a 12 V strike at 0.8 A for 4 seconds uses 0.011 Wh, but the inrush can be 1–2 A and can brown out the controller.
- Magnetic lock is continuous: a 12 V maglock at 0.4 A uses 4.8 W and 115 Wh/day, which changes the entire solar design.
- Camera and display: a video intercom camera can add 1–3 W when active; a night backlight can add 1–2 W for 4–8 hours.
- Daily energy: a pedestal with 24 V 80 mA standby and 1 hour of camera activity is typically 50–70 Wh/day.
- Autonomy: 3 days at 60 Wh/day is 180 Wh usable, or a 20S 10–12 Ah NiMH pack after derating.
- Cold charging: NiMH must not charge below 0 °C; an outdoor pedestal needs a thermal design or a heated compartment.


## An access-control pedestal is a standby security node with pulse outputs

The pedestal must be ready before the user arrives. The reader, keypad, camera, network module and controller are all in a low-power but active state. The controller polls the reader, maintains a secure connection, watches the door position switch and listens for a request-to-exit. That standby load is the baseline that the solar panel must replace every day.

When a user presents a card or enters a code, the reader wakes, the controller authenticates, the strike releases and the door opens. The event lasts a few seconds, but it combines a reader pulse, a strike pulse and, in a video intercom, a camera and audio session. The battery must supply all three without dropping below the controller's brown-out threshold.

The access-control load is therefore not one number. It is a standby floor, a set of short pulses and an optional video session. A pack sized only on the standby current will fail on a cold morning with a sticky door strike; a pack sized only on the strike current will be unnecessarily large.


| Load block | Typical current | Duty | Daily energy at 24 V |
| --- | --- | --- | --- |
| Controller and network | 30–80 mA | 24 h | 17.3–46.1 Wh |
| RFID reader | 20–60 mA | 24 h | 11.5–34.6 Wh |
| Keypad backlight | 20–50 mA | Night | 5–20 Wh |
| Camera, idle | 80–150 mA | 24 h | 46.1–86.4 Wh |
| Camera, active | 200–400 mA | 1–2 h | 11.5–46.1 Wh |
| Door strike | 0.5–1.5 A | 3–5 s/event | 0.01–0.05 Wh/event |
| Magnetic lock | 0.3–0.5 A | Continuous | 86–144 Wh |



## Standby current sets the daily floor

The standby current is the sum of the controller, the reader, the network module and the idle camera. A pedestal with 80 mA at 24 V uses 1.92 W and 46.1 Wh/day. That is already a significant load for a 50 W panel in winter. If the camera is a video intercom with a live preview, the idle current can be 150 mA and the daily floor rises to 86 Wh.

The network connection is often the largest standby item. A 4G module must stay registered to receive calls and commands; a Wi-Fi module must maintain its association; an Ethernet PHY draws tens of milliamps. A pedestal that uses a low-power cellular module and sleeps the camera until a call arrives can cut the floor by half.

The standby current should be measured with the production firmware, the production reader and the production network module. A bench measurement with a powered Ethernet switch and a lab router will not reflect the field. The measurement should include the camera's idle state, the reader's polling state and the keypad's backlight state.


| Standby item | Current at 24 V | 24 h energy | Reduction option |
| --- | --- | --- | --- |
| Controller | 30 mA | 17.3 Wh | Low-power MCU |
| RFID reader | 30 mA | 17.3 Wh | Polling interval |
| Keypad backlight | 20 mA | 11.5 Wh | Motion wake |
| Camera idle | 100 mA | 57.6 Wh | Sleep until call |
| 4G registered | 50 mA | 28.8 Wh | Low-power module |
| Ethernet PHY | 20 mA | 11.5 Wh | Energy-efficient PHY |
| Total | 250 mA | 144 Wh | Design target: 80 mA |



## Reader and keypad pulses are small but not free

A 13.56 MHz RFID reader generates a field to power the card. The field current can be 100–300 mA for 50–200 ms per read, and the reader may poll every 200–500 ms when a card is present. The average current is small, but the pulse repeats and can excite a weak battery or a long cable.

A keypad with a backlight is a more visible load. A 20 mA backlight left on for 12 hours uses 5.8 Wh at 24 V; a 50 mA backlight uses 14.4 Wh. The backlight should be motion-activated or scheduled, not continuously on. A capacitive keypad with an LED ring can be brighter and more power-hungry than a simple membrane keypad.

The reader and keypad are also part of the security function. If the pack voltage sags during a read, the controller may reject a valid card or reboot. The pack should be sized so that the reader pulse does not take the controller below its reset threshold, and the controller should have a local bulk capacitor to ride through the pulse.


| Event | Current | Duration | Energy | Design note |
| --- | --- | --- | --- | --- |
| RFID field on | 100–300 mA | 50–200 ms | 0.001–0.006 Wh | Bulk capacitor |
| Keypad scan | 5–20 mA | Continuous | 0.1–0.5 Wh/day | Low-power scan |
| Backlight | 20–50 mA | 4–12 h | 2–14 Wh/day | Motion or timer |
| Door position switch | 1–5 mA | Continuous | 0.02–0.1 Wh/day | Pull-up resistor |
| Request-to-exit | 10–30 mA | Continuous | 0.2–0.7 Wh/day | PIR or button |



## Door strike and magnetic lock: energy versus inrush

A door strike is a pulse load. At 12 V and 0.8 A for 4 seconds, the energy is 0.011 Wh. The inrush can be 1–2 A for a few milliseconds, and the strike coil is inductive, so the release generates a voltage spike. The controller needs a flyback diode and a separate output driver; the battery needs enough headroom to supply the pulse without dropping the rail.

A magnetic lock is the opposite. It draws 0.3–0.5 A continuously while the door is secured. At 12 V that is 3.6–6 W and 86–144 Wh/day, which is larger than the entire pedestal standby load. A solar-powered access point with a maglock needs a much larger panel and battery, or a lock that is only energized during the unlock event.

The lock type also affects the fail-safe/fail-secure decision. A fail-safe strike releases when power is lost, which is good for life safety but bad for security. A fail-secure maglock stays locked when power is lost, which is good for security but may trap people. The battery and the access control design must be reviewed together with the site's life-safety plan.


| Lock type | Current | Duration | Daily energy | Design implication |
| --- | --- | --- | --- | --- |
| Fail-safe strike | 0.5–1.5 A | 3–5 s/event | 0.01–0.05 Wh/event | Pulse output and flyback |
| Fail-secure strike | 0.5–1.5 A | 3–5 s/event | 0.01–0.05 Wh/event | Same, but fail-secure |
| Magnetic lock | 0.3–0.5 A | Continuous | 86–144 Wh | Large panel and battery |
| Motorized lock | 0.5–2 A | 1–3 s/event | 0.01–0.04 Wh/event | Polarity control |
| Electric latch | 0.2–1 A | Continuous or pulse | 17–86 Wh | Check holding current |



## Camera, display and night backlight

A video intercom adds an image sensor, an encoder, a display and sometimes a second network link. In idle mode the camera may be off and the display dark; in a call it may draw 2–4 W. A 10-minute call per day at 3 W is 0.5 Wh, which is small. A continuous live view is 72 Wh/day, which is not.

The display is the other variable. A 3.5-inch touchscreen at 1–2 W for 5 minutes per call is 0.1–0.2 Wh. A 7-inch display left on for 12 hours is 12–24 Wh. The firmware should blank the display when no one is interacting, and the backlight should be motion-activated.

Night operation adds IR illumination and a brighter display. Two IR LEDs at 1 W each for 30 seconds per call is 0.017 Wh; an all-night porch light is 40 Wh. The access-control pedestal should not be the porch light unless the energy budget includes it.


| Video load | Power | Typical duty | Daily energy |
| --- | --- | --- | --- |
| Camera idle | 0.5–2 W | 24 h | 12–48 Wh |
| Camera active | 2–4 W | 5–20 min/day | 0.2–1.3 Wh |
| Display, 3.5 in | 1–2 W | 5 min/call | 0.1–0.2 Wh |
| Display, 7 in | 2–4 W | 5 min/call | 0.2–0.3 Wh |
| IR LEDs | 1–3 W | 30 s/call | 0.01–0.03 Wh |
| Porch light | 4–8 W | 10 h | 40–80 Wh |



## Solar budget and autonomy

The panel must replace the daily load plus charging and conversion losses. A 60 Wh/day pedestal at 24 V with 80% charger efficiency needs 75 Wh from the panel. At 4 peak-sun hours and 75% system efficiency, that is 25 W delivered, or a 30–35 W nameplate panel. A 45 W panel gives margin for winter and cloudy days.

The battery must carry the pedestal through the longest expected cloudy period. At 60 Wh/day and 3 days, the usable energy is 180 Wh. At 80% depth of discharge and 85% cold derating, the nameplate is 265 Wh. A 20S 12 Ah NiMH pack at 24 V stores 288 Wh, which is a good match. A 20S 7 Ah pack stores 168 Wh and would give less than two days.

The solar panel and the battery must be sized together. A 45 W panel can recharge a 288 Wh pack in about 8–10 hours of good sun, which is two days. If the site has a week of cloud, the pack will not recover. The design should specify the worst-case cloudy period and the recharge time, not just the daily average.


| Sizing step | Formula | Example | Result |
| --- | --- | --- | --- |
| Daily load | Sum of blocks | 60 Wh | 60 Wh/day |
| Panel energy | Daily ÷ charger efficiency | 60 ÷ 0.80 | 75 Wh |
| Delivered panel power | Panel Wh ÷ sun h ÷ system eff. | 75 ÷ 4 ÷ 0.75 | 25 W |
| Nameplate panel | Delivered ÷ 0.85 | 25 ÷ 0.85 | 29.4 W |
| Usable battery | Daily × autonomy | 60 × 3 | 180 Wh |
| Nameplate at 80% DoD | Usable ÷ 0.80 | 180 ÷ 0.80 | 225 Wh |
| Nameplate at 0 °C | Above ÷ 0.85 | 225 ÷ 0.85 | 264.7 Wh |



## Cold, heat and the outdoor enclosure

An outdoor pedestal is a thermal challenge. In summer the black anodized housing can reach 60 °C; in winter it can fall below −10 °C. The pack should be separated from the camera and the radio, and the enclosure should have a reflective finish or a shade. A thermal pad to the housing can help in cold weather but hurts in hot weather.

NiMH charging must stop below 0 °C. A pedestal in a cold climate needs a heated compartment, a charge window when the sun warms the housing, or a pack qualified for low-temperature charging. A 5 W heater running for 8 hours uses 40 Wh, which is two-thirds of the daily load. Insulation is usually cheaper than heating.

Condensation is the other risk. A sealed pedestal that heats and cools can pull moisture through the cable glands and condense it on the cells. A breathable membrane, a desiccant pocket and a proper gasket are part of the design. The pack should be tested for damp heat and thermal cycling, not just IP65.


| Temperature | Capacity | Charge | Design action |
| --- | --- | --- | --- |
| +50 °C | 95–100% | Reduced current | Shade and vent |
| +25 °C | 100% | Yes | Reference |
| 0 °C | 85–90% | Stop at 0 °C | Insulate or heat |
| −10 °C | 75–85% | No | Heater or reduced autonomy |
| −20 °C | 65–75% | No | Low-temp cells or heated box |



## A load audit for the access point

The audit should record the controller, reader, keypad, camera, lock and network module, plus the call rate and the door schedule. The standby current should be measured at the battery terminals with all devices connected. The strike current should be measured with a peak-hold meter or a shunt.

The audit should also record the door hardware. A sticky closer, a misaligned strike or a heavy door can double the strike current and duration. A door that is used 200 times a day has a different duty cycle from a door used 20 times a day. The battery sees the sum, not the average of a lab test.

The result should be a table like the one below. If the measured standby current is higher than the datasheet, the panel and battery must be recalculated. If the strike inrush is higher than the controller's output rating, a relay or a separate supply is required.


| Audit item | Unit | Example | Why |
| --- | --- | --- | --- |
| Controller | mA at 24 V | 40 | Standby floor |
| Reader | mA | 30 | RF field and polling |
| Camera | mA | 100 | Idle and active |
| Network | mA | 50 | Registration and heartbeat |
| Lock type | strike / maglock | strike | Pulse vs continuous |
| Lock current | A | 0.8 | Inrush and driver |
| Calls per day | events | 80 | Strike and camera duty |
| Winter temperature | °C | −5 | Charge strategy |

## Syndication and live links

- Canonical Ueeshop article: https://weijiangpower.com/news/solar-access-control-pedestal-nimh-load-profile-standby-reader-pulses-door-strike-night-display
- GitHub note: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH62-S03A.md
- Series index: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH62-INDEX.md
- LinkedIn company page: https://www.linkedin.com/company/weijiang-power
- Facebook brand page: https://www.facebook.com/profile.php?id=61593945272969
- WhatsApp channel: https://whatsapp.com/channel/0029Vb9GVbiADTO7kZ926F3e

All capacities and runtimes are design values. Verify the actual load profile, solar yield, charge termination and enclosure temperature before production.

