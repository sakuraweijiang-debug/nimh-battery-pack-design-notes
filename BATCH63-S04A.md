# What a Solar Perimeter Siren and Strobe Demand from a NiMH Pack: Standby, Siren Burst, Strobe Pulse and Self-Test Loads

**Series:** Solar Perimeter Sirens and Strobes NiMH Power · S04A · A · Load profile and principles  
**Canonical:** https://weijiangpower.com/news/solar-perimeter-siren-strobe-nimh-load-profile-standby-siren-burst-strobe-pulse-self-test  
**Publisher:** Weijiang Power (Huizhou Shenzhou Super Power Technology)  
**Scope:** NiMH cells and packs. Lithium is mentioned only as a boundary, not as a product claim.

A solar perimeter siren is not an audio product that happens to have a battery. It is a radio receiver that waits for weeks, then delivers a short, high-current burst into a horn and a strobe. The battery spends almost all of its life at a few tens of milliamps and almost none of it at the nameplate current. That inverted duty cycle is the design problem.

This is the load-profile paper in the solar perimeter siren and strobe series. It quantifies the device side: receiver standby, tamper loop, charger quiescent current, siren driver, strobe driver and self-test. The next paper converts those numbers into a 10S 12 V or 20S 24 V NiMH pack specification, and the third paper covers the tests and approvals that prove the design.


## Key facts at a glance

Typical values for an outdoor warning device with a 12 V or 24 V siren driver, a xenon or LED strobe and a wireless receiver. Treat them as design centres and confirm against the actual horn, flash tube, receiver and firmware.

- Standby is the real load: a receiver, tamper loop and charger quiescent path can hold 10–60 mA at 12 V, which is 2.9–17.3 Wh per day before the siren ever sounds.
- The siren is a short pulse: a piezo horn may draw 0.2–0.6 A, a magnetodynamic horn 0.8–2.0 A at 12 V, for a cut-off of 15–180 s in most residential and commercial settings.
- The strobe is a current transient: a xenon tube can pull 1–3 A during flash and several amps of inrush, while an LED strobe may hold 0.15–0.6 A.
- Self-test is a scheduled load: a daily 5–30 s test at 0.5–1.5 A is small in energy but it is the only time the pack is loaded on a quiet site.
- Daily energy is modest: a quiet solar siren often uses 3–8 Wh/day; a busy site with long alarm tests and a heated enclosure can use 12–20 Wh/day.
- Solar harvest is seasonal: a 10 W panel may deliver 30–40 Wh on a clear summer day, 8–15 Wh on a grey winter day, and less after dust, angle and regulator losses.
- NiMH fits the pulse: a 10S or 20S NiMH pack has the low internal resistance to supply a 1–2 A siren burst without the voltage collapse of a small primary pack.
- NiMH boundary: sealed NiMH is a good fit for 2.5–10 Ah packs at 0.05–0.2C charge; it is not a fit for a 24/7 LTE camera or a continuous 20 W floodlight.


## A perimeter siren is a dormant receiver with two violent outputs

The product spends its life in a receive state. A wireless receiver listens for a trigger, a tamper switch watches the lid and wall, a microcontroller sleeps or idles, and a charger holds the pack at a float voltage. In that state the current is set by the receiver, the tamper loop and the charger quiescent path, not by the siren.

When a trigger arrives, the firmware wakes, checks the trigger, starts the siren driver and the strobe, and runs a timer. The current waveform is a step, not a ramp: the horn and flash tube go from near zero to their operating current in milliseconds. The pack voltage sags according to the pack resistance and the cable resistance, and the siren may drop out if the voltage falls below its own cutoff.

The correct sizing model is therefore a table of states with current and duration, plus a separate peak-current check. A pack that has plenty of watt-hours can still fail because its internal resistance or its PTC fuse cannot deliver the first 200 milliseconds of the siren burst.


| State | Typical current at 12 V | Typical duration | What it stresses |
| --- | --- | --- | --- |
| Receiver standby | 8–40 mA | Most of the day | Daily mAh and self-discharge |
| Tamper and lid loop | 1–15 mA | 24 h | Continuous drain and false triggers |
| Charger quiescent | 1–5 mA | 24 h | Float behaviour and heat |
| Siren, piezo | 0.2–0.6 A | 15–180 s | Pulse current and voltage sag |
| Siren, magnetodynamic | 0.8–2.0 A | 15–180 s | Peak current, PTC and cable drop |
| Xenon strobe | 1–3 A average during flash | 1–10 s bursts | Inrush and capacitor recharge |
| LED strobe | 0.15–0.6 A | 1–10 s bursts | Continuous pulse load |
| Daily self-test | 0.5–1.5 A | 5–30 s | Scheduled load and diagnostics |



## Standby is set by the receiver, tamper loop and charger, not the siren

A receiver that draws 25 mA at 12 V consumes 0.3 W, or 7.2 Wh per day. Over a seven-day cloudy spell that is 50 Wh, which is most of a 12 V 7 Ah pack's usable energy. The same product with a 10 mA receiver consumes 2.9 Wh per day and has a completely different solar and battery budget.

The tamper loop is usually a small current through a switch and a resistor, but a broken loop, a wet connector or a poor gasket can turn it into a leakage path. The charger quiescent current matters too: a linear charger that holds 5 mA continuously adds 1.4 Wh per day and heats the enclosure. A switching charger with 1 mA standby is easier on the pack.

Standby current is also temperature-dependent. A receiver that draws 20 mA at 20°C may draw 30–40 mA at −20°C because the oscillator and bias circuits are not compensated, and a liquid-crystal display or LED indicator may add load that the installer never sees in daylight. Measure the product at both temperature extremes, not only on the bench.


| Standby block | Typical current | Energy at 12 V, 24 h | Design note |
| --- | --- | --- | --- |
| Receiver, low-power | 8–15 mA | 2.3–4.3 Wh | Polling interval and radio class |
| Receiver, legacy | 20–40 mA | 5.8–11.5 Wh | Often the largest single load |
| Tamper loop | 1–5 mA | 0.3–1.4 Wh | Check wet-harness leakage |
| Charger quiescent | 1–5 mA | 0.3–1.4 Wh | Linear chargers waste more |
| Indicator LED | 2–10 mA | 0.6–2.9 Wh | Disable in production firmware |
| Heater, if fitted | 0.3–1.0 A | 0.1–24 Wh | Duty cycle is decisive |



## The siren burst: piezo and magnetodynamic drivers are different loads

A piezo horn is a capacitive load. It draws a moderate current, often 0.2–0.6 A at 12 V, and its sound output depends on the drive frequency and the horn geometry. A magnetodynamic horn is an inductive load with a moving armature; it draws 0.8–2.0 A at 12 V and can draw more at startup because the coil is cold and the armature is at rest.

The pack sees the siren current plus the strobe current plus the receiver. If the siren is rated at 1.2 A and the strobe at 1.5 A, the simultaneous peak can be 2.7 A, not 1.2 A. The cable, connector, PTC and MOSFET must be selected for that sum, and the pack must hold its voltage above the siren's minimum operating voltage for the whole burst.

The siren's own cutoff matters. Many 12 V sirens are specified for 9–15 V, but the sound output falls as the voltage falls, and some drivers shut down below 10 V. A 10S NiMH pack at 1.0 V/cell is 10.0 V, so the last part of the discharge has no margin for a 2 A burst. Size the pack so the siren burst is delivered above 11 V, not at the end of the discharge.


| Siren type | Current at 12 V | Startup behaviour | Energy for 30 s | Pack implication |
| --- | --- | --- | --- | --- |
| Piezo, small | 0.2–0.4 A | Capacitive inrush | 0.02–0.04 Wh | Low peak, easy load |
| Piezo, high-output | 0.4–0.7 A | Capacitive inrush | 0.04–0.07 Wh | Check driver frequency |
| Magnetodynamic, 15 W | 1.0–1.4 A | Inductive kick and high cold current | 0.10–0.14 Wh | Low-resistance pack |
| Magnetodynamic, 30 W | 1.8–2.5 A | 2–3× steady current at start | 0.18–0.25 Wh | Short, thick wiring |



## The strobe: xenon inrush versus LED pulse

A xenon strobe charges a capacitor to several hundred volts, then discharges it through a tube. The average current during a flash may be 1–3 A at 12 V, but the input current is pulsed: the capacitor recharges between flashes, so the pack sees a train of current pulses rather than a constant load. The inrush at the moment of recharge can be several amps.

An LED strobe is a different load. It may draw 0.15–0.6 A continuously during the flash sequence, with a much lower inrush. The LED is easier on the pack and the wiring, but it may need a boost converter if the LED string is 18–24 V and the pack is 10S 12 V. The boost converter's input current is higher than its output current, and its efficiency and minimum input voltage must be checked at the end of discharge.

The combination matters. A xenon strobe and a magnetodynamic siren can produce a simultaneous 3–5 A peak. A 10S 7 Ah pack with 100 mΩ resistance drops 0.3–0.5 V at that peak, which is acceptable; a 10S 2.5 Ah pack with 250 mΩ drops 0.75–1.25 V, which can trip a low-voltage cutoff. The pack's pulse resistance, not only its capacity, decides whether the product works.


| Strobe type | Input current at 12 V | Pulse shape | Energy per 10 s | Design note |
| --- | --- | --- | --- | --- |
| Xenon, 5 J | 1.0–1.8 A average | Recharge pulses, high inrush | 0.03–0.05 Wh | Input capacitor and soft start |
| Xenon, 10 J | 1.5–3.0 A average | Higher inrush | 0.05–0.08 Wh | Check fuse and PTC trip |
| LED, 1 W | 0.15–0.30 A | Constant during flash | 0.004–0.008 Wh | Boost if LED string is 18 V |
| LED, 3 W | 0.35–0.60 A | Constant during flash | 0.010–0.017 Wh | Thermal and boost losses |



## Self-test and supervision are the only regular loads on a quiet site

A solar siren may never sound in service, so the daily self-test is the only proof that the pack, siren and strobe still work. A test that runs the siren for 10 s at 1 A costs 0.033 Wh; a test that runs the strobe and siren together for 30 s costs 0.15–0.25 Wh. Daily testing for a year is 12–90 Wh, which is small compared with standby but not negligible for a 60 Wh pack.

The test also creates a voltage sag that can be used as a health check. If the pack voltage under a 1 A test falls faster than it did when new, the pack has lost capacity or its internal resistance has risen. The firmware can report that trend before the siren fails in a real alarm. This is more useful than a simple voltage reading at float.

Supervision current and test current should be measured separately. A product that reports “battery OK” from a 10 mA measurement is not testing the siren path at all. A good self-test closes the siren driver for a short, current-limited burst, measures the voltage and current, and compares the result with a stored baseline.


| Test mode | Load | Duration | Energy per test | What it proves |
| --- | --- | --- | --- | --- |
| Receiver ping | 10–30 mA | 1–5 s | <0.001 Wh | Radio and microcontroller alive |
| Battery voltage | 1–5 mA | 1 s | <0.001 Wh | State of charge, not pulse health |
| Siren test | 0.5–1.5 A | 5–30 s | 0.008–0.15 Wh | Horn and driver |
| Strobe test | 0.3–2.0 A | 2–10 s | 0.002–0.06 Wh | Flash tube or LED string |
| Combined test | 1.5–3.5 A | 5–30 s | 0.03–0.35 Wh | Full alarm path and pack sag |



## Solar harvest and the winter week set the panel and pack together

A 10 W panel is not a 10 W source for eight hours. At a fixed tilt in a mid-latitude winter, it may see 2–3 equivalent sun hours, and its output falls with dust, bird droppings, shade and high cell temperature. A realistic winter yield for a 10 W panel is 8–15 Wh/day; a summer yield is 30–40 Wh/day.

The pack must cover the longest expected cloudy period, not the average day. A site with 7 days of autonomy and 7 Wh/day needs 49 Wh usable. At 70% usable depth of discharge, that is a 70 Wh nameplate pack, which is close to a 12 V 7 Ah NiMH pack (84 Wh nameplate, about 59 Wh usable). A 12 V 10 Ah pack gives more margin for cold and aging.

The panel and pack also interact through the charge controller. A controller that limits charge current to 0.1C protects the NiMH pack but may waste panel output on a bright day. A controller that allows 0.3C can overheat a small pack. The right compromise is a controller with a clear charge profile, temperature compensation and a load-disconnect threshold that leaves enough voltage for the siren burst.


| Panel rating | Winter yield, 2.5 h | Summer yield, 4.5 h | Best fit | Caution |
| --- | --- | --- | --- | --- |
| 5 W | 5–8 Wh/day | 15–20 Wh/day | 3–6 Wh/day load | Marginal in winter |
| 10 W | 10–16 Wh/day | 30–40 Wh/day | 6–10 Wh/day load | Most common size |
| 20 W | 20–32 Wh/day | 60–80 Wh/day | 12–20 Wh/day load | Overkill for a quiet siren |
| 30 W | 30–48 Wh/day | 90–120 Wh/day | Heated or high-power sites | Charge controller must limit current |



## A worked daily energy budget for a 12 V solar siren

Take a 12 V siren with a 20 mA receiver, a 2 mA tamper loop, a 2 mA charger quiescent path, a 1.2 A magnetodynamic horn for 30 s twice a year, a 1.5 A xenon strobe for 10 s twice a year and a daily 10 s self-test at 1 A. The standby load is 24 mA, or 0.288 W, which is 6.9 Wh per day. The self-test adds 0.033 Wh per day. The alarm events are negligible on an annual average but matter for the peak-current check.

Add a 0.5 W enclosure heater that runs 20% of the time in winter: that is 2.4 Wh per day, a 35% increase. Add a 10 mA indicator LED left on: 2.9 Wh per day, a 42% increase. These “small” loads are often the difference between a 7-day and a 4-day autonomy.

The table below uses three scenarios. The quiet site is the design case for most residential installations. The busy site has a longer daily test and a heated enclosure. The alarm day is not a daily energy case; it is a peak-current and voltage-sag case, and it must be checked separately.


| Daily block | Quiet site | Busy site | Alarm day | Notes |
| --- | --- | --- | --- | --- |
| Receiver standby | 5.8 Wh | 5.8 Wh | 5.8 Wh | 20 mA at 12 V |
| Tamper and charger | 1.2 Wh | 1.2 Wh | 1.2 Wh | 4 mA total |
| Self-test | 0.03 Wh | 0.15 Wh | 0.15 Wh | 10 s vs 30 s at 1 A |
| Heater | 0 Wh | 2.4 Wh | 2.4 Wh | 0.5 W at 20% duty |
| Alarm siren and strobe | 0 Wh | 0 Wh | 0.22 Wh | Two 30 s siren bursts and strobes |
| Total | 7.0 Wh/day | 9.6 Wh/day | 9.8 Wh/day | Use the busy site for sizing |



## What NiMH does well here, and where it stops

NiMH is a good match for a solar siren because the load is a low average current with a short high-current burst. A 10S 7 Ah D-cell pack has low enough resistance to deliver 2–3 A with modest sag, and it has enough capacity for a 7-day cloudy spell. A 20S 2.5 Ah pack does the same at 24 V with thinner wiring and a lower current.

NiMH is not a good match for a continuous load. If the product adds a 4 W floodlight for 10 hours, the daily energy becomes 40 Wh, and a 12 V 7 Ah pack is empty in less than two days. If the product adds a 4G router that draws 3 W continuously, the daily energy is 72 Wh, and the pack and panel must be redesigned around a different chemistry or a much larger array.

The honest boundary is this: NiMH wins when the average load is below about 10 Wh/day and the peak is below about 3 A for less than a few minutes. Above that, the pack becomes large, heavy and expensive, and the solar array becomes the dominant cost. The next paper shows how to calculate the boundary for a specific product.


| Application case | Average load | Peak load | NiMH fit | Reason |
| --- | --- | --- | --- | --- |
| Wireless siren, no light | 3–8 Wh/day | 1–3 A | Excellent | Low average, short pulse |
| Siren with LED strobe | 5–12 Wh/day | 1–3 A | Good | LED strobe is easy on the pack |
| Siren with xenon strobe | 5–12 Wh/day | 3–5 A | Good with low-resistance pack | Inrush and PTC must be checked |
| Siren with 4 W floodlight | 40–50 Wh/day | 3–5 A | Poor | Continuous lighting dominates |
| Siren with 4G router | 70–80 Wh/day | 2–4 A | Poor | Continuous radio load |
| Heated enclosure, severe winter | 15–25 Wh/day | 3–5 A | Possible with 20–30 Ah | Heater duty cycle decides |

## Syndication and live links

- Canonical Ueeshop article: https://weijiangpower.com/news/solar-perimeter-siren-strobe-nimh-load-profile-standby-siren-burst-strobe-pulse-self-test
- GitHub note: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH63-S04A.md
- Series index: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH63-INDEX.md
- LinkedIn company page: https://www.linkedin.com/company/weijiang-power
- Facebook brand page: https://www.facebook.com/profile.php?id=61593945272969
- WhatsApp channel: https://whatsapp.com/channel/0029Vb9GVbiADTO7kZ926F3e

All capacities and runtimes are design values. Verify the actual load profile, solar yield, charge termination and enclosure temperature before production.

