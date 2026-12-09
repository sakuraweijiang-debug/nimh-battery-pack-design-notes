# Selecting and Sizing NiMH Packs for Solar Access Control: 10S 12 V, 20S 24 V, Strike Inrush and Solar Autonomy

**Series:** Solar Access Control NiMH Power · S03B · B · Selection and design  
**Canonical:** https://weijiangpower.com/news/selecting-sizing-nimh-packs-solar-access-control-10s-12v-20s-24v-strike-inrush-solar-autonomy  
**Publisher:** Weijiang Power (Huizhou Shenzhou Super Power Technology)  
**Scope:** NiMH cells and packs. Lithium is mentioned only as a boundary, not as a product claim.

Access control is a low-energy, high-availability application. The pack rarely works hard, but it must be ready every time a card is presented, every time a gate command arrives and every time the network sends a firmware update. The design problem is availability, not power density.

This paper is the selection and design paper in the solar access-control series. It works through 10S and 20S architectures, capacity for 3-day autonomy, strike inrush, magnetic lock loads, charge control and the thermal rules for an outdoor pedestal. The third paper covers the system and component standards.


## Key facts at a glance

The examples use a 60 Wh/day, 80-call pedestal at 24 V. The method applies to 12 V systems with the current doubled and the cell count halved.

- 10S is 12 V nominal: best for 12 V controllers, strikes and locks; current is twice the 24 V case for the same power.
- 20S is 24 V nominal: best for 24 V intercoms and long cable runs; lower current and lower loss.
- Capacity: a 3-day, 60 Wh/day pedestal needs about 180 Wh usable, or 265 Wh nameplate after 80% DoD and 85% cold derating.
- Strike inrush: a 12 V strike can draw 1–2 A for a few milliseconds; the protection board and controller output must handle it.
- Magnetic lock: a continuous 0.4 A load adds 115 Wh/day at 12 V; it changes the panel and battery size completely.
- Charge control: −ΔV or dT/dt, temperature sensing, no charge below 0 °C.
- Thermal: separate the pack from the camera and radio; use a reflective housing and a breathable membrane.
- Service: a 20S pack is a technician-replaceable unit, not a user-serviceable item.


## Choose 12 V or 24 V from the controller and the lock

The controller, reader and lock voltage decide the architecture. A 12 V controller with a 12 V strike and a 12 V maglock is a natural 10S system. A 24 V intercom with a 24 V strike and a 24 V gate relay is a natural 20S system. Mixing voltages with DC-DC converters adds loss and failure modes.

The cable run also matters. A pedestal at the end of a long driveway may have 20–30 m of cable. At 12 V and 2 A, a 1 mm² cable drops about 1.1 V over 30 m, which is 9% of nominal. At 24 V and 1 A, the same cable drops 0.55 V, which is 2.3%. The higher voltage is more forgiving of a long run.

The practical rule is to match the highest-power device, usually the lock or the intercom, and use a DC-DC converter only for the reader if necessary. The pack should be close to the controller to keep the strike pulse short.


| Architecture | Nominal | Best use | Cable note |
| --- | --- | --- | --- |
| 10S | 12 V | 12 V controller and strike | Short cable, high current |
| 20S | 24 V | 24 V intercom and strike | Long cable, lower loss |
| 2P10S | 12 V | Long autonomy | Larger enclosure |
| 2P20S | 24 V | Long autonomy and long cable | Heavy pack |
| 10S + 24 V converter | 12 V | Mixed loads | Avoid for strike |



## Capacity: standby dominates, so size on the daily floor

The daily energy is mostly standby. A 24 V pedestal with 80 mA standby uses 46 Wh/day; a 12 V pedestal with 160 mA uses the same 46 Wh/day. The camera, network and reader are the continuous loads. The strike is a pulse and contributes almost nothing to the daily energy, but it sets the peak current.

A 3-day autonomy at 60 Wh/day is 180 Wh usable. At 80% depth of discharge, the nameplate is 225 Wh. At 85% cold derating, it is 265 Wh. A 20S 12 Ah pack at 24 V stores 288 Wh, which is a good match. A 20S 7 Ah pack stores 168 Wh and would give about 2.2 days at 60 Wh/day before derating.

The pack should be sized so that it does not deep-cycle every day. A 288 Wh pack with a 60 Wh daily load cycles at about 21% DoD, which is good for life. A 168 Wh pack cycles at 36% DoD, which is still acceptable but leaves less margin for cloudy days.


| Case | Daily Wh | Autonomy | Usable Wh | Nameplate at 0.8/0.85 |
| --- | --- | --- | --- | --- |
| Small 12 V | 30 | 2 days | 60 | 88 Wh |
| Residential 24 V | 60 | 3 days | 180 | 265 Wh |
| Video 24 V | 90 | 3 days | 270 | 397 Wh |
| Gate + access | 110 | 3 days | 330 | 485 Wh |
| Cold site | 60 | 4 days | 240 | 353 Wh |



## Cell selection: energy density versus pulse capability

An access-control pack is not a power tool pack. The continuous current is low, and the strike pulse is short. A high-capacity cell is usually a better choice than a high-rate cell, because the pack needs energy for 3 days of standby, not 20 A for 10 seconds. The cell should still have enough pulse capability to supply the strike without excessive sag.

A 20S 12 Ah pack with 150 mΩ total resistance at a 2 A strike pulse drops 0.3 V, which is 1.25% of nominal. That is acceptable. A 20S 7 Ah pack with 250 mΩ drops 0.5 V, which is still acceptable for the strike but leaves less margin for the camera and the network module. The pack designer should measure the pulse with the production cable.

The cell format should be chosen for the enclosure. AA cells are easy to service but require many parallel strings for 12 Ah. 18650-size NiMH cells give more energy per volume and are a better fit for a sealed pedestal. Sub-C cells are a compromise for high-current pulses but are larger and heavier.


| Cell type | Capacity | Pulse capability | Best use |
| --- | --- | --- | --- |
| AA NiMH | 2,000–2,700 mAh | Medium | Serviceable small packs |
| 18650-size NiMH | 3,500–4,500 mAh | Medium | Sealed pedestal packs |
| Sub-C NiMH | 2,500–4,000 mAh | High | Strike-heavy packs |
| Prismatic NiMH | 1,000–3,000 mAh | Low–medium | Thin enclosures |
| 2P strings | Double capacity | Improved | 12 Ah and above |



## Charge control and the solar controller

The solar controller must charge the NiMH pack with a proper profile. A PWM controller with a fixed output voltage is not enough; it will overcharge the pack. An MPPT controller with a NiMH charge profile and temperature sensing is the right choice for a 45 W panel.

The charge current should be limited to 0.1–0.2C. A 20S 12 Ah pack at 0.2C accepts 2.4 A, which is 58 W at 24 V. A 45 W panel cannot exceed that, so the charger current limit is not the bottleneck. A 100 W panel could exceed it, and the charger must limit the current.

The charger should also protect against reverse current at night and against over-discharge by the load. A low-voltage disconnect at 20–21 V for a 24 V pack protects the cells and keeps enough energy for one more strike. The disconnect should be above the controller's own brown-out threshold, not below it.


| Charge parameter | Typical value | Why | Risk if ignored |
| --- | --- | --- | --- |
| Charge rate | 0.1–0.2C | Heat and termination | Overcharge |
| Termination | −ΔV or dT/dt | Full charge | Overcharge |
| Temperature limit | 0–45 °C | Cell chemistry | Leakage |
| Reverse current | Blocked | Night drain | Flat battery |
| Low-voltage disconnect | 20–21 V for 24 V | Protect cells | Deep discharge |
| Trickle | 0.01–0.03C | Maintain | Aging |



## Strike inrush and protection coordination

The strike is the highest current event in the system. A 12 V strike can draw 1–2 A for a few milliseconds, and the controller's output driver may be rated for only 1 A. The result is a blown driver or a reset. The design should use a relay or a dedicated strike driver, not the controller's logic output.

The battery protection board must also handle the strike pulse. A board rated for 3 A continuous and 5 A peak is usually enough for a single strike, but a magnetic lock plus a camera plus a network module can exceed that. The protection board should be sized for the sum of the continuous loads plus the strike peak, not just the strike.

The cable between the pack and the controller should be short and thick enough to keep the pulse voltage drop low. A 1 mm² cable at 2 A and 5 m drops about 0.18 V, which is acceptable. A 0.5 mm² cable drops 0.36 V, which may be enough to reset the controller. The connector should be rated for the pulse current.


| Load | Current | Duration | Protection action |
| --- | --- | --- | --- |
| Strike | 1–2 A | 3–5 s | Relay or dedicated driver |
| Maglock | 0.3–0.5 A | Continuous | Separate output |
| Camera | 0.2–0.4 A | Active | Regulated rail |
| Network | 0.05–0.15 A | Continuous | Bulk capacitor |
| Total peak | 2–3 A | Milliseconds | 5 A protection headroom |



## Thermal design for an outdoor pedestal

The pedestal housing is often black anodized aluminium or powder-coated steel. In direct sun it can reach 60 °C, and the camera and radio add their own heat. The pack should be mounted in a shaded compartment with an air gap from the electronics. A reflective cover or a light colour reduces the solar gain.

In winter, the pack should be insulated from the cold metal. A closed-cell foam box and a gasket can keep the cells 5–10 °C warmer than the ambient air. A heater may be needed in severe climates, but it must be included in the energy budget. A 3 W heater for 8 hours is 24 Wh, which is 40% of a 60 Wh daily load.

Condensation is the hidden failure. A sealed housing that breathes with temperature cycles can pull moisture through the cable glands. A breathable membrane, a desiccant pocket and a drain path are part of the design. The pack should be tested for damp heat and thermal cycling, not just IP65.


| Thermal measure | Effect | Energy cost | Best use |
| --- | --- | --- | --- |
| Shade | −5–10 °C in summer | 0 Wh | All sites |
| Reflective cover | −3–8 °C in summer | 0 Wh | Hot sites |
| Insulated box | +5–10 °C in winter | 0 Wh | Cold sites |
| 3 W heater | Keeps above 0 °C | 24 Wh/day | Severe cold |
| Breathable vent | Stops condensation | 0 Wh | Humid sites |



## Mechanical and service rules

A 20S 12 Ah pack can weigh 5–7 kg. The pedestal must be designed to carry that mass, and the pack must be restrained so it does not move during a door strike or a wind gust. The terminals should be recessed, the connector keyed and the cable gland rated for the cable.

The pack should be replaceable by a technician in the field. A sealed pack with a keyed connector and a clear label is easier to service than a pack with loose cells. The installation manual should state the torque, the cable route, the minimum bend radius and the low-voltage disconnect procedure.

The label should include the chemistry, voltage, capacity, energy in Wh, the charge voltage and the warning text. A pack that is shipped as a spare should have the UN 3496 marking and the terminal protection. The service kit should include a torque wrench, a replacement gasket and a desiccant pack.


| Mechanical item | Requirement | Test | Risk |
| --- | --- | --- | --- |
| Pack retention | No movement | Vibration | Chafing |
| Terminal protection | Recessed | Probe | Short |
| Cable gland | Correct torque | IP65 | Water ingress |
| Connector | Keyed | Reverse polarity | Damage |
| Label | Chemistry and rating | Visual | Misconnection |



## A selection checklist for an access-control project

The checklist below is the minimum set of decisions for an access-control pack. It should be completed before the pack is quoted and reviewed with the installer. The next paper covers the system and component standards that the product must meet.

The most common mistake is to size the pack on the reader current alone. The camera, network module and lock are the loads that actually decide the daily energy and the peak current. A checklist that records all four is more useful than a datasheet capacity comparison.


| Decision | Option A | Option B | Recommended |
| --- | --- | --- | --- |
| Voltage | 10S 12 V | 20S 24 V | Match controller and lock |
| Capacity | 7 Ah | 12 Ah | 12 Ah for 3-day autonomy |
| Cell type | High-capacity | High-rate | High-capacity |
| Protection | 3 A | 5 A | 5 A peak |
| Charger | PWM | MPPT | MPPT for 45 W panel |
| Heater | None | 3 W | 3 W for severe cold |
| Enclosure | Sealed | Vented | Sealed with membrane |

## Syndication and live links

- Canonical Ueeshop article: https://weijiangpower.com/news/selecting-sizing-nimh-packs-solar-access-control-10s-12v-20s-24v-strike-inrush-solar-autonomy
- GitHub note: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH62-S03B.md
- Series index: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH62-INDEX.md
- LinkedIn company page: https://www.linkedin.com/company/weijiang-power
- Facebook brand page: https://www.facebook.com/profile.php?id=61593945272969
- WhatsApp channel: https://whatsapp.com/channel/0029Vb9GVbiADTO7kZ926F3e

All capacities and runtimes are design values. Verify the actual load profile, solar yield, charge termination and enclosure temperature before production.

