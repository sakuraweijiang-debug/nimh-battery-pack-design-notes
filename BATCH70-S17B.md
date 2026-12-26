# Selecting a NiMH Pack for a Solar 4G PTZ Security Camera: 6S vs 2S, Cold Capacity and Peak Current

**Series:** Solar 4G PTZ Security Camera NiMH Power · S17B · B · Selection and design  
**Canonical:** https://weijiangpower.com/news/solar-4g-ptz-camera-nimh-pack-selection-6s-2s-cold-peak-current  
**Publisher:** Weijiang Power (Huizhou Shenzhou Super Power Technology)  
**Scope:** NiMH cells and packs. Lithium is mentioned only as a boundary, not as a product claim.

The load profile of a solar 4G PTZ camera is dominated by two requirements that pull cell selection in opposite directions: very low standby loss over months, and a short high-current pulse when LTE, IR and motors overlap. Nickel-metal hydride remains attractive for hot-car and eave installations because it is safer than lithium in sustained high ambient and has a well-understood low-voltage architecture. The task is to choose a series count, cell size and electrode design that do not sacrifice one requirement for the other.

This selection paper compares the common 2S and 6S approaches and shows why a 6S AA pack is often the better match for a 3.8 V modem and a 5 V motor rail. Values are representative and should be confirmed against the chosen cell datasheet and pack measurements.


## Key facts at a glance

Selection targets for the reference solar 4G PTZ camera; all currents are at the named rail unless stated.

- Load rails: 3.8 V LTE and video, 5.0 V pan-tilt, 3.3 V logic and IR.
- Continuous pack peak: about 1.3 A; 0.2 s inrush about 2.5 A; daily energy around 0.4-1.0 Wh.
- Candidate 1: 6S1P AA, 7.2 V, 4.5 Ah, 32.4 Wh; buck converters with 85-90 percent efficiency.
- Candidate 2: 2S2P AA, 2.4 V, 5.0 Ah, 12 Wh; boost converters must carry the full LTE and motor load.
- Low-self-discharge cells are preferred: roughly 3 percent/month at 20-25 C instead of 15-20 percent/month for conventional cells.
- Cell internal impedance and low-temperature discharge are more important than a few hundred mAh of extra rated capacity.
- Use a matched pack, an NTC bonded to the cells, a 30-50 percent SoC storage target and charge inhibition below 0 C.
- Request UN 3496 transport evidence and IEC 62133-1 cell and pack safety reports for the exact cell family.


## Start with the load requirement

A pack selection exercise becomes manageable when the load is expressed as four requirements: quiescent current, average daily energy, maximum continuous current and short-circuit or stall current. For this camera the quiescent requirement is below 0.25 mA, the average daily load is roughly 0.4-1.0 Wh depending on events, the continuous peak is about 1.3 A and the 0.2 s inrush is about 2.5 A. The first two favor capacity and low self-discharge; the last two favor low internal impedance and a converter architecture that can use the pack voltage efficiently.

The camera also has a cold-start requirement. A winter installation at -10 C must still attach to LTE and pull a locked or stiff motor. Testing only at 25 C will hide both capacity loss and voltage sag, so the selection table should include a cold pulse column, not just a capacity column.


| Requirement | Target | Why it matters | Verification |
| --- | --- | --- | --- |
| Sleep current | Below 0.25 mA at pack | Standby and self-discharge dominate most days | Energy profiler over 30 min |
| Daily energy | 0.4-1.0 Wh | Panel and reserve sizing | Event ledger plus soak |
| Continuous current | 1.3 A at 7.2 V | LTE stream, IR and motors | 48 h event capture |
| Short inrush | 2.5 A for 0.2 s | Motor start and stall | Current probe at -10 C |
| Cold capacity | At least 0.7 x nameplate at -10 C | Winter autonomy | Cell datasheet and chamber test |



## 6S versus 2S: converter current, not cell count alone

With two NiMH cells in series, the pack sits near 2.4 V and must boost to both 3.8 V and 5 V. A 2.5 A motor pulse then becomes more than 5 A at the 2.4 V pack before converter losses. That is difficult for AA cells, PCB traces and a compact boost stage, and it produces more heat inside a sealed camera. A 6S pack at 7.2 V steps down to both rails; the same output power draws far less current from the cells, and a buck converter is generally more efficient at this power level.

The 6S approach has a wider pack voltage range: six cells can fall to about 6.0 V under load and rise to about 8.4 V during equalization. The 3.8 V and 5 V converters must tolerate that range, and the charger must be able to deliver the full charge voltage from a 12 W panel. With good MPPT and a 1.5 A charge current, the 4.5 Ah pack remains comfortably within a 0.33 C charge rate, which is moderate for NiMH.


| Architecture | Nominal pack | Motor pulse current at pack | Converter type | Main trade-off |
| --- | --- | --- | --- | --- |
| 2S2P AA, 5.0 Ah | 2.4 V | About 5.2 A for 2.5 A at 5 V | Boost | High current, more loss and heat |
| 4S1P AA, 2.5 Ah | 4.8 V | About 2.1 A for 2.5 A at 5 V | Buck-boost or buck | Borderline at cold and aged |
| 6S1P AA, 4.5 Ah | 7.2 V | About 1.3 A | Buck | Lower current; needs 6-cell management |
| 6S1P 18650, 3.4 Ah | 7.2 V | About 1.3 A | Buck | Harder field replacement, sealed pack |
| 6S2P AA, 8.0 Ah | 7.2 V | About 1.3 A | Buck | Unnecessary energy, added size and cost |



## Low-self-discharge cells are mandatory

The camera can sit without a motion event for days. Conventional NiMH cells can lose 15-20 percent of capacity per month, which on a 4.5 Ah pack is 22-30 mAh/day, comparable to or larger than the active event budget. Low-self-discharge cells lose roughly 2-3 percent per month and are normally supplied partially charged. A supplier should state the storage loss test temperature and the preconditioning cycle, not only a bold label on the wrap.

A simple incoming check is to measure open-circuit voltage and capacity on ten cells after a 30-day rest at 25 C. Cells that have lost more than five percent of their initial 0.2 C capacity in that period deserve investigation. This test does not replace a full qualification, but it catches the common mistake of using a high-capacity conventional cell in a solar product where standby dominates.


| Cell type | Self-discharge, 25 C | Lost capacity on 4.5 Ah | Suitability | Comment |
| --- | --- | --- | --- | --- |
| Conventional high-capacity AA | 15-20 percent/month | 22-30 mAh/day | Poor for standby | Energy saved by events is lost while idle |
| Low-self-discharge AA | 2-3 percent/month | 3-4.5 mAh/day | Good | Need supplier storage data |
| Low-self-discharge 18650 | 2-3 percent/month | 2.3-3.4 mAh/day on 3.4 Ah | Good, sealed pack | Fewer cells and lower pack resistance |
| Aged LSD pack, 2 years | 3-4 percent/month plus capacity fade | Leaves about 80 percent capacity | Design margin required | Test aged packs, not only new cells |



## Voltage architecture for 3.8 V LTE and 5 V motors

The 3.8 V cellular rail is the most sensitive load because current steps are large and frequent. A synchronous buck converter with a 2.5-3 A rating and good load-transient response keeps the modem from reseting during LTE transmit. The 5 V motor rail can use a separate boost or buck-boost if the pack is below 5 V at end of discharge, but with six cells a buck converter covers the whole range. A small 3.3 V buck or LDO supplies logic and sensors; the IR array should not share the logic LDO because its pulse current would disturb the MCU.

Protection should be at the pack, not only at the load. A resettable fuse, reverse-polarity MOSFET, low-side current sense for fuel gauging and per-cell voltage monitoring during charge are minimum provisions. The charge controller must understand NiMH termination: negative delta voltage, a dT/dt guard, a time limit and a temperature window. A solar panel with no charge termination can overcharge a small pack during a clear weekend, so a dedicated NiMH charger IC is strongly preferred over a simple comparator.


| Rail | Load | Recommended converter | Design current | Key issue |
| --- | --- | --- | --- | --- |
| 3.8 V | LTE and H.265 encoder | Synchronous buck, 3 A | 1.6 A peak | Load-step recovery and input capacitor |
| 5.0 V | Two pan-tilt motors | Buck or buck-boost, 2.5 A | 2 x 0.7 A start | Ramp and stall detection |
| 3.3 V | MCU, PIR, sensors | Buck or LDO, 300 mA | 0.15 A | Keep noise away from PIR |
| 3.3 V | IR array and spotlight | Buck, 1.5 A | 0.45-0.9 A | Separate return and local capacitor |
| Pack charge | NiMH charger | Boost or buck MPPT | 1.5 A maximum | Temperature and dT/dt termination |



## Cold capacity and pulse voltage

Capacity derating at -10 C is commonly about 20-25 percent for standard NiMH. Low-self-discharge cells are not automatically superior in cold; their electrode formulation can trade some low-temperature performance for storage life. The selection must therefore compare datasheet curves at the actual discharge rate, 0.3 C rather than 0.05 C. A cell with a slightly lower room-temperature capacity but flatter voltage at -10 C may deliver more usable energy to the converter.

Impulse voltage sag matters more than a simple capacity multiplier. At 1.6 A, a 4.5 Ah AA cell is at roughly 0.36 C; at -10 C, internal resistance may double, and six aged cells could add 0.3-0.5 V of drop. The 3.8 V buck input must still be above its minimum. Measure ten aged packs after 300 cycles, because a fresh sample at room temperature tells the project almost nothing about a winter field failure.


| Condition | Capacity, % of 25 C | Cell resistance trend | Pack voltage at 1.6 A | Action |
| --- | --- | --- | --- | --- |
| 25 C, new | 100 | Reference | About 6.8-7.0 V | Baseline |
| 0 C, new | 88-92 | 1.2x | About 6.6-6.8 V | Check converter margin |
| -10 C, new | 75-80 | 1.8-2.2x | About 6.2-6.6 V | Use cold-tested cells |
| -10 C, aged 300 cycles | 68-72 | 2.2-2.6x | About 5.9-6.3 V | Increase capacity or lower internal resistance |
| -20 C, new | 62-68 | 2.5-3x | About 5.8-6.2 V | Only with a cold-rated design |



## Charge control on a solar panel

A 12 W panel with an 18 V maximum-power voltage should feed a buck MPPT controller, not a simple series regulator. The charger needs to start at low irradiance, charge at up to 1.5 A, taper near full charge and terminate on NiMH criteria. The 0 C charge inhibit must be hardware-backed by the pack NTC and firmware; a panel voltage reading cannot tell whether the cells are safe to charge.

NiMH has a high charge efficiency near 90 percent, but only if it is not overcharged. A 4.5 Ah pack at 1.5 A is a 0.33 C charge, which is gentle enough for a small panel and keeps the temperature rise low. If the camera wakes for a motion event during charging, the charger should reduce current or pause if the pack NTC rises above 45 C, then resume after the event. The energy lost by pausing is smaller than the risk of a hot pack in a sealed housing.


| Control | Setting | Benefit | Risk if omitted |
| --- | --- | --- | --- |
| MPPT input | 18 V panel, 12 W | More energy in low light | 16-30 percent yield loss |
| Charge current | 1.5 A maximum, 0.33 C | Low heating | Overcharge and short cell life |
| Termination | -dV, dT/dt, timer | Full charge without heating | Venting or cell dry-out |
| Temperature window | 0-45 C | Safe charge | Gas generation below 0 C, damage above 45 C |
| NTC placement | Bonded to cell body | True cell temperature | False reading from ambient air |



## Pack construction and mechanical fit

A six-cell AA pack in an outdoor camera should be welded, not held by a loose plastic carrier. Spot-welded nickel tabs reduce contact resistance and vibration movement. Cells should be matched in groups of six within a narrow capacity band, and the pack should have a firm flame-retardant sleeve, a potting-free low thermal resistance path to the NTC and a strain-relieved wire harness. The pack must not press on a PCB or block the antenna keep-out.

The enclosure also sets the thermal environment. A sealed black camera in summer sun can reach 55-65 C inside, well above the 45 C charge limit. A light-colored or ventilated solar module and a charger that pauses above 45 C will do more for life than adding extra cells. Keep the NTC on the cell body and keep the pack away from the LTE power amplifier and the 5 V regulator.


| Item | Specification | Inspection | Why |
| --- | --- | --- | --- |
| Cell matching | Capacity within 2-3 percent | Supplier report and sample check | Prevents reverse polarity of weak cell |
| Connection | Spot-welded nickel tabs | Pull test and 20 mOhm resistance check | Vibration and contact resistance |
| NTC | 10 kOhm B 3435 | Thermal epoxy or polyester tape to cell | Charge safety |
| Harness | Strain relief, keyed connector | Tug test and continuity | Field reliability |
| Pack tolerance | No sharp edge, no pressure on PCB | Drop and vibration check | Creep and short-circuit risk |



## Supplier evidence and selection decision

The supplier should provide the exact cell model, a current datasheet, IEC 62133-1 cell and pack reports, UN 3496 transport test summary, a storage-loss test and a capacity-versus-temperature curve at 0.2 C and 0.5 C. Do not accept a report for a different cell or a generic 18650 or Li-ion certificate. A factory audit or incoming sample inspection is also needed because low-self-discharge performance varies by production lot and storage age.

For this camera the selection decision is a 6S1P low-self-discharge AA pack at 4.5 Ah with a bonded NTC and a 3 A buck converter for the 3.8 V rail. It has enough reserve for 20 days at 160 mAh/day, a moderate charge rate with a 12 W panel and a peak current within the safe operating area of a matched AA cell. If the camera is redesigned for a sealed 18650 pack, the same 6S architecture with 3.4 Ah cells can reduce volume, but field replaceability and shipping documentation must be re-evaluated.


| Selection criterion | 6S1P AA 4.5 Ah | 6S1P 18650 3.4 Ah | 2S2P AA 5.0 Ah | Decision |
| --- | --- | --- | --- | --- |
| Energy | 32.4 Wh | 24.5 Wh | 12 Wh | AA 6S |
| Peak current | 1.3 A continuous, 2.5 A inrush | 1.3 A, 2.5 A | 5.2 A from 2.4 V | AA 6S |
| Field replacement | Easy, standard AA | Sealed pack | Easy | AA 6S |
| Cold reserve | About 3.2 Ah at -10 C aged | About 2.4 Ah | About 3.5 Ah but high current | AA 6S |
| Cost and availability | Low, wide supply | Higher, shipping controls | Low | AA 6S |
| Recommendation | Preferred for outdoor camera | Alternative if sealed | Reject for PTZ peak | 6S1P AA LSD |

## Syndication and live links

- Canonical Ueeshop article: https://weijiangpower.com/news/solar-4g-ptz-camera-nimh-pack-selection-6s-2s-cold-peak-current
- GitHub note: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH70-S17B.md
- Series index: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH70-INDEX.md
- LinkedIn company page: https://www.linkedin.com/company/weijiang-power
- Telegram channel: https://t.me/weijiangpower
- WhatsApp channel: https://whatsapp.com/channel/0029Vb9GVbiADTO7kZ926F3e

All currents, energies and runtimes are design values. Verify the actual PIR standby current, LTE attach and streaming peaks, dual-axis motor inrush, cold capacity and local December solar yield on the production sample before release.

