# Selecting a NiMH Pack for a Solar 24 GHz Radar Detector: 3S2P, Low-Self-Discharge and Cold Operation

**Series:** Solar 24 GHz Radar Detector NiMH Power · S19B · B · Selection and design  
**Canonical:** https://weijiangpower.com/news/solar-24ghz-radar-detector-nimh-pack-3s2p-cold-operation  
**Publisher:** Weijiang Power (Huizhou Shenzhou Super Power Technology)  
**Scope:** NiMH cells and packs. Lithium is mentioned only as a boundary, not as a product claim.

A solar radar detector spends its energy on a pulsing 24 GHz front end, not on a motor or a siren. The pack must supply a steady average current for weeks, accept a small solar charge and still work on a cold morning. The choice is therefore driven by low self-discharge, predictable capacity and a voltage rail that matches the radar without an extra conversion stage.

This paper compares 3S2P, 2S2P and 4S architectures for a 24 GHz detector with an 868 MHz alarm link and a small siren. It then sets out cell matching, charge control, enclosure design and supplier evidence for a design review.


## Key facts at a glance

Reference requirements for a solar 24 GHz radar detector; replace with measured radar, radio and siren values for the actual design.

- Radar: 24 GHz front end, 28 mA at 3.3 V with 10 percent duty; average about 2.8 mA.
- Peak load: 0.45 A at 3.6 V including 868 MHz transmit and a 350 mA siren.
- Daily energy: about 80 mAh/day, or 0.29 Wh, including self-discharge and four alarm events.
- Preferred pack: 3S2P low-self-discharge AA, 3.6 V, 5.0 Ah, 18 Wh.
- Alternative: 3S1P 18650 NiMH, 3.6 V, 3.4 Ah, sealed pack.
- Charge: 3S NiMH, 4.35 V maximum, 0 C inhibit, NTC bonded to the cells.
- Solar: 3 W panel at the pole with no reflective object in the radar beam.


## Start with the average load, then the peak

The selection target is not the radar's 28 mA peak; it is the 2.8 mA average at 10 percent duty, plus the controller and radio standby. For a first design, set the pack capacity from the daily load and the required dark-day reserve. A 5 Ah pack at 80 mAh/day gives 62 days at nameplate, or about 39 days at -10 C with aging. A 2.5 Ah pack gives half that, which may still be enough for a sunny site but leaves little margin for shade.

The peak requirement is modest and should not drive a large cell. The 0.45 A system peak is 0.09 C for a 5 Ah pack and 0.18 C for a 2.5 Ah pack, both comfortable for a good AA cell. What matters is that the 3.3 V rail does not droop when the 868 MHz transmitter and siren fire together. Use a 1 A regulator, a local 100-220 uF capacitor and a star ground.


| Requirement | Target | Effect on selection | Verification |
| --- | --- | --- | --- |
| Radar duty cycle | 200 ms every 2 s | Average 2.8 mA | Current integrator |
| Daily energy | About 80 mAh/day | 5.0 Ah pack for reserve | 24 h soak |
| System peak | About 0.45 A | 2P for impedance margin | Siren and RF burst |
| Cold operation | -10 C detection | Capacity and regulator dropout | Chamber walk test |
| Self-discharge | 2-3 percent/month | Low-self-discharge cells | 28-day storage test |



## 3S2P versus 2S and 4S

A 3S2P pack at 3.6 V connects to a 3.3 V radar through a low-dropout regulator or a small buck. No boost is needed, so the radar sees a quiet supply and the average current stays close to its datasheet value. The two parallel strings give 5.0 Ah and lower impedance. This is the simplest architecture for a 3.3 V radar and the one chosen for the reference detector.

A 2S pack at 2.4 V boosts to 3.3 V and 5 V. At 10 percent radar duty, the boost runs in burst mode and may inject ripple into the radar supply; the input current is also higher. A 4S pack at 4.8 V buckles down to 3.3 V with good efficiency, but one 2.5 Ah string gives only half the capacity of the 3S2P and the charger needs a higher voltage. Unless the product needs a 5 V siren, 3S is the better match. A sealed 3S1P 18650 NiMH pack at 3.4 Ah is a compact alternative for a premium model.


| Pack | Nominal | Radar rail | Capacity | Efficiency | Decision |
| --- | --- | --- | --- | --- | --- |
| 3S2P AA LSD | 3.6 V | LDO or buck 3.3 V | 5.0 Ah | High | Preferred |
| 3S1P AA LSD | 3.6 V | LDO or buck 3.3 V | 2.5 Ah | High | Lower reserve |
| 2S2P AA LSD | 2.4 V | Boost 3.3 V | 5.0 Ah | Moderate | Ripple and higher input current |
| 4S1P AA LSD | 4.8 V | Buck 3.3 V | 2.5 Ah | High | Less capacity; higher charger voltage |
| 3S1P 18650 LSD | 3.6 V | LDO or buck | 3.4 Ah | High | Sealed premium option |



## Parallel strings need matching and layout

Two AA strings in parallel do not automatically share current equally. If one string has lower resistance, it delivers more current and ages faster. Buy cells from the same lot, sort within 2-3 percent capacity and similar AC impedance, and build the pack with equal wire lengths and a symmetric busbar. Spot-weld the parallel connections at both ends, not only at one end, so both strings see the same impedance.

At only 0.45 A peak, current sharing is not thermally critical, but it matters for capacity and cycle life. A mismatched parallel string can lose 10-15 percent of usable capacity over 300 cycles. Measure the current in each string during a 0.45 A pulse at -10 C if the pack allows a split harness. If the imbalance is above 10 percent, reject the pack or revise the busbar.


| Check | Method | Acceptance | Frequency |
| --- | --- | --- | --- |
| Capacity matching | 0.2 C discharge | Within 3 percent in a pack | Each lot |
| AC impedance | 1 kHz meter | Within 10 percent in parallel pairs | Each lot |
| Parallel current share | 0.45 A pulse, each string | Within 10 percent | Design validation |
| Busbar and wires | Four-wire resistance | Equal within 5 percent | First article |
| Tab weld | Pull and cross-section | No cold weld | First article and audit |



## Low-self-discharge cells and cold capacity

A 5 Ah pack that loses 3 percent per month loses 5 mAh/day; a conventional pack at 15 percent loses 25 mAh/day. In a solar detector that already waits through long cloudy periods, the difference is a 30 percent larger daily load. Specify low-self-discharge cells and ask for a 28-day and 90-day storage-loss curve. Check the actual production cells, because high-capacity conventional cells are often sold in similar wraps.

Cold capacity is about 0.78 at -10 C for a new low-self-discharge cell and about 0.70 after two years. The 5 Ah nameplate becomes about 3.5 Ah at -10 C aged. That is still 43 days at 80 mAh/day. The peak current is low, so the cold voltage sag is modest; the radar module's temperature drift is the larger risk. Test the pack and radar together in a chamber, not separately.


| Condition | Capacity multiplier | Usable from 5.0 Ah | Days at 80 mAh/day | Action |
| --- | --- | --- | --- | --- |
| 25 C, new | 1.00 | 5.0 Ah | 62 | Reference |
| 0 C, new | 0.90 | 4.5 Ah | 56 | Normal |
| -10 C, new | 0.78 | 3.9 Ah | 49 | Use TCXO radar |
| -10 C, 2-year aged | 0.70 | 3.5 Ah | 43 | Design margin |
| -20 C, new | 0.65 | 3.25 Ah | 40 | Confirm radar operating limit |



## Charge control and pack protection

A 3 W, 6 V panel feeds a buck charger set for 3S NiMH. The charge voltage should be about 4.35 V, with a current limit around 1 A, which is 0.2 C for a 5 Ah pack. Termination needs negative delta voltage and dT/dt, not a simple voltage cutoff. NiMH reaches full charge with a small voltage drop that is easy to miss when the charger is powered by a small panel; a timer and temperature slope provide a second guard.

Protect the pack against short circuit and reverse insertion. A resettable fuse, a series MOSFET for charge and discharge, and a keyed connector are appropriate. The NTC should be bonded to a cell in the middle of the pack, not placed on the PCB, and the charger must inhibit current below 0 C and above 45 C. If the radar is mounted on a pole in direct sun, expect the enclosure to reach 50-60 C; a charge pause is acceptable, but the pack must not vent or swell.


| Parameter | Setting | Reason | Verification |
| --- | --- | --- | --- |
| Pack | 3S NiMH, 3.6 V, 5.0 Ah | Matches radar rail | Nominal and end voltage |
| Charge voltage | 4.35 V maximum | 3S NiMH full charge | Charge curve |
| Charge current | 1 A maximum, 0.2 C | Low heating | Panel simulator |
| Termination | -dV and dT/dt | Avoid overcharge | Full-charge test |
| Temperature | 0-45 C | Safe NiMH charge | Chamber sweep |
| Protection | Fuse, MOSFET, keyed connector | Short and reverse protection | Fault test |



## Radome, antenna and pole mechanics

The 24 GHz radar needs a radome that is electrically transparent and mechanically stable. A 2-3 mm ABS or PC dome with uniform wall thickness is a good starting point; avoid carbon fiber, metal-filled paint and metal mesh. The antenna should be at least 10 mm from the inner surface and the radome seam should not run across the beam. Test the complete housing for detection range, not the bare module.

The solar panel and the radar share a pole but should not share a reflective plane. A panel directly in front of the radar is a permanent target; mount them on opposite sides or at different heights with at least 0.5 m separation. The pole must resist wind and the cable must not move in front of the radome. Use a drip loop, a UV-rated cable and a gasket at the entry. A radar in a wet radome can lose range, so a breathable vent away from the beam helps equalize pressure without a direct water path.


| Design point | Option | Risk | Verification |
| --- | --- | --- | --- |
| Radome material | 2-3 mm ABS or PC | Metal particle paint blocks radar | Detection range through radome |
| Radome gap | At least 10 mm from antenna | Detuning and reflection | Mechanical check and test |
| Panel position | Opposite side or 0.5 m above | False target from reflection | Static target test |
| Cable routing | Drip loop, UV cable | Wind motion and water entry | Outdoor soak |
| Pole | Galvanized or stainless | Corrosion and alignment | Salt mist if coastal |



## Pack mechanics, connector and field service

The 3S2P pack is larger than a single AA string and must fit a pole-mounted enclosure without blocking the radar antenna. Build it as a welded 3S2P block with a fixed keyed connector, a pull tab and a labelled polarity. A loose six-cell carrier can lose contact in wind vibration and is difficult to seal. If the product is designed for field replacement, use a gasketed battery bay and a connector rated for at least 2 A.

Keep the pack below and behind the radar module, separated from the antenna by a metal bracket or a ground plane only if the radar supplier approves it; do not place a battery pack directly in the 24 GHz beam. The pack should be held with a foam pad and a strap, not compressed against the radome. The connector should be latched and strain-relieved so a service technician cannot pull the wires out of the pack. A simple service label should state the cell type, pack voltage and charge inhibit temperature.


| Mechanical point | Design measure | Risk if omitted | Verification |
| --- | --- | --- | --- |
| Pack retention | Foam pad and strap | Vibration and connector wear | Transport vibration |
| Connector | Keyed, latched, 2 A minimum | Reverse fit or intermittent contact | Mating cycle test |
| Placement | Below or behind radar, outside beam | Radar reflection and false target | Range test with pack installed |
| Service label | Cell type, voltage, temperature | Wrong charger or cell | Visual inspection |
| Strain relief | Cable tie and service loop | Tab crack at connector | Pull test |



## Supplier evidence and selection decision

Ask for the exact cell model, capacity at 0.2 C, AC impedance, 28-day and 90-day storage loss, capacity at -10 C at 0.5 C, IEC 62133-1 and UN 3496 documents. The pack maker should provide a matched 3S2P drawing, spot-weld pull data, busbar resistance, NTC placement, connector rating and a pack-level safety report. If the detector is sold in Europe, the 24 GHz module certificate and EN 300 440 report should match the module in the BOM.

For this detector, the 3S2P low-self-discharge AA pack at 5.0 Ah is the preferred choice. It matches the 3.3 V radar with a simple regulator, gives more than a month of dark-day reserve at -10 C aged and keeps the peak current below 0.1 C. A sealed 3S1P 18650 NiMH pack at 3.4 Ah is an acceptable compact alternative if the radome and pole can accommodate a sealed pack and the field service model allows it.


| Criterion | 3S2P AA 5.0 Ah | 3S1P AA 2.5 Ah | 3S1P 18650 3.4 Ah | Decision |
| --- | --- | --- | --- | --- |
| Dark-day reserve at -10 C aged | About 43 days | About 21 days | About 29 days | 3S2P AA |
| Peak current | 0.09 C | 0.18 C | 0.13 C | All acceptable |
| Radar rail | LDO or buck 3.3 V | LDO or buck | LDO or buck | 3S architecture |
| Field service | AA pack replaceable | AA pack | Sealed | AA pack |
| Recommendation | Preferred | Lower reserve | Compact premium | 3S2P AA |

## Syndication and live links

- Canonical Ueeshop article: https://weijiangpower.com/news/solar-24ghz-radar-detector-nimh-pack-3s2p-cold-operation
- GitHub note: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH70-S19B.md
- Series index: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH70-INDEX.md
- LinkedIn company page: https://www.linkedin.com/company/weijiang-power
- Telegram channel: https://t.me/weijiangpower
- WhatsApp channel: https://whatsapp.com/channel/0029Vb9GVbiADTO7kZ926F3e

All currents, energies and runtimes are design values. Verify the actual radar duty cycle, RF transmit bursts, siren pulse load, false-alarm rate, cold capacity and local winter solar yield before production.

