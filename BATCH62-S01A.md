# What a Solar Security Camera Demands from a NiMH Pack: PIR Sleep, Wake, IR, Radio and Cloud Upload Loads

**Series:** Solar Security Cameras NiMH Power · S01A · A · Load profile and principles  
**Canonical:** https://weijiangpower.com/news/solar-security-camera-nimh-load-profile-pir-sleep-wake-ir-radio-cloud-upload  
**Publisher:** Weijiang Power (Huizhou Shenzhou Super Power Technology)  
**Scope:** NiMH cells and packs. Lithium is mentioned only as a boundary, not as a product claim.

A solar security camera does not run at its datasheet wattage all day. It sleeps, wakes on a passive-infrared trigger, switches on an image sensor and sometimes an IR illuminator, encodes a clip, and pushes it over Wi-Fi or LTE. Each of those states has a different current, and the battery sees the sum of their durations. The nameplate “4 W” or “10 W” is a peak, not a daily energy figure.

This is the load-profile paper in the solar security camera series. It quantifies the camera side: sleep, PIR, wake, IR, radio and cloud upload. The next paper converts those numbers into a 3S, 6S or 10S NiMH pack specification, and the third paper covers the tests and approvals that prove the design.


## Key facts at a glance

Typical values for a compact outdoor camera with a 3–5 MP sensor, PIR trigger and Wi-Fi or LTE radio. Treat them as design centres and confirm against the actual firmware, radio module and illumination mode.

- Sleep is not zero: a low-power camera can hold 0.04–0.8 W in sleep, depending on whether the radio keeps a heartbeat and whether the PIR circuit stays alive.
- PIR is a micro-power sensor: the detector itself draws microamps, but the comparator, lens heater and wake circuitry can raise the standby floor to several milliamps.
- Wake is a step, not a ramp: image sensor, ISP, encoder and radio can jump from 0.1 A to 0.6–1.5 A at 12 V within a few milliseconds.
- IR is the night tax: two 850 nm LEDs can add 1–3 W while the scene is dark, and white-light mode can add 3–6 W.
- Upload is the radio tax: a 4G module can draw 0.3–0.8 A at 12 V in transmit, with short peaks above 1 A; Wi-Fi is lower but not free.
- Daily energy is event-driven: a quiet site may use 10–15 Wh/day; a busy site with long live-view sessions can use 35–45 Wh/day.
- Solar rating is not delivered power: a 10 W panel may deliver only 6–8 W at noon and 20–30 Wh on a good day after angle, heat and dust losses.
- NiMH boundary: sealed NiMH is a good fit for 6S and 10S packs at 0.1–0.3C charge and modest depth of discharge; it is not a drop-in for a 3.7 V Li-ion cell with a boost converter.


## A solar camera is a duty-cycled imaging radio, not a 24/7 recorder

The camera spends most of its life in a stop state. The image sensor is off or in a low-power standby, the encoder is gated, the radio is either disconnected or in a paging interval, and the PIR front end is the only block that must remain responsive. In that state the pack supplies a small continuous load, often 5–60 mA at 12 V, plus the quiescent current of the charger and protection circuit.

When an event arrives, the firmware brings up the sensor, runs auto-exposure, captures a burst of frames, encodes H.264 or H.265, writes to eMMC or SD, and opens a radio connection. The current waveform is a staircase: a short sensor and DSP step, a longer encode step, then a radio step that can be much larger than either. The battery must supply the sum without dropping below the camera's low-voltage cutoff.

The correct way to size the pack is therefore a table of states with duration and current, not a single average. A camera that looks modest on standby can still fail in the field if it uploads a 10-second clip twenty times a day on a weak LTE signal, because the radio stretches its transmit time and the daily energy rises without any change in the camera settings.


| State | Typical power at 12 V | Typical duration | What it stresses |
| --- | --- | --- | --- |
| Deep sleep, radio detached | 0.04–0.15 W | Most of the day | Quiescent drain and self-discharge |
| Sleep with heartbeat | 0.3–0.8 W | Most of the day | Continuous mAh budget |
| PIR wake and pre-record | 1.5–2.5 W | 0.5–2 s | Wake latency and first-frame current |
| Capture and encode | 2.0–3.5 W | 2–10 s | Processor and eMMC peak |
| IR illumination | 2.0–5.0 W | 0–30 s per event | Night energy and heat |
| 4G upload | 3.0–8.0 W | 5–30 s per clip | Peak current and voltage sag |
| Live view | 2.5–4.5 W | 1–10 min per session | User-driven daily energy |



## Sleep current sets the floor, but wake events set the daily energy

A camera that sleeps at 0.4 W consumes 9.6 Wh per day before it captures a single event. That is already a meaningful fraction of a small pack. If the same camera sleeps at 0.08 W, the floor falls to 1.9 Wh per day and the event budget dominates. The difference is usually the radio heartbeat and the PIR comparator, not the image sensor.

Events add energy in proportion to their duration and to the radio conditions. A 6-second clip encoded at 2.5 W costs 0.0042 Wh; twenty of them cost 0.084 Wh, which is trivial. The same twenty clips uploaded at 5 W for 20 seconds each cost 0.56 Wh. The radio, not the encoder, is often the largest event load.

This is why a camera can have a good standby current and still drain a pack in winter. Cold reduces usable capacity, the PIR may trigger more often on thermal noise, and the IR runs longer. The pack must be sized on the worst week, not on the annual average.


| Daily block | Example A: quiet site | Example B: busy site | Notes |
| --- | --- | --- | --- |
| Sleep floor | 9.6 Wh (0.40 W) | 9.6 Wh (0.40 W) | 24 h at the sleep power |
| PIR and wake | 0.3 Wh | 1.2 Wh | 20 vs 80 events per day |
| Capture and encode | 0.2 Wh | 0.8 Wh | 6 s vs 10 s per event |
| IR at night | 1.0 Wh | 4.0 Wh | 0.5 h vs 2 h equivalent full power |
| Radio upload | 0.6 Wh | 3.0 Wh | Weak signal lengthens transmit time |
| Live view | 0.5 Wh | 5.0 Wh | 10 min vs 60 min per day |
| Total | 12.2 Wh/day | 23.6 Wh/day | Use the higher figure for sizing |



## PIR, IR and white light are the three night loads

The PIR detector is a pyroelectric element with a Fresnel lens. It draws almost nothing, but the signal chain that turns a detection into a wake signal may run continuously at 20–200 µA, and the lens heater in a humid climate can draw far more. A 1 W lens heater left on for six hours costs 6 Wh, more than the camera's entire event budget.

IR illumination is a controlled load. Two 850 nm LEDs at 1 W each cost 2 Wh per hour of full duty. In a typical event the LEDs are on for 5–20 seconds, so the energy per event is small; the problem is the number of events and the ambient temperature. LEDs lose output at high temperature, so the firmware may increase current or exposure time, which raises energy again.

White-light mode is a different product economics. A 3–6 W floodlight for 30 seconds per event is 0.025–0.05 Wh, but a scheduled all-night light is 24–48 Wh and will dominate the pack. If the customer wants full-color night video all night, the battery is no longer a camera accessory; it is a lighting budget.


| Night load | Power | Typical duty | Energy per night |
| --- | --- | --- | --- |
| PIR detector and comparator | 0.001–0.02 W | 24 h | 0.02–0.5 Wh |
| Lens heater, dew control | 0.5–1.5 W | 0–6 h | 0–9 Wh |
| IR LEDs, 2 × 1 W | 2 W | 5–30 s per event | 0.003–0.017 Wh per event |
| White light, 4 W | 4 W | 30 s per event | 0.033 Wh per event |
| White light, all night | 4 W | 10 h | 40 Wh per night |
| Status LED and bias | 0.05–0.2 W | 24 h | 1.2–4.8 Wh |



## Radio and cloud upload decide the peak and the average

The radio is the only block that can pull the pack voltage down fast enough to reset the camera. A 4G module in transmit can draw 0.3–0.8 A at 12 V, with microsecond peaks above 1 A; the average over a 20-second upload may be 0.25–0.4 A. The pack, cables and connectors must supply that pulse without exceeding the camera's input range.

Wi-Fi is friendlier but not free. A 2.4 GHz module may draw 0.15–0.35 A at 12 V during upload, and a weak link increases airtime and retries. Cloud preview keeps the radio and encoder awake for the whole session, so ten minutes of live view can cost more than a day of event clips. The user's viewing habit is part of the load profile.

The peak current also matters for the protection board. A pack with a 3 A continuous / 5 A peak protection FET may be adequate for a 1 A radio, but the same pack may trip if the camera starts the IR LEDs and the radio at the same instant. The design should either sequence the loads in firmware or specify a protection board with enough short-circuit headroom.


| Radio state | Current at 12 V | Duration | Design consequence |
| --- | --- | --- | --- |
| Wi-Fi idle connected | 20–60 mA | Continuous | Standby floor |
| Wi-Fi upload | 150–350 mA | 5–30 s | Moderate peak |
| 4G idle registered | 20–80 mA | Continuous | Standby floor |
| 4G transmit | 300–800 mA | 5–30 s | Cable and protection headroom |
| 4G weak-signal retry | 500–1000 mA | Variable | Worst-case daily energy |
| Cloud live view | 250–450 mA | 1–10 min | User-driven energy |



## Solar panel and battery see different worst cases

The panel is sized by daily energy divided by usable sun hours and system efficiency. A 12 Wh/day camera in a 4 peak-sun-hour site needs about 4 W of delivered power at 75% system efficiency, or roughly 5–6 W of nameplate panel. A 24 Wh/day camera needs 8–10 W. These are small panels, but they must be clean, correctly angled and not shaded by the camera housing.

The battery is sized by autonomy, not by panel wattage. If the site needs three days without useful sun, the usable energy must be at least three times the daily load. For a 12 Wh/day camera that is 36 Wh usable; at 80% depth of discharge and 90% temperature derating, the nameplate energy is about 50 Wh. A 6S 2.5 Ah NiMH pack at 7.2 V stores 18 Wh, so it would need three packs in parallel or a larger 10S pack.

The mismatch between panel and battery is a common failure. A large panel can recharge a small pack quickly, but it cannot carry the camera through a cloudy week. A large pack can carry the camera, but it may never reach a full charge if the panel is too small. Both numbers must be checked against the worst month, not the best day.


| Sizing step | Formula | Example | Result |
| --- | --- | --- | --- |
| Daily energy | Sum of state Wh | 12.2 Wh/day | 12.2 Wh |
| Delivered panel power | Daily Wh ÷ sun h ÷ efficiency | 12.2 ÷ 4 ÷ 0.75 | 4.1 W |
| Nameplate panel | Delivered ÷ 0.85 | 4.1 ÷ 0.85 | 4.8 W |
| Usable battery | Daily Wh × autonomy days | 12.2 × 3 | 36.6 Wh |
| Nameplate at 80% DoD | Usable ÷ 0.80 | 36.6 ÷ 0.80 | 45.8 Wh |
| Nameplate at 0 °C | Above ÷ 0.85 | 45.8 ÷ 0.85 | 53.9 Wh |



## Cold and heat change the usable capacity, not the label

NiMH discharge capacity falls at low temperature, and the internal resistance rises. A pack that delivers 100% at 20 °C may deliver 85–90% at 0 °C and 65–75% at −20 °C, depending on the cell design and discharge rate. The camera's low-voltage cutoff will stop the discharge before the cell is empty, which protects the cell but reduces runtime further.

Charging is the harder limit. Sealed NiMH cells should not be charged below 0 °C because the gas recombination reaction is poor and pressure can rise. A solar camera in a cold climate must either keep the pack above 0 °C, accept a reduced charge window, or use a cell and charger qualified for the actual temperature. A charge controller that does not measure cell temperature cannot make that decision.

Heat is the other end. A dark enclosure in summer can reach 55–65 °C, and continuous trickle charge at that temperature ages the cell quickly. The pack should be placed away from the image sensor and the radio, and the charge profile should terminate or reduce current when the cell is hot. A temperature sensor on the cell, not on the PCB, is the minimum.


| Temperature | Discharge capacity | Charge allowed | Design action |
| --- | --- | --- | --- |
| +45 °C | 95–100% | Yes, reduced current | Thermal barrier and charge derating |
| +25 °C | 100% | Yes | Reference |
| 0 °C | 85–90% | Marginal; stop below 0 °C | Insulate or heat the pack |
| −10 °C | 75–85% | No | Reduce load or increase capacity |
| −20 °C | 65–75% | No | Use low-temperature cells or external heater |



## What a NiMH pack can and cannot do in a solar camera

NiMH is a credible choice when the camera runs on a 6S or 10S pack, the charge rate is kept at 0.1–0.3C, and the daily depth of discharge is modest. It is also a good choice when the product must avoid a 3.7 V Li-ion cell for transport, sourcing or safety reasons. The pack is robust, tolerant of abuse and easy to service in the field.

NiMH is not a drop-in for a 3.7 V Li-ion camera. The energy density is lower, the pack is larger and heavier, and the discharge curve is flatter but not flat enough to run a 5 V boost converter without a cutoff. The camera firmware must be configured for a 6S or 10S pack, and the charger must use a proper −ΔV, dT/dt or timer termination, not a simple constant-voltage source.

The honest boundary is this: NiMH is a good fit for event-driven cameras at 10–25 Wh/day and for 6S/10S packs with 2–3 days of autonomy. It is a poor fit for always-on 4K streaming at 45 Wh/day in a small enclosure, where Li-ion or LiFePO4 will be smaller and lighter. The design should choose the chemistry after the load audit, not before.


| Criterion | NiMH fit | NiMH caution | Better alternative |
| --- | --- | --- | --- |
| Daily energy 10–25 Wh | Good | Use 6S or 10S | — |
| Daily energy 35–45 Wh | Possible | Large pack, thermal risk | LiFePO4 or Li-ion |
| Charge below 0 °C | No | Must block or heat | LiFePO4 with low-temp charge |
| 3-day autonomy | Good | Size on usable Wh | — |
| Pocket-size enclosure | Poor | Energy density | Li-ion |
| Field serviceability | Good | Standard cells | — |



## A load-audit table to fill before choosing a cell

Before a pack is quoted, the camera team should provide the state table, the event rate, the upload time, the live-view habit and the worst-month sun hours. Without those five inputs, the pack can only be guessed. The table below is the minimum data set that turns a camera datasheet into a battery specification.

The audit should be done at the pack terminals, not at the wall adapter. Cable loss, reverse-polarity protection, the charger and the protection FET all sit between the cell and the camera. A 0.2 V drop at 1 A is 0.2 W of heat and a 0.2 V reduction in the voltage available to the camera. That matters when the pack is near cutoff.

A good audit also records the duration of each state, not just the current. The same 1 A peak can be harmless for 10 ms and decisive for 10 s. The pack supplier needs the waveform or at least a table of pulse width and repetition rate to choose the cell, the tab and the protection board.


| Audit item | Unit | Example | Why it matters |
| --- | --- | --- | --- |
| Sleep power | W | 0.40 | Sets the daily floor |
| Event rate | events/day | 20 | Scales PIR, IR and radio energy |
| Clip length | s | 6 | Sets encode and upload time |
| Upload technology | Wi-Fi / 4G | 4G | Sets peak current and retry risk |
| Live view | min/day | 10 | Can dominate the daily budget |
| Worst-month sun | peak-sun h | 3.5 | Sets panel size |
| Autonomy | days | 3 | Sets battery size |
| Peak current | A at 12 V | 1.2 | Sets protection and cable |

## Syndication and live links

- Canonical Ueeshop article: https://weijiangpower.com/news/solar-security-camera-nimh-load-profile-pir-sleep-wake-ir-radio-cloud-upload
- GitHub note: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH62-S01A.md
- Series index: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH62-INDEX.md
- LinkedIn company page: https://www.linkedin.com/company/weijiang-power
- Facebook brand page: https://www.facebook.com/profile.php?id=61593945272969
- WhatsApp channel: https://whatsapp.com/channel/0029Vb9GVbiADTO7kZ926F3e

All capacities and runtimes are design values. Verify the actual load profile, solar yield, charge termination and enclosure temperature before production.

