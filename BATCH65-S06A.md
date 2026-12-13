# What a Solar Active Infrared Beam Barrier Demands from a NiMH Pack: Emitter Duty Cycle, Receiver AGC, Dew Heater, Supervision and Night Energy

**Series:** Solar Active Infrared Beam Barrier NiMH Power · S06A · A · Load profile and principles  
**Canonical:** https://weijiangpower.com/news/solar-active-infrared-beam-barrier-nimh-load-profile-emitter-duty-receiver-agc-dew-heater-supervision-night-energy  
**Publisher:** Weijiang Power (Huizhou Shenzhou Super Power Technology)  
**Scope:** NiMH cells and packs. Lithium is mentioned only as a boundary, not as a product claim.

A beam barrier is the one security device that never sleeps. A camera wakes on a PIR event and a siren wakes on an alarm, but an active infrared barrier must keep a beam alive from dusk to dawn: the transmitter pulses an LED thousands of times a second and the receiver watches for the missing pulses. The load is small in absolute terms and completely continuous, which is the opposite of the burst profile that most solar security products are designed around.

This is the load-profile paper in the solar active infrared beam barrier series. It walks through the five loads that share the pack: the emitter pulse train, the receiver with its automatic gain control, the dew heater that many northern installations need, the supervision radio that reports to the panel, and the alarm and tamper events. The second paper converts those numbers into a 3S, 4S or 6 V pack and a panel budget; the third paper covers the alarm-system and battery standards that prove the design.


## Key facts at a glance

Design values for a 30-100 m outdoor beam pair, a 3.6 V or 4.8 V pack, a 2-6 W panel and a 868 MHz or LoRa supervision link. They are typical figures for the class, not catalogue maxima; confirm them against the actual emitter, receiver, heater and firmware.

- The load is continuous: a 60 m pair draws about 28 mA at 3.6 V through a 12 h night, which is 1.2-1.3 Wh, and it draws that whether or not anything crosses the beam.
- The emitter is a duty-cycle design: 1 A pulses of 80 us at 250 Hz are a 2% duty cycle, or 20 mA average; the peak sets the connector and the PTC, the average sets the energy.
- The receiver spends its current on gain, not on light: a photodiode and a transimpedance stage need 3-5 mA, while the AGC, demodulator and decision logic add 4-8 mA, and the AGC range of 4-20 dB is what decides fog performance.
- The dew heater can outweigh the electronics: 1 W for 4 h is 4 Wh, three times the 1.3 Wh that the beam pair uses all night. If a heater is fitted, the heater sizes the pack.
- 3S is a boost architecture: a 4.8 V infrared LED string runs direct from a 4S pack and needs a boost converter from 3S, which costs 8-12% of the emitter energy and adds a switching node next to a sensitive receiver.
- Cold is a capacity and a charging problem: at -20 C a NiMH cell keeps 65-75% of its capacity and roughly doubles its resistance, and charging below 0 C is not permitted, so a winter pack may enter the season at partial charge.
- Five nights of autonomy needs about 6.5 Wh usable: that is a 3S 3 Ah pack at 70% depth of discharge. Adding the heater raises the requirement to about 21.5 Wh, which is 3S 6 Ah or more.
- NiMH boundary: a 12 V legacy beam head wired to an existing panel, or a northern site with a 2 W heater, is better served by a Li-ion pack or a mains supply; sealed NiMH fits the 3.6-4.8 V, 1-2 Wh per night outdoor segment.


## A beam barrier is two optical radios with an alarm relay

An active infrared barrier is a pair of units. The transmitter drives one or more infrared LEDs at 850-950 nm with a coded pulse train; the receiver focuses that light onto a photodiode, demodulates the code and closes a relay when the code disappears for longer than the alarm window. A reflective version puts the transmitter and receiver in one housing and uses a passive reflector at the far end.

The pack therefore feeds a continuous optical link, a decision processor, a supervision radio and a relay. There is no sleep state to design around, and there is no duty cycle that can be traded for battery life without changing the product specification. A beam that is pulsed at 1 Hz instead of 250 Hz saves energy and fails the standard detection test, because a slow beam can be stepped through.

The installation context matters as much as the electronics. The units are mounted on posts or walls, often in direct sun, always in weather, and frequently where mains cable cannot reach. That is why the product exists in a solar variant at all, and why the pack has to survive a full winter rather than a full night. The table below lists the blocks and the failure each one contributes.


| Block | Typical value | What it sets | Where it fails |
| --- | --- | --- | --- |
| IR emitter | 1 A pulse, 80 us, 250 Hz | Peak current and average energy | LED ageing and lens contamination |
| Emitter driver | boost 85-92% or direct from 4S | Pack current at low state of charge | Switching noise into the receiver |
| Receiver front end | photodiode, 3-8 mA | Continuous night load | Sunlight saturation and AGC lock |
| AGC and demodulator | 4-20 dB range | Fog and rain tolerance | Gain hunting at dawn |
| Decision MCU | 10-30 uA sleep, 1-2 mA active | Alarm window and tamper logic | Firmware that never sleeps |
| Supervision radio | 25 mW, 5-20 ms burst | Reporting and battery status | Retries on a weak link |
| Dew heater | 0.5-2 W, thermostat | Cold-climate energy budget | Stuck on in mild weather |
| Pack | 3S 2-6 Ah or 4S 2-5 Ah | Autonomy and pulse delivery | Resistance and cold capacity |



## Night load is continuous, and that is what separates it from a camera

A solar security camera spends most of the night at 0.3-1.5 mA and wakes for seconds. A beam barrier spends the whole night at tens of milliamps. The arithmetic is unglamorous: 20 mA at 3.6 V is 0.072 W, which is 0.86 Wh over 12 hours; a receiver at 8 mA adds 0.035 W, or 0.42 Wh. The pair lands at 1.2-1.3 Wh per night before any heater or radio retry.

That number explains the product economics. A 3S 2 Ah pack stores 7.2 Wh nameplate and about 5 Wh usable, which is four winter nights; a 3S 3 Ah pack gives five to six. The pack is not sized by the alarm event, because an alarm event is a 60 mA relay pulse for 200 ms and is irrelevant. It is sized by the ordinary night, repeated three hundred and sixty times.

The second consequence is thermal. Continuous current in a sealed housing raises the cell temperature a few degrees above ambient, and a NiMH cell that is held at high state of charge at 40-50 C loses capacity to self-discharge faster than the datasheet curve suggests. The receiver is usually the warmest block, and putting the pack behind the same sun-facing plate is a mistake that shows up as a second-winter failure.


| Function | Current at 3.6 V | Energy over 12 h | Share of night load |
| --- | --- | --- | --- |
| Emitter, 2% duty | 20 mA | 0.86 Wh | 67% |
| Receiver and AGC | 8 mA | 0.42 Wh | 31% |
| MCU and watchdog | 0.4 mA | 0.017 Wh | 1% |
| Supervision radio, average | 1.2 mA | 0.052 Wh | 4% |
| Alarm relay, 20 events | negligible average | 0.0008 Wh | 0% |
| Pair total | 29.6 mA | 1.28 Wh | 100% |



## The emitter is a duty-cycle problem, not a power problem

The infrared LED is driven far above its continuous rating for a very short time. A 1 A pulse of 80 us at 250 Hz is a duty cycle of 2%, so the average current is 20 mA while the peak is fifty times larger. The LED junction survives because the thermal time constant is milliseconds; the pack sees the average for energy and the peak for voltage sag.

This split matters when the pack is chosen. A 3S pack built from 2 Ah AA cells with 150 mOhm of resistance drops 0.15 V at 1 A, which is acceptable; the same pack at -20 C with tripled resistance drops 0.45 V, which pushes a boost converter into current limit at the bottom of the discharge curve. The emitter then dims, the receiver loses code, and the product reports a beam break that never happened.

The pulse code itself is a design choice with an energy cost. A longer code improves immunity to a steady light source but increases the duty cycle; a higher repetition rate improves response time and increases average current proportionally. Doubling the rate from 250 Hz to 500 Hz at the same pulse width doubles the emitter energy, which is a 0.86 Wh decision made in firmware.


| Pulse current | Width | Rate | Duty | Average at 3.6 V | Comment |
| --- | --- | --- | --- | --- | --- |
| 0.5 A | 60 us | 200 Hz | 1.2% | 6 mA | short range, 30 m |
| 1.0 A | 80 us | 250 Hz | 2.0% | 20 mA | 60 m baseline |
| 1.5 A | 80 us | 500 Hz | 4.0% | 60 mA | 100 m, high immunity |
| 1.5 A | 120 us | 500 Hz | 6.0% | 90 mA | quad beam, high margin |
| 2.0 A | 100 us | 1 kHz | 10.0% | 200 mA | only with a large pack |



## The receiver spends its current on AGC, not on the photodiode

A photodiode with a transimpedance amplifier is a 3-5 mA circuit. The rest of the receiver is the part that costs: a synchronous demodulator, a band-pass filter, an automatic gain control loop, a threshold comparator and a microcontroller that decides whether the missing code is a bird, a leaf, fog or a person. Together they add 4-8 mA, and they run at full current all night.

The AGC is there because the received signal varies by four orders of magnitude. A 60 m beam through clear air may return 100 nA of photocurrent; through 30 m of dense fog it may return a fraction of that. The AGC raises the gain until the code is recoverable, and when it reaches its limit the receiver declares a fault or an alarm, depending on the configuration.

For the pack designer the consequence is that fog is an energy event even when nobody crosses the beam. A receiver that hunts gain, or a transmitter that boosts output to hold margin, draws more current on exactly the days when the panel produces least. Dimensioning the pack on a clear-sky average is therefore the same mistake as dimensioning a solar camera without a cloudy week.


| Condition | Signal loss | AGC response | Current change | Energy effect |
| --- | --- | --- | --- | --- |
| Clear night | 0 dB | mid gain | baseline | none |
| Light rain | 3-6 dB | gain up 1 step | +1-2 mA | +0.05 Wh |
| Dense fog | 10-20 dB | near limit | +3-6 mA | +0.15-0.3 Wh |
| Dawn sun in axis | saturates | gain down, filter | -2 mA | none |
| Lens dew | 8-15 dB | gain up, heater on | +1 W heater | +4 Wh |
| Foliage growth | 6-12 dB | maintenance flag | none | site visit |



## The dew heater can outweigh the electronics

Condensation on the receiver window is the most common cause of false alarms in temperate and cold climates. A 0.5-2 W resistive heater behind the window, switched by a thermistor or a humidity sensor, keeps the optics clear. Four hours of 1 W heating is 4 Wh, which is over three times the 1.28 Wh that the beam pair uses in a whole night.

The heater also breaks the simple sizing rule, because it is a seasonal load that arrives when the panel is weakest. A 3 W panel that produces 8 Wh on a June day produces 3.5 Wh on a December day at the same latitude; adding a 4 Wh heater turns a comfortable design into a deficit that must be covered by stored energy, night after night.

There are cheaper options than a resistive heater: a hydrophobic coating on the window, a slanted optical hood, a desiccant cartridge in the housing, or a heater that only runs below 3 C and above 85% relative humidity. Each of them reduces the energy, and each of them has a failure mode. The honest position is that a heater is a specification decision, not a firmware tweak.


| Option | Power | Hours per night | Energy | Comment |
| --- | --- | --- | --- | --- |
| No heater, coated window | 0 W | 0 | 0 Wh | adequate to -5 C in dry sites |
| Thermostat heater | 1 W | 2-4 h | 2-4 Wh | runs only near freezing |
| Continuous heater | 1 W | 10 h | 10 Wh | dominates the pack |
| High-power heater | 2 W | 4 h | 8 Wh | needs a 10 W panel |
| Desiccant cartridge | 0 W | 0 | 0 Wh | service interval 6-12 months |



## Supervision, tamper and alarm events are noise in the energy budget

The supervision radio carries a status message every 5-60 minutes depending on the grade of the alarm system, plus a battery report and an alarm message when the beam is cut. At 25 mW for 5-20 ms, even 288 messages a day cost well under 0.1 Wh, and the alarm relay is smaller still.

The events are not the problem; the retries are. A marginal radio link that retries three times per message, or a panel that polls every 30 seconds, can multiply the supervision energy by ten. The same is true of a tamper switch that is misaligned and triggers a report every time the wind moves the housing.

This is worth measuring rather than estimating. A 24-hour current log through a shunt, split into emitter, receiver, radio and heater channels, resolves the question in one night and prevents a pack that is oversized for the electronics and undersized for a retry loop.


| Event | Current | Duration | Events per day | Energy per year |
| --- | --- | --- | --- | --- |
| Supervision message | 25 mA | 15 ms | 288 | 0.009 Wh |
| Battery report | 25 mA | 15 ms | 24 | 0.001 Wh |
| Alarm transmission | 25 mA | 15 ms | 20 | 0.0006 Wh |
| Relay pulse | 60 mA | 200 ms | 20 | 0.002 Wh |
| Retry storm, 3x | 25 mA | 15 ms | 864 | 0.027 Wh |
| Tamper chatter | 25 mA | 15 ms | 2000 | 0.062 Wh |



## Beam geometry changes the current

A single beam is one emitter and one receiver. A double beam stacks two optical channels so that a small animal cannot block both; a quad beam uses four channels and can discriminate by height and sequence. Each additional channel adds an emitter, a receiver channel and decision logic, and the current rises roughly in proportion to the number of active channels.

Range is the other variable. The same emitter that holds a 30 m link with 1 A pulses needs more power or a larger lens at 100 m, and a larger lens means a narrower alignment window. That is why long-range units are often sold with alignment scopes and why their installation instructions run to twenty pages.

The pack implication is simple: a quad-beam 100 m pair is not a 3 Ah product. It is a 6-10 Ah product if it must run five nights, and at that point the cost comparison with a Li-ion pack or a mains-fed unit becomes honest, because the NiMH pack is no longer small.


| Configuration | Channels | Typical range | Night current | Pack implication |
| --- | --- | --- | --- | --- |
| Single beam | 1 | 30-60 m | 20-29 mA | 3S 2-3 Ah |
| Double beam | 2 | 50-80 m | 35-45 mA | 3S 3-4 Ah |
| Quad beam | 4 | 80-100 m | 60-80 mA | 3S 6-8 Ah |
| Reflective single | 1 + reflector | 10-25 m | 15-25 mA | 3S 2 Ah |
| Quad with heater | 4 + 1 W | 80-100 m | 60-80 mA + 83 mA | 3S 10 Ah or Li-ion |



## Where NiMH fits, and where it does not

Sealed NiMH fits the 3.6-4.8 V, 1-2 Wh per night, moderate-climate beam barrier. It is tolerant of overcharge in a way that Li-ion is not, which matters for a panel that can deliver more current than the pack accepts on a bright day; it has no transport restriction by air; and it is available in AA and D formats that keep the pack replaceable in the field.

It does not fit three cases. A legacy 12 V head that expects a 12 V lead-acid battery needs ten cells and a different charge strategy. A northern site with a continuous 2 W heater needs 8-10 Wh per night, which is a 3S 10 Ah pack and a 15 W panel, and Li-ion will be smaller and cheaper. A very long-range quad beam with a 200 mA average is no longer a small-pack product.

The boundary is worth stating in the product literature, because the alternative is a customer who buys a NiMH unit for a site that needed a lithium unit and concludes that the chemistry failed. It did not fail; it was asked to carry a load that belongs to another architecture.


| Chemistry | Energy density | Cold capacity | Overcharge tolerance | Fit for this product |
| --- | --- | --- | --- | --- |
| Sealed NiMH | 60-90 Wh/kg | 65-75% at -20 C | good with delta-V | best fit, 3S and 4S |
| Li-ion NMC | 150-220 Wh/kg | 70-80% at -20 C | needs protection | heater-heavy and long range |
| LiFePO4 | 90-120 Wh/kg | 80-90% at -20 C | tolerant | large fixed installations |
| Lead-acid | 30-40 Wh/kg | 50-60% at -20 C | tolerant | legacy 12 V heads |
| NiCd | 40-60 Wh/kg | 60-70% at -20 C | very tolerant | not offered; cadmium restricted |

## Syndication and live links

- Canonical Ueeshop article: https://weijiangpower.com/news/solar-active-infrared-beam-barrier-nimh-load-profile-emitter-duty-receiver-agc-dew-heater-supervision-night-energy
- GitHub note: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH65-S06A.md
- Series index: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH65-INDEX.md
- LinkedIn company page: https://www.linkedin.com/company/weijiang-power
- Facebook brand page: https://www.facebook.com/profile.php?id=61593945272969
- WhatsApp channel: https://whatsapp.com/channel/0029Vb9GVbiADTO7kZ926F3e

All currents, energies and runtimes are design values. Verify the actual emitter duty cycle, receiver AGC range, heater duty and local winter solar yield before production.

