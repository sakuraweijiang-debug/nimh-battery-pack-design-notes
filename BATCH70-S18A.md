# What a Solar Smart Deadbolt Demands from a NiMH Pack: Sleep Current, Motor Pulse and Lock Events

**Series:** Solar Smart Deadbolt NiMH Power · S18A · A · Load profile and principles  
**Canonical:** https://weijiangpower.com/news/solar-smart-deadbolt-nimh-pack-sleep-current-motor-pulse-lock-events  
**Publisher:** Weijiang Power (Huizhou Shenzhou Super Power Technology)  
**Scope:** NiMH cells and packs. Lithium is mentioned only as a boundary, not as a product claim.

A smart deadbolt spends almost its entire life asleep and then asks its battery for a high-current pulse in less than a second. That pattern is easy to misread. A large capacity cell can still sag and reset the controller during an unlock, while a modest pack with low internal resistance and low self-discharge can run for months on a small solar panel. The design problem is pulse quality, not simply energy.

This paper models a solar smart deadbolt with a 4S1P AA NiMH pack at 4.8 V nominal and 2.5 Ah, a boost stage to 6 V for the lock motor, and a BLE or keypad wake path. The figures are representative design estimates for planning and should be replaced by measurements on the actual lock mechanism.


## Key facts at a glance

Representative design values for a solar smart deadbolt; replace with measured lock, motor and solar data before design freeze.

- Pack: 4S1P low-self-discharge AA NiMH, 4.8 V nominal, 2.5 Ah, 12 Wh; 5.8 V maximum at warm full charge.
- Sleep: MCU, BLE wake and motor-driver leakage total about 0.030 mA, or 0.72 mAh/day.
- Self-discharge: about 2.5 mAh/day at 3 percent/month for a 2.5 Ah pack; it dominates standby.
- One unlock: 6 V motor at 0.8 A for 0.9 s, plus 2 s of electronics; about 0.40 mAh from the 4.8 V pack.
- Peak: 1.14 A boost input while running, 2.0 A for 0.2 s if the bolt stalls or is misaligned.
- Cold: at -10 C use 0.78 capacity and expect internal resistance to double; test aged cells, not fresh.


## A deadbolt is a pulse load with a tiny energy bill

The daily energy of a connected deadbolt is surprisingly small. Ten unlocks at 0.40 mAh each plus 3.2 mAh of standby and self-discharge give only about 7.2 mAh/day, or 0.035 Wh at 4.8 V. A 2 W panel can replace that energy in minutes when sun is available. The hard part is delivering 6 V at 0.8 A from a pack that may be cold and partly discharged, and doing so without resetting the radio or corrupting the position sensor.

The load has four phases: wake on BLE or keypad, authenticate and energize the boost, drive the motor through the lock or unlock stroke, then retract and return to sleep. The motor phase is short but determines the cell, the capacitor bank and the boost current limit. Firmware that holds the motor energized after the bolt reaches its end-stop wastes energy and heats the driver.


| Phase | Duration | Pack-side current | Energy per event | Design focus |
| --- | --- | --- | --- | --- |
| BLE advertising or keypad scan | Continuous, low duty | 0.02-0.05 mA average | Minor | Sleep current and wake filter |
| Authentication and boost pre-charge | 0.2-0.5 s | 0.15-0.30 A | 0.02 mAh | Inrush control |
| Motor stroke | 0.7-1.0 s | 1.1-1.2 A | 0.28 mAh | Cell impedance and boost rating |
| Position check and retract | 0.2-0.4 s | 0.3-0.8 A | 0.06 mAh | Current-based end-stop detection |
| Sleep return | Immediate | Below 0.05 mA | None | Turn off boost and LED |



## Sleep current and self-discharge dominate standby

A smart deadbolt cannot use a mechanical switch to disconnect the pack because it must listen for BLE, a keypad or a fingerprint sensor. The sleep budget therefore includes the MCU in stop mode, the radio wake receiver, the touch or keypad front end and leakage through the high-side motor switch. In the reference design the total is 0.030 mA. At 4.8 V that is 0.72 mAh/day, and pack self-discharge at 3 percent per month adds 2.5 mAh/day.

Measure the pack current with the motor driver disabled and the boost off. A board drawing 0.5 mA in sleep loses 12 mAh/day, which is more than a dozen unlocks. The usual culprits are a pull-up on a motor-driver enable pin, a leakage path through an unpowered BLE module's I/O protection diodes, or a voltage divider that is never switched. Put the divider on a MOSFET switch and sample it only when needed.


| Standby item | Current at 4.8 V | mAh/day | Fix if too high |
| --- | --- | --- | --- |
| MCU stop, RTC and wake | 0.012 mA | 0.29 | Use a low-leakage regulator and GPIO configuration |
| BLE or keypad front end | 0.010 mA | 0.24 | Duty-cycle scan; avoid back-powering |
| Motor driver and boost leakage | 0.008 mA | 0.19 | High-side switch and bleed resistor |
| Total measured sleep | 0.030 mA | 0.72 | Check over one hour |
| Pack self-discharge, 2.5 Ah | not a current | 2.50 | Use low-self-discharge cells |



## The motor pulse sets cell impedance

The lock motor is geared and only runs briefly, but its start current is several times the running current. A 6 V, 0.8 A running load is about 4.8 W. With a 4S pack near 4.8 V and an 88 percent boost efficiency, the pack current is about 1.14 A. A stub or misaligned bolt can raise the current to 2.0 A; the driver should limit this within 0.2-0.3 s before the cells are stressed or the boost overheats.

This is why cell internal resistance matters more than nameplate capacity. A low-self-discharge 2.5 Ah AA cell at 1.14 A is at roughly 0.46 C, which is a normal pulse. At -10 C, six-year-old cells or a poor contact can push the voltage below the boost's minimum input. Use welded tabs, a short harness and a 1,000-2,200 uF low-ESR capacitor at the boost input to supply the first few milliseconds of the motor start.


| Condition | Motor current at 6 V | Pack current at 4.8 V | Duration | Design response |
| --- | --- | --- | --- | --- |
| Normal unlock, 25 C | 0.8 A | 1.14 A | 0.9 s | Boost rated 2.5 A |
| Cold unlock, -10 C | 0.9 A | 1.45 A with losses | 1.0 s | Use cold-rated cells and 2,200 uF |
| Bolt misalignment | 1.2 A | 1.7 A | 0.3 s | Current limit and retry |
| Stall or obstruction | 1.5-2.0 A | 2.0 A peak | 0.2 s | Cut off and report jam |
| Two locks from one pack | Not recommended | 2.3 A | 0.9 s | Separate boost or larger pack |



## Voltage architecture: 4S NiMH feeding a 6 V boost

Four AA cells in series give 4.8 V nominal, 4.0 V near end of discharge and up to 5.8 V during warm full charge. Because the pack is below 6 V for most of its life, the motor needs a boost converter. This is an advantage for energy use: the boost can draw the pack down to 4.0 V while holding the motor at 6 V, so the lock does not slow as the battery discharges. It also means the boost must handle a 2.0 A input peak and a 6 V output fault.

A five-cell pack would let the motor run directly from 6 V, eliminating boost losses, but the charge voltage rises to about 7.25 V and the panel and charger must be designed for it. A 2S pack would require 5-6 A from the cells for the same motor pulse, which is not sensible for AA cells. For this product, 4S with a current-limited boost and a bulk capacitor is the practical compromise.


| Architecture | Pack voltage | Motor drive | Pack pulse current | Trade-off |
| --- | --- | --- | --- | --- |
| 2S2P AA, 5.0 Ah | 2.4 V | Boost to 6 V | About 5.2 A | High current and losses |
| 4S1P AA, 2.5 Ah | 4.8 V | Boost to 6 V | 1.14 A running | Boost required, low pack current |
| 5S1P AA, 2.5 Ah | 6.0 V | Direct or buck | 0.8 A | Higher charge voltage |
| 4S1P 18650 LSD, 3.4 Ah | 4.8 V | Boost to 6 V | 1.14 A | More capacity, sealed pack |
| 4S2P AA, 5.0 Ah | 4.8 V | Boost to 6 V | 1.14 A | Unnecessary size for most locks |



## Cold torque and charge inhibition

Cold affects a deadbolt in two ways: the cells lose capacity and internal resistance rises, while the grease in the gearbox becomes stiffer. A lock that consumes 0.8 A at 25 C may draw 0.9-1.0 A at -10 C before any cell sag. The voltage at the boost input therefore falls from both sides. Test the complete mechanical assembly in a cold chamber; a motor alone on a bench does not capture gearbox drag.

NiMH charging below 0 C is not safe without a specially qualified profile because oxygen recombination cannot keep up with charge current. Use a pack NTC bonded to a cell and stop charge below 0 C. The lock still unlocks from the pack, and solar charging resumes when the cell rises above 0 C. In a cold climate, mount the pack on the protected interior side of the door where possible; the exterior keypad can remain cold.


| Temperature | Capacity, new | Capacity, 2-year aged | Extra torque effect | Charge policy |
| --- | --- | --- | --- | --- |
| 25 C | 1.00 | 0.90 | Reference | Normal 0.25 C charge |
| 0 C | 0.90 | 0.81 | Slight grease drag | Inhibit below 0 C |
| -10 C | 0.78 | 0.70 | 10-20 percent higher current | Inhibit |
| -20 C | 0.65 | 0.58 | 25-35 percent higher; verify lock | Inhibit; state operating limit |



## Solar panel and door-side irradiance

A 2 W panel on a door frame rarely sees the rated power. The door may face north, sit under an overhang or be shaded by a porch roof for most of the day. The correct design method is to measure the panel's daily yield at the actual mounting position in the worst month, not to size from the nameplate. A 2 W panel might deliver 6-8 Wh on a clear day, 2-3 Wh in haze and 0.5-1 Wh in heavy overcast; the deadbolt needs only 0.04 Wh/day.

Because the energy margin is large, the panel's main purpose is to keep the pack near full charge through standby and self-discharge. That changes the design priority: low-light charging and shade tolerance matter more than peak power. A panel that charges at 0.05-0.1 A for several hours each day is sufficient. Keep the panel clean, tilt it out of the door shadow and route the cable so the door closer and hinge cannot pinch it.


| Door-side condition | 2 W panel daily yield | Daily load | Days to recover from 50 percent SoD |
| --- | --- | --- | --- |
| Clear south-facing, no shade | 6-8 Wh | 0.04 Wh | Less than one day |
| Hazy or thin cloud | 2-3 Wh | 0.04 Wh | One day |
| Heavy overcast | 0.5-1 Wh | 0.04 Wh | One to two days |
| Deep porch shade | 0.1-0.2 Wh | 0.04 Wh | Two to four days |
| No direct sun, bright ambient | 0.03-0.08 Wh | 0.04 Wh | Marginal; reduce standby or move panel |



## Ingress, cable routing and mechanical integration

The battery and electronics usually sit inside the interior escutcheon, while the solar panel is outside. The interconnect must pass through the door or frame without compromising fire rating, weather sealing or the lock's torque resistance. Use a protected channel, a grommet and a service loop; never run the cable through the latch pocket where the bolt can shear it. If the door is fire-rated, obtain the lock manufacturer's guidance before drilling.

The pack must be secured against vibration and dropping. A spot-welded 4S AA stick with a keyed connector and a foam pad is preferable to a loose carrier that can reverse a cell when the door slams. Keep the NTC on a cell body, keep the antenna clear of the metal escutcheon and keep the boost inductor away from the keypad or BLE antenna. The connector should be keyed and latched so a service technician cannot install the pack backwards.


| Integration point | Risk | Design measure | Verification |
| --- | --- | --- | --- |
| Door cable passage | Pinch, fire rating, water path | Grommet and service loop; no latch pocket | Door cycle and IP test |
| Pack retention | Cell reversal or tab fatigue | Welded pack, foam pad, keyed connector | Door slam and vibration |
| Antenna keep-out | Reduced BLE range | Antenna on exterior escutcheon, ground plane check | RSSI test at 10 m |
| NTC placement | False charge termination | Bonded to cell, not PCB | Chamber charge test |
| Boost inductor | Audible noise and EMI | Shielded part, fixed frequency, local input capacitor | EMC pre-scan |



## Daily ledger and design freeze

At ten unlocks per day, the 4S 2.5 Ah pack consumes about 7.2 mAh/day. Even with 30 unlocks and a 2 percent/month self-discharge assumption, the load is under 14 mAh/day. The pack's usable energy at -10 C and after two years is still roughly 1.6 Ah, so energy is not the limiting factor. The design is limited by pulse voltage, cold torque and the reliability of the charging path.

The freeze criteria should reflect that. Require a cold unlock with aged cells at 70 percent state of charge, a boost input above its minimum during a 2.0 A stall, a sleep current below 0.05 mA, no charging below 0 C and at least 200 days between charges in deep shade. If those meet, a 4S 2.5 Ah low-self-discharge pack is the correct choice; if not, improve the motor drive and cell impedance before adding capacity.


| Check | Target | Measured on | Action if failed |
| --- | --- | --- | --- |
| Sleep current | Below 0.05 mA at 4.8 V | Production sample | Find leakage or back-powering |
| Unlock energy | Below 0.6 mAh per event | Lock mechanism | Check end-stop timing |
| Cold unlock | Pass at -10 C, aged pack, 70 percent SoC | Complete lock | Lower gear ratio or use lower-resistance cell |
| Peak voltage | Boost input above 3.8 V at 2.0 A | Oscilloscope | Add input capacitor or reduce boost current |
| Solar recharge | Full charge in 2 days after 10 overcast days | Door-side panel | Move panel or reduce standby |
| Charge inhibit | Below 0 C, current under 1 mA | Pack NTC | Fix firmware or NTC bond |

## Syndication and live links

- Canonical Ueeshop article: https://weijiangpower.com/news/solar-smart-deadbolt-nimh-pack-sleep-current-motor-pulse-lock-events
- GitHub note: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH70-S18A.md
- Series index: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH70-INDEX.md
- LinkedIn company page: https://www.linkedin.com/company/weijiang-power
- Telegram channel: https://t.me/weijiangpower
- WhatsApp channel: https://whatsapp.com/channel/0029Vb9GVbiADTO7kZ926F3e

All currents, energies and runtimes are design values. Verify the actual sleep current, 6 V motor pulse, BLE wake energy, cold torque and local winter solar yield on the production lock before release.

