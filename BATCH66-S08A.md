# What a Solar Barrier Gate Demands from a NiMH Pack: Motor Inrush, Duty Cycle, Standby Controller, Loop Detector and Night Safety

**Series:** Solar Barrier Gate NiMH Power · S08A · A · Load profile and principles  
**Canonical:** https://weijiangpower.com/news/solar-barrier-gate-nimh-load-profile-motor-inrush-duty-cycle-standby-controller-loop-detector-night-safety  
**Publisher:** Weijiang Power (Huizhou Shenzhou Super Power Technology)  
**Scope:** NiMH cells and packs. Lithium is mentioned only as a boundary, not as a product claim.

A barrier gate spends most of its energy standing still. The arm moves for a few seconds per vehicle: an inrush of 8-12 A for half a second, a run at 1.5-3 A for two to four seconds, a short brake. Then the controller, the loop detector, the radio receiver and the safety photocells stay on until the next car. On a site with a hundred vehicles a day the standby load is larger than the motion load, and many designers do not notice until the first winter.

This is the load-profile paper of the solar barrier gate series. It separates the motion cycle, the standby electronics, the safety devices and the night beacon, puts a current, a duration and an energy on each, and closes with the daily Wh budget and the autonomy of a 20S NiMH string on a 150 W panel. The next two papers cover pack selection and the test and certification route.


## Key facts at a glance

Typical values for a 3-6 m vehicle barrier gate with a 24 V DC brushless gear motor, a 24 V controller, one loop detector, a photocell pair and an LED beacon, powered by a 24 V 20S NiMH string and a 100-200 W panel. Confirm against the actual drive and controller.

- Inrush is the peak that sizes the string: 8-12 A at 24 V for 0.3-0.6 s during acceleration, then 1.5-3 A for 1.5-4 s of run, plus a short brake pulse at the end of travel.
- One open-close cycle costs about 0.08-0.12 Wh: 24 V x 9 A x 0.5 s plus 24 V x 2.5 A x 2.5 s is 42 Ws for the opening, similar for closing, less 15-25% recovered by braking - so 0.10 Wh net for the pair.
- Standby is the silent majority: a controller board, radio receiver and display draw 20-50 mA at 24 V, 0.5-1.2 W, or 12-29 Wh a day - more than 100 vehicle cycles.
- A loop detector is a continuous load too: 20-60 mA at 12 V per channel, 0.24-0.72 W, and many sites have two loops: one at the entrance and one at the exit or the anti-tailgate position.
- Safety devices add up: a photocell pair at 25-50 mA and 12 V, a radar sensor at 1-2 W, and an LED beacon at 2-6 W when lit, are 1-8 Wh a day depending on the night mode.
- A 100-cycle site uses about 25-45 Wh a day: motion 10-12 Wh, standby 12-29 Wh, safety 2-6 Wh. That is 1.0-1.9 Ah a day from a 24 V pack.
- A 20S 12 Ah NiMH string carries 200 Wh usable: at 70% depth of discharge on 24 V that is 4-8 sunless days for the 100-cycle site, and it can deliver the 10 A inrush at 20 C with a 10S or 20S string of D or F cells.
- NiMH boundary: a site above about 300 cycles a day, a 6 m arm with a 12 A inrush, or a climate that needs charging below 0 C is a better fit for LiFePO4 or a mains supply; sealed NiMH fits the 20-150 cycle solar gate where safety, cost and cold discharge matter.


## A barrier gate is a motor load with a computer attached

A vehicle barrier gate has three electrical parts: a drive that converts 24 V DC into arm rotation through a brushless gear motor or a brushed DC motor with a worm gearbox; a controller that sequences the motor, reads the loops and the photocells, and talks to the access system; and the accessories - photocells, radar, loop detectors, beacon, push button, intercom. The battery feeds all three, and in a solar gate the pack is usually the only buffer between the panel and the motor.

The drive is a high-ratio gearbox, so the reflected inertia is small and the motor accelerates quickly, which is why the current jumps to two to three times the run value in the first half second. The controller limits the inrush with a current-limited drive or a soft start; a cheap controller does not, and the pack sees a 12 A step. On a 24 V 20S NiMH string with 10 Ah D cells the pack resistance is 20 x 8 mOhm plus interconnects, around 0.20 Ohm, so 12 A drops 2.4 V and the bus dips from 25 V to 22.6 V for the inrush.

The gate also has a duty cycle - how many cycles an hour and what fraction of an hour the motor runs - and that is a mechanical and thermal rating of the motor and gearbox. A NiMH pack handles the electrical part of a moderate duty cycle well because the pulses are short and the average is low, and it does not like a true continuous duty or a high ambient temperature. The table lists the blocks and where each one presses on the pack.


| Block | Typical value | When it draws | What it sets |
| --- | --- | --- | --- |
| Drive, acceleration | 8-12 A at 24 V | 0.3-0.6 s per move | pack resistance and fuse |
| Drive, run | 1.5-3 A at 24 V | 1.5-4 s per move | cycle energy |
| Drive, brake | reverse pulse, 2-5 A | 0.1-0.3 s | controller algorithm |
| Controller, receiver, display | 20-50 mA at 24 V | continuous | standby energy |
| Loop detector | 20-60 mA at 12 V | continuous | standby energy |
| Photocells and radar | 25-50 mA, 1-2 W | continuous | safety energy |
| Beacon, LED | 2-6 W | when the arm moves or at night | night energy |



## The motion cycle: inrush, run, brake, hold

An opening move starts with the brake releasing and the drive applying current to the motor against the arm weight and the gearbox friction. The current jumps to 8-12 A for 300-600 ms, falls to 1.5-3 A as the arm accelerates and the back-EMF builds, holds that level until the arm is near vertical, then the controller either cuts the drive and lets the mechanical brake stop the arm or applies a short reverse pulse for an electronic brake. The closing move is lighter - gravity helps - at 1.2-2.5 A.

The energy of one move is the integral of voltage times current: 24 V x 9 A x 0.5 s = 108 J for the acceleration, 24 V x 2.5 A x 2.5 s = 150 J for the run, 258 J or 0.072 Wh for the opening, and about 0.05-0.07 Wh for the closing. With a regenerative drive recovering 15-25% on the way down, the pair nets 0.08-0.12 Wh. At 100 cycles a day that is 8-12 Wh, or 0.33-0.5 Ah a day at 24 V, and at 300 cycles a day 24-36 Wh.

The inrush is a voltage-sag event, not an energy event. The controller's under-voltage lockout and the motor drive's current limit both react to the bus voltage during that half second, so a pack that is healthy at 26 V fully charged but at 21 V and 0 C in January will drop the bus below the lockout on the first move of the morning. The commissioning sheet should log the bus minimum during the inrush at end of discharge, not only the open-circuit voltage.


| Phase | Current at 24 V | Duration | Energy per move |
| --- | --- | --- | --- |
| Acceleration | 8-12 A | 0.3-0.6 s | 0.02-0.03 Wh |
| Run | 1.5-3 A | 1.5-4 s | 0.03-0.06 Wh |
| Brake pulse | 2-5 A | 0.1-0.3 s | 0.002-0.005 Wh |
| Opening total | - | 2-5 s | 0.06-0.08 Wh |
| Closing total | - | 2-4 s | 0.04-0.07 Wh |
| Open-close net, with regen | - | one cycle | 0.08-0.12 Wh |



## Standby load is the silent majority

Between vehicles the controller keeps its microcontroller, its radio receiver and usually a small display or LED indicators alive; the loop detector keeps driving the loop at 30-130 kHz and measuring the inductance shift; the access controller may be powered from the same 24 V bus. The sum is 20-50 mA at 24 V for the gate controller alone and 20-60 mA per loop detector channel at 12 V through a converter, or 0.5-1.5 W continuously.

Continuous power is what makes the daily energy budget large. 1 W over 24 hours is 24 Wh, which at 24 V is 1.0 Ah a day; over a sunless week that is 7 Ah, more than half of a 12 Ah string. A controller with a 60 mA quiescent draw and two loop detectors can consume 40 Wh a day before a single car arrives. Turn off the display backlight, move the radio receiver to a low-power listen mode, and use a loop detector with an automatic sensitivity reduce when no vehicle is present, and the standby drops by a third to a half.

The standby current is also temperature-dependent. The controller's relay coils draw more at cold; an LCD heater, if fitted, is 0.5-1 W; and the pack's self-discharge climbs with the temperature in a sunlit cabinet, although the panel usually covers it while the sun shines. The design rule is to measure the 24 h standby energy with the gate idle, at 20 C and at 0 C, because it is the line that decides whether a 100 W or a 200 W panel is needed.


| Standby element | Current | Power | Wh per day |
| --- | --- | --- | --- |
| Gate controller and MCU | 10-25 mA at 24 V | 0.24-0.6 W | 5.8-14.4 |
| Radio receiver, 433 MHz | 5-15 mA at 24 V | 0.12-0.36 W | 2.9-8.6 |
| Loop detector, one channel | 20-60 mA at 12 V | 0.24-0.72 W | 5.8-17.3 |
| LED display, dim | 5-20 mA at 24 V | 0.12-0.48 W | 2.9-11.5 |
| Photocell pair | 25-50 mA at 12 V | 0.3-0.6 W | 7.2-14.4 |
| Radar sensor | 40-80 mA at 12 V | 0.5-1.0 W | 12-24 |



## Safety devices: photocells, radar and the beacon

A barrier gate has two safety requirements: it must not close on a vehicle or a person, and it must warn before it moves. The photocell pair across the lane draws 25-50 mA at 12 V continuously and switches the controller input when the beam is broken. A microwave or radar sensor draws 0.5-1 W and detects movement in the closing zone. A flashing LED beacon, 2-6 W, runs while the arm is moving and sometimes all night as a warning light. Each of these is small, and together they are 10-30 Wh a day on a site where the beacon runs at night.

The photocell and radar supply is often taken from a 12 V rail derived from the 24 V pack. A linear regulator from 24 V to 12 V at 50 mA dissipates 0.6 W in heat; a small buck module at 85-90% saves most of that, but the module itself has a quiescent draw that matters on a standby load. The safest design puts the safety devices on the controller's switched rail: on at all times when the site is armed, off during service. A gate that is closed at night with no traffic can lower the beacon duty and keep the photocells on, because the photocells are the safety, not the warning.

The beacon is the one accessory whose energy can be controlled. A 5 W halogen beacon replaced by a 2 W LED flashing at 1 Hz with a 10% duty is a 200 mW average, 4.8 Wh a day if run 24 h. On a solar gate the beacon is usually powered only during movement and at dusk, not all night, and the motion energy for the beacon - 2 W for 6 s per cycle, 100 cycles - is only 0.33 Wh a day. The night-time always-on beacon is the design decision that decides whether the panel is 100 W or 200 W.


| Device | Duty | Power | Wh per day |
| --- | --- | --- | --- |
| Photocell pair | continuous | 0.3-0.6 W | 7.2-14.4 |
| Radar sensor | continuous | 0.5-1.0 W | 12-24.0 |
| LED beacon, during motion | 6 s x 100 cycles | 2-4 W | 0.3-0.7 |
| LED beacon, all night | 12 h at 10 % duty | 2-4 W | 2.4-4.8 |
| Warning voice or buzzer | 6 s x 100 cycles | 1-3 W | 0.2-0.5 |
| Status lamp | continuous | 0.1-0.3 W | 2.4-7.2 |



## Duty cycle, temperature and motor current

A barrier gate is rated for a duty cycle, commonly 30-50% for a mechanical gate and much lower for a fast one: a 1.5 s opening on a 6 m arm is a 0.5 Hz motion and the motor is not built to do it continuously. The electrical duty cycle of the pack is the same as the mechanical one: peak 10 A, average under 2 A, rest between cycles. That is a benign profile for a NiMH cell with 3-5C discharge capability as long as the pulses are short and the average does not overheat the string.

The temperature extremes do the real damage. At -20 C a NiMH cell keeps 65-75% of its capacity, its internal resistance roughly doubles, and the 10 A inrush sags the bus further; at the same time the motor gearbox grease stiffens and the arm is heavier to lift. The controller should be set to extend the acceleration ramp in cold weather, which lowers the inrush by 20-30% at the cost of a slower move. Charging is the harder limit: below 0 C the pack must not be charged, so a solar gate in a cold climate needs a charge lock-out with a pack thermistor and a panel charge current that is acceptable at 0-45 C, or a charge-allow heater.

At the hot end, a steel cabinet in the sun reaches 55-65 C and the pack sits behind a door panel at 45-55 C. Capacity is slightly higher when warm and calendar life is shorter; every 10 C above 20 C roughly halves the calendar life of the cell. A ventilated cabinet, a white or reflective door, and a pack mounted away from the drive heatsink are basic. The bus voltage also sags less at 45 C, so the inrush margin is set by the cold end, not the hot end.


| Condition | Capacity | Pack resistance | Inrush sag at 10 A | Action |
| --- | --- | --- | --- | --- |
| 25 C, full | 100 % | 1.0x | 2.0-2.4 V | none |
| 0 C, full | 85-90 % | 1.4x | 2.8-3.4 V | soft start recommended |
| -20 C, full | 65-75 % | 1.8-2.2x | 3.4-4.4 V | extend ramp, keep 30 % SOC |
| -20 C, 20 % SOC | 15-20 % | 2.5x | 4.5-5.5 V | below lockout risk |
| 45 C, full | 102 % | 0.9x | 1.8-2.2 V | derate life, ventilate |



## Voltage architectures: 12 V 10S and 24 V 20S

Small barrier gates with a 12 V brushed motor and a 3 m arm run a 10S NiMH string, 12 V nominal, 10-13.5 V at full charge. The inrush is 10-15 A at 12 V for a 0.3 kW drive; the string resistance of 10 D cells at 8 mOhm is 0.08-0.12 Ohm, so the sag is similar in volts to the 20S string. The advantage of 12 V is that the controller, loop detectors, photocells and radio all run directly from the bus; the disadvantage is twice the current for the same power and larger cables.

The 24 V 20S string is the mainstream for 4-6 m arms and 0.4-0.8 kW drives. The controller is a 24 V unit, the safety devices run through 12 V regulators, and the pack is 20 cells of D or F format. The cells are matched in capacity to within 2-3% and each cell is connected through nickel strip rated for 15-20 A on the series path. A 20S string has 20 chances of a weak cell, and one weak cell limits the whole string; cell grading and a voltage-monitored BMS-or-supervisory board is not an optional extra on a 20S NiMH string in a solar gate.

There is also a 48 V option in large sites: 40S NiMH, 48 V, for a 1 kW drive. At that point the pack has 40 cells and 480 Wh and the string management problem is real; sealed NiMH is still used in some industrial markets but LiFePO4 with an integrated BMS dominates. A NiMH supplier is honest about this: the sweet spot for NiMH in solar gates is 12 V and 24 V, 150-350 Wh, 20-150 cycles a day, with a panel of 100-200 W.


| Architecture | Cells | Voltage range | Typical pack | Typical gate |
| --- | --- | --- | --- | --- |
| 12 V 10S | 10 x D 10 Ah | 10.0-13.5 V | 120 Wh | 3 m arm, 0.3 kW |
| 12 V 10S F | 10 x F 12 Ah | 10.0-13.5 V | 144 Wh | 3-4 m arm, 0.4 kW |
| 24 V 20S D | 20 x D 10 Ah | 20.0-27.0 V | 240 Wh | 4-5 m arm, 0.5 kW |
| 24 V 20S F | 20 x F 12 Ah | 20.0-27.0 V | 288 Wh | 5-6 m arm, 0.7 kW |
| 48 V 40S | 40 x F 12 Ah | 40-54 V | 576 Wh | 6 m arm, 1 kW, boundary |



## Daily energy budget and the autonomy table

For a mid-size site - 24 V, 4 m arm, 100 cycles a day, one loop detector, a photocell pair, a radar and a beacon lit during motion - the motion is 8-12 Wh, the controller and receiver 9-23 Wh, the loop 6-17 Wh, the photocell and radar 3-10 Wh and the beacon 0.3-0.7 Wh. The total is 25-45 Wh a day, 1.0-1.9 Ah a day at 24 V. A quiet site with 30 cycles and no radar sits at 15-25 Wh; a busy site with 300 cycles and an all-night beacon reaches 45-70 Wh.

On the supply side a 150 W panel at a fixed tilt produces roughly 500-600 Wh a day in June and 120-200 Wh in December in a temperate latitude, so the December surplus over a 35 Wh load is thin and the pack must carry the difference through a run of dark days. A 24 V 20S 12 Ah NiMH string stores 288 Wh and gives 200 Wh usable at 70% depth of discharge, which is 4-8 days for the 100-cycle site and 2-4 days for the busy one. A 100 W panel halves the December harvest and pushes the site into an active load-management design: beacon off at night, radar duty-cycled, display off.

Two observations decide whether the solar design is real. The first is the no-load standby measurement over 24 h at the site temperature - if it exceeds the December harvest, no pack size saves the site. The second is the end-of-discharge inrush test: set the pack at 20% state of charge at 0 C and command an opening; if the bus falls below the controller lockout, the design needs a larger pack, a different cell, or a soft start. The sizing table in the selection paper uses these numbers directly.


| Site scenario | Motion Wh/day | Standby and safety Wh/day | Total Wh/day | At 24 V |
| --- | --- | --- | --- | --- |
| Quiet, 30 cycles, photocells only | 2.4-3.6 | 12-20 | 15-25 | 0.6-1.0 Ah |
| Mid, 100 cycles, loop, radar, beacon moving | 8-12 | 16-33 | 25-45 | 1.0-1.9 Ah |
| Busy, 300 cycles, all accessories | 24-36 | 20-38 | 45-70 | 1.9-2.9 Ah |
| Night beacon always on | +0.3-0.7 | +2.4-4.8 | +2.7-5.5 | +0.1-0.2 Ah |
| Cold morning, -20 C, 20 % SOC | inrush sag +50 % | unchanged | limit check | lockout risk |



## Duty class and the NiMH boundary

Sealed NiMH at 24 V and 12 Ah has three real advantages on a solar gate: it delivers the 10 A inrush without a heater and down to -20 C, it will not enter thermal runaway from a shorted cell in the way a lithium pack can, and it is a mature, low-cost industrial cell that can be replaced cell by cell in the field. Those are the reasons solar boom gates, construction-site barriers and temporary campus gates use NiMH packs, and they are the applications this series is written for.

The boundary is a duty boundary. Above about 300 cycles a day, a 6 m arm with a 12 A inrush, a 1 kW drive, a 48 V bus, or a requirement to charge at -10 C, the arithmetic favours LiFePO4: half the weight, a BMS that reports state of charge to the access system, and a charge window that can be extended with a heater. A NiMH pack of 20S 12 Ah weighs about 20 kg, while a LiFePO4 of the same 288 Wh weighs about 3-4 kg and costs more. The honest recommendation is to use NiMH where the daily duty is moderate, the climate is cold, safety in a public place is the priority, and the gate is a solar retrofit where the existing 24 V controller must not change.

What Weijiang supplies for solar barrier gates is a 10S or 20S string of D or F cells, capacity-matched within 2-3%, spot-welded with 0.2 x 10 mm nickel strip, fitted with a 10 kOhm NTC per string, a 30 A automotive blade fuse and a thermal cutout at 72-77 C, in a hard plastic carrier or a heat-shrink sleeve with the customer's SB50 or Anderson connector. Samples in 7-15 days, production in 15-25 days, standard cells with no strict MOQ.


| Criterion | Sealed NiMH | LiFePO4 | Call |
| --- | --- | --- | --- |
| Inrush at -20 C | delivers 10 A, sag 15-18 % | BMS may trip at -20 C | NiMH |
| Charge below 0 C | not allowed | not allowed without heater | both need lock-out |
| 20S / 48 V | 20-40 cells, bulky | BMS integrated | LiFePO4 above 24 V |
| Safety in public | no thermal runaway | BMS protected | NiMH |
| Weight, 288 Wh | about 20 kg | 3-4 kg | LiFePO4 for pole top |
| Cost, 288 Wh | lower | higher | NiMH |
| Daily duty > 300 cycles | life margin thin | preferred | LiFePO4 |

## Syndication and live links

- Canonical Ueeshop article: https://weijiangpower.com/news/solar-barrier-gate-nimh-load-profile-motor-inrush-duty-cycle-standby-controller-loop-detector-night-safety
- GitHub note: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH66-S08A.md
- Series index: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH66-INDEX.md
- LinkedIn company page: https://www.linkedin.com/company/weijiang-power
- Facebook brand page: https://www.facebook.com/profile.php?id=61593945272969
- WhatsApp channel: https://whatsapp.com/channel/0029Vb9GVbiADTO7kZ926F3e

All currents, energies and runtimes are design values. Verify the actual motor inrush, gate travel time, loop-detector current and local winter solar yield before production.

