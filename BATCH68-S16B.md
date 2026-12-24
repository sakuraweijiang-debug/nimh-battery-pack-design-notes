# Solar Wireless Alarm Repeater Pack Selection: 3S AA NiMH, a 5 µA Regulator and a Charger That Never Floats the String

**Series:** Solar Wireless Alarm Repeater NiMH Power · S16B · B · Selection and design  
**Canonical:** https://weijiangpower.com/news/solar-wireless-alarm-repeater-nimh-pack-selection-design  
**Publisher:** Weijiang Power (Huizhou Shenzhou Super Power Technology)  
**Scope:** NiMH cells and packs. Lithium is mentioned only as a boundary, not as a product claim.

A repeater's battery is sized by the parts that are not the radio. The listening schedule brings the load down to 12 mAh a day, and at that level a 50 µA regulator quiescent current and a 3% a month self-discharge are a third of the budget. The pack choice, the regulator choice and the charger choice are therefore one decision, and the format question, 3S AA or 3S 18650 or 2S, is mostly about cold voltage and housing space rather than about capacity.

This is the selection and design paper of the solar wireless alarm repeater series. It compares the four formats on the same 12 mAh a day load, writes the regulator and charger specification, covers the radome and the antenna, and works a barn repeater through a 0.5 W panel. The third paper covers the test and certification route.


## Key facts at a glance

The figures below are design targets for a 3.6 V, 868 MHz preamble-sampling repeater with 12 mAh a day of load and a 40-60 mA transmit peak. They are illustrative of a product class and should be re-measured on the final board.

- 3S AA LSD 2.0 Ah: 3.6 V, 7.2 Wh, 180-250 mΩ, 150 days at 12 mAh/day to 90% depth of discharge.
- 3S 18650 LSD 3.0 Ah: 3.6 V, 10.8 Wh, 60-120 mΩ, 225 days, for shaded sites or high frame rates.
- 2S AA LSD 2.0 Ah: 2.4 V, 4.8 Wh, 180-250 mΩ, works with 1.8-3.6 V radios but leaves 2.1-2.2 V at -25 °C.
- 3S AAA LSD 1.0 Ah: 3.6 V, 3.6 Wh, 250-350 mΩ, 75 days, smallest housing.
- Regulator quiescent budget: under 5 µA total; a 50 µA LDO costs 1.2 mAh a day, 10% of the load.
- Charger from a 0.5 W, 6 V panel: 80-90 mA, 0.04-0.05 C on 2.0 Ah, hysteresis on at 4.00 V and off at 4.20 V, no float.
- Panel yield at 50 °N, 0.5 W flat: about 0.30 Wh a day in December, 83 mAh at 3.6 V, 7x the load; 1.75 Wh in June.
- Housing: plastic radome with the antenna at the edge, 10-20 dB better than die-cast metal, IP65 on a pole.


## What the pack inherits from the load profile

The load profile leaves five requirements: 3.6 V nominal, 12 mAh a day, a 40-60 mA transmit peak for 40 ms, a 150-day reserve, and an outdoor -25 °C to 70 °C environment. It also leaves two warnings. The regulator's quiescent current has to be in the microamp class, because at 12 mAh a day a milliamps-scale leak would dominate. And self-discharge is 17% of the budget, so low-self-discharge cells are worth more than extra capacity.

What the pack does not need is low resistance. A 3S AA string at 250 mΩ sags only 20 mV at 60 mA, so the format is not chosen for its burst capability. It is chosen for its voltage margin at -25 °C, its ability to fit the housing, and the availability of low-self-discharge cells in the right capacity. That makes the format comparison simpler and more honest than in the siren and valve cases.

The table lists the requirements with the component each one drives. Every row is a part choice, not a wish: the regulator row is an LDO or buck with a stated quiescent current, the charger row is a topology with a stated termination, and the reserve row is the capacity at 90% depth of discharge.


| Requirement | Target | Drives | If missed |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| R | a | i | l |
| 3 | . | 6 |  | V | , |  | 3 | . | 0 | - | 4 | . | 2 |  | V |
| 3 | S |  | N | i | M | H | , |  | 3 | . | 3 |  | V |  | L | D | O |
| r | e | g | u | l | a | t | o | r |  | d | r | o | p | o | u | t |



## Four formats on the same 12 mAh a day

The 3S AA 2.0 Ah string is the default: 7.2 Wh, 150 days at 12 mAh a day, 180-250 mΩ, and a shape that fits a 70 x 50 x 30 mm radome with room for the board. It is the same cells as the smoke and gas alarms earlier in the series, which keeps the supply chain simple. At -25 °C it holds 3.2-3.3 V under the 60 mA burst, which leaves the 3.3 V rail in regulation through an LDO with a 100 mV dropout.

The 3S 18650 3.0 Ah string gives 10.8 Wh, 225 days, and lower resistance in a package half the volume of three AA cells, at roughly twice the cell cost and with a spot-welded pack that cannot be user-replaced. It is the right answer for a shaded site, a northern latitude or a protocol that relays 1,000 frames a day. The 3S AAA 1.0 Ah string is the smallest: 3.6 Wh, 75 days, and a housing that fits inside a door frame; it is adequate for a temperate site with a 0.5 W panel and almost no events.

The 2S AA 2.0 Ah string is the interesting one. At 2.4 V nominal it can run a 1.8-3.6 V radio and an MCU directly, with no regulator at all if the peripherals tolerate it, which removes the quiescent-current problem in one move. At -25 °C under a 60 mA burst the pack sits at 2.1-2.2 V, which is still above the radio's minimum but below the point where the battery monitor and the LDO for the sensor interface stay accurate. It is a valid design for a temperate product and a marginal one for a Class IV outdoor product. The table puts the four side by side.


| Format | Nominal, capacity | Energy | Resistance | Reserve at 12 mAh/day | Voltage at -25 °C, 60 mA | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| 3 | S |  | A | A |  | L | S | D |
| 3 | . | 6 |  | V | , |  | 2 | . | 0 |  | A | h |
| 7 | . | 2 |  | W | h |
| 1 | 8 | 0 | - | 2 | 5 | 0 |  | m | Ω |
| 1 | 5 | 0 |  | d | a | y | s |
| 3 | . | 2 | - | 3 | . | 3 |  | V |
| d | e | f | a | u | l | t | , |  | r | e | c | o | m | m | e | n | d | e | d |



## The regulator: a part chosen for its quiescent current

The radio and the MCU can run from 3.6 V directly, but the sensor interface, the LED and any 3.3 V peripheral need a regulator. An LDO with 1-2 µA quiescent current and a 150 mV dropout at 50 mA is the obvious choice: it costs 0.04-0.09 mAh a day and it is quiet, which matters because the radio's sensitivity is 10-15 dB worse if a switching regulator's ripple lands in its supply. A buck converter is only justified if the pack is a 3S 18650 string and the load includes a 3.3 V rail at tens of milliamps; at 12 mAh a day the switching losses and the quiescent current are a net loss.

The regulator's quiescent current has to be measured, not read from the datasheet. A part specified at 1 µA typically is 1 µA only in a narrow load and temperature range, and 10-20 µA at 70 °C. The test is a µA meter in series with the pack, with the radio asleep and the MCU in its deepest mode, at 20 °C and at 70 °C. Anything above 5 µA is a redesign, because 5 µA is 0.12 mAh a day and 50 µA is 1.2 mAh a day, a tenth of the whole budget.

The second half of the regulator story is the load switch for the radio. Even a low-power receiver has leakage and a sleep current of a few microamps; a PFET load switch that disconnects it between listening windows can cut another 1-3 µA. The switch has to be selected for low leakage and it needs a gate drive that the MCU can manage without an extra regulator, which is another reason the 3.6 V rail is convenient.


| Regulator option | Quiescent current | Charge per day | Ripple | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L | D | O | , |  | 1 | - | 2 |  | µ | A |
| 1 | - | 2 |  | µ | A |
| 0 | . | 0 | 4 | - | 0 | . | 0 | 9 |  | m | A | h |
| n | o | n | e |
| r | e | c | o | m | m | e | n | d | e | d |



## Charging from a 0.5 W panel: hysteresis, no float, temperature inhibit

A 0.5 W, 6 V panel delivers 80-90 mA at full sun, which is 0.04-0.05 C on a 2.0 Ah pack and exactly the current the cells accept without heating. The charger can be a simple current-limited buck or even a series-pass circuit with a current limit and a comparator: charge when the pack is below 4.00 V, stop at 4.20 V or after a 1-2 hour timer, and disconnect the panel when the pack is full. It does not need an MPPT tracker at this power; it does need a reverse-blocking element so the dark panel does not leak the pack.

No float voltage is the rule that keeps the pack alive. A 3S NiMH string held at 4.20 V with a trickle of 0.02 C recombines oxygen, heats up and dries out, and in a sealed radome it fails within two years. The hysteresis band of 4.00-4.20 V means the charger tops up in bursts every few days and the pack sits at 70-95% state of charge, which is also the best place for cycle life. The charger's quiescent current, measured at night from the pack, must be under 2 µA, or it becomes the second-largest load.

Temperature completes the specification. Below 0 °C the charger stops; above 45 °C it stops. In a pole-mounted radome in summer the interior reaches 60 °C and the pack should be on the shaded side of the housing with an air gap from the panel. The NTC is a 10 kΩ bead epoxied to the middle cell and read by the MCU's ADC, so the same sensor that protects the charge can also log the pack's temperature on the heartbeat.


| Charger parameter | Target | Reason |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P | a | n | e | l |
| 0 | . | 5 | - | 1 |  | W | , |  | 6 |  | V |  | V | m | p |
| 7 | - | 1 | 4 | x |  | D | e | c | e | m | b | e | r |  | l | o | a | d |  | a | t |  | 5 | 0 |  | ° | N |



## The radome, the antenna and the pole

A repeater is a radio product before it is a battery product, and the housing is part of the antenna. A die-cast aluminium box with an internal antenna loses 10-20 dB, which is the difference between hearing a sensor at -95 dBm and not hearing it at all. A UV-stabilised polycarbonate radome with the antenna on the edge of the board farthest from the pack, the regulator and the metal pole loses a fraction of that. If the housing has to be metal, the antenna goes outside on a bulkhead connector and a short coax, and the connector's insertion loss is 0.2-0.5 dB.

The pack and the antenna interact in two ways. The cells are metal, so an antenna 10 mm from a 3S AA pack is detuned by 3-6 dB; the pack goes at one end of the housing and the antenna at the other, with at least 30-40 mm between them. And the charger's wiring to the panel runs past the antenna if it is routed carelessly, so the panel cable enters at the bottom of the radome and stays away from the top.

The pole mounting has its own rules: the repeater sits at least 2 m above ground to clear the Fresnel zone of the sensor-to-repeater link, faces the sensor side of the yard, and is not fixed to a metal mast that blocks the pattern. In a warehouse the repeater goes on a column at the cross-aisle where it can see both the sensor line and the panel, and it is commissioned with the racks full, because stock attenuates 868 MHz by 10-30 dB and a link that works in an empty warehouse can fail on a busy Monday.


| Housing factor | Effect | Design answer |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| D | i | e | - | c | a | s | t |  | m | e | t | a | l |
| 1 | 0 | - | 2 | 0 |  | d | B |  | l | o | s | s |
| p | l | a | s | t | i | c |  | r | a | d | o | m | e |  | o | r |  | e | x | t | e | r | n | a | l |  | a | n | t | e | n | n | a |



## Cold, heat and the reserve month by month

At -10 °C the 2.0 Ah pack gives 70-80% of its rated capacity, 1.5-1.6 Ah, which is 125-135 days at 12 mAh a day; at -25 °C it is 60-70%, 100-115 days. The listening budget does not rise much in the cold because the receiver's current is nearly temperature-independent, so the winter reserve is simply the capacity derating. That is the opposite of the gas alarm, where the heater duty rises in the cold and the reserve shrinks from both sides.

Heat is the charger's problem rather than the load's. At 60 °C inside the radome, the charge is inhibited and the pack runs on its reserve for the afternoon; at night it cools and the charger tops it up. The self-discharge at 60 °C roughly doubles, from 2 mAh a day to 4, but the panel's June yield is 1.75 Wh a day, twenty times the load, so the energy is there; what matters is that the charger stops before the cells vent.

The month-by-month table shows the balance for a 0.5 W panel at 50 °N and a 2.0 Ah pack. December's yield of 0.30 Wh a day is 0.083 Ah at 3.6 V, seven times the 12 mAh load, and the pack is full again within two days of any sunny spell after a long event. The reserve, not the energy, is what the 2.0 Ah pack buys: 150 days at 20 °C, 100-115 days at -25 °C, far beyond any realistic dark spell.


| Month | Panel yield, Wh/day | Load, Wh/day | Surplus | Pack change per month |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| D | e | c |
| 0 | . | 3 | 0 |
| 0 | . | 0 | 4 | 3 |
| + | 0 | . | 2 | 5 | 7 |
| + | 2 | . | 0 |  | A | h |  | e | q | u | i | v | a | l | e | n | t |



## Sizing example: a barn repeater on a 0.5 W panel

A barn repeater relays 100 frames a day from three door contacts to a panel in the farmhouse, 40 m away. It runs the 30 ms per second preamble sampling, so its daily load is 12 mAh at 3.6 V, 0.043 Wh. A 3S AA 2.0 Ah LSD pack gives 150 days of reserve at 20 °C and 100-115 days at -25 °C. A 0.5 W panel at 50 °N, tilted 30°, yields about 0.45 Wh a day in December, ten times the load; even a shaded barn wall with half the yield gives five times.

The design choices that matter are the ones the table has been building: an LDO with 1-2 µA quiescent current, a charger with 4.00/4.20 V hysteresis and a 2 µA night quiescent, a plastic radome with the antenna at the top and the pack at the bottom, and a commission with the barn full of hay. The 40 mA transmit burst is trivial for the pack; the 30 ms listening window is the whole design.

The next paper takes the same product into the test house: EN 300 220 for the transmitter and receiver, EN 301 489 for EMC, EN 50131-1 and EN 50130-5 for the system, IEC 62133-1 for the pack, and a field test that measures frame loss rather than voltage.


| Sizing step | Value | Comment |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| D | a | i | l | y |  | l | o | a | d |
| 1 | 2 |  | m | A | h | , |  | 0 | . | 0 | 4 | 3 |  | W | h |
| 3 | 0 |  | m | s |  | l | i | s | t | e | n | i | n | g |  | p | e | r |  | s | e | c | o | n | d |



## Where the solar repeater stops being the right product

A repeater inside a building with mains power should be mains-powered. The 12 mAh a day of a preamble-sampling design sounds small, but a mains adapter and a small backup cell costs less than a solar panel, a radome and an installer on a ladder. The solar repeater is for the locations where there is no mains: a barn, a container yard, a self-storage site, a marina pontoon, a farm gate, a construction site.

Where the protocol cannot use a long preamble, the repeater has to listen continuously, and then the load is 288 mAh a day, a 2 W panel and a 2.5 Ah pack. That is still a solar product, but it is a different design with a different cost, and the honest answer is to say so rather than pretend a 30 ms listening window works with sensors that send a 5 ms frame.

Where the site is large, a 12 V repeater with a LiFePO4 pack and a 20 W panel is the right architecture, the same one as the emergency call box. The 3.6 V 3S NiMH repeater is the product for a one-hop extension of a domestic or small commercial 868 MHz system.


| Case | Verdict | Alternative |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| I | n | d | o | o | r |  | w | i | t | h |  | m | a | i | n | s |
| n | o | t |  | a |  | s | o | l | a | r |  | p | r | o | d | u | c | t |
| m | a | i | n | s |  | a | d | a | p | t | e | r |  | w | i | t | h |  | b | a | c | k | u | p |

## Syndication and live links

- Canonical Ueeshop article: https://weijiangpower.com/news/solar-wireless-alarm-repeater-nimh-pack-selection-design
- GitHub note: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH68-S16B.md
- Series index: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH68-INDEX.md
- LinkedIn company page: https://www.linkedin.com/company/weijiang-power
- Telegram channel: https://t.me/weijiangpower
- WhatsApp channel: https://whatsapp.com/channel/0029Vb9GVbiADTO7kZ926F3e

All currents, energies and runtimes are design values. Verify the actual listening duty, preamble-sampling average, regulator quiescent current, relayed frame rate and local winter solar yield before production.

