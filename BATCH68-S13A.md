# Solar LPG and CO Gas Alarm Load Profile: Pulsed Sensors, Siren Bursts and a Valve That Wants Amps, Not Ampere-Hours

**Series:** Solar LPG and CO Gas Alarm NiMH Power · S13A · A · Load profile and principles  
**Canonical:** https://weijiangpower.com/news/solar-lpg-co-gas-alarm-load-profile-sensor-power  
**Publisher:** Weijiang Power (Huizhou Shenzhou Super Power Technology)  
**Scope:** NiMH cells and packs. Lithium is mentioned only as a boundary, not as a product claim.

Two sensors share one ceiling alarm and they have almost nothing in common electrically. The CO cell is an electrochemical battery in its own right: it produces a few tens of nanoamps per ppm and asks for no heater at all. The LPG sensor is a hot surface: a tin-dioxide film or a catalytic bead that only reports gas when it is at 300-450 °C, and keeping a surface that hot costs tens of milliamps at 3.6 V. Everything else in the product, the sounder, the radio and the valve output, is an event load that is asleep for years and loud for minutes.

This is the load-profile paper of the solar LPG and CO gas alarm series. It separates the standbys that report every day from the events that report once, puts a current, a duty cycle and a charge in milliampere-hours on each of them, and states which ones the solar panel and the NiMH pack are really there to cover. The next two papers cover pack selection and the test and certification route.


## Key facts at a glance

The numbers below are representative values for a 3.6 V combination alarm with a duty-cycled metal-oxide LPG sensor, an electrochemical CO cell, a 90 dB siren and a 868 MHz radio. They are illustrative design targets for a real product class, not measurements of one specific model.

- Standby budget, pulsed MOX: 85-100 mAh/day at 3.6 V, of which 85-90 mAh is sensor heater current.
- Standby budget, continuous pellistor: 3.0 V at 80 mA is 67 mA at 3.6 V, about 1,600 mAh/day, roughly 18 times the pulsed design.
- Electrochemical CO cell: 50-100 nA per ppm of output; the potentiostat and ADC ask for 2-5 µA, under 0.1 mAh/day.
- Siren event: 550 mA for 10 minutes at 3.6 V is 92 mAh, the largest single charge item in the product.
- Latching valve pulse: 6 V, 0.7 A for 2 s is 2.5 mAh at 3.6 V after the boost, but the boost input sees about 2.2 A.
- Radio heartbeat at 868 MHz: 40 mA for 40 ms every 30 minutes is about 0.03 mAh/day.
- Low-self-discharge NiMH at 3%/month: 60 mAh/month on a 2.0 Ah pack, or 2 mAh/day, about 2% of the standby load.
- EN 50291-1 alarm timing: 100 ppm CO in 10-40 min, 300 ppm within 3 min; LPG LEL is 1.8-2.1% by volume in air.


## What the alarm is asked to do before the battery is discussed

A combination LPG and CO alarm is a domestic safety device for kitchens, boiler rooms, caravans, leisure boats and off-grid cabins. Its job is to give the alarm signal early, reliably and loudly, and then to stay quiet and self-checking for years. The two gases make very different demands. CO is a toxic gas that kills at concentrations in the tens of ppm, so the CO channel is threshold-based: EN 50291-1 sets an alarm window of 60-90 minutes at 50 ppm, 10-40 minutes at 100 ppm, and requires the alarm within 3 minutes at 300 ppm, with no alarm before 120 minutes at 30 ppm.

LPG is a flammable gas, so the combustible channel is explicit in terms of the lower explosive limit. Commercial propane and butane mixtures ignite in air at about 1.8-2.1% by volume, and EN 50194-1 works in percentages of that LEL, with the alarm required well before the mixture becomes explosive and the product tested at temperatures and humidity extremes. A DC-operated alarm does not need an Ex rating for the room, but the sensor, the relay that drives a shutoff valve and the enclosure still have to be designed so a leak cannot be ignited by the product itself.

Battery consequence follows from the sensor chemistry, not from the standards text. The CO channel is a constant, tiny drain that never stops and never wakes up. The LPG channel is the opposite: it is either being heated or it is blind, so its whole design is a duty-cycle negotiation between response time, detected concentration and average current. Everything the standards ask for on response time turns directly into heater-on time and therefore into milliampere-hours.


| Function | Standard driver | Typical requirement | What it means for the load |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| C | O |  | a | l | a | r | m |  | t | h | r | e | s | h | o | l | d |
| E | N |  | 5 | 0 | 2 | 9 | 1 | - | 1 |
| 1 | 0 | - | 4 | 0 |  | m | i | n |  | a | t |  | 1 | 0 | 0 |  | p | p | m | , |  | w | i | t | h | i | n |  | 3 |  | m | i | n |  | a | t |  | 3 | 0 | 0 |  | p | p | m |
| C | O |  | c | e | l | l |  | a | l | w | a | y | s |  | b | i | a | s | e | d | , |  | A | D | C |  | p | o | l | l | e | d |  | e | v | e | r | y |  | s | e | c | o | n | d |



## Two sensors, two completely different loads

The electrochemical CO cell is a true amperometric device. The working electrode oxidises CO at a platinum electrode and the current that flows is proportional to concentration, typically 50-100 nA per ppm. A 100 ppm atmosphere therefore produces 5-10 µA, which the potentiostat converts to a voltage through a transimpedance stage and the microcontroller reads through a 12-bit ADC. The cell needs no heating current. A 5 µA potentiostat and a 1 Hz conversion that takes a few microseconds cost about 0.1-0.2 mAh a day, and the cell itself has a five-to-ten-year service life with a T90 response under a minute.

The combustible sensor has the opposite profile. The dominant domestic choice is a metal-oxide semiconductor film, typically tin dioxide with a palladium or additive layer, heated to 250-400 °C. A typical sensor draws 20-40 mA at 3.0-3.3 V when continuously on. At 3.6 V through a regulator or a duty-limited resistive load that is 20-35 mA of average current, which is 480-840 mAh a day. A catalytic-bead pellistor is worse: two matched beads in a Wheatstone bridge, usually 2.9-3.1 V at 70-90 mA, about 60-75 mA at 3.6 V and over 1.5 Ah a day. Nobody solar-powers a continuously heated pellistor from a 7 Wh pack.

So the LPG channel is pulsed. The heater is switched on with a low-side FET for a few seconds, the microcontroller lets the film settle and reads the voltage divider, then switches the heater off and waits. What matters for the energy budget is the duty ratio, and what matters for the safety case is that the duty ratio still catches a leak. A gas alarm at 10% LEL does not need to respond in milliseconds; it needs to respond within a minute or two, which is what a 4-6 second window every 30 seconds delivers. The table compares the four sensor options on the same 3.6 V rail.


| Sensor | Heater or bias | Duty strategy | Average current at 3.6 V | Charge per day |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| E | l | e | c | t | r | o | c | h | e | m | i | c | a | l |  | C | O |
| n | o | n | e | , |  | 2 | - | 5 |  | µ | A |  | p | o | t | e | n | t | i | o | s | t | a | t |
| c | o | n | t | i | n | u | o | u | s | , |  | A | D | C |  | 1 |  | H | z |
| 0 | . | 0 | 0 | 5 | - | 0 | . | 0 | 0 | 8 |  | m | A |
| 0 | . | 1 | 2 | - | 0 | . | 2 |  | m | A | h |



## The alarm event: sounder, valve pulse and radio bursts

An alarm event is a short, violent charge event. The siren is the biggest item: a piezo or magnetic sounder delivering 85-90 dB(A) at 3 m draws 500-600 mA at 3.6 V while it modulates, with peaks of 700 mA. The standards require the alarm signal to be sustained for minutes, not seconds; a ten-minute event at 550 mA is 92 mAh, which is a whole week of standby. A magnetic transducer is more efficient in watts per decibel than a piezo driven at resonance but its current is higher and more inductive, so a 22-47 µF bulk capacitor and a clamping diode across the sounder driver are standard practice to keep the 3.6 V rail from browning out the microcontroller.

The optional valve output is a different shape of demand. A latching solenoid valve is closed by a short current pulse into a coil, typically 0.5-1.0 A at 5-6 V for 1-3 seconds, after which the magnet holds the valve closed with no power at all. On the charge ledger that pulse is trivially small, 2-4 mAh at 3.6 V once the boost converter is accounted for. On the power ledger it is the worst event in the product: 0.7 A at 6 V is 4.2 W, and a boost converter at 85% efficiency pulls 1.4 A from 3.6 V, with an inrush peak near 2.2 A while the coil inductance charges. The pack, its balance and the charger's protection input all have to survive that, not the milliampere-hours.

The radio is the third event. A 868 MHz FSK transceiver at +10 dBm transmits for 30-60 ms at 35-45 mA, and repeated alarm transmissions every few seconds average out to half a milliampere. An optional Wi-Fi or LTE module is a different class altogether: a Wi-Fi association burst is 250-350 mA for 100-300 ms and an LTE Cat-M or NB-IoT attach can pull 1-2 A for a millisecond, which is why cellular gas alarms usually run from a larger pack or a 12 V supply, and why the design should decide early whether the radio is local-only or internet-connected.


| Event | Current at 3.6 V | Duration | Charge | Peak power |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| S | i | r | e | n | , |  | 8 | 5 | - | 9 | 0 |  | d | B |  | a | t |  | 3 |  | m |
| 5 | 0 | 0 | - | 6 | 0 | 0 |  | m | A |
| 1 | 0 |  | m | i | n |
| 8 | 3 | - | 1 | 0 | 0 |  | m | A | h |
| 2 | . | 0 | - | 2 | . | 2 |  | W |



## A day in the life: the standby budget in full

Putting the pieces together gives a standby budget that is dominated by one line. The MOX heater at 4 s per 30 s, 30 mA at 3.0 V through an LDO or a series resistor, averages 3.8 mA on the 3.6 V rail, or 91 mAh a day. The CO potentiostat adds 0.15 mAh, the microcontroller at 6 µA sleep with a 50 µs wake every 250 ms adds 0.2 mAh including the wake overhead, and the LED blink at 400 µA for 20 ms every 40 seconds adds 0.005 mAh. The 868 MHz supervision heartbeat at 40 mA for 40 ms every 30 minutes adds 0.03 mAh, and the daily sensor self-test, 1 mA for 2 s, adds 0.0006 mAh. The total lands at 91.4 mAh a day.

That number is the one the panel has to replace. A 1 W panel on a caravan roof in a northern summer delivers perhaps 4-5 Wh a day; in a rainy week it delivers 0.6-1 Wh. The pack at 7.2 Wh has to carry the gap. At 91 mAh a day, 2.0 Ah of capacity is 22 days of standby with no sun at all, and 18-20 days if the pack is kept at a 90% depth of discharge. The design decision is not whether a solar panel can run the alarm, it is whether a 2-5 W panel plus the reserve covers the darkest realistic spell.

The arithmetic also shows what a design change is worth. Shortening the heater window from 4 s to 2.5 s and lengthening the interval from 30 s to 40 s cuts the duty from 13.3% to 6.25%, which halves the daily load to 45 mAh and halves the panel. That is only permissible if the gas test still passes: the film needs its settling time at the test concentration, and a warm-up pulse has to be long enough for the sensor resistance to fall into the measurable range. The energy budget and the response-time test are the same negotiation seen from two sides.


| Item | Current or pulse | Duty | Charge per day |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| M | O | X |  | h | e | a | t | e | r | , |  | 4 |  | s |  | p | e | r |  | 3 | 0 |  | s |
| 3 | 0 |  | m | A |  | a | t |  | 3 | . | 0 |  | V |
| 1 | 3 | . | 3 | % |
| 9 | 1 |  | m | A | h |



## Cold, humidity and sensor ageing move the budget

Sensor current is not constant with temperature. A metal-oxide film at a fixed heater voltage runs hotter in cold air, because the heater's own resistance has a negative temperature coefficient and the thermal loss to the enclosure rises, so the same 3.0 V produces a different sensing temperature and a different resistance. At -10 °C the sensor resistance at a given gas concentration can be several times its 20 °C value, and the divider swing the ADC sees shrinks. Good designs either thermistor-compensate the heater with a series element or vary the heater pulse length with measured temperature, which increases the average current in winter by 10-25%.

Humidity hits the opposite way. Water vapour adsorbs on the tin-dioxide surface, frees carriers and lowers the baseline resistance, which is why MOX gas alarms drift between a dry heating season and a humid summer. The drift is handled in firmware as a slow baseline tracker, but the tracker can only work if the sensor is powered often enough to see the baseline. That sets a floor on the duty cycle that no amount of energy optimisation can go below. Long-lived CO cells drift too, typically 5-15% of output per year, and are compensated by a temperature sensor on the cell.

Ageing matters for the end-of-life sizing. A three-to-five-year MOX sensor and a five-to-ten-year CO cell age differently, and the service plan decides whether the product is one sealed 10-year unit or a replaceable-battery unit. If the alarm is sealed for the life of the sensors, the pack is the only replaceable element and the panel has to fill both the working load and the self-discharge for the whole term. The temperature model in the sizing table above uses the worst month, not the annual mean, because the darkest month is also the coldest and therefore the month with the highest heater duty.


| Condition | Effect on the alarm | Effect on the load | Compensation |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| - | 1 | 0 |  | ° | C |  | a | m | b | i | e | n | t |
| M | O | X |  | r | e | s | i | s | t | a | n | c | e |  | r | i | s | e | s | , |  | r | e | s | p | o | n | s | e |  | s | l | o | w | s |
| h | e | a | t | e | r |  | d | u | t | y |  | + | 1 | 0 | - | 2 | 5 | % |  | w | i | t | h |  | c | o | m | p | e | n | s | a | t | i | o | n |
| t | h | e | r | m | i | s | t | o | r |  | o | r |  | p | u | l | s | e | - | l | e | n | g | t | h |  | c | o | n | t | r | o | l |



## Self-discharge is a small line here, not the main one

In a smoke alarm that sits idle for ten years, self-discharge is the load. In a gas alarm it is a rounding error, and that difference is worth being explicit about because it changes the cell chemistry choice. Low-self-discharge NiMH at 3% loss per month on a 2.0 Ah pack loses 60 mAh a month, about 2 mAh a day, against 91 mAh a day of heater current. Even standard NiMH at 15-20% a month loses 10-13 mAh a day on the same pack, which is noticeable but not fatal; the real penalty of standard chemistry would be the loss of charge during a long dark spell.

What this means is that a gas alarm can use energy-optimised NiMH cells and does not have to pay the price premium of a low-self-discharge blend, provided the panel is sized on the worst month and the pack is held at a partial state of charge. The same logic makes a 3.6 V three-cell string the natural format: it matches the sensor heater and the sounder without a boost, it has a 300-450 mΩ pack resistance that holds 550 mA sags to 0.2-0.25 V, and it survives the 2.2 A valve inrush long enough for the bulk capacitor to carry the edge.

There is one more self-discharge effect to model honestly: the charger. If the panel is left connected through a simple diode and series resistor, the pack is trickle-charged continuously, and the oxygen-recombination cycle at full charge vents about 1-3 mA for a 2 Ah cell. That current consumes water, heats the cell and shortens life. This is why the design uses a charge controller with a termination criterion rather than a permanent diode, a subject the next paper returns to.


| Chemistry or loss path | Loss per month | Per day, 2.0 Ah pack | Share of 91 mAh/day |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L | S | D |  | N | i | M | H | , |  | 3 | % | / | m | o | n | t | h |
| 6 | 0 |  | m | A | h |
| 2 | . | 0 |  | m | A | h |
| 2 | . | 2 | % |



## What the load profile tells the pack and panel designer

The first output of the load profile is the daily charge: 85-100 mAh a day for a pulsed MOX combination alarm at 3.6 V, dominated by the heater. The second is the peak: 550-700 mA for the siren, 1.4-2.2 A for the valve boost input, and 1-2 A plus for any cellular radio. The third is the duration: a single alarm event of ten minutes costs about a whole day of standby, and a valve trip happens once, so the pack has to hold enough reserve for the siren to finish even if the sun never appears.

For the pack that means a 3S string of 2.0-2.5 Ah LSD AA cells, 200-400 mΩ of pack resistance and a design capacity that covers 14-20 days of standby, the siren event and the end-of-life derating. For the panel it means 1-3 W at 5-6 V, with a charge controller that limits the current to 0.1-0.2 C and terminates on voltage and temperature. For the charger it means a charge budget that can also refill after an alarm, because a gas alarm that has sounded for ten minutes and tripped a valve is exactly the moment when the household expects it to be ready again.

The last section of the series turns these numbers into the housekeeping the test plan has to prove: a load profile that has been measured rather than assumed, a sensor duty cycle that still meets the response window at the extremes of temperature, and a pack whose low-battery warning arrives before the siren stops being able to do its job.


| Design output | Number from the profile | Component it fixes | Margin to keep |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| D | a | i | l | y |  | c | h | a | r | g | e |
| 8 | 5 | - | 1 | 0 | 0 |  | m | A | h | / | d | a | y |
| p | a | n | e | l |  | 1 | - | 3 |  | W | , |  | p | a | c | k |  | 2 | . | 0 | - | 2 | . | 5 |  | A | h |
| 1 | . | 4 | x |  | o | n |  | t | h | e |  | w | o | r | s | t |  | m | o | n | t | h |



## Three things to remember about this load profile

The CO channel is effectively free and the LPG channel is the whole budget. A design that uses a pulsed 30 mA heater at 13% duty pays about 91 mAh a day; the same alarm with a continuously heated pellistor would pay 1.5-1.8 Ah a day and would need a panel ten times larger. The difference between a solar-viable gas alarm and a mains-only one is the heater duty cycle, not the radio.

The event loads are led by the siren and complicated by the valve. Ten minutes of 85-90 dB siren is 92 mAh, a full standby day, and the valve sits outside the charge budget while dominating the current budget. Design the 3.6 V rail for the valve inrush first and the siren becomes easy.

Self-discharge is a minor line at 2 mAh a day but a permanent trickle overcharge at 2 mA would be half the load again. The solar controller is not an accessory in this product; it is the component that keeps the pack alive between alarms, and the next paper sizes it together with the pack.


| Takeaway | Number | Consequence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P | u | l | s | e | d |  | h | e | a | t | e | r |  | d | o | m | i | n | a | t | e | s |  | s | t | a | n | d | b | y |
| 9 | 1 |  | o | f |  | 9 | 1 | . | 4 |  | m | A | h | / | d | a | y |
| p | a | n | e | l |  | a | n | d |  | p | a | c | k |  | s | i | z | e | d |  | o | n |  | t | h | e |  | h | e | a | t | e | r |  | d | u | t | y |

## Syndication and live links

- Canonical Ueeshop article: https://weijiangpower.com/news/solar-lpg-co-gas-alarm-load-profile-sensor-power
- GitHub note: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH68-S13A.md
- Series index: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH68-INDEX.md
- LinkedIn company page: https://www.linkedin.com/company/weijiang-power
- Telegram channel: https://t.me/weijiangpower
- WhatsApp channel: https://whatsapp.com/channel/0029Vb9GVbiADTO7kZ926F3e

All currents, energies and runtimes are design values. Verify the actual heater duty ratio, siren current, valve inrush and local winter solar yield on the production sample before release.

