# Selecting and Sizing NiMH Packs for Solar Motion Security Lights: 3S 3.6 V, 4S 4.8 V, 6 V 4xAA, Pulse Current, Cold Charging and Panel Budget

**Series:** Solar Motion Security Light NiMH Power · S05B · B · Selection and design  
**Canonical:** https://weijiangpower.com/news/selecting-sizing-nimh-packs-solar-motion-security-lights-3s-4s-6v-4xaa-pulse-current-cold-charging-panel-budget  
**Publisher:** Weijiang Power (Huizhou Shenzhou Super Power Technology)  
**Scope:** NiMH cells and packs. Lithium is mentioned only as a boundary, not as a product claim.

Sizing a solar motion light pack starts with the boost converter, not with the battery catalogue. The LED sets the output power, the driver efficiency sets the pack current, the pack resistance sets the voltage sag, and the dim schedule sets the daily energy. Only then does the cell count and capacity follow.

This is the selection and sizing paper in the solar motion security light series. It compares the three architectures that dominate the market — 3S 3.6 V from three AA or AAA cells, 4S 4.8 V from four AA cells, and the 6 V 4×AA cassette used by many legacy fixtures — and gives a worked example for a 15 W floodlight with a 10% dim mode.


## Key facts at a glance

The values below are design centres for 5–20 W solar floodlights with a boost driver, a PIR and a 5–20 W panel. Arithmetic examples are marked illustrative; confirm the actual driver efficiency, LED forward voltage and cell datasheet before release.

- Three architectures dominate: 3S 3.6 V (three AA/AAA), 4S 4.8 V (four AA) and the 6 V 4×AA cassette; the first two are the same cell count in different formats, the third is a legacy 4-cell format with a 6 V label.
- Current scales inversely with voltage: a 15 W LED at 88% efficiency draws 4.7 A from 3.6 V and 3.5 A from 4.8 V, so 4S halves the resistive loss for the same pack resistance.
- Resistance decides the burst: a 3S pack of 2 Ah AA cells is 75–120 mΩ; a 4.7 A burst drops 0.35–0.56 V, which is the difference between a bright trigger and a dropout.
- Capacity follows the dim schedule: 10% dim for 5 hours at 15 W is 7.5 Wh, which is more than the whole usable energy of a 3S 2.5 Ah pack.
- 70% depth of discharge is the practical limit: a 3S 5 Ah pack stores 18 Wh and delivers about 12.6 Wh before the low-voltage cut-off, which is 1.3 days at 9.5 Wh/day.
- Charge acceptance caps the panel: 0.15C on a 5 Ah pack is 0.75 A, or 2.7 W at 3.6 V; a 15 W panel cannot be fully absorbed unless the controller runs the load direct.
- Cold charging is forbidden below 0°C: the negative-delta-V termination is unreliable when the cell is cold, and overcharge at low temperature can vent the cell.
- 4S is the safer cold-climate choice: at the same power it needs 25% less current, so the doubled cold resistance produces a similar absolute sag to a warm 3S pack.


## Step one: convert LED watts into pack amps

The LED array is specified in watts and lumens, but the pack sees amps. The conversion chain is: LED electrical power, driver efficiency, pack voltage at the moment of the burst. A 15 W array at 88% efficiency needs 17.0 W; at 3.6 V that is 4.7 A, at 3.0 V it is 5.7 A, and at 4.8 V it is 3.5 A.

Use the worst-case voltage, not the nominal. A 3S pack at the end of a dim night may be at 3.1–3.2 V per pack, and the burst then draws 5.3–5.5 A. If the driver has a fixed input current limit, the light simply dims; if it has an undervoltage lockout at 2.9 V, it may drop out. The specification should state the minimum voltage at which full output is guaranteed.

The driver's efficiency is not constant. At 10% load a boost converter may be 75–80% efficient, at full load 88–92%, and at 1% load 60%. The dim mode therefore draws more input power per lumen than the burst, which is why dim efficiency belongs in the energy budget.


| LED array | LED voltage | LED current | Boost input at 3.6 V | Boost input at 4.8 V |
| --- | --- | --- | --- | --- |
| 6 W | 18 V | 0.33 A | 1.9 A | 1.4 A |
| 10 W | 24 V | 0.42 A | 3.2 A | 2.4 A |
| 15 W | 30 V | 0.50 A | 4.7 A | 3.5 A |
| 20 W | 30 V | 0.67 A | 6.3 A | 4.7 A |
| 30 W | 36 V | 0.83 A | 9.5 A | 7.1 A |



## Step two: choose the architecture, then the cell format

3S 3.6 V is the default for three-cell products. It uses three 1.2 V cells in series, charges from a 5–6 V panel through a buck or linear controller, and works with a boost driver that has a 2.7–3.0 V input range. Its weakness is current: every watt costs 1.33 A at 3.6 V.

4S 4.8 V uses four cells and reduces the current by 25%. It also moves the pack's minimum voltage up: at 1.0 V/cell the pack is 4.0 V, which gives the boost driver far more headroom at the end of a dim night. The cost is a fourth cell, a 6.0–7.0 V charge window, and the need for a balancer if the cells are not matched.

The 6 V 4×AA cassette is a mechanical standard, not an electrical one. Four AA cells in series are 4.8 V nominal, 5.8–6.0 V at full charge, and the '6 V' label comes from the historical 1.5 V alkaline expectation. A NiMH cassette in a fixture designed for alkaline cells will be undercharged by a charger that expects 6 V, and over-discharged by a cut-off set for 4.5 V. Check the charger, not the label.


| Architecture | Nominal | Full charge | Cut-off at 1.0 V/cell | 15 W burst current | Best use |
| --- | --- | --- | --- | --- | --- |
| 3S AAA | 3.6 V | 4.35 V | 3.0 V | 4.7 A | 3–8 W path and wall lights |
| 3S AA | 3.6 V | 4.35 V | 3.0 V | 4.7 A | 8–15 W, replaceable cassette |
| 4S AA | 4.8 V | 5.8 V | 4.0 V | 3.5 A | 10–20 W, cold climate |
| 6 V 4×AA | 4.8 V | 5.8 V | 4.0 V | 3.5 A | Legacy fixtures |
| 5S AA | 6.0 V | 7.25 V | 5.0 V | 2.8 A | 20 W with 6 V driver |
| 2S 18650 NiMH | 2.4 V | 2.9 V | 2.0 V | 7.1 A | Rare, high current |



## Step three: capacity from the daily energy and the autonomy target

Capacity is set by daily energy, depth of discharge and the number of cloudy days the product must ride through. The equation is: usable energy = daily energy × autonomy days; nameplate energy = usable / 0.7; capacity = nameplate / pack voltage. For 9.5 Wh/day and 1.5 days, usable is 14.3 Wh, nameplate is 20.4 Wh, and a 3S pack needs 5.7 Ah, which rounds to 6 Ah.

The 70% depth-of-discharge limit is not arbitrary. A NiMH pack cycled to 100% depth every night loses capacity faster, and the low-voltage cut-off at 1.0 V/cell is already conservative; going below 0.95 V/cell risks cell reversal in a series string that is not perfectly balanced. A 70% limit also leaves headroom for the cold-capacity loss.

Self-discharge is the third term. A standard NiMH cell loses 2–3% per month, a low-self-discharge cell 0.5–1% per month. For a product that may sit in a warehouse for six months, that is 12–18% versus 3–6% of capacity, which is the difference between a one-day and a two-day autonomy margin.


| Daily load | Autonomy | Usable needed | Nameplate at 70% DoD | 3S capacity | 4S capacity |
| --- | --- | --- | --- | --- | --- |
| 5 Wh | 1 day | 5.0 Wh | 7.1 Wh | 2.0 Ah | 1.5 Ah |
| 9.5 Wh | 1.5 days | 14.3 Wh | 20.4 Wh | 5.7 Ah | 4.3 Ah |
| 9.5 Wh | 2 days | 19.0 Wh | 27.1 Wh | 7.5 Ah | 5.6 Ah |
| 15 Wh | 2 days | 30.0 Wh | 42.9 Wh | 11.9 Ah | 8.9 Ah |
| 21 Wh | 1.5 days | 31.5 Wh | 45.0 Wh | 12.5 Ah | 9.4 Ah |



## Step four: pulse resistance and the voltage-sag check

The sag check is separate from the energy check. Pack resistance is the sum of cell resistance, tab and weld resistance, connector resistance and PCB trace resistance. A 3S pack of 2 Ah AA cells at 25–40 mΩ per cell is 75–120 mΩ; a 4S pack of the same cells is 100–160 mΩ but carries 25% less current, so the absolute sag is similar.

At 4.7 A, 100 mΩ gives 0.47 V. Starting from 3.6 V the driver sees 3.13 V, which is acceptable if the lockout is 2.9 V. Starting from 3.2 V it sees 2.73 V, which is below the lockout; the light drops out at the end of the night. A 4S pack starting from 4.2 V sees 3.85 V at 3.5 A, and even at 4.0 V it sees 3.65 V, so it holds full output much longer.

The PTC is part of the resistance and part of the protection. A 5 A hold PTC has 30–80 mΩ, and its hold current derates to about 60% at 60°C. In a hot enclosure a 4.7 A burst may sit above the derated hold current and trip after 2–5 seconds, which looks like a flicker fault. Select the PTC for the hot hold current, not the 25°C rating.


| Pack | Cell resistance | Pack resistance | Sag at 4.7 A | Driver input from 3.6 V | Verdict |
| --- | --- | --- | --- | --- | --- |
| 3S 1 Ah AAA | 60–90 mΩ | 180–270 mΩ | 0.85–1.27 V | 2.33–2.75 V | Dropout |
| 3S 2 Ah AA | 25–40 mΩ | 75–120 mΩ | 0.35–0.56 V | 3.04–3.25 V | Marginal |
| 3S 2.5 Ah AA | 20–30 mΩ | 60–90 mΩ | 0.28–0.42 V | 3.18–3.32 V | Acceptable |
| 3S 5 Ah AA | 15–22 mΩ | 45–66 mΩ | 0.21–0.31 V | 3.29–3.39 V | Good |
| 4S 2 Ah AA | 25–40 mΩ | 100–160 mΩ | 0.35–0.56 V (3.5 A) | 3.64–3.85 V | Good |
| 4S 4 Ah AA | 15–22 mΩ | 60–88 mΩ | 0.21–0.31 V (3.5 A) | 3.79–3.89 V | Best |



## Step five: charge path, panel voltage and charge acceptance

The charge controller must match the panel's maximum power voltage to the pack's charge window. A 3S pack needs 4.2–4.5 V absorption and 4.05–4.15 V float; a 4S pack needs 5.6–6.0 V absorption and 5.4–5.5 V float. A '12 V' panel with a 17–18 V open-circuit voltage needs a buck converter, and a 6 V panel with a 7–9 V open-circuit voltage can feed a 4S pack through a linear controller at low current.

Charge acceptance is the real limit. At 0.1C a 5 Ah pack takes 0.5 A; at 0.15C it takes 0.75 A. A 15 W panel at 4.2 V can deliver 3.5 A, five times more than the pack accepts. The controller must limit current to the cell datasheet value, and the surplus panel capacity is only useful if the controller can run the LED directly during daylight, which most simple solar light controllers cannot.

Temperature derating applies to charge as well as discharge. Above 45°C the charge current should be reduced to 0.05C, and below 0°C charging should be inhibited. A controller that measures pack temperature with an NTC and a panel current with a shunt can implement both without a full BMS.


| Pack | Absorption | Float | Max charge at 0.15C | Panel MPP needed | Controller |
| --- | --- | --- | --- | --- | --- |
| 3S 2 Ah | 4.35 V | 4.10 V | 0.30 A | 5.5 V / 5 W | Linear or buck |
| 3S 5 Ah | 4.35 V | 4.10 V | 0.75 A | 5.5 V / 10 W | Buck with current limit |
| 4S 2 Ah | 5.80 V | 5.45 V | 0.30 A | 7.0 V / 6 W | Buck |
| 4S 4 Ah | 5.80 V | 5.45 V | 0.60 A | 7.0 V / 10 W | Buck with MPPT |
| 5S 3 Ah | 7.25 V | 6.90 V | 0.45 A | 9.0 V / 12 W | Buck with MPPT |



## Step six: cold-climate design and the 0°C charge inhibit

Cold affects three things at once: capacity falls to 65–75% at −20°C, resistance doubles or triples, and charging must stop below 0°C. A product specified for −20°C operation therefore needs a pack sized on the cold capacity, a burst power that tolerates the cold sag, and a charge inhibit that is enforced by hardware, not only by firmware.

The simplest hardware inhibit is a thermistor in the charge path that cuts the charger below 2°C with hysteresis. A firmware-only inhibit can be bypassed by a controller that reboots in the cold, and a charger that keeps trickling at −10°C will damage the cell. The pack should also be thermally coupled to the housing so that the thermistor reads cell temperature, not air temperature.

For a 15 W light in a −20°C climate, 4S is the better architecture: at 3.5 A the cold sag is 0.7–1.1 V from a 4.0 V pack, which leaves 2.9–3.3 V at the driver input, still above a 2.7 V lockout. A 3S pack at 4.7 A would sag 1.0–1.7 V from 3.0 V and drop out.


| Condition | Capacity | 3S 4.7 A sag | 4S 3.5 A sag | Action |
| --- | --- | --- | --- | --- |
| 25°C | 100% | 0.35–0.56 V | 0.35–0.56 V | Full power |
| 0°C | 85–90% | 0.5–0.8 V | 0.5–0.8 V | Full power, charge inhibit |
| −10°C | 75–85% | 0.7–1.1 V | 0.7–1.1 V | Reduce to 80% |
| −20°C | 65–75% | 1.0–1.7 V | 0.7–1.2 V | 4S, reduce to 70% |
| −30°C | 50–60% | 1.5–2.5 V | 1.0–1.7 V | Not recommended |



## Step seven: worked example for a 15 W light with a 10% dim

Take a 15 W LED, 88% boost efficiency, a 10% dim for 5 hours, twelve 40-second triggers, and a target of 1.5 cloudy days. The daily load is 7.5 Wh of dim, 2.0 Wh of triggers and 0.04 Wh of standby, or 9.5 Wh. At 1.5 days the usable energy is 14.3 Wh, the nameplate at 70% DoD is 20.4 Wh, and a 3S pack needs 5.7 Ah.

The nearest standard pack is 3S 6 Ah from three AA 6 Ah cells or three 2 Ah cells in parallel, which stores 21.6 Wh. Its resistance with 15–22 mΩ cells is 45–66 mΩ, so the 4.7 A burst sags 0.21–0.31 V, and the driver input stays above 3.2 V for most of the night. A 15 W panel with a buck controller and a 0.9 A current limit recharges the pack in one good winter day.

If the same product must work at −20°C, the pack becomes 4S 4 Ah: 16.0 Wh nameplate, 11.2 Wh usable, 1.2 days at 9.5 Wh — slightly short of the 1.5-day target, so 4S 5 Ah is the safer choice. The cost is one more cell and a 6 V charge window; the benefit is that the burst still works at −20°C.


| Design item | 3S temperate | 4S cold climate | Why |
| --- | --- | --- | --- |
| Cell count | 3 | 4 | Voltage and sag |
| Capacity | 6 Ah | 5 Ah | Cold capacity loss |
| Nameplate energy | 21.6 Wh | 24.0 Wh | V × Ah |
| Usable at 70% DoD | 15.1 Wh | 16.8 Wh | 1.6 days at 9.5 Wh |
| Pack resistance | 45–66 mΩ | 60–88 mΩ | 4 cells in series |
| Burst sag | 0.21–0.31 V | 0.21–0.31 V at 3.5 A | Lower current |
| Panel | 15 W, 5.5 V MPP | 15 W, 7.0 V MPP | Charge window |
| Charge limit | 0.9 A | 0.75 A | 0.15C |



## The specification sheet that should leave the building

A pack specification for a solar motion light should state the load profile it was sized for, not only the cell and the capacity. The minimum set is: LED power and boost efficiency, dim level and hours, trigger count and duration, daily Wh, autonomy days, pack architecture, capacity, resistance limit, burst sag limit, charge window and rate, cold inhibit temperature, and the enclosure temperature class.

Two numbers prevent most field failures. The first is the maximum pack resistance at 25°C and at −20°C, because it is the only way to guarantee the burst. The second is the maximum charge current at 45°C, because it is the only way to prevent overcharge in a sealed black housing. Both should be acceptance-tested on the first article, not assumed from the cell datasheet.

Finally, write down the duty cycle the pack is not designed for. A 15 W light with a 30% dim for 8 hours is a different product, and a customer who enables that mode in firmware should see a warning, not a warranty claim. The boundary statement is part of the specification.


| Specification line | Example value | Test method | Acceptance |
| --- | --- | --- | --- |
| Architecture | 3S 6 Ah AA | Visual and dimension | Fit in cassette |
| Nameplate energy | 21.6 Wh | 0.2C discharge | ≥20.5 Wh |
| Pack resistance | ≤66 mΩ at 25°C | 1 kHz AC or 10 A step | ≤80 mΩ after 50 cycles |
| Burst sag | ≤0.35 V at 4.7 A | Pulse test at 50% SoC | Driver input ≥3.1 V |
| Charge window | 4.35 V absorb / 4.10 V float | Charger set-point | ±1% |
| Charge rate | 0.9 A max at 25°C, 0.45 A at 45°C | Current probe | Within datasheet |
| Cold inhibit | Charge off below 0°C | Climate chamber | No charge current at −5°C |
| Daily energy | 9.5 Wh at 25°C | 24 h profile replay | ≤10.5 Wh |

## Syndication and live links

- Canonical Ueeshop article: https://weijiangpower.com/news/selecting-sizing-nimh-packs-solar-motion-security-lights-3s-4s-6v-4xaa-pulse-current-cold-charging-panel-budget
- GitHub note: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH64-S05B.md
- Series index: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH64-INDEX.md
- LinkedIn company page: https://www.linkedin.com/company/weijiang-power
- Facebook brand page: https://www.facebook.com/profile.php?id=61593945272969
- WhatsApp channel: https://whatsapp.com/channel/0029Vb9GVbiADTO7kZ926F3e

All capacities and runtimes are design values. Verify the actual load profile, solar yield, charge termination and enclosure temperature before production.

