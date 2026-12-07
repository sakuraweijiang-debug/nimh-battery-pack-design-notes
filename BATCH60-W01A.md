# What a Solar-Powered Trail Camera Demands from a Battery

**Series:** Solar Trail Camera NiMH Power · W01A  
**Canonical:** https://weijiangpower.com/news/solar-trail-camera-battery-load-profile-pir-sleep-image-capture-ir-flash-cellular-upload-cold-condensation  
**Publisher:** Weijiang Power (Huizhou Shenzhou Super Power Technology)  
**Scope:** NiMH cells and packs; lithium is mentioned only as an honest boundary, not as a product claim.

A trail camera is sold as a months-long unattended product, but its battery sees a strange duty cycle: microamps for hours, then a 1.8 A IR flash, then a cellular modem that can dominate the entire daily energy budget. The average current is small; the peak current and the cold night decide whether the pack works.

This paper turns a 6S or 8S AA NiMH trail-camera pack into a charge-per-day budget. It separates the jobs NiMH does well from the jobs where lithium AA or a heated lithium pack is the honest choice. All numbers are illustrative design values; replace them with a measured profile on the actual camera.


## Key facts at a glance

These are the design values that decide the pack; they are typical figures, not catalogue maxima.

- PIR standby is the baseline. A 150 µA PIR front-end plus 30 µA MCU, 25 µA regulator and 3 µA RTC draws 208 µA, or 4.99 mAh/day, before a single photo.
- The IR flash is the peak-current test. Twelve LEDs at 1.8 A for 1.5 s cost 0.75 mAh per night event, and the pulse exposes every milliohm in the pack, tabs and connector.
- The modem is the energy test. A 400 mA LTE attach and upload for 25 s costs 2.78 mAh; twelve uploads a day cost 33.4 mAh, more than the standby and capture combined.
- A 6S 2.5 Ah pack stores 18 Wh. At 53.7 mAh/day it gives about 37 days on nameplate; a 6S 2P 5 Ah pack gives about 75 days. Solar has to replace the difference, not the whole pack.
- Cold nights are a voltage problem before they are a capacity problem. At −20 °C a NiMH cell delivers about 65% of its 25 °C capacity, and the IR flash sag roughly doubles.
- Condensation kills more cameras than cycle life. A breathing housing wets the lens, PIR window, PCB and cell terminals long before the cells reach their cycle limit; IP66 plus a protected vent matters more than another 500 mAh.


## A trail camera is a sleep-dominated node with three bursts

A trail camera is not a video camera. It spends almost all of its life in stop mode, watching a PIR window and a few housekeeping rails. A trigger wakes the MCU, captures one or a short burst of JPEGs, maybe fires IR LEDs, writes to SD, and optionally attaches to a cellular network to upload a thumbnail and metadata.

The product classes have very different power budgets. A compact no-glow camera with BLE setup is a few tens of milliamps per day. A cellular camera that uploads every event can be several times higher. A continuous security camera belongs to a different power class and should not be sized with the same pack.


| Device class | Typical sensor and radio | Duty cycle | Energy/day | NiMH fit |
| --- | --- | --- | --- | --- |
| Compact no-glow camera | PIR, 940 nm IR, SD, BLE | 10–30 triggers/day | 20–45 mAh | 6S/8S AA, good |
| Cellular trail camera | PIR, IR, LTE Cat-M/NB-IoT | 10–30 triggers + 6–12 uploads/day | 45–80 mAh | 6S/8S 2.5–5 Ah, good |
| Time-lapse camera | Timer, no PIR | 24–96 frames/day | 10–30 mAh | 6S 2 Ah, good |
| Continuous security camera | PIR/radar, Wi-Fi, video | Continuous | 1–3 Wh/day | Li-ion or mains, poor |



## PIR standby: the current you cannot see on the spec sheet

The PIR front-end is not a passive sensor. Its comparator, reference and filter draw continuously, and the camera's stop-mode current is the sum of the PIR, MCU retention, regulator quiescent current, RTC and SD-card standby. A camera that claims “12 months standby” on alkaline cells may still draw 200–500 µA in the real product.

Measure the whole camera at the battery terminals, not the MCU datasheet. A 6S pack at 7.2 V makes every microamp count: 200 µA is 4.8 mAh/day, which is 1.75 Ah over a year before any photo.


| Standby block | Current | Duty | Charge/day |
| --- | --- | --- | --- |
| PIR front-end and comparator | 150 µA | Continuous | 3.60 mAh |
| MCU stop mode and retention | 30 µA | Continuous | 0.72 mAh |
| Regulator quiescent current | 25 µA | Continuous | 0.60 mAh |
| RTC and housekeeping | 3 µA | Continuous | 0.07 mAh |
| SD card standby | 10 µA | Continuous | 0.24 mAh |
| Total | 218 µA | — | 5.23 mAh |



## Image capture and IR flash: the peak-current test

A 12 MP JPEG capture is a short, moderately high current event: the sensor, image signal processor and JPEG encoder can draw 250–350 mA for two to five seconds. The SD write adds 50–100 mA for another second or two. These loads are easy for a 2.5 Ah AA pack.

The IR flash is different. Twelve 940 nm LEDs can draw 1.5–2 A for one to two seconds. The pack, tab welds, spring contacts and connector all see that pulse. A 6S pack with 90 mΩ total resistance drops 0.16 V at 1.8 A at room temperature; at −20 °C the same pack can drop 0.32 V, which may be enough to brown out the camera at end of discharge.


| Event stage | Current | Duration | Charge/event |
| --- | --- | --- | --- |
| PIR wake and MCU boot | 40 mA | 0.8 s | 0.009 mAh |
| Image capture and JPEG encode | 300 mA | 4 s | 0.333 mAh |
| IR flash, 12 LEDs | 1.8 A | 1.5 s | 0.750 mAh |
| SD write | 100 mA | 2 s | 0.056 mAh |
| LTE attach and upload | 400 mA | 25 s | 2.78 mAh |
| Modem idle tail | 80 mA | 5 s | 0.111 mAh |



## Cellular upload: the energy that decides the card

A cellular trail camera can capture thirty photos a day and upload only ten. The upload rate, not the trigger rate, often sets the battery. The modem has to attach to the network, negotiate a bearer, send a thumbnail and metadata, and then fall back to sleep. The attach and tail dominate the useful payload.

The design move is to separate capture from upload: store full-resolution images on SD, upload a compressed thumbnail and metadata immediately, and upload the full image on demand or during a scheduled window. This keeps the daily modem energy predictable and avoids retry storms in poor coverage.


| Daily scenario | Triggers | Night share | Uploads | Load/day | Energy/day at 7.2 V |
| --- | --- | --- | --- | --- | --- |
| Quiet ridge | 10 | 40% | 3 | 20.5 mAh | 0.148 Wh |
| Normal trail | 30 | 40% | 10 | 53.7 mAh | 0.387 Wh |
| Busy gate | 60 | 50% | 20 | 106.7 mAh | 0.768 Wh |
| Night-only security | 20 | 100% | 20 | 83.6 mAh | 0.602 Wh |
| Time-lapse, no PIR | 48 frames | — | 2 | 18.4 mAh | 0.132 Wh |



## Cold nights: capacity, IR flash and voltage sag

The camera housing sits at air temperature, not in a heated shelter. On a clear winter night the case can be several degrees colder than the air because it radiates to the sky. The pack is at its weakest exactly when the IR flash and modem need their highest current.

At −20 °C a NiMH cell delivers about 65% of its 25 °C capacity and its internal resistance roughly doubles. The camera's low-voltage cutoff may trip during an IR flash even though the pack still has usable capacity at a lower current. The fix is to derate the pack, limit flash current or use a boost converter with a controlled input current.


| Condition | Capacity | IR flash sag, 6S | LTE attach sag | Design action |
| --- | --- | --- | --- | --- |
| 25 °C | 100% | 0.16 V | 0.04 V | Baseline |
| 0 °C | 90% | 0.19 V | 0.05 V | Derate 10% |
| −10 °C | 80% | 0.24 V | 0.06 V | Derate 20%, limit uploads |
| −20 °C | 65% | 0.32 V | 0.08 V | Derate 35%, IR boost or larger pack |
| −30 °C | 45% | 0.49 V | 0.12 V | Lithium AA or heated pack |



## Condensation and the sealed camera body

A trail camera lives in rain, fog, dew and temperature cycling. The housing breathes as the day warms and the night cools; moist air enters through the lens bezel, PIR window, SD door, cable gland and pressure-equalisation path. Water films on the lens and PIR window cause false triggers and blurred images; water on the PCB causes leakage and corrosion.

IP66 protects against dust and powerful water jets, but it does not stop internal condensation. A protected vent equalises pressure without letting liquid water in, a conformal coat protects the PCB, and a replaceable desiccant cartridge buffers the humidity that enters during assembly and service.


| Failure mode | Mechanism | Symptom | Design action |
| --- | --- | --- | --- |
| Water film on lens or PIR window | Breathing and temperature cycling | False triggers, blurred images | Hood, vent, desiccant |
| PCB leakage | Condensation on flux and dust | Brown-out, corrupted files | Conformal coat, wash, vent |
| Connector corrosion | Capillary ingress at the gland | Intermittent SD or modem | Gold contacts, gasket, strain relief |
| Cell terminal creep | Overcharge at high temperature | White or green deposits | Charge temperature limit, separate cell bay |
| Gasket compression set | UV, heat and over-compression | Water ingress after a season | EPDM at 25–30% compression |
| Desiccant saturation | Repeated day/night cycling | Fogging, no buffering | Replaceable cartridge, sized by volume |



## Daily energy budget: from triggers to mAh

The daily budget is the sum of standby, capture, IR, SD and modem. It is not the sum of datasheet maxima. Use the measured stop current, the measured capture energy at the actual resolution, and the measured upload energy at the actual signal strength.

A normal trail camera at 30 triggers, 12 night events and 10 uploads lands near 54 mAh/day at 7.2 V, or 0.39 Wh/day. A busy gate camera can double that. The pack and panel should be sized for the busy month, not the quiet week.


| Budget line | Normal trail | Busy gate | Basis |
| --- | --- | --- | --- |
| Standby | 5.23 mAh | 5.23 mAh | 218 µA continuous |
| Capture and SD | 11.67 mAh | 23.34 mAh | 0.389 mAh per trigger |
| IR flash | 9.00 mAh | 22.50 mAh | 0.75 mAh per night event |
| Cellular upload | 27.80 mAh | 55.60 mAh | 2.78 mAh per upload |
| Total | 53.7 mAh | 106.7 mAh | Sum of lines |
| Energy at 7.2 V | 0.387 Wh | 0.768 Wh | mAh × V ÷ 1,000 |



## Where NiMH fits and where lithium is the honest choice

NiMH is a good fit when the camera uses AA cells, the pack is accessible, and a 3–6 W solar panel can replace self-discharge and winter deficit. It handles the IR flash pulse well, has no shipping restriction under UN 3496/A199, and is familiar to users who already own NiMH AA cells.

NiMH is the wrong choice for a sealed five-year camera with no service access, for a −30 °C site with no solar recovery, or for a continuous video product. In those cases lithium AA or a heated lithium pack is smaller, lighter and more predictable. A supplier who claims a rechargeable pack is always the answer is selling a chemistry, not a design.


| Application | NiMH fit | Reason | Recommended action |
| --- | --- | --- | --- |
| Reusable AA trail camera | Excellent | Familiar form factor, pulse capability | 6S/8S 2.5–5 Ah LSD, 3–6 W panel |
| Cellular camera in deep cold | Fair | Capacity and charge limit | 8S 5 Ah, heated box, or lithium AA |
| Sealed five-year no-service camera | Poor | Self-discharge and service life | Lithium primary |
| Continuous security camera | Poor | Energy density and continuous load | Li-ion or mains |
| Time-lapse camera with solar | Good | Low average load, accessible | 6S 2–2.5 Ah, 2–3 W panel |

## Syndication and live links

- Canonical Ueeshop article: https://weijiangpower.com/news/solar-trail-camera-battery-load-profile-pir-sleep-image-capture-ir-flash-cellular-upload-cold-condensation
- GitHub note: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH60-W01A.md
- Blogger: pending
- LinkedIn company page: https://www.linkedin.com/company/weijiang-power
- Facebook brand page: https://www.facebook.com/61593945272969
- WhatsApp channel: https://whatsapp.com/channel/0029Vb9GVbiADTO7kZ926F3e
- Pinterest board: NiMH Battery Design Notes
- Reddit: pending
- Full series index: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH60-INDEX.md

All capacities are design values. Verify the actual camera load profile, charge temperature and enclosure ingress before production.

