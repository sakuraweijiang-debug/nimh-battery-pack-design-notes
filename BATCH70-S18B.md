# Selecting NiMH Cells for a Solar Smart Deadbolt: 4S AA, Low Self-Discharge and Cold Torque

**Series:** Solar Smart Deadbolt NiMH Power · S18B · B · Selection and design  
**Canonical:** https://weijiangpower.com/news/solar-smart-deadbolt-nimh-cells-4s-aa-low-self-discharge-cold-torque  
**Publisher:** Weijiang Power (Huizhou Shenzhou Super Power Technology)  
**Scope:** NiMH cells and packs. Lithium is mentioned only as a boundary, not as a product claim.

Smart deadbolts are sold on convenience, so a six-month battery replacement becomes a complaint and a winter lockout becomes a return. Solar charging helps, but only if the cells accept a small daily charge, retain it for weeks and deliver a cold motor pulse without collapsing. Nickel-metal hydride cells fit this role when the pack is designed around low self-discharge and low impedance rather than headline capacity.

This paper compares the practical options for a 6 V motor lock: 4S and 5S AA packs, low-self-discharge versus conventional cells, and the option of a sealed 18650 NiMH pack. It then sets out charge control, mechanical integration and supplier evidence for a design review.


## Key facts at a glance

Reference requirements for a solar smart deadbolt; all values are design targets to be confirmed with the lock mechanism and cell supplier.

- Motor rail: 6 V, 0.8 A running for 0.9 s, 2.0 A stall limit for 0.2 s.
- Sleep target: below 0.05 mA at the 4.8 V pack; standby energy is dominated by self-discharge.
- Candidate: 4S1P AA low-self-discharge, 4.8 V, 2.5 Ah, 12 Wh, boost to 6 V.
- Alternative: 5S1P AA, 6.0 V, 2.5 Ah, direct motor drive; charger needs about 7.25 V.
- Low-self-discharge cells: about 3 percent/month at 20-25 C, versus 15-20 percent/month for conventional cells.
- Use a matched pack, welded tabs, bonded NTC and charge inhibition below 0 C.
- Solar panel: 2 W at the door, with actual daily yield measured in December, not nameplate.
- Ask for IEC 62133-1, UN 3496, storage-loss, cold-discharge and cycle-life evidence for the exact cell.


## Translate lock behavior into cell requirements

The lock specification has to be written in electrical terms: sleep current, daily energy, motor pulse, stall current, operating temperature and expected mechanical life. For the reference deadbolt, sleep is below 0.05 mA, daily energy is about 0.04 Wh, the motor pulse is 1.14 A from the pack and a stall can reach 2.0 A for 0.2 s. The cell must supply that pulse at -10 C after two years while retaining at least 70 percent state of charge.

The mechanical life matters too. A deadbolt may be cycled 20-30 times per day in a busy home and 100,000 cycles in a qualification test. The cell is not deeply cycled, but the pack tabs, welds and connector see thermal and vibration stress every day. A supplier that can deliver matched low-self-discharge cells consistently is more valuable than one that offers an extra 200 mAh with poor lot control.


| Requirement | Target | Selection consequence | Test method |
| --- | --- | --- | --- |
| Sleep current | Below 0.05 mA | Low-leakage cells and board | Pack current over 1 h |
| Motor pulse | 1.14 A running, 2.0 A stall | Low internal resistance AA | Cold pulse waveform |
| Daily energy | About 0.04 Wh | Solar recharge, not large capacity | 10 unlocks plus 24 h standby |
| Cold operation | -10 C unlock | Low-temperature voltage, NTC | Chamber with complete lock |
| Mechanical life | 100,000 cycles | Welded pack and strain relief | Cycle test on lock |



## 4S versus 5S: boost or direct drive

A 4S pack is the most common choice because four AA cells give 4.8 V nominal and the motor can be driven through a boost converter. The boost holds 6 V as the pack falls, so the bolt speed stays consistent. It also adds a switching stage, an inductor and a bulk capacitor; those components must be rated for a 2.0 A input peak and must not generate noise that disturbs the BLE antenna or keypad.

A 5S pack reaches 6.0 V nominal and can drive the motor through a small buck or direct PWM. This removes the boost losses and makes the motor rail simpler, but the charger has to reach about 7.25 V and the panel cable carries the higher voltage. At -10 C a five-cell pack has one more cell that can sag. The choice is close for a 6 V motor; for a 3 V motor the count would change completely. Decide with measured motor speed and torque at end of discharge, not by nominal voltage alone.


| Pack | Nominal | Motor path | Charger output | Cold pulse advantage | Decision |
| --- | --- | --- | --- | --- | --- |
| 4S1P AA 2.5 Ah | 4.8 V | Boost to 6 V | 5.6-5.8 V | Good with low-impedance cells | Preferred for this lock |
| 5S1P AA 2.5 Ah | 6.0 V | Buck or direct PWM | 7.0-7.25 V | One more cell to sag | Alternative if boost EMI is difficult |
| 4S1P 18650 3.4 Ah | 4.8 V | Boost to 6 V | 5.6-5.8 V | Lower pack resistance | Sealed premium model |
| 2S2P AA 5.0 Ah | 2.4 V | Boost to 6 V | 2.8-2.9 V | Pack current above 5 A | Reject for this motor |



## Low-self-discharge cells and capacity matching

In a solar deadbolt, the panel may be shaded for days and the lock may sit idle. A conventional NiMH cell that loses 15-20 percent per month on a 2.5 Ah pack will lose 12.5-16.7 mAh/day, several times the actual unlock load. A low-self-discharge cell at 2-3 percent per month loses 1.7-2.5 mAh/day. This is the single largest selection decision, larger than the difference between 2.3 Ah and 2.6 Ah rated cells.

Matched cells are important because the pack is only as strong as the weakest cell in series. Ask the pack maker for cells from one production lot, sorted within 2-3 percent capacity and similar internal resistance. If four cells are assembled from mixed lots, the weakest cell can be driven into reversal on a cold motor pulse. A pack-level test of one sample per lot is not enough; inspect open-circuit voltage and AC resistance on every production pack.


| Cell type | Self-discharge at 25 C | Lost capacity per day on 2.5 Ah | Cycle life at 50 percent DoD | Fit |
| --- | --- | --- | --- | --- |
| Conventional 2.5 Ah AA | 15-20 percent/month | 12.5-16.7 mAh | 300-500 cycles | Poor for standby |
| LSD 2.3 Ah AA | 2-3 percent/month | 1.5-2.3 mAh | 500-800 cycles | Good |
| LSD 2.5 Ah AA | 2-3 percent/month | 1.7-2.5 mAh | 500-800 cycles | Preferred |
| LSD 18650 3.4 Ah | 2-3 percent/month | 2.3-3.4 mAh | 500-800 cycles | Good for sealed pack |
| Aged LSD pack | 3-4 percent/month | Plus capacity fade | About 80 percent after 300 cycles | Use margin in design |



## Internal resistance, pulse voltage and contact design

Cell impedance is not printed on the wrap and is rarely a headline number, but it decides whether the lock works at -10 C. A 2.5 Ah AA cell at 1.14 A is at 0.46 C; a good cell might show 30-50 mOhm at 25 C and 70-100 mOhm at -10 C. Four cells add 0.28-0.40 V of sag, plus tab, harness and connector resistance. If the boost input is already at 4.0 V near end of discharge, the pulse can push it close to 3.6 V.

Keep the high-current loop short. Use welded nickel tabs, 20-22 AWG wire for the pack-to-PCB run, a connector rated for at least 3 A and a 1,000-2,200 uF low-ESR capacitor at the boost input. Do not route the motor current through a thin ground return shared with the MCU. Star-ground the motor, MCU and radio returns at the boost input; measure the voltage at the boost pins, not at the pack terminals, when judging converter margin.


| Source of resistance | Typical value at 25 C | At -10 C | Mitigation |
| --- | --- | --- | --- |
| Four AA cells | 120-200 mOhm | 280-400 mOhm | Low-impedance LSD cells |
| Tabs and welds | 20-40 mOhm | 25-50 mOhm | Four-point weld, quality inspection |
| Harness and connector | 30-80 mOhm | 30-90 mOhm | Short 20-22 AWG, 3 A connector |
| Sense or protection FET | 10-30 mOhm | 15-40 mOhm | Choose low Rds(on) parts |
| Bulk capacitor | Supplies first 1-5 ms | Higher ESR | Low-ESR 1,000-2,200 uF at boost input |



## Charge control from a shaded panel

A 2 W panel at a door produces a few milliamps to a few hundred milliamps, so the charger must work at very low input current. A buck MPPT dedicated to NiMH can extract useful energy from a 6 V panel, charge at up to 0.5 A and terminate on -dV or dT/dt. Because the panel is small, a fixed 0.25 C charge rate is not guaranteed; the controller should accept whatever current is available and count charge time rather than assume a constant current.

The temperature window is critical. Inhibit charge below 0 C, pause above 45 C and bond the NTC to a cell. When the lock is unlocked, pause charging if the input current plus motor pulse would overload the panel or cause the pack voltage to dip; the energy lost during a 1 s unlock is negligible. Use a charge LED or app status that reports charging rather than making a simple voltage-based guess, which is often wrong under load.


| Charger parameter | Recommended | Reason | Verification |
| --- | --- | --- | --- |
| Input | 6 V nominal, 2 W panel | Low-light start | Panel simulator sweep |
| Charge current | Up to 0.5 A, 0.2 C | Gentle for AA | Measure over 24 h |
| Termination | -dV, dT/dt, timer | NiMH full-charge detection | Charge and overcharge test |
| Temperature | 0-45 C, cell NTC | Safety | Chamber sweep |
| Pause on motor pulse | During unlock | Avoid input droop | Oscilloscope on pack and panel |



## Mechanical pack and enclosure

The battery pack lives in a confined metal escutcheon and may be serviced by a homeowner. It should be a welded 4S stick with a keyed latch, a pull tab and a label showing polarity. A loose four-cell carrier is tempting for field replacement but has higher contact resistance and can reverse a cell. If replaceable AA cells are a marketing requirement, use a carrier with gold-plated contacts and verify a 2.0 A pulse after 50 insertion cycles.

The enclosure must protect the pack from door vibration, rain and condensation. A gasketed battery bay on the interior escutcheon is appropriate; the exterior keypad should be sealed to IP65 or better. Keep the pack away from the motor and boost inductor, and leave a thermal path so the NTC sees cell temperature rather than heat from the driver. A pack that reaches 55 C in direct summer sun will trigger charge pause and may age prematurely.


| Design item | Option A: welded pack | Option B: user-replaceable carrier | Recommendation |
| --- | --- | --- | --- |
| Contact resistance | Low | Higher, degrades with cycling | Welded pack for reliability |
| Field service | Swap pack with connector | Replace four AA cells | Welded pack or premium carrier |
| Cell reversal risk | Low with keyed pack | Higher if user mixes cells | Add reverse-polarity protection |
| Vibration | Excellent | Good if latched | Foam support |
| Cost | Moderate | Low | Welded pack for OEM, carrier for retail |



## Supplier qualification and incoming checks

A cell supplier should provide the exact model number, capacity at 0.2 C and 1 C, self-discharge after 28 and 90 days, a capacity-versus-temperature curve at 0.5 C, AC impedance, IEC 62133-1 and UN 3496 documentation. The datasheet must be for the cell being quoted, not a similar family. Low-self-discharge claims should come with a test method and sample size.

Incoming inspection can be simple: open-circuit voltage within a narrow band, AC resistance on every cell, a 0.2 C capacity check on a sample and a 30-day storage check on two cells per lot. For a solar lock, also run a pack pulse test at -10 C from 50 percent state of charge on one pack per lot. Record the results by lot; if a later field issue appears, the lot trace is what makes a recall or containment possible.


| Incoming check | Sample | Acceptance | Frequency |
| --- | --- | --- | --- |
| Open-circuit voltage | All cells | Within 10 mV of lot mean | Each lot |
| AC impedance | All cells | Within supplier band; matched in sets of four | Each lot |
| 0.2 C capacity | 5 cells | At least 95 percent of rated | Each lot |
| Storage loss | 2 cells, 30 days, 25 C | No more than 5 percent | Each lot or quarterly |
| Cold pulse | 1 pack, -10 C, 50 percent SoC | Boost input stays above 3.8 V | Each lot |



## Selection decision and design freeze

For a 6 V motor smart deadbolt, the preferred pack is 4S1P AA low-self-discharge at 2.5 Ah, with welded tabs, a keyed connector, a bonded NTC and a boost rated for a 2.0 A input pulse. The 2.5 Ah capacity is already more than the energy budget requires; it is selected because it is a common low-self-discharge AA size with good impedance and supply. A sealed 4S 18650 NiMH pack at 3.4 Ah is a reasonable premium option if the lock body can accommodate it.

The freeze gate is a cold pulse on an aged pack, not a room-temperature capacity check. Require at least 20 unlocks at -10 C from 60 percent state of charge without a reset, a boost input above 3.8 V at peak, and no charge current below 0 C. If either fails, change the cell impedance, the motor gearing or the input capacitor before approving the design.


| Criterion | 4S AA 2.5 Ah | 5S AA 2.5 Ah | 4S 18650 3.4 Ah | Decision |
| --- | --- | --- | --- | --- |
| Cold pulse at 1.14 A | Good with LSD cell | One extra cell to sag | Best | 4S AA or 18650 |
| Motor drive | Boost | Direct or buck | Boost | 4S AA |
| Field service | Easy AA pack | Easy AA pack | Sealed | 4S AA |
| Charge voltage | 5.8 V | 7.25 V | 5.8 V | 4S AA |
| Recommendation | Preferred | Alternative | Premium sealed | 4S1P LSD AA |

## Syndication and live links

- Canonical Ueeshop article: https://weijiangpower.com/news/solar-smart-deadbolt-nimh-cells-4s-aa-low-self-discharge-cold-torque
- GitHub note: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH70-S18B.md
- Series index: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH70-INDEX.md
- LinkedIn company page: https://www.linkedin.com/company/weijiang-power
- Telegram channel: https://t.me/weijiangpower
- WhatsApp channel: https://whatsapp.com/channel/0029Vb9GVbiADTO7kZ926F3e

All currents, energies and runtimes are design values. Verify the actual sleep current, 6 V motor pulse, BLE wake energy, cold torque and local winter solar yield on the production lock before release.

