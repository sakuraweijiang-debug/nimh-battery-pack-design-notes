# What a Solar Gate Opener Demands from a NiMH Pack: Standby, Motor Starts, Lock Release and Safety-Edge Loads

**Series:** Solar Gate Openers NiMH Power · S02A · A · Load profile and principles  
**Canonical:** https://weijiangpower.com/news/solar-gate-opener-nimh-load-profile-standby-motor-start-lock-release-safety-edge  
**Publisher:** Weijiang Power (Huizhou Shenzhou Super Power Technology)  
**Scope:** NiMH cells and packs. Lithium is mentioned only as a boundary, not as a product claim.

A gate opener is a standby device with a motor attached. For 99% of the day it draws tens of milliamps to keep the control board, radio receiver, photo eyes and keypad alive. Then, for twenty or forty seconds, it asks the battery for several amps to move a gate that may weigh hundreds of kilograms. The battery must be sized for both, and the second one is usually the harder constraint.

This is the load-profile paper in the solar gate opener series. It quantifies standby, cycle energy, motor start, lock release and safety-edge loads, and it separates the energy problem from the voltage-sag problem. The next paper converts the profile into a 10S or 20S NiMH pack specification; the third covers the safety and certification tests.


## Key facts at a glance

Typical values for a residential or light-commercial swing or sliding gate with a 12 V or 24 V DC operator. Confirm against the actual operator manual, gate weight and accessory list.

- Standby is continuous: a control board with a radio receiver, photo eyes and keypad can draw 30–100 mA at 24 V, or 0.7–2.4 W, all day.
- Cycle energy is small: a 24 V operator averaging 5 A for 40 seconds uses about 1.33 Wh per complete open-and-close cycle.
- Motor start is the peak: a 12 V or 24 V DC operator can draw 5–15 A for a few hundred milliseconds at start, and 2–8 A while moving.
- Locks are pulse loads: a solenoid lock may draw 0.5–2 A for 3–8 seconds; a magnetic lock may draw 0.3–0.5 A continuously while secured.
- Safety devices are not optional: photo eyes, safety edges and their wireless receivers add both standby and test-pulse current.
- Daily energy: a 20-cycle day with 50 mA standby and modest accessories is typically 55–90 Wh/day.
- Autonomy: 3 cloudy days at 70 Wh/day is 210 Wh usable, which is a 20S 12–15 Ah NiMH pack, not a small 7 Ah battery.
- Cold charging: NiMH must not be charged below 0 °C; a gate operator in winter needs a charge window, a heater or a low-temperature qualified pack.


## A gate operator is a standby controller with a motor attached

The control board, radio receiver, loop detector, photo eyes and keypad are the continuous load. They must be alive to receive a command, detect a vehicle and stop the gate if a person is in the path. A modern board with a cellular module can draw 100–250 mA at 24 V, which is 2.4–6 W and 58–144 Wh per day before the gate moves.

The motor is the intermittent load. A DC operator may run at 2–8 A while moving and 5–15 A at start. The start current lasts only a few hundred milliseconds, but it is the moment when the pack voltage sags, the control board may brown out and the radio may reset. A pack that has enough energy but too much internal resistance will fail here.

The lock and the safety devices sit between the two. A solenoid lock is a short high-current pulse; a magnetic lock is a continuous load. A safety edge may be a simple resistive strip or a wireless transmitter with its own battery. Each accessory adds a load that the original solar calculation did not include, and each one can turn a working system into a flat battery after a few cloudy days.


| Load block | Typical current | Duty | Daily energy at 24 V |
| --- | --- | --- | --- |
| Control board, no radio | 10–30 mA | 24 h | 5.8–17.3 Wh |
| Radio receiver | 5–20 mA | 24 h | 2.9–11.5 Wh |
| Photo eyes | 20–60 mA | 24 h | 11.5–34.6 Wh |
| Keypad or reader | 30–80 mA | 24 h | 17.3–46.1 Wh |
| Cellular module | 50–150 mA | 24 h | 28.8–86.4 Wh |
| Motor | 2–8 A moving | 20–60 s/cycle | 0.7–3.2 Wh/cycle |
| Lock | 0.5–2 A | 3–8 s/cycle | 0.01–0.11 Wh/cycle |



## Cycle energy is small; standby and accessories dominate

A complete gate cycle is an open plus a close. If the operator averages 5 A at 24 V for 40 seconds total, the energy is 24 × 5 × 40 ÷ 3600 = 1.33 Wh. At 20 cycles per day that is 26.7 Wh. That is less than a single 50 mA standby load running all day. The motor is visible and noisy, but it is not the main energy consumer in a lightly used gate.

The standby load is the quiet consumer. A board with 50 mA at 24 V uses 28.8 Wh/day; add photo eyes at 30 mA and a keypad at 40 mA and the total rises to 69.1 Wh/day. At that point the motor is only 28% of the daily energy. If the site has a cellular intercom, the standby load can exceed 100 Wh/day and the solar array must be sized accordingly.

This is why a gate that works perfectly in summer can fail in winter. The motor energy is roughly constant, but the standby load continues, the panel output falls, and the battery capacity drops with temperature. The pack must be sized on the winter daily load, not the summer one.


| Daily block | Example A: 10 cycles | Example B: 20 cycles | Notes |
| --- | --- | --- | --- |
| Control board standby | 17.3 Wh | 17.3 Wh | 30 mA at 24 V |
| Radio and photo eyes | 17.3 Wh | 17.3 Wh | 30 mA combined |
| Keypad | 11.5 Wh | 11.5 Wh | 20 mA |
| Motor | 13.3 Wh | 26.7 Wh | 1.33 Wh per cycle |
| Lock | 0.1 Wh | 0.2 Wh | Small energy, high peak |
| Accessories | 5.0 Wh | 10.0 Wh | Loop, edge receiver |
| Total | 64.5 Wh | 82.0 Wh | Use 82 Wh for sizing |



## Motor start current and voltage sag

The motor is a inductive load with a high inrush current. At the instant the operator closes the motor relay, the current can be five to ten times the running current for a few hundred milliseconds. The pack voltage drops by I × R_internal, plus the cable and connector drop. A 24 V pack with 100 mΩ internal resistance and a 10 A start draws a 1 V sag before the cable; a 12 V pack with the same resistance and a 15 A start draws 1.5 V, which is 12.5% of nominal.

The control board may reset if the voltage falls below its own brown-out threshold, even if the battery is still healthy. The result is a gate that starts, stops, and starts again, or a radio that loses its pairing. The fix is not always a bigger battery; sometimes it is a shorter cable, a larger connector, a soft-start ramp or a separate regulator for the control board.

The pack design should specify the maximum start current and the allowable sag at the operator terminals. A 20S NiMH pack with low-resistance tabs and a 30 A protection board is a different design from a 20S pack with a 5 A board. The protection board must not trip on the start pulse, and the tabs must not heat up over repeated cycles.


| System | Start current | Pack resistance | Voltage sag | Risk |
| --- | --- | --- | --- | --- |
| 12 V, 10 A | 10 A | 80 mΩ | 0.8 V | Board brown-out |
| 12 V, 15 A | 15 A | 80 mΩ | 1.2 V | Relay drop-out |
| 24 V, 10 A | 10 A | 100 mΩ | 1.0 V | Usually acceptable |
| 24 V, 15 A | 15 A | 100 mΩ | 1.5 V | Check board threshold |
| 24 V, 20 A | 20 A | 60 mΩ | 1.2 V | Low-resistance pack |



## Lock release and safety edge loads

A solenoid lock is a pulse load. At 12 V and 1 A for 5 seconds, the energy is only 0.017 Wh, but the current can pull the pack down at the same moment the motor starts. If the lock and the motor share the same output, the combined current may exceed the control board's accessory limit or the pack's protection threshold. The lock should have its own timed output and, if necessary, its own regulator.

A magnetic lock is the opposite. It draws 0.3–0.5 A continuously while the gate is secured, which is 7.2–12 Wh per day at 24 V. That is small compared with a cellular module, but it is continuous and it never stops. A fail-safe lock also releases on power loss, which may be unacceptable for a security gate; the access control design must decide fail-safe versus fail-secure before the battery is sized.

Safety edges and photo eyes add a test pulse. Some manufacturers send a short current pulse through the edge every few seconds to verify that the sensor is alive. The average current may be small, but the pulse can interfere with the radio or the control board if the wiring is not separated. The battery sees a repetitive small load that is easy to miss in a static current measurement.


| Accessory | Current | Duration | Daily energy | Design note |
| --- | --- | --- | --- | --- |
| Solenoid lock | 0.5–2 A | 3–8 s/cycle | 0.01–0.11 Wh | Separate timed output |
| Magnetic lock | 0.3–0.5 A | Continuous | 7.2–12 Wh | Fail-safe vs fail-secure |
| Photo eye pair | 20–60 mA | Continuous | 11.5–34.6 Wh | Test pulse |
| Safety edge receiver | 10–30 mA | Continuous | 5.8–17.3 Wh | Wireless pair |
| Keypad backlight | 20–50 mA | Night | 5–20 Wh | Timer or motion wake |
| Cellular intercom | 50–150 mA | Continuous | 28.8–86.4 Wh | Separate supply |



## Solar budget and autonomy

The panel must replace the daily load plus charging and conversion losses. A 82 Wh/day system at 24 V with 80% charger efficiency needs about 102 Wh from the panel. At 4 peak-sun hours and 75% system efficiency, that is 34 W delivered, or a 40–45 W nameplate panel. A 60 W panel gives margin for winter and cloudy days.

The battery must carry the system through the longest expected cloudy period. At 82 Wh/day and 3 days, the usable energy is 246 Wh. At 80% depth of discharge and 85% cold derating, the nameplate energy is 362 Wh. A 20S 15 Ah NiMH pack at 24 V stores 360 Wh, which is a realistic size for a 3-day residential gate. A 20S 7 Ah pack stores 168 Wh and would give less than two days.

The panel and battery solve different problems. A larger panel recovers faster after a cloudy spell, but it cannot keep the gate running during the spell. A larger battery carries the load, but it may never recharge if the panel is undersized. The design should check both the energy balance and the recharge time after a 3-day outage.


| Sizing step | Formula | Example | Result |
| --- | --- | --- | --- |
| Daily load | Sum of blocks | 82 Wh | 82 Wh/day |
| Panel energy | Daily ÷ charger efficiency | 82 ÷ 0.80 | 102.5 Wh |
| Delivered panel power | Panel Wh ÷ sun h ÷ system eff. | 102.5 ÷ 4 ÷ 0.75 | 34.2 W |
| Nameplate panel | Delivered ÷ 0.85 | 34.2 ÷ 0.85 | 40.2 W |
| Usable battery | Daily × autonomy | 82 × 3 | 246 Wh |
| Nameplate at 80% DoD | Usable ÷ 0.80 | 246 ÷ 0.80 | 307.5 Wh |
| Nameplate at 0 °C | Above ÷ 0.85 | 307.5 ÷ 0.85 | 361.8 Wh |



## 10S versus 20S: the voltage decides the current

A 10S NiMH pack is 12 V nominal. It is the right choice for a 12 V operator, a 12 V lock and a 12 V access control system. The current is twice the 24 V current for the same power, so the cables, connectors and protection board must be larger. A 10S 8 Ah pack stores 96 Wh, which is enough for a light-duty gate with a small panel and a short autonomy requirement.

A 20S pack is 24 V nominal. It halves the current, reduces cable loss and matches the 24 V operators that dominate light-commercial gates. A 20S 8 Ah pack stores 192 Wh; a 20S 15 Ah pack stores 360 Wh. The higher voltage also gives the motor more headroom at the end of discharge, which matters when the pack is cold.

The cell count is not the only difference. A 20S pack needs 20 matched cells, a 20-cell balance harness and a protection board rated for the full string. The mechanical design must keep the cells cool and the tabs short. A 10S pack is simpler, but it may need a boost converter for a 24 V operator, which adds loss and a failure mode.


| Parameter | 10S | 20S | Design consequence |
| --- | --- | --- | --- |
| Nominal voltage | 12 V | 24 V | Match the operator |
| Current for 1 kW | 83 A | 42 A | 20S uses smaller cable |
| 8 Ah energy | 96 Wh | 192 Wh | 20S doubles energy |
| 15 Ah energy | 180 Wh | 360 Wh | 3-day autonomy |
| Cells to match | 10 | 20 | Balance harness |
| Typical use | 12 V residential | 24 V residential/light commercial |



## Cold weather and charge control

NiMH capacity falls at low temperature and the internal resistance rises. A pack that delivers 100% at 20 °C may deliver 85% at 0 °C and 70% at −20 °C. The motor start current is higher in cold weather because the gate hardware is stiffer and the battery is weaker, so the voltage sag is worse at the exact moment the system needs it most.

Charging below 0 °C is not allowed for sealed NiMH. The charger must measure cell temperature and stop charge when the pack is cold. A solar gate opener in a winter climate has three options: insulate and heat the battery compartment, accept a reduced charge window when the sun warms the enclosure, or use a pack and charger qualified for low-temperature charging. The first option is the most common.

A charge heater is a load, and it must be included in the energy budget. A 2 W heater running for 8 hours uses 16 Wh, which is 20% of a 82 Wh daily load. The heater should be thermostatically controlled and should not run from the battery when the pack is already low. A well-insulated box and a solar gain design can reduce the heater duty more cheaply than a larger panel.


| Temperature | Capacity | Charge | Gate design action |
| --- | --- | --- | --- |
| +45 °C | 95–100% | Reduced current | Vent the enclosure |
| +25 °C | 100% | Yes | Reference |
| 0 °C | 85–90% | Stop at 0 °C | Insulate or heat |
| −10 °C | 75–85% | No | Heater or reduced autonomy |
| −20 °C | 65–75% | No | Low-temp cells or heated box |



## A load audit for the gate site

The site audit should record the operator model, the gate weight and length, the number of cycles per day, the accessories, the standby current, the solar exposure and the winter temperature. The operator manual's solar cycle chart is a good starting point, but it assumes a specific accessory load. The actual site may be different.

The audit should measure the standby current with all accessories connected, the motor current while moving, the start current with a peak meter, and the lock current. A clamp meter with a peak-hold function is enough for the motor; a shunt and oscilloscope are better for the start pulse. The measurements should be taken at the battery terminals, not at the control board.

The result should be a table like the one below. If the measured standby current is higher than the manual's assumption, the solar panel and battery must be recalculated. If the start current is higher than the protection board's rating, the pack must be changed before the gate is installed.


| Audit item | Unit | Example | Why |
| --- | --- | --- | --- |
| Operator model | — | 24 V DC swing | Sets voltage and current |
| Gate weight | kg | 300 | Sets motor energy |
| Cycles per day | cycles | 20 | Sets motor energy |
| Standby current | mA at 24 V | 50 | Sets daily floor |
| Motor running current | A | 5 | Sets cable and pack |
| Motor start current | A | 12 | Sets protection headroom |
| Lock current | A | 1.0 | Sets pulse load |
| Winter temperature | °C | −5 | Sets charge strategy |

## Syndication and live links

- Canonical Ueeshop article: https://weijiangpower.com/news/solar-gate-opener-nimh-load-profile-standby-motor-start-lock-release-safety-edge
- GitHub note: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH62-S02A.md
- Series index: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH62-INDEX.md
- LinkedIn company page: https://www.linkedin.com/company/weijiang-power
- Facebook brand page: https://www.facebook.com/profile.php?id=61593945272969
- WhatsApp channel: https://whatsapp.com/channel/0029Vb9GVbiADTO7kZ926F3e

All capacities and runtimes are design values. Verify the actual load profile, solar yield, charge termination and enclosure temperature before production.

