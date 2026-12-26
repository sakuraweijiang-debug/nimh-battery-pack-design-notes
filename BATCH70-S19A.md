# What a Solar Millimeter-Wave Radar Detector Demands from a NiMH Pack: Pulsed RF, False-Alarm Control and Standby

**Series:** Solar 24 GHz Radar Detector NiMH Power · S19A · A · Load profile and principles  
**Canonical:** https://weijiangpower.com/news/solar-mmwave-radar-detector-nimh-pack-pulsed-rf-standby  
**Publisher:** Weijiang Power (Huizhou Shenzhou Super Power Technology)  
**Scope:** NiMH cells and packs. Lithium is mentioned only as a boundary, not as a product claim.

A millimeter-wave radar detector does not need to illuminate a scene like a camera. It transmits short bursts, listens for the Doppler or range signature of a moving person and goes quiet. That makes it a good fit for solar power, but the radar module is not a micro-power sensor: at 24 GHz a typical front end draws tens of milliamps while active. The average current, not the peak, decides the solar panel and battery, while the transmit burst and siren decide the peak current and wiring.

This paper models a solar 24 GHz radar detector with a 3S2P AA NiMH pack, a pulsed radar front end, an 868 MHz alarm link and a small siren. The numbers are representative design values for a first-pass energy ledger and should be replaced with module and site measurements.


## Key facts at a glance

Representative design values for a solar 24 GHz radar detector; replace with measured radar, radio and siren data before design freeze.

- Pack: 3S2P low-self-discharge AA NiMH, 3.6 V nominal, 5.0 Ah, 18 Wh; 2.5 Ah cells in two parallel strings.
- Radar: 24 GHz module, 28 mA at 3.3 V while active, 200 ms on every 2 s, 10 percent duty cycle.
- Average radar current: 2.8 mA at 3.3 V, about 2.9 mA at the 3.6 V pack after conversion.
- Daily load: about 80 mAh/day including standby, self-discharge and four alarm events, or 0.29 Wh.
- Peak: radar plus 868 MHz transmit plus siren is about 0.45 A at 3.6 V; radar alone is 28 mA.
- Solar example: 3 W panel, about 12 Wh on a clear December day and 1.2 Wh in rain.


## A radar detector is a duty-cycled sensor

A 24 GHz radar module can detect a walking person in a fraction of a second. Running it continuously at 28 mA would consume 672 mAh/day, far more than the rest of the detector. Pulsing the radar for 200 ms every 2 s reduces the average to 2.8 mA, while still giving five measurement windows each ten seconds. The firmware must decide how many windows confirm a target before raising an alarm; that decision trades detection latency against energy and false alarms.

The design should separate the radar duty cycle from the alarm verification burst. A first pass can use a longer 1 s window with the radar on for 400 ms, then reduce to 200 ms every 2 s in normal operation. When a target is seen, the controller can confirm with two or three active windows and then wake the radio. This is more efficient than running the radar continuously and gives better rejection of rain, foliage and passing cars.


| Operating mode | Radar on-time | Period | Duty cycle | Average radar current at 3.3 V |
| --- | --- | --- | --- | --- |
| Continuous | 100 percent | None | 100 percent | 28 mA |
| Fast search | 400 ms | 2 s | 20 percent | 5.6 mA |
| Normal search | 200 ms | 2 s | 10 percent | 2.8 mA |
| Low power | 100 ms | 2 s | 5 percent | 1.4 mA |
| Sleep between zones | 0 ms | Until schedule | 0 percent | Below 0.1 mA |



## Radar duty cycle becomes average current

At a 10 percent duty cycle, 28 mA becomes 2.8 mA. A 3.3 V LDO from a 3.6 V pack is only about 92 percent efficient, so the pack-side average is about 3.0 mA, or about 72 mAh/day. That single term is larger than the controller, radio and sensor standby combined. If the module accepts 3.3 V and the pack is 3.6 V nominal, a low-dropout regulator is acceptable; at end of discharge the pack may be 3.3 V, so the radar might need a small buck-boost or a lower-dropout part to hold regulation.

The radar's peak current is modest, 28 mA, but its pulsed current can couple into the 3.3 V analog supply and shift the detection threshold. Put a 100-220 uF low-ESR capacitor near the module, keep the radar ground separate from the MCU ground until the star point and avoid routing the 868 MHz antenna wire over the radar supply. These details are not battery issues, but they decide whether the confirmed target is real.


| Load | Current at 3.3 V | Duty cycle | Average at 3.3 V | Pack-side mAh/day |
| --- | --- | --- | --- | --- |
| 24 GHz radar front end | 28 mA | 10 percent | 2.8 mA | 72 |
| MCU, RTC and watchdog | 0.08 mA | 100 percent | 0.08 mA | 2.0 |
| 868 MHz receiver | 0.012 mA | 100 percent | 0.012 mA | 0.3 |
| Divider and charger | 0.020 mA | 100 percent | 0.020 mA | 0.5 |
| Pack self-discharge | not a current | 100 percent | Equivalent 0.21 mA | 5.0 |



## Alarm events add a small, visible charge

A radar detector may alarm only a few times a day in a stable outdoor site. Each event can wake the 868 MHz transmitter, flash an LED and sound a small siren for 20-30 s. At 0.35 A the siren costs about 0.83 mAh per 30 s event, so four events add only 3-4 mAh/day. The bigger risk is false alarms: twenty short siren bursts a day add 17 mAh and, more importantly, destroy customer trust. False-alarm control is therefore part of the energy design.

Use two-stage confirmation: the radar must see a target in two consecutive windows and the controller must check a simple motion pattern before sounding the siren. The 868 MHz transmitter can send an alarm message first, then the siren can be limited to a local fixed burst. If the site is indoors or in a covered porch, shorten the siren time and rely on the radio link. Use a piezo sounder or a small magnetic buzzer with an efficiency rating, not a general-purpose speaker.


| Event source | Current at 3.6 V | Duration | Charge per event | Events per day | mAh/day |
| --- | --- | --- | --- | --- | --- |
| Radar confirmation burst | 28 mA radar | 1 s | 0.008 mAh | 20 windows | 0.2 |
| 868 MHz alarm transmit | 60-120 mA | 1-2 s | 0.03-0.07 mAh | 4 | 0.2 |
| LED indicator | 8 mA | 5 s | 0.01 mAh | 4 | 0.04 |
| Siren | 350 mA | 30 s | 2.9 mAh | 4 | 11.7 |
| Siren with 20 false alarms | 350 mA | 30 s | 2.9 mAh | 20 | 58.3 |



## 3S2P voltage architecture and peak current

A 3S2P pack at 3.6 V matches a 3.3 V radar and MCU without the loss of a boost. The two parallel strings give 5.0 Ah and halve the pack impedance compared with a single 2.5 Ah string. The peak load is small: radar 28 mA, an 868 MHz transmit pulse of 120 mA, a siren of 350 mA and the MCU ripple. Even with all of them coincident, the pack current is under 0.5 A, or 0.1 C for a 5 Ah pack. The 2P arrangement is chosen for capacity and low sag, not because the peak is high.

The 3.3 V rail should be a buck converter or a low-dropout regulator with a 1 A rating. A buck converter handles the falling pack voltage better and has lower loss at 3.3 V if the pack is above 3.8 V during charge. A low-dropout regulator is simpler and has no switching noise near the radar, but it wastes the difference between pack and 3.3 V. For a 3.6 V pack and a 28 mA radar, the loss is small; still, check the LDO's dropout at -10 C and at end of discharge.


| Architecture | Pack voltage | Radar rail | Pack capacity | Peak pack current | Decision |
| --- | --- | --- | --- | --- | --- |
| 3S2P AA 5.0 Ah | 3.6 V | LDO or buck to 3.3 V | 5.0 Ah | About 0.45 A | Preferred |
| 3S1P AA 2.5 Ah | 3.6 V | LDO or buck | 2.5 Ah | About 0.45 A | Half the reserve |
| 2S2P AA 5.0 Ah | 2.4 V | Boost to 3.3 V | 5.0 Ah | About 0.75 A | Extra conversion loss |
| 4S1P AA 2.5 Ah | 4.8 V | Buck to 3.3 V | 2.5 Ah | About 0.35 A | Capacity too low |
| 3S1P 18650 3.4 Ah | 3.6 V | LDO or buck | 3.4 Ah | About 0.45 A | Sealed alternative |



## Monthly self-discharge is the quiet-day load

For a 5.0 Ah pack at 3 percent per month, self-discharge is about 5 mAh/day. That is more than the MCU and radio standby combined and almost equal to the difference between a 10 percent and 5 percent radar duty cycle. Low-self-discharge cells are therefore mandatory for a solar radar detector, especially when the panel is shaded in winter. A conventional cell at 15 percent per month would lose 25 mAh/day, adding 30 percent to the daily budget without detecting anything moving.

Check self-discharge after the pack has been stored at 50 percent state of charge for 28 days at 25 C. For production, confirm the cell is the same low-self-discharge model as the qualification sample. A supplier may switch to a higher-capacity conventional cell without changing the wrap; that change is visible in a storage-loss test but not in a one-off capacity check. Keep the cell model and lot on the pack label and in the test record.


| Cell type | Self-discharge | Lost per day on 5.0 Ah | Share of 80 mAh/day | Verdict |
| --- | --- | --- | --- | --- |
| Conventional NiMH | 15-20 percent/month | 25-33 mAh | 31-41 percent | Reject |
| Low-self-discharge | 2-3 percent/month | 3.3-5.0 mAh | 4-6 percent | Required |
| Aged low-self-discharge | 3-4 percent/month | 5-6.7 mAh | 6-8 percent | Design margin |
| Lithium primary, not rechargeable | About 1 percent/year | Negligible | Not solar | Not this product |



## Solar panel, winter yield and shading

A 3 W panel on the radar mounting pole is exposed to the same weather as the detector but may be tilted differently. In a northern December a clean 3 W panel at 30-40 degrees tilt might deliver 10-14 Wh on a clear day, 6-8 Wh with haze, 2-4 Wh in heavy overcast and 0.8-1.5 Wh in rain. The detector needs 0.29 Wh/day, so the energy margin is large unless the panel is shaded by a wall, eave or vegetation. Measure the site at noon in December before choosing the mounting point.

The panel and radar share a pole, so wind loading and cable routing matter. A pole-mounted radar should face the detection zone and the panel should face the equator with no shadow from the detector housing. Keep the radar radome above the panel if possible; a panel directly in front of the radar can reflect the 24 GHz signal and create a permanent false target. Separate the radar and panel by at least 0.5 m or put them on opposite sides of the pole.


| December condition | 3 W panel yield | Daily load | Energy margin | Operational meaning |
| --- | --- | --- | --- | --- |
| Clear, cold, clean panel | 10-14 Wh | 0.29 Wh | +9.7 to +13.7 Wh | Full charge by midday |
| Thin haze | 6-8 Wh | 0.29 Wh | +5.7 to +7.7 Wh | Normal recovery |
| Heavy overcast | 2-4 Wh | 0.29 Wh | +1.7 to +3.7 Wh | Recovers daily |
| Rain or wet snow | 0.8-1.5 Wh | 0.29 Wh | +0.5 to +1.2 Wh | Draws a little reserve |
| Panel half shaded at noon | 3-5 Wh | 0.29 Wh | +2.7 to +4.7 Wh | Acceptable if shading brief |



## Cold operation, radome and false-alarm immunity

The NiMH pack loses capacity at -10 C, but the 0.45 A peak is only 0.09 C for a 5 Ah pack, so voltage sag is modest. The bigger cold issue is the radar module. A 24 GHz front end without temperature compensation can shift its oscillator and detection threshold as the enclosure cools. Choose a module with a temperature-compensated oscillator or a crystal reference, and characterize detection range at -10 C and 25 C before fixing the threshold.

The radome must be transparent at 24 GHz and kept dry. Condensation on the inside of the dome, metal paint, a mounting bracket in the beam or a nearby moving tree can all create false alarms. Use a molded ABS or PC radome with a consistent wall thickness, no metallic coating and a drain or breathable membrane away from the antenna. Test the installed detector with a person walking at the specified speed and with rain, a passing car and foliage movement; false-alarm immunity is part of the product, not an optional extra.


| Issue | Effect | Design measure | Verification |
| --- | --- | --- | --- |
| Cold oscillator drift | Range and threshold change | TCXO or compensated module | Chamber detection test at -10 C |
| Condensation | Attenuation and reflection | Sealed radome, vent away from antenna | Humidity and rain test |
| Metallic paint | Radar blockage | Specify non-metallic finish | Inspect BOM and sample |
| Moving foliage | False alarms | Two-window confirmation and pattern filter | Field trial for 14 days |
| Panel reflection | Permanent false target | Separate panel and radar by 0.5 m | Walk test and static test |



## Daily ledger and design freeze

The normal daily load is about 80 mAh/day: 72 mAh for the radar, 2 mAh for the MCU, 0.3 mAh for the radio receiver, 0.5 mAh for the divider and 5 mAh for self-discharge, plus a few mAh for alarms. A 5.0 Ah pack aged to 80 percent and derated at -10 C to 78 percent still holds about 3.1 Ah, or more than 35 days without sun at 80 mAh/day. The pack is not large by accident; it gives the detector a month of reserve and keeps the radar duty cycle stable through a cloudy week.

The freeze criteria are simple: at -10 C the radar detects a walking person at the specified range, the 868 MHz link reports an alarm, the pack voltage stays above the 3.3 V rail's dropout during a siren burst, and the sleep current including radar off-time is below 0.15 mA. If those pass, the 3S2P 5.0 Ah low-self-discharge pack is a sound choice. If they do not, reduce the radar duty cycle or improve the regulator before increasing cell count.


| Check | Target | Measured on | Action if failed |
| --- | --- | --- | --- |
| Sleep current, radar off | Below 0.15 mA at 3.6 V | Production sample | Find leakage or regulator quiescent |
| Average radar current | Below 3.0 mA at 3.3 V | Current integrator | Adjust duty cycle or module |
| Peak pack current | Below 0.6 A | Oscilloscope | Add bulk capacitor or limit siren |
| Cold detection | Meets range at -10 C | Chamber walk test | Change module or threshold |
| False alarms | No more than 1 per 7 days | Field trial | Improve confirmation logic |
| Charge inhibit | Below 0 C, current under 1 mA | NTC and charger | Fix NTC bond or firmware |

## Syndication and live links

- Canonical Ueeshop article: https://weijiangpower.com/news/solar-mmwave-radar-detector-nimh-pack-pulsed-rf-standby
- GitHub note: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH70-S19A.md
- Series index: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH70-INDEX.md
- LinkedIn company page: https://www.linkedin.com/company/weijiang-power
- Telegram channel: https://t.me/weijiangpower
- WhatsApp channel: https://whatsapp.com/channel/0029Vb9GVbiADTO7kZ926F3e

All currents, energies and runtimes are design values. Verify the actual radar duty cycle, RF transmit bursts, siren pulse load, false-alarm rate, cold capacity and local winter solar yield before production.

