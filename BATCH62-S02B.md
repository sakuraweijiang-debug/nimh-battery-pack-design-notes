# Selecting and Sizing NiMH Packs for Solar Gate Openers: 10S and 20S, 12 V and 24 V, Cycle Budget and Cold Weather

**Series:** Solar Gate Openers NiMH Power · S02B · B · Selection and design  
**Canonical:** https://weijiangpower.com/news/selecting-sizing-nimh-packs-solar-gate-openers-10s-20s-12v-24v-cycle-budget-cold-weather  
**Publisher:** Weijiang Power (Huizhou Shenzhou Super Power Technology)  
**Scope:** NiMH cells and packs. Lithium is mentioned only as a boundary, not as a product claim.

A gate opener pack is sized by the worst day, not the average day. The worst day has a cold morning, a stiff gate, a visiting delivery van, a keypad backlight left on and a cloudy sky. The pack must start the motor at that moment, and it must still have enough energy to run the standby load until the sun returns.

This paper is the selection and design paper in the solar gate opener series. It works through 10S and 20S architectures, capacity for 3-day autonomy, cell choice for start current, charge control, heater budget and the mechanical rules that keep a heavy pack alive outdoors. The third paper covers the safety and certification tests.


## Key facts at a glance

The examples use an 82 Wh/day, 20-cycle residential gate at 24 V. The same method applies to 12 V systems; only the current and cell count change.

- 10S is 12 V nominal: best for 12 V operators and small residential gates; current is twice the 24 V case for the same power.
- 20S is 24 V nominal: the natural choice for 24 V operators and light-commercial gates; lower current and lower cable loss.
- Capacity: a 3-day, 82 Wh/day gate needs about 246 Wh usable, or 360 Wh nameplate after 80% DoD and 85% cold derating.
- Start current: specify the protection board for the measured start pulse, not the running current; 15–30 A headroom is common.
- Cell choice: high-rate NiMH cells with low internal resistance are preferred over high-capacity cells for start-heavy gates.
- Charge control: −ΔV or dT/dt termination, temperature sensing, and no charge below 0 °C.
- Heater: a 2 W heater for 8 h adds 16 Wh/day; include it in the panel and battery budget.
- Mechanical: 20S packs are heavy; the enclosure, straps and terminals must carry the mass and resist vibration.


## Choose the voltage architecture first

The operator nameplate decides the architecture. A 12 V DC operator with a 12 V lock and 12 V access control is a natural 10S system. A 24 V operator with a 24 V lock and 24 V intercom is a natural 20S system. A 24 V operator can run from a 10S pack through a boost converter, but the converter must supply the start pulse, which is a expensive and failure-prone approach.

The voltage also sets the current for the same power. An 82 Wh/day load at 24 V averages 3.4 Ah/day; at 12 V it averages 6.8 Ah/day. The motor start current doubles at 12 V, so the protection board, cables and connectors must be larger. A 12 V system can be perfectly reliable, but it is less forgiving of a long cable run.

The practical rule is to match the operator voltage and keep the pack close to the operator. If the pack must be remote, use 24 V to reduce cable loss. If the site is a small 12 V gate with a short cable, 10S is simpler and cheaper.


| Architecture | Nominal | Operator | Best use |
| --- | --- | --- | --- |
| 10S | 12 V | 12 V DC | Small residential gate, short cable |
| 20S | 24 V | 24 V DC | Residential and light commercial |
| 10S + boost | 12 V | 24 V DC | Avoid if start current is high |
| 2P10S | 12 V | 12 V DC | Long autonomy, larger enclosure |
| 2P20S | 24 V | 24 V DC | Heavy gate, 3+ days autonomy |



## Capacity: use the winter daily load and the autonomy days

The capacity calculation starts with the winter daily load, not the summer load. A gate that uses 64 Wh/day in summer may use 82 Wh/day in winter because the motor runs longer, the heater runs and the standby load is unchanged. The battery must carry that load for the number of cloudy days the site requires.

A 3-day autonomy at 82 Wh/day is 246 Wh usable. At 80% depth of discharge, the nameplate is 307 Wh. At 85% cold derating, it is 362 Wh. A 20S 15 Ah pack at 24 V is 360 Wh, which is a good match. A 20S 8 Ah pack is 192 Wh and would give about 1.9 days at 82 Wh/day before derating, which is not enough for a cloudy winter site.

The depth of discharge should be chosen for cycle life. A gate that cycles 20 times a day may only discharge 10–20% of the pack on a sunny day, which is good for life. The pack should be large enough that it does not deep-cycle every day; the autonomy requirement naturally provides that margin.


| Case | Daily Wh | Autonomy | Usable Wh | Nameplate at 0.8/0.85 |
| --- | --- | --- | --- | --- |
| Light 12 V | 45 | 2 days | 90 | 132 Wh |
| Residential 24 V | 82 | 3 days | 246 | 362 Wh |
| Busy 24 V | 110 | 3 days | 330 | 485 Wh |
| Commercial 24 V | 150 | 4 days | 600 | 882 Wh |
| Cold site | 82 | 4 days | 328 | 482 Wh |



## Cell choice: start current before nameplate capacity

A gate opener is a high-rate load for a few seconds. The cell must deliver 5–15 A without excessive voltage sag, and it must do so after sitting at 60% state of charge on a cloudy day. A high-capacity cell with a thin current collector may have a higher internal resistance than a lower-capacity high-rate cell. The datasheet capacity alone is not enough.

The cell datasheet should include the internal resistance, the 10-second peak current at 50% state of charge, and the voltage curve at the expected current. If those are not available, the pack maker should test a sample at the actual start pulse. A 20S pack with 100 mΩ total resistance at 15 A drops 1.5 V, which is 6.25% of nominal; a 200 mΩ pack drops 3 V, which may brown out the control board.

The tab and interconnect design matters as much as the cell. A nickel tab that is too thin will heat up and add resistance. A spot weld with insufficient nugget area will fail after repeated thermal cycling. The pack should be designed for the start current, not for the average current.


| Cell type | Capacity | Internal resistance | Start suitability |
| --- | --- | --- | --- |
| High-rate AA | 1,800–2,200 mAh | Low | Good for small 12 V |
| Standard AA | 2,400–2,700 mAh | Medium | Light-duty 12 V |
| High-rate 18650-size | 3,000–3,800 mAh | Low–medium | Good for 20S |
| High-capacity 18650-size | 4,000–4,500 mAh | Medium–high | Autonomy, not start |
| Sub-C high-rate | 2,500–3,500 mAh | Low | Heavy gate, high current |



## Charge control and the solar controller interface

The solar controller and the NiMH charger are not the same device. The solar controller regulates the panel to charge the battery; the NiMH charger terminates the charge. A single MPPT controller with a NiMH profile can do both, but it must measure cell temperature and use a proper termination method. A controller with only a fixed absorption voltage is not suitable.

The charge current should be limited to what the panel can deliver and what the cells can accept. A 20S 15 Ah pack at 0.2C accepts 3 A, which is 72 W at 24 V. A 60 W panel cannot exceed that, so the charger current limit is not the bottleneck. A 120 W panel could exceed it, and the charger must limit the current to protect the cells.

The charger should also protect against reverse current from the battery to the panel at night. A blocking diode or a controller with a built-in reverse-current path is required. Without it, the panel can drain the battery through the controller's quiescent circuit, especially in a small system.


| Charge parameter | Typical value | Why | Risk if ignored |
| --- | --- | --- | --- |
| Charge rate | 0.1–0.2C | Heat and termination | Overcharge or slow charge |
| Termination | −ΔV or dT/dt | Detect full charge | Overcharge |
| Temperature limit | 0–45 °C | Cell chemistry | Leakage or venting |
| Reverse current | Blocked | Night drain | Flat battery |
| Trickle | 0.01–0.03C | Maintain | Aging at heat |
| Equalisation | Not applicable | NiMH is not lead-acid | Overcharge |



## Thermal design and heater budget

A gate operator enclosure is often a dark metal or plastic box in direct sun. In summer it can reach 55–65 °C, and in winter it can fall below −10 °C. The pack should be placed in a shaded compartment with an air gap from the controller and the motor. A thermal pad to the enclosure can help in cold weather but hurts in hot weather; the design must choose the dominant risk.

A heater is sometimes necessary to keep the pack above 0 °C for charging. A 2 W heater running for 8 hours uses 16 Wh, which is 20% of an 82 Wh daily load. The heater should be thermostatically controlled at 2–5 °C, and it should have a low-voltage cutoff so it does not drain the pack when the sun is absent.

Insulation is cheaper than heating. A closed-cell foam box around the pack, a reflective outer cover and a small air gap can raise the winter temperature by 5–10 °C without any electrical load. The pack should be tested in a thermal chamber with the production enclosure, not as a bare pack.


| Thermal measure | Effect | Energy cost | Best use |
| --- | --- | --- | --- |
| Insulated box | +5–10 °C in winter | 0 Wh | All cold sites |
| Reflective cover | −5–10 °C in summer | 0 Wh | All hot sites |
| 2 W heater | Keeps above 0 °C | 16 Wh/day at 8 h | Cold sites |
| Thermal pad | Conducts heat to case | 0 Wh | Controller heat reuse |
| Vent | Reduces summer peak | 0 Wh | Hot sites |



## Mechanical rules for a heavy outdoor pack

A 20S 15 Ah NiMH pack can weigh 6–9 kg. The enclosure, straps and terminals must carry that mass through vibration, wind and thermal expansion. A pack that is simply dropped into a plastic box will move, chafe the insulation and eventually short. The pack should be mechanically located, not just electrically connected.

The terminals should be recessed and protected against accidental short. The cable gland should be rated for the cable diameter and torqued to the manufacturer's specification. The pack should have a drain path if water enters, and the cells should not sit in a puddle. A breathable membrane can equalise pressure without letting liquid water in.

The service procedure should be defined before installation. A 20S pack is not a user-serviceable item; it should be replaced as a unit by a trained technician. The connector should be keyed and colour-coded to prevent reverse connection. The installation manual should state the torque, the cable route and the minimum bend radius.


| Mechanical item | Requirement | Test | Risk |
| --- | --- | --- | --- |
| Pack retention | No movement under vibration | Random vibration | Chafing and short |
| Terminal protection | Recessed or insulated | Probe test | Accidental short |
| Cable gland | Correct diameter and torque | IP66 | Water ingress |
| Drain path | No pooling | Spray test | Corrosion |
| Service disconnect | Keyed connector | Reverse polarity | Damage |



## Commissioning and handover

A gate pack should be commissioned with a load test, not just a voltage check. The installer should record the open-circuit voltage, the pack temperature, the standby current, the motor start current and the number of cycles completed during the test. The gate should complete ten full cycles without a low-voltage warning or a controller reset.

The handover should include the charge settings, the low-voltage disconnect point, the heater setpoint (if fitted) and the service interval. The owner should know that the gate will slow down or stop when the battery is low, and that the pack must be replaced by a technician. A label on the inside of the enclosure with the pack part number and the date of installation saves time at the next service.

The commissioning record is also the baseline for warranty. If the pack fails early, the record shows whether the site was correctly sized and whether the charger was set for NiMH. A pack that was commissioned with a lead-acid profile is not a manufacturing defect.


| Commissioning item | Target | Record | Fail action |
| --- | --- | --- | --- |
| Open-circuit voltage | 25.5–27.0 V for 20S | DMM reading | Charge or replace |
| Standby current | ≤ design value | Clamp meter | Find parasitic load |
| Motor start current | ≤ protection rating | Peak meter | Check pack or cable |
| Ten-cycle test | No reset | Cycle log | Check sag and charger |
| Low-voltage warning | Before cutoff | Controller event | Adjust threshold |
| Heater setpoint | 2–5 °C | Thermostat | Recalibrate |



## A selection checklist for a gate project

The checklist below is the minimum set of decisions for a gate pack. It should be completed before the pack is quoted, and it should be reviewed with the installer. A gate is a safety device, so the battery cannot be selected only on cost.

The next paper covers the standards that apply to the operator and the pack: IEC 60335-2-103, EN 12453, EN 12604, UL 325, IEC 62133-1, IEC 61951-2 and UN 3496. The test plan should be built from those standards, not from a generic battery datasheet.


| Decision | Option A | Option B | Recommended |
| --- | --- | --- | --- |
| Voltage | 10S 12 V | 20S 24 V | Match operator |
| Capacity | 8 Ah | 15 Ah | 15 Ah for 3-day autonomy |
| Cell type | High-rate | High-capacity | High-rate for start |
| Protection | 15 A | 30 A | 30 A for start pulse |
| Charger | PWM | MPPT | MPPT above 60 W |
| Heater | None | 2 W | 2 W for cold sites |
| Enclosure | Sealed | Vented | Sealed with membrane |

## Syndication and live links

- Canonical Ueeshop article: https://weijiangpower.com/news/selecting-sizing-nimh-packs-solar-gate-openers-10s-20s-12v-24v-cycle-budget-cold-weather
- GitHub note: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH62-S02B.md
- Series index: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH62-INDEX.md
- LinkedIn company page: https://www.linkedin.com/company/weijiang-power
- Facebook brand page: https://www.facebook.com/profile.php?id=61593945272969
- WhatsApp channel: https://whatsapp.com/channel/0029Vb9GVbiADTO7kZ926F3e

All capacities and runtimes are design values. Verify the actual load profile, solar yield, charge termination and enclosure temperature before production.

