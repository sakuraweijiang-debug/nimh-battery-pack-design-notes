# What a Solar 4G PTZ Security Camera Demands from a NiMH Pack: PIR Sleep, LTE Wake and Pan-Tilt Bursts

**Series:** Solar 4G PTZ Security Camera NiMH Power · S17A · A · Load profile and principles  
**Canonical:** https://weijiangpower.com/news/solar-4g-ptz-camera-nimh-pack-pir-sleep-lte-wake-pan-tilt-bursts  
**Publisher:** Weijiang Power (Huizhou Shenzhou Super Power Technology)  
**Scope:** NiMH cells and packs. Lithium is mentioned only as a boundary, not as a product claim.

A solar 4G PTZ camera is often described as a camera with a solar panel attached. Electrical design is less tidy: the majority of days pass at tens or hundreds of microamps, then a motion event wakes a cellular modem, a video encoder, IR LEDs and two gear motors within the same second. The battery must survive long quiet periods, and it must also hold its terminal voltage through a short coincident peak. This paper builds a transparent design ledger for a representative outdoor model powered by a 6S 4.5 Ah NiMH pack.

The numbers below are design estimates for a PIR-wake architecture with no continuous cellular paging. They are intended to make the dominant loads visible before a product team freezes a cell, pack or panel. They are not measurements of a specific commercial camera.


## Key facts at a glance

Representative design values used throughout this paper; replace them with measured data at design freeze.

- Pack: 6S1P AA NiMH, 7.2 V nominal, 4.5 Ah, 32.4 Wh; buck converters for 3.8 V LTE/video and 5.0 V pan-tilt.
- Sleep: 0.12 mA controller and RF, 0.02 mA PIR front end, 0.03 mA divider and charger quiescent = 0.17 mA.
- Daily event budget: 10 recorded motion events plus 24 cloud keep-alives, about 55-82 mAh/day.
- Largest continuous pulse: LTE transmit at 1.6 A and 3.8 V; with IR and motors the input-side peak is about 1.3 A for several seconds.
- Short inrush: both motors plus LTE can approach 2.5 A at 7.2 V for 0.2 s.
- Cold capacity: use 0.90 at 0 C, 0.78 at -10 C and a 0.90 aging factor when sizing a winter reserve.
- Solar example: 12 W panel, 42 Wh on a clear December day, 3 Wh in rain or snow.
- NiMH charging is inhibited below 0 C unless the pack has a qualified low-temperature charge profile.


## Why a PTZ camera is not a trail camera

A trail camera usually wakes, captures a still image and goes back to sleep. A solar 4G PTZ camera does more in one event: it authenticates on the cellular network, negotiates a cloud session, rotates to a preset, starts a video stream, switches IR illumination and may accept a live-view command from the user. Those actions overlap. The modem can draw 1.6 A for seconds while the two motors are starting and the IR array is settling.

The system also has an always-present floor. PIR electronics, the low-power microcontroller, a real-time clock and divider leak continuously. Low-self-discharge NiMH cells still lose roughly two to three percent of capacity per month. Together these small terms decide whether the panel can recover after a week of cloud, while the pulse currents decide whether the pack voltage collapses during a live view.


| Mode | What stays powered | Typical duration | Why it matters |
| --- | --- | --- | --- |
| Deep standby | PIR, RTC, wake logic, charger divider | Most of the day | All standby current and self-discharge accumulate here |
| Keep-alive | LTE modem, cloud handshake, no camera | 1-3 s, 24 times/day | Repeated high current can exceed the event video budget |
| Motion clip | LTE, encoder, camera, IR, optional pan/tilt | 8-15 s | Coincident load and voltage sag |
| Live view | LTE uplink, PTZ, IR or white light | 30-120 s | Worst-case daily energy; should be rate-limited in firmware |



## Standby is a sum of tiny currents

Standby current should be measured at the battery terminal, not at the 3.3 V logic rail, because a buck converter and a feedback divider scale the battery current. In the reference design, logic, PIR and housekeeping sum to 0.17 mA. That is only 4.1 mAh per day. Self-discharge of a 4.5 Ah pack at three percent per month is 4.5 mAh per day, larger than the standby load. Ignoring self-discharge therefore hides more than half of the quiet-day budget.

A useful check is to disconnect the PIR and charger divider for an hour and watch the current settle. A board that still draws several milliamps is not sleeping; it is usually a modem left registered, an indicator LED, or a pull-up resistor that back-powers an unpowered block through an input protection diode.


| Standby branch | Current at 7.2 V | mAh per day | Measurement note |
| --- | --- | --- | --- |
| MCU, RTC and wake logic | 0.12 mA | 2.9 | Clamp meter or energy profiler; average over 10 min |
| PIR front end | 0.02 mA | 0.5 | Pulse currents are filtered by the local capacitor |
| Feedback divider and charger | 0.03 mA | 0.7 | A 10 MOhm divider still costs 0.7 uA at 7.2 V |
| Total measured standby | 0.17 mA | 4.1 | Subtract PIR pulses before averaging |
| Pack self-discharge, 3 percent/month | not a current | 4.5 | Use 4 percent/month for 45 C or aged cells |



## The LTE wake is the largest scheduled pulse

Cellular attach is not a constant current. The modem first scans, then transmits at its highest power for the attach and first uplink packets, then settles into a lower streaming current. A 1.6 A peak for 2.5 s sounds small in mAh, but it stresses the pack and the buck converter. The converter must be designed for the peak at the lowest expected battery voltage, not at 7.2 V nominal.

Cloud keep-alives deserve their own accounting line. If each handshake costs 0.7 mAh at the 7.2 V pack and happens 24 times per day, it consumes about 17 mAh/day, more than four times the measured standby. A firmware schedule that reduces keep-alives to 30 or 60 minutes can return more energy than a larger panel.


| LTE phase | Current at 3.8 V | Duration | Pack-side charge | Design note |
| --- | --- | --- | --- | --- |
| Boot and scan | 0.8-1.2 A | 1-2 s | 0.5-0.9 mAh | Peak current budgeting |
| Attach and first packets | 1.6 A | 2-3 s | 1.2-1.8 mAh | Highest thermal and voltage stress |
| 1080p H.265 stream | 0.30-0.40 A | 12 s | 1.0-1.4 mAh | Bitrate and frame rate are the main controls |
| Cloud keep-alive | 0.8-1.6 A | 1.5 s | 0.5-0.9 mAh | Reduce frequency before enlarging the battery |



## Pan, tilt and IR create coincident peaks

A PTZ camera starts moving when the user requests it or when a preset is recalled. Acceleration current can be double the running current for a fraction of a second, and a stalled motor has no load back-EMF limit. The driver should ramp the PWM, detect overcurrent and distinguish a legitimate end-stop from an obstruction. These firmware choices lower the peak that the NiMH pack sees.

IR illumination is often powered from a 3.3 V rail with an array current around 0.45 A. If the white-light spotlight is also fitted, another 0.5-0.8 A may appear. The combination of two motors, IR and LTE is the worst-case operating point, not the sleeping camera. Measure it with a current probe while recording a 1080p clip and moving the head, then calculate the pack current with converter efficiency included.


| Load | Rail | Typical current | Duration | Pack-side equivalent at 7.2 V |
| --- | --- | --- | --- | --- |
| Two-axis motors, running | 5.0 V | 2 x 300 mA | 1-2 s | 0.45 A |
| Two-axis motors, start or stall | 5.0 V | 2 x 700 mA | 0.2-0.5 s | 1.1 A |
| IR array | 3.3 V | 450 mA | 8-12 s | 0.23 A |
| White spotlight | 3.3 V | 600 mA | 8-12 s | 0.30 A |
| LTE stream plus logic | 3.8 V | 350 mA | 12 s | 0.20 A |



## Daily charge ledger for a 6S 4.5 Ah pack

The ledger is more informative when keep-alives and motion events are separated. In a quiet installation, 24 keep-alives at 0.7 mAh plus 4.1 mAh standby and 4.5 mAh self-discharge produce about 25 mAh/day. Ten motion clips add roughly 15 mAh. With 25 clips, a busier site reaches roughly 80 mAh/day, or 0.58 Wh at 7.2 V. These values are small enough that a 4.5 Ah pack has a large reserve; the risk moves from energy to cold voltage sag and charge availability.

The reserve should be written as usable charge, not nameplate. At -10 C a new cell may deliver 78 percent of its rated capacity, and after two years of cycling another 10 percent may be gone. A 4.5 Ah nameplate is therefore about 3.2 Ah at -10 C when aged. Reserving 20 percent for low-voltage cut-off still leaves about 2.5 Ah, or more than 20 days at 120 mAh/day.


| Scenario | Events per day | Standby + self-discharge | Event and keep-alive charge | Total mAh/day | Days on 3.2 Ah usable |
| --- | --- | --- | --- | --- | --- |
| Quiet site, 1 clip/day | 1 | 8.6 mAh | 26 mAh | 35 | 91 |
| Normal site, 10 clips/day | 10 | 8.6 mAh | 41 mAh | 50 | 64 |
| Busy site, 25 clips/day | 25 | 8.6 mAh | 73 mAh | 82 | 39 |
| Busy site plus 10 min live view | 25 | 8.6 mAh | 128 mAh | 137 | 23 |
| Worst case, 60 clips/day | 60 | 8.6 mAh | 153 mAh | 162 | 20 |



## Solar panel and December yield

A 12 W panel is not a 12 W source at the battery. Panel temperature, angle, soiling, MPPT or buck efficiency and the charge acceptance of NiMH all reduce the delivered energy. In a northern mid-latitude December, a clean 12 W panel at a reasonable tilt may produce roughly 42 Wh on a clear day, 25 Wh with haze, 10 Wh under heavy overcast and only 2-4 Wh in rain or wet snow. The load at 80 mAh/day is 0.58 Wh, so even bad weather has a margin, but the controller must continue charging at low irradiance and must not waste the morning window.

A camera mounted under an eave can lose 30-60 percent of its solar access. The panel should be placed outside the shade of the eave and checked at solar noon in December, not at installation in June. If the site cannot clear four hours of direct winter sun, choose a larger panel or reduce the keep-alive rate rather than adding cells to an already oversized pack.


| December sky | 12 W panel yield at battery | Daily load, 80 mAh | Energy margin | Operational meaning |
| --- | --- | --- | --- | --- |
| Clear, cold | 42 Wh | 0.58 Wh | +41 Wh | Full recharge before noon |
| Thin haze | 25 Wh | 0.58 Wh | +24 Wh | Normal recovery |
| Heavy overcast | 10 Wh | 0.58 Wh | +9.4 Wh | Still recovers daily |
| Rain or wet snow | 3 Wh | 0.58 Wh | +2.4 Wh | Draws a little reserve |
| Panel half shaded at noon | 12-18 Wh | 0.58 Wh | +11 to +17 Wh | Acceptable only if shading is brief |



## Cold-weather derating and charge inhibit

NiMH capacity falls with temperature, but for this camera the more visible cold symptom is transient voltage sag. A 1.6 A LTE pulse is only 0.36 C for a 4.5 Ah pack at 25 C, yet cell internal resistance can double at -10 C. The pack voltage may dip enough to reset the modem even though the remaining energy is ample. Use a four-wire measurement at the pack terminals and test with aged cells, not only fresh ones.

Charging is a separate cold problem. Standard NiMH charge acceptance is poor below 0 C and can create gas and venting. A solar camera left in a cold climate should inhibit charge below 0 C, keep the panel connected to the controller, and wake from PIR while charging is blocked. A pack NTC must be bonded to the cells and read by the charger; a temperature reading from the enclosure or the panel is not sufficient.


| Temperature | Capacity multiplier, new | Aged multiplier after 2 years | Charge allowed | Check |
| --- | --- | --- | --- | --- |
| 25 C | 1.00 | 0.90 | Yes | Reference capacity |
| 0 C | 0.90 | 0.81 | Inhibit or qualified profile | Cell voltage under 1.6 A pulse |
| -10 C | 0.78 | 0.70 | Inhibit | LTE reset and motor start |
| -20 C | 0.65 | 0.58 | Inhibit | Do not rely on nameplate capacity |



## Field verification and design freeze

Before freezing the pack, run a 72-hour soak with the real camera, real cloud account and real SIM card. Record battery voltage, pack current, modem current, event count, panel voltage and panel current at one-second resolution. The resulting dataset will show whether the firmware really enters deep sleep, how much each keep-alive costs and how far the pack sags when the motors start in cold conditions.

The acceptance criteria should be explicit. A deep-sleep current below 0.25 mA, pack voltage above the converter cut-off during a simultaneous pan-tilt and LTE peak at -10 C, full recovery after five overcast December days and no charge current below 0 C are practical gates for this design. Once these are met, the 6S 4.5 Ah pack is not chosen because it is large; it is chosen because it keeps the converter input above its dropout through aged cold pulses.


| Verification item | Method | Pass criterion | Evidence |
| --- | --- | --- | --- |
| Deep sleep | Energy profiler, 30 min | Below 0.25 mA at 7.2 V | CSV trace and screenshot |
| Cold LTE attach | Climate chamber at -10 C | No reset; pack above converter cut-off | Oscilloscope capture |
| Pan-tilt start with IR | Current probe on pack | Peak below 2.8 A for 0.2 s | Waveform with cursor values |
| Overcast autonomy | Panel simulator, 5 days | No low-voltage disconnect | Daily state-of-charge log |
| Cold charge inhibit | Chamber at -2 C | Charge current below 1 mA | Charger telemetry |

## Syndication and live links

- Canonical Ueeshop article: https://weijiangpower.com/news/solar-4g-ptz-camera-nimh-pack-pir-sleep-lte-wake-pan-tilt-bursts
- GitHub note: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH70-S17A.md
- Series index: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH70-INDEX.md
- LinkedIn company page: https://www.linkedin.com/company/weijiang-power
- Telegram channel: https://t.me/weijiangpower
- WhatsApp channel: https://whatsapp.com/channel/0029Vb9GVbiADTO7kZ926F3e

All currents, energies and runtimes are design values. Verify the actual PIR standby current, LTE attach and streaming peaks, dual-axis motor inrush, cold capacity and local December solar yield on the production sample before release.

