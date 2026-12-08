# Selecting and Sizing NiMH Packs for DECT Cordless Handsets

**Series:** DECT Cordless Handset NiMH Power · W02B  
**Canonical:** https://weijiangpower.com/news/selecting-sizing-nimh-packs-dect-cordless-handsets-2s-aaa-aa-low-self-discharge-charge-control-cradle-thermal-design  
**Publisher:** Weijiang Power (Huizhou Shenzhou Super Power Technology)  
**Scope:** NiMH cells and packs; lithium is mentioned only as an honest boundary, not as a product claim.

Most DECT handset packs are two AAA NiMH cells in series, and most of them are selected by habit rather than by calculation. The handset is a low-average, high-peak load that lives on a charger, so the correct pack is not simply the largest cell that fits. It is the cell that delivers the required talk and standby time at end of life, survives the cradle's thermal environment, and keeps the contact resistance low enough for the transmit burst.

This paper gives a practical eight-step method. The numbers are for a 2.4 V handset, but the same logic applies to 3.6 V three-cell designs and to the small number of DECT handsets that use a single Li-ion cell.


## Key facts at a glance

The sizing example uses a 700 mAh AAA reference pack and the load profile from the first paper in this series. Change the load table first; change the cell second.

- Start from the load audit: a typical handset needs 25–40 mAh/day, with a 100–200 mA transmit peak and a 0.5–1.0 mA standby floor.
- Two-cell series is the default: 2 × AAA gives 1.44–1.92 Wh; 2 × AA gives 2.40–3.12 Wh; 3 × AAA gives 2.16–2.88 Wh at 3.6 V.
- Use 80% depth of discharge, then apply temperature and ageing factors: a 700 mAh cell is worth about 450–500 mAh in a real end-of-life calculation, not 700 mAh.
- Low-self-discharge cells cut shelf loss from about 3%/month to about 1%/month, which is worth 10–15 days of standby on a 700 mAh pack.
- Charge termination: −ΔV of 5–10 mV per cell, dT/dt of 1 °C/min, a safety timer and a 0–45 °C temperature window are the minimum set.
- The cradle is a thermal system: a 5–10 °C rise over ambient is normal; a 15 °C rise should trigger a redesign, not a higher-temperature cell.


## Step 1: write the load audit in mAh/day and A peak

Before looking at a cell datasheet, write down four load cases: standby, talk, backlight and ringing. For each, record the current, the duty cycle and the daily duration. The result is a mAh/day figure for energy and a separate peak figure for the contact and protection design.

The table below is the reference case used throughout this paper. It deliberately separates the transmit burst from the talk average, because a pack that passes a 40 mA continuous test may still fail when the same handset draws 150 mA for 4.17% of every frame.

If the customer cannot provide a load audit, measure it. A inline current logger on the battery lead, sampling at 1 kHz or faster, will capture the slot structure. A 1 Hz logger will miss the burst entirely and produce a misleadingly low average.


| Load case | Current | Duty / duration | Daily mAh |
| --- | --- | --- | --- |
| Standby paging | 0.7 mA | 24 h | 16.8 |
| Talk | 42 mA | 10 min | 7.0 |
| Backlight | 30 mA | 20 min | 10.0 |
| Ringing | 150 mA | 20 s total | 0.8 |
| Peak for contact design | 150–200 mA | 4.17% during call | — |
| Daily total | — | — | 34.6 |



## Step 2: choose the cell format and string

The handset mechanical design usually decides the format before the battery engineer does. A slim handset takes two AAA cells side by side or end to end; a larger handset can take two AA cells; a few designs use three AAA cells to obtain a 3.6 V rail. The pack designer should still check that the chosen format can deliver the peak current at end of life.

AAA cells have higher internal resistance than AA cells, so the voltage sag under a 150 mA burst is larger. At 2.4 V nominal, a 700 mAh AAA cell with 80 mΩ internal resistance drops about 12 mV per cell at 150 mA, plus contact and tab resistance. That is usually acceptable, but it becomes visible at −10 °C and at end of cycle life.

A 2S string is the simplest: one temperature sensor, one protection board and a single 2.4 V output. A 3S string needs a higher cut-off and more careful cell matching, and it may not fit the handset's existing charge circuit. Do not change the string voltage without checking the handset's regulator, audio chain and charge control.


| Format | Nominal voltage | Typical capacity | Energy | Best fit |
| --- | --- | --- | --- | --- |
| 2 × AAA | 2.4 V | 600–800 mAh | 1.44–1.92 Wh | Slim mainstream handset |
| 2 × AA | 2.4 V | 1000–1300 mAh | 2.40–3.12 Wh | Long standby, larger handset |
| 3 × AAA | 3.6 V | 600–800 mAh | 2.16–2.88 Wh | Handset with 3.6 V rail |
| 1 × Li-ion | 3.7 V | 500–1000 mAh | 1.85–3.70 Wh | Slim high-end handset |



## Step 3: size capacity from usable energy, not nameplate

A 700 mAh cell does not deliver 700 mAh at the handset terminals after two years in a cradle. Apply three factors: depth of discharge (typically 80% for a daily partial cycle), temperature (0.9 for a 0–40 °C indoor environment) and ageing (0.9 at end of life). The product is 0.648, so the usable capacity is about 454 mAh.

At 34.6 mAh/day, that gives 13 days away from the cradle. If the requirement is 14 days, the 700 mAh cell is marginal and an 800 mAh cell is the safer choice. If the requirement is seven days, 700 mAh is comfortable. This is how the capacity decision should be made: requirement first, factor second, cell third.

The same calculation explains why a larger cell is not always better. A 1000 mAh AA pack adds 40% energy but also adds volume, weight and cost. In a handset that is docked every night, the extra capacity is mostly unused; in a handset used in a large house or a workshop, it may be the difference between one and two days of standby.


| Cell | Nameplate | Usable at 0.648 | Days at 34.6 mAh/day | Comment |
| --- | --- | --- | --- | --- |
| AAA 600 mAh | 600 mAh | 389 mAh | 11.2 | Marginal for two weeks |
| AAA 700 mAh | 700 mAh | 454 mAh | 13.1 | Reference case |
| AAA 800 mAh | 800 mAh | 518 mAh | 15.0 | Good margin for two weeks |
| AA 1000 mAh | 1000 mAh | 648 mAh | 18.7 | Larger compartment |
| AA 1300 mAh | 1300 mAh | 842 mAh | 24.3 | Long standby, heavier |



## Step 4: low-self-discharge cells change the standby answer

Standby is a continuous load, so self-discharge and paging current add up. A standard NiMH cell loses about 3% of its capacity per month at 20 °C; a low-self-discharge cell loses about 1%; the best consumer cells claim 0.5%. On a 700 mAh pack, the difference between 3% and 1% is 14 mAh per month, or about 0.47 mAh per day.

That sounds small, but it is 1.4% of the daily load in the reference case and a much larger fraction of the load in a handset that is rarely used. For a spare pack that sits in a drawer for three months, the difference is 42 mAh versus 14 mAh, which is the difference between a usable pack and a flat one.

Low-self-discharge cells usually trade a little capacity for a more stable positive electrode and a tighter separator. The pack designer should ask for the self-discharge test condition, not just the marketing label: 1 month at 20 °C, measured after a full charge and a 1C discharge, is a common basis.


| Self-discharge | Loss per month on 700 mAh | Loss per day | Three-month shelf loss |
| --- | --- | --- | --- |
| 3%/month (standard) | 21 mAh | 0.70 mAh | 63 mAh |
| 1%/month (LSD) | 7 mAh | 0.23 mAh | 21 mAh |
| 0.5%/month (best LSD) | 3.5 mAh | 0.12 mAh | 10.5 mAh |



## Step 5: charge control for a handset that lives on a cradle

The charge controller must handle three phases: fast charge, top-up and trickle. Fast charge at 0.15–0.25C is normal for a 700 mAh pack. Termination should use −ΔV of 5–10 mV per cell, backed by a dT/dt of about 1 °C/min, a safety timer and a temperature window of 0–45 °C. No single method is sufficient on its own in a handset, because the cell is small and the thermal mass is low.

A timer alone is acceptable only if the charger current is low enough that a missed termination cannot overheat the pack. A voltage-only termination is not reliable for NiMH, because the end-of-charge voltage plateau is flat and depends on temperature and charge rate.

The trickle phase should be low: 0.02–0.05C, and preferably pulsed or timer-limited. A continuous 0.1C trickle in a closed handset will keep the cell warm and shorten life. The charger IC datasheet's 'trickle' current is not a recommendation for a sealed handset; it is a maximum.


| Method | Typical setting | Strength | Weakness |
| --- | --- | --- | --- |
| −ΔV | 5–10 mV per cell | Direct end-of-charge signal | Weak at low rate and low temperature |
| dT/dt | ≈ 1 °C/min | Catches overcharge | Needs a good thermistor contact |
| Safety timer | 1.1–1.2 × expected charge time | Backstop for missed termination | Does not detect early failure |
| Temperature window | 0–45 °C charge | Prevents charge outside safe range | Adds cost and calibration |
| Trickle | 0.02–0.05C | Maintains full charge | Continuous heat and electrolyte loss |



## Step 6: cradle thermal design

The cradle is often the hottest place the pack ever sees. The handset sits in a closed plastic well, the charge current flows through spring contacts, and the base station's power supply may be nearby. A 5–10 °C rise over ambient is normal. A 15 °C rise means the pack is being charged in a small oven.

Three design changes reduce the rise: lower the fast-charge current, increase the contact area, and open a convection path through the cradle. A fourth is to move the thermistor from the protection board to the cell body, so the charger sees the cell temperature rather than the board temperature. The thermistor should be bonded to the cell with a thermally conductive adhesive, not left floating in the pack.

The pack should be specified for the cradle's measured temperature, not for a laboratory bench. If the cradle reaches 42 °C in a 25 °C room, the pack will see 42 °C every night for years. A cell rated for 45 °C is not a licence to operate at 45 °C continuously; it is a survival limit.


| Heat source | Typical contribution | Design response |
| --- | --- | --- |
| Fast-charge I²R in cell | 3–8 °C | Reduce current or shorten fast phase |
| Spring-contact resistance | 2–5 °C | Increase contact area, gold plating, clean contacts |
| Base-station power supply | 2–4 °C | Separate the supply or add ventilation |
| Closed handset well | 3–6 °C | Open convection path, avoid insulating foam |
| Total rise over ambient | 5–15 °C | Measure at the cell, not at the PCB |



## Step 7: pack construction for drop and contact resistance

A DECT handset is dropped, placed down hard and picked up by the battery cover. The pack must survive that without losing contact. The two weak points are the cell tab weld and the spring contact between the pack and the handset.

Use nickel-plated steel tabs with a weld schedule validated by pull test and cross-section. A spot weld that looks good on the outside can have a small nugget and a high resistance. The pack should be tested for contact resistance before and after a drop sequence, not just for open-circuit voltage.

The pack wrapper should leave a clear window for the thermistor and should not compress the cell against a sharp edge. A 0.2 mm plastic shell is enough for a handset pack; a hard potting compound adds weight and makes cell replacement impossible.


| Construction item | Recommended practice | Verification |
| --- | --- | --- |
| Cell tab weld | Nickel-plated steel, validated schedule | Pull test and cross-section |
| Wire and connector | Stranded wire, strain relief | Flex and pull test |
| Thermistor | Bonded to cell body | Temperature response check |
| Pack wrapper | 0.2 mm shell, no sharp edges | Drop and visual inspection |
| Contact resistance | < 50 mΩ pack plus contacts | Milliohm meter before/after drop |



## Step 8: verification and sourcing checklist

The final step is to turn the design into a purchase specification. The checklist should include the load profile, the cell format, the minimum capacity at 0.2C, the self-discharge limit, the charge method, the cradle temperature and the mechanical tests. It should also include the evidence the supplier must provide: cell datasheet, IEC 62133-1 certificate, IEC 61951-2 report, UN 3496 test summary and a production test record.

A supplier that can quote a price but cannot provide a charge-termination recommendation or a cradle thermal measurement is not a pack partner; it is a cell reseller. The DECT handset is a mature product, and the difference between a one-year and a three-year pack is usually in these details, not in the cell brand.

The next paper covers the tests and approvals in detail, including the IEC 62133-1 test matrix, the IEC 61951-2 performance tests and the UN 3496 transport requirements.


| Checklist item | Target / evidence | Why it matters |
| --- | --- | --- |
| Load audit | mAh/day and peak current | Prevents undersizing |
| Cell format | 2S AAA or AA, fit checked | Mechanical and electrical compatibility |
| Capacity | ≥ 700 mAh at 0.2C, ≥ 80% at 2 years | End-of-life standby |
| Self-discharge | ≤ 1%/month at 20 °C | Shelf and spare-pack life |
| Charge control | −ΔV + dT/dt + timer + temperature | Cradle safety |
| Cradle rise | ≤ 10 °C over ambient | Cycle life |
| Certificates | IEC 62133-1, IEC 61951-2, UN 3496 | Market access |
| Production record | 100% OCV, impedance, charge/discharge | Batch consistency |

## Syndication and live links

- Canonical Ueeshop article: https://weijiangpower.com/news/selecting-sizing-nimh-packs-dect-cordless-handsets-2s-aaa-aa-low-self-discharge-charge-control-cradle-thermal-design
- GitHub note: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH61-W02B.md
- Blogger: pending
- LinkedIn company page: https://www.linkedin.com/company/weijiang-power
- Facebook brand page: https://www.facebook.com/61593945272969
- WhatsApp channel: https://whatsapp.com/channel/0029Vb9GVbiADTO7kZ926F3e
- Pinterest board: NiMH Battery Design Notes
- Reddit: pending
- Full series index: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH61-INDEX.md

All capacities are design values. Verify the actual handset load profile, cradle temperature and charge termination before production.

