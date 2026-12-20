# Selecting and Sizing NiMH Packs for Solar Wireless PIR Alarms: 3S AA or 3S 18650, Low Self-Discharge Cells, Cold Charging and a Ten-Year Sizing Approach

**Series:** Solar Wireless PIR Alarm NiMH Power · S09B · B · Selection and design  
**Canonical:** https://weijiangpower.com/news/selecting-sizing-nimh-packs-solar-wireless-pir-alarms-3s-aa-3s-18650-low-self-discharge-cold-charging-ten-year-sizing  
**Publisher:** Weijiang Power (Huizhou Shenzhou Super Power Technology)  
**Scope:** NiMH cells and packs. Lithium is mentioned only as a boundary, not as a product claim.

Choosing a pack for a solar PIR alarm is choosing a cell that does not leak. The radio uses hundredths of a milliamp; the cell loses 8-12 mAh a day by itself. A standard high-capacity cell with 18% a month self-discharge is a worse choice than a 1900 mAh low-self-discharge cell with 12%, even though the datasheet capacity is 20% lower. The rest of the design is a small panel, a gentle charger, a cold lock-out and a housing that does not cook the pack.

This is the selection paper of the solar wireless PIR alarm series. It explains why 3S is the natural architecture for a PIR node, compares AA, 4/3A and 18650 in low-self-discharge versions, sets out the charger for a 0.5-1 W panel, the cold lock-out and the protection, and closes with a sizing table that starts from the self-discharge term rather than the Ah rating.


## Key facts at a glance

Practical values for a 2-4 Wh pack in a post-mounted enclosure, charged by a 0.5-1 W panel and feeding an 868 MHz PIR node. Confirm the MCU brown-out level, the radio pulse current and the enclosure temperature before fixing the cell.

- 3S is the natural architecture: three NiMH cells give 3.0-4.2 V, a direct match for a 3.3 V MCU, a 3.6 V radio and a buck or boost LED driver, with no regulator in the 45 mA transmit path.
- AA is the standard format: three LSD AA cells at 1.9-2.0 Ah give 6.0-6.4 Wh, weigh 90 g, and are replaceable from any shop; a 18650 LSD pack at 2.4-2.5 Ah gives 7.5-9 Wh in the same footprint class for sites with spec-driven maintenance.
- Low-self-discharge cells win: 10-15% a month against 15-20% for standard cells; over a year that is 0.5-1.0 Ah of difference on a 2 Ah pack - more than the active load of the whole year.
- The charger is tiny: a 0.5-1 W panel gives 15-60 mAh a day at the pack in December, a 10-25 mA average, or 0.005-0.01C - a trickle that needs a timer or a pulse scheme rather than a -dV termination.
- Cold lock-out is mandatory: charging stops below 0 C and above 45 C; a pack NTC and a firmware window do it, with a 3.0 V cutoff and a 3.3 V recharge threshold.
- Protection is simple but present: a 2-3 A PTC, a thermal cutout at 72-77 C, a 10 kOhm NTC and a latched connector; the pack is small and should be built as a sealed assembly, not a loose AA holder.
- AA in a holder is a field failure waiting to happen: a spring contact adds 20-50 mOhm and corrodes; weld the cells or use a vibration-proof carrier with gold-plated contacts.
- NiMH boundary: a node that reports every minute, streams over Wi-Fi, or sits under a panel that is shaded year-round needs a Li-ion or a larger panel; the 3S NiMH PIR node is sized for a 0.5-1 W panel and an 8-15 mAh/day loss.


## Why 3S is the natural architecture for a PIR node

A 3.3 V MCU, a 3.6 V radio and a 3.3-3.6 V PIR module all want a 3.0-4.2 V rail. Three NiMH cells in series give exactly that range: 4.2 V at full charge, 3.6 V nominal, 3.0 V at the recommended cutoff, with no regulator between the pack and the transmit pulse. A single Li-ion cell gives 2.5-4.2 V, which needs a buck-boost for the 3.6 V radio and is less efficient at the low end; a 2S NiMH pack at 2.4 V needs a boost for everything.

The 3S string also matches the available cells. Three AA cells at 1.9-2.0 Ah LSD give 5.7-6.0 Wh at 3.6 V, 90 g; three 18650 cells at 2.4-2.5 Ah give 7.2-7.5 Wh and 135 g; three 4/3A cells at 3.8-4.2 Ah give 11-12 Wh and 210 g for a two-year interval. The voltage window is the same for all three, so the pack selection is a capacity and size decision, not a change in the electronics.

The cutoff and the brown-out must be set together. A 3S pack cutoff at 3.0 V gives 95% of the usable capacity; an MCU brown-out at 2.7 V gives 0.3 V of margin for the transmit sag and the cold. The pack's fuel gauge, if there is one, can be a simple voltage lookup with a temperature correction or a coulomb counter in the MCU; for a node that draws 10 microamps, the coulomb counter costs more current than it saves, so a voltage lookup at rest plus a transmit-sag flag is the right choice.


| Architecture | Range | Regulator | Fits when |
| --- | --- | --- | --- |
| 3S AA LSD | 3.0-4.2 V | none, direct to 3.3 V LDO | standard, replaceable |
| 3S 18650 LSD | 3.0-4.2 V | none | sealed, installer-serviced |
| 3S 4/3A LSD | 3.0-4.2 V | none | long interval, cold site |
| 1S Li-ion 18650 | 2.5-4.2 V | buck-boost for 3.6 V | smaller, different charging |
| 2S LiFePO4 | 5.0-7.2 V | buck to 3.3 V | not native, more parts |



## AA, 4/3A or 18650 for the same energy

The AA LSD cell is 1.9-2.0 Ah, 14.5 mm by 50.5 mm, 30 g, 25-35 mOhm. Three of them in a welded pack give 5.7-6.0 Wh, 3.0-4.2 V, 90 g. The pack fits a post-mounted box the size of a paperback, and the cells are the most widely available rechargeable format in the world. The sealed AA pack should still be spot-welded with nickel strip; a spring holder on a fence post is an invitation to corrosion and intermittent contact.

The 18650 LSD cell is 2.4-2.5 Ah, 18.2 mm by 65 mm, 45 g, 25-35 mOhm. Three give 7.2-7.5 Wh in a pack of 135-145 g. The energy density is 25% higher than AA, the cell is more robust, and the pack is sealed and serviced as a unit - which is what a professional installer prefers. The 4/3A LSD cell at 3.8-4.2 Ah gives 11-12 Wh and 210 g, the longest interval of the three and the best choice for a node on a remote post where a service visit costs more than the pack.

The format is also a maintenance decision. An AA pack can be replaced by the household; an 18650 or 4/3A pack is a service part the installer carries. If the product is a retail driveway alarm, AA is the language the buyer understands; if it is a supervised perimeter node sold to a security contractor, a sealed 18650 or 4/3A pack with a five-year life is the better offer. The table compares them on the numbers that decide this.


| Format | Capacity | Energy, 3S | Weight, 3S | Self-discharge | Typical use |
| --- | --- | --- | --- | --- | --- |
| AA LSD, welded | 1900-2000 mAh | 5.7-6.0 Wh | 85-95 g | 10-15 %/month | retail, replaceable |
| 18650 LSD | 2400-2500 mAh | 7.2-7.5 Wh | 135-145 g | 10-15 %/month | sealed installer pack |
| 4/3A LSD | 3800-4200 mAh | 11.0-12.5 Wh | 200-220 g | 10-15 %/month | remote post, long interval |
| AA standard | 2400-2500 mAh | 7.2-7.5 Wh | 90-100 g | 15-20 %/month | not recommended |
| 18650 standard | 2600-2700 mAh | 7.8-8.1 Wh | 140-150 g | 15-20 %/month | not recommended |



## Low self-discharge cells are the right cells for a standby load

The self-discharge of a NiMH cell is set by the alloy and the separator. A low-self-discharge cell uses a modified negative electrode that suppresses the reaction with the electrolyte and a thicker, more wettable separator that holds more electrolyte; the result is a cell that loses 10-15% a month instead of 15-20% and holds 70-85% after a year at 20 C. The capacity penalty is 10-20% against a standard cell of the same size, and the price premium is 20-40%.

On a PIR node the trade is easy. A 2.0 Ah LSD pack loses 200-300 mAh a month, a 2.5 Ah standard pack 375-500 mAh; over a year the LSD pack retains more charge than the standard one, and over the 5-8 year life of the product the LSD pack's lower overcharge stress means a longer calendar life. The only case for the standard cell is a node with a 1 W panel and a heavy heartbeat, which is not this class.

The temperature effect is larger than the cell choice. An LSD cell at 45 C loses 25-30% a month, a standard cell 35-45%. A white ventilated enclosure on the shaded side of a post runs 5-10 C cooler than a dark sealed box, which is worth as much as upgrading the cell. In the datasheet, quote the retention at 20 C and 45 C; buyers who test in a thermal chamber will find the 45 C line and want it documented.


| Cell | Capacity | Retention 28 days, 20 C | At 45 C | Verdict |
| --- | --- | --- | --- | --- |
| AA LSD | 1900-2000 mAh | 85-90 % | 70-75 % | default |
| AA standard | 2400-2500 mAh | 80-85 % | 55-65 % | not for this load |
| 18650 LSD | 2400-2500 mAh | 85-90 % | 70-75 % | default sealed |
| 18650 standard | 2600-2700 mAh | 80-85 % | 55-65 % | live-view class only |
| 4/3A LSD | 3800-4200 mAh | 85-90 % | 70-75 % | long interval |



## Charging from a 0.5-1 W panel

A 0.5 W panel produces 0.08-0.25 Wh a day in December and 0.6-1.2 Wh in June, 15-60 mAh a day at the 3.6 V pack. The charge current is 10-25 mA average, 0.005-0.01C on a 2 Ah pack. At that rate a NiMH pack never reaches the -dV or dT/dt termination signature - the voltage rise at the top is a few millivolts and the temperature rise is below the noise floor - so the charger cannot use fast-charge termination logic. It needs a timer-based or pulse-based top-up, or a voltage clamp at 1.42-1.45 V per cell (4.26-4.35 V on 3S) with a small hysteresis.

There are two charger architectures that work at this power. The first is a linear clamp: the panel feeds the pack through a diode and a shunt reference that limits the pack voltage to 4.25 V at 25 C, with a series resistor that sets the current at 15-30 mA. The efficiency is poor (the panel's 5 V is dropped to the pack) but the parts are three, the quiescent is microamps and the reliability is high. The second is a small buck or boost converter with a fractional open-circuit MPPT sample every few minutes and a timer-based charge termination; it harvests 15-25% more in winter for the cost of a chip and a 10-20 microamp quiescent.

The charge window is 0-45 C and the timer should be set for the panel rather than the pack: a 0.5 W panel cannot overcharge a 2 Ah pack, but a 1 W panel in June at 8 V open-circuit feeding a 4.25 V clamp can push 100 mA for six hours, 600 mAh, 30% of the pack, into a full pack at 45 C. That is the case that needs a real termination or a thermal cutback, not a clamp alone. The design rule: under 0.5 W, a clamp with a timer is enough; above 1 W, use a charge controller with dT/dt and a temperature window.


| Charge parameter | 0.5 W panel | 1 W panel | Note |
| --- | --- | --- | --- |
| Daily yield, December | 0.08-0.25 Wh | 0.15-0.5 Wh | 15-60 mAh at 3.6 V |
| Average current | 10-25 mA | 20-50 mA | 0.005-0.025C on 2 Ah |
| Termination | clamp + timer | clamp + dT/dt or timer | -dV not usable below 0.1C |
| Voltage limit, 25 C | 4.25-4.35 V (3S) | 4.25-4.35 V | 1.42-1.45 V per cell |
| Temperature window | 0-45 C | 0-45 C | NTC lock-out |
| Quiescent of charger | < 20 microamps | < 20 microamps | or it eats the harvest |
| Components | 3-5 | 8-12 | reliability trade |



## Cold charging and the winter lock-out

NiMH charging is a chemical reduction that only proceeds cleanly above 0 C. Below 0 C the charge current generates gas at the negative electrode faster than it can recombine, the cell pressure rises, the vent opens, and electrolyte is lost; the capacity drops and the cell dries out over a few winters. Above 45 C the alloy corrodes faster, the charge acceptance falls and the cell heats into a thermal runaway of oxygen recombination. The charge window is therefore 0-45 C, and the pack thermistor is the sensor for it.

The winter lock-out has to be a firmware state, not a hope. A 10 kOhm NTC bonded to the middle cell reports the pack temperature to the MCU or to the charger; the charge path switches off below 0 C and above 45 C, with 3-5 C of hysteresis so that a sunrise does not chatter the switch. The panel can stay connected to the charger input with the charge switch off; the charger's quiescent current must be microamps so that the shut-down does not drain the pack. A pack that enters winter at 60-80% SOC, not 100%, has room for a cold charge if a warm day comes, and has a better cold discharge margin.

Discharge has no such limit. A NiMH cell discharges to -20 C with 65-75% of its capacity and a resistance of 1.8-2.2 times the 20 C value; the 45 mA transmit pulse still works if the pack is above 20% SOC. The low-battery report should be temperature-corrected so that the hub does not see a fleet of low-battery alarms on the first cold night. A simple lookup of open-circuit voltage against temperature at rest gives a usable state of charge to within 10-15% for the app.


| Condition | Charge allowed | Discharge allowed | Note |
| --- | --- | --- | --- |
| -20 C | no | yes, 65-75 % capacity | sag doubles, keep SOC > 20 % |
| 0 C | no, switch off | yes, 85-90 % | hysteresis 3-5 C |
| 5-40 C | yes | yes | normal window |
| 45 C | switch off | yes, 100 % | derate life |
| 50 C, sunlit box | no | yes | ventilate, white enclosure |



## Pack protection, connectors and the enclosure

A 3S PIR pack is small enough that the protection can be simple and complete. The cells are spot-welded with 0.15 x 6-8 mm nickel strip; a 2-3 A hold PTC is in series with the string; a one-shot thermal cutout at 72-77 C is taped to the cells in the charge path; a 10 kOhm NTC B25/50 3950 is bonded to the middle cell; the pack is wrapped in a flame-retardant sleeve and leads out through a 2.0 mm latched JST connector with 24 AWG wire. The total series resistance is 110-150 mOhm, which is irrelevant at 45 mA.

The enclosure decisions are as important as the electrical ones. The pack sits in the shade of the post, on a standoff from the housing wall, in a white or light-coloured IP65 box with a Gore-style breather so that pressure and humidity equalise without condensation. The panel is mounted above and to the sunny side; the cable enters through a gland at the bottom with a drip loop. The box is sized so that the pack does not touch the lid or the back wall, and the NTC is against the cells, not against the plastic.

The connector and the service design close the pack. A 2.0 mm JST PH is rated 2 A, plenty for 45 mA, and its latch survives the vibration of a fence post; a 1.25 mm connector without a latch does not. A short lead with a service loop lets the pack be disconnected without pulling on the welds. The pack label carries the chemistry, voltage, capacity, date code and the 0-45 C charge warning, and the manual says how to replace the pack without opening the sealed electronics compartment.


| Item | Specification | Why |
| --- | --- | --- |
| Cell connection | spot-welded 0.15 x 6-8 mm nickel strip | no soldering heat, low resistance |
| Series protection | PTC 2-3 A hold, thermal cutout 72-77 C | short and overcharge heat |
| Temperature sensing | 10 kOhm NTC B25/50 3950, bonded to middle cell | charge window and SOC correction |
| Connector | JST PH 2.0 latched, 24 AWG | vibration and service |
| Enclosure | IP65, white, breather, standoff | shade and condensation |
| Label | chemistry, voltage, capacity, date, 0-45 C | service and compliance |



## Field service and battery replacement design

A solar PIR node sold to a security contractor is expected to run for five to eight years on one pack, with a replacement visit at year four or five if the site is shaded. The design should make that visit a five-minute job: a pack connector that can be reached by removing one lid screw, a pack that is keyed so it cannot be inserted reversed, a label that gives the replacement part number, and firmware that resets the fuel gauge when a new pack is connected. The panel and the enclosure do not need to be opened for a pack change.

The calendar life of the cell sets the interval. An LSD NiMH cell at 25-35 C in a shaded box loses 10-15% a month but recovers most of it in cycling; the irreversible capacity fade is about 15-20% after three years and 25-35% after five at 35 C, faster at 45 C. A 2.0 Ah pack is therefore at 1.4-1.6 Ah after five years, still enough for a node whose active load is 0.5 mAh a day and whose panel covers the self-discharge. At 45 C enclosure temperature the interval shortens to three to four years, which is why the thermal design pays back.

The replacement strategy should be in the product documentation, not discovered by the customer. A retail AA unit is replaced by the household; a sealed unit is exchanged by the installer at a fixed interval or when the fuel gauge crosses 30%. Spare packs shipped as service parts are a small, steady revenue line for the OEM and a reason for the cell supplier to keep the same cell in production for the life of the product - which is why a 5-8 year supply commitment on the exact cell is part of the pack selection, not an afterthought.


| Item | Design choice | Benefit |
| --- | --- | --- |
| Pack access | one screw, keyed connector | five-minute replacement |
| Fuel gauge reset | firmware command or auto-detect | accurate state of charge after change |
| Replacement interval | 4-5 years at 35 C, 3-4 at 45 C | planned service visit |
| Spare part | same cell, sealed pack with label | supply continuity |
| Documentation | part number, warning, torque | field service quality |



## Sizing table and the boundary

The sizing table starts from the daily loss, not the capacity. A quiet node at 9 mAh a day with a 0.5 W panel fits a 3S AA LSD 2.0 Ah pack, 135-190 days without sun. An active node at 11 mAh a day fits the same pack or the 18650 LSD 2.5 Ah for a longer interval. A busy node at 14 mAh a day and a 1-minute heartbeat at 15 mAh a day fit the 18650 or the 4/3A. In every case the panel is sized for December at the actual mounting: a 0.5 W panel on the top of the post facing south is enough for 9-12 mAh a day; a shaded side-mounted panel needs a 1 W panel or a better location.

The boundary of the NiMH PIR node is: a 0.5-1 W panel, 8-15 mAh a day of loss, a 3S 2-4 Ah LSD pack, 868 MHz transmit at 25-45 mA, and a climate where discharge at -20 C is needed with a charge lock-out below 0 C. Inside that box, the cell choice is a 5-8 year decision and the pack is the cheapest part of the system. Outside it - Wi-Fi cameras, minute heartbeats, no-sun sites, charging below 0 C - the honest recommendation is a Li-ion cell or a larger panel, and this series does not pretend otherwise.

Weijiang builds the 3S AA, 18650 and 4/3A low-self-discharge packs used in this class: spot-welded cells matched within 3%, PTC, thermal cutout, NTC, latched connector, flame-retardant sleeve and a label with the charge window. Samples in 7-15 days, production in 15-25 days, no strict MOQ on standard cells, and the IEC 62133-1 report and IEC 61951-2 datasheet supplied with the batch.


| Scenario | Daily loss | Recommended pack | Sunless days at 70 % DoD | Panel |
| --- | --- | --- | --- | --- |
| Quiet, 20 triggers, 6 h heartbeat | 8.5-11 mAh | 3S AA LSD 2.0 Ah | 135-190 | 0.5 W, top of post |
| Active, 100 triggers | 8.7-12 mAh | 3S 18650 LSD 2.5 Ah | 145-200 | 0.5-1 W |
| Busy, 500 triggers | 9.6-14 mAh | 3S 4/3A LSD 4.0 Ah | 195-280 | 1 W |
| Heartbeat 1 min, 100 triggers | 10.5-15.5 mAh | 3S 18650 LSD 2.5 Ah | 110-160 | 1 W |
| Wi-Fi camera node | 40-95 mAh | outside NiMH PIR envelope | n/a | Li-ion or wired |

## Syndication and live links

- Canonical Ueeshop article: https://weijiangpower.com/news/selecting-sizing-nimh-packs-solar-wireless-pir-alarms-3s-aa-3s-18650-low-self-discharge-cold-charging-ten-year-sizing
- GitHub note: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH66-S09B.md
- Series index: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH66-INDEX.md
- LinkedIn company page: https://www.linkedin.com/company/weijiang-power
- Facebook brand page: https://www.facebook.com/profile.php?id=61593945272969
- WhatsApp channel: https://whatsapp.com/channel/0029Vb9GVbiADTO7kZ926F3e

All currents, energies and runtimes are design values. Verify the actual sleep current, transmit burst length, supervision interval and local winter solar yield before production.

