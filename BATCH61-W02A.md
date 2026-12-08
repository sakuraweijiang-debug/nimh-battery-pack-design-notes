# What a DECT Cordless Handset Demands from a Battery

**Series:** DECT Cordless Handset NiMH Power · W02A  
**Canonical:** https://weijiangpower.com/news/dect-cordless-handset-battery-load-profile-standby-paging-talk-bursts-backlight-ringing-charging-dock-heat  
**Publisher:** Weijiang Power (Huizhou Shenzhou Super Power Technology)  
**Scope:** NiMH cells and packs; lithium is mentioned only as an honest boundary, not as a product claim.

A DECT handset is not a phone that runs on average current. It sleeps for most of every second, wakes for a paging window, and then, during a call, switches a radio transmitter on for one time slot out of twenty-four. The cell sees a low average drain, repeated current steps and a warm charging cradle. Those three conditions, not the nameplate capacity alone, decide whether the pack lasts through a normal day and through two or three years of nightly charging.

This paper is the load-profile paper in the DECT series. It quantifies the handset side: paging, talk, backlight, ringing and cradle heat. The next paper turns those numbers into a pack specification, and the third paper covers the tests and approvals that prove the design.


## Key facts at a glance

Typical values for a 2.4 V, two-cell AAA NiMH handset in a domestic DECT system. Treat them as design centres and confirm against the actual handset firmware and charging cradle.

- Frame and slot: a DECT frame is 10 ms long and carries 24 slots; a handset normally transmits in one slot and receives in one slot, so the transmit duty cycle is about 4.17% .
- Standby paging: a handset can sleep for roughly 640 ms between paging windows; the resulting average standby current is typically 0.5–1.0 mA at 2.4 V.
- Talk average: a handset in a call typically draws 35–50 mA average, with transmit bursts of 100–200 mA .
- Backlight: a display backlight of 20–40 mA for 10–20 seconds per interaction can cost more daily energy than the call itself in a low-talk household.
- Charging: a 700 mAh AAA pack is usually charged at 0.15–0.25C (about 105–175 mA) and then held on a low-current trickle or timer.
- Heat is the life limiter: a cradle that holds the pack at 40–45 °C while trickle-charging will age the cell faster than the same pack used at 20–25 °C.


## A DECT handset is a slot radio, not a continuous transmitter

DECT uses a 10 ms time-division frame. Within that frame there are 24 slots, twelve in each direction, and a handset is assigned one downlink slot for receive and one uplink slot for transmit. The gross air rate is 1.152 Mbit/s, and a single slot carries a 32 kbit/s ADPCM voice channel plus signalling and guard bits.

For the battery, the important number is duty cycle. One transmit slot out of twenty-four is 4.17%. A 150 mA transmit burst therefore contributes only about 6.3 mA to the average during a call. The receive slot and the baseband processor run continuously while the call is up, so they set the rest of the average. This is why a handset can talk for many hours on a small pack even though the instantaneous current looks high.

The peak current still matters for the cell, the protection circuit and the spring contacts. It causes an instantaneous IR drop that must not trip the low-voltage cut-off, and it imposes a small repeated load on the positive tab. A pack designed only from the average will pass a capacity test and still fail on a weak contact.


| Parameter | Typical value | What it means for the pack |
| --- | --- | --- |
| DECT frame length | 10 ms | Sets the 100 Hz repetition rate of the transmit burst |
| Slots per frame | 24 (12 up, 12 down) | One uplink slot per handset in a normal call |
| Transmit duty cycle | 1/24 = 4.17% | Peak current is averaged down by roughly 24× |
| Gross air rate | 1.152 Mbit/s | 480 bits per slot; 320 payload bits for 32 kbit/s voice |
| Transmit burst current | 100–200 mA at 2.4 V | Contact and tab resistance must keep IR drop small |
| Receive slot current | 30–50 mA | Runs in the other slot of the same frame |



## Standby is a paging receiver with a 640 ms wake window

In idle mode the handset does not monitor every frame. It sleeps, wakes for a paging message at a defined interval, checks whether the base station is calling it, and goes back to sleep. A common interval is one frame every 640 ms, which is 1.56% receive duty. With a 40 mA receive chain, the radio contributes about 0.63 mA average; the sleep current of the microcontroller, RTC and leaky components adds another 50–100 µA.

The resulting 0.5–1.0 mA standby current is small, but it is continuous. At 0.7 mA, a handset consumes 16.8 mAh per day just waiting. Over a two-week holiday with the handset off the cradle, that is 235 mAh, or a third of a 700 mAh pack before any self-discharge.

Paging interval is a firmware choice, not a battery choice. If a customer reports short standby time, measure the interval and the sleep current before blaming the cell. A pack with low self-discharge can recover part of the loss, but it cannot compensate for a handset that never enters its deepest sleep state.


| Standby block | Current | Duty | Average |
| --- | --- | --- | --- |
| Sleep: MCU, RTC, bias | 50–100 µA | 100% | 0.05–0.10 mA |
| Paging receive | 30–50 mA | 1.56% (one frame per 640 ms) | 0.47–0.78 mA |
| Display off leakage | < 5 µA | 100% | < 0.005 mA |
| Typical total | — | — | 0.5–1.0 mA |
| Daily energy at 0.7 mA | — | 24 h | 16.8 mAh/day |



## Talk mode: the transmit slot sets the peak, the baseband sets the average

During a call the handset transmits in its uplink slot, receives in its downlink slot, and keeps the audio codec, display and keypad scanner alive. A 120 mA transmit burst at 4.17% duty averages to 5.0 mA; a 40 mA receive slot at the same duty averages to 1.7 mA. The baseband and audio chain typically add 12–18 mA continuously, and the speaker adds another 15–25 mA at normal volume.

That produces a talk average near 40 mA. On a 2.4 V, 700 mAh pack with 80% usable capacity, continuous talk time is about 14 hours. Real calls are shorter and the handset returns to standby between them, so the daily talk energy is usually modest. The peak, however, is repeated 100 times per second and is the condition that the contact system and the protection FET must survive.

A handset that is moved constantly during a call, or held at the edge of coverage, may raise its transmit power and increase the burst current. The pack should be specified at the maximum transmit power, not at the typical one.


| Talk-mode load | Current | Duty | Average |
| --- | --- | --- | --- |
| Transmit burst | 100–200 mA | 4.17% | 4.2–8.3 mA |
| Receive slot | 30–50 mA | 4.17% | 1.3–2.1 mA |
| Baseband, codec, keypad | 12–18 mA | 100% | 12–18 mA |
| Speaker at normal volume | 15–25 mA | 100% (voice peaks higher) | 15–25 mA |
| Typical talk average | — | — | 35–50 mA |
| Continuous talk, 700 mAh × 80% | — | — | ≈ 11–16 h |



## Backlight, ringing and speaker: short events that shape user perception

The backlight is a small load with a disproportionate effect on perceived battery life. A 30 mA backlight left on for 20 seconds costs 0.17 mAh; if the user checks the screen 40 times a day, that is 6.7 mAh. In a household that rarely makes calls, the display can be the largest daily load after standby.

Ringing is shorter but has a higher peak. A ringer plus vibration plus backlight can pull 100–180 mA for two seconds. Ten unanswered calls per day cost less than 1 mAh, so ringing is not an energy problem; it is a peak and contact problem. The same is true of the speaker: the average is modest, but the current waveform has short peaks that can excite a weak spring contact.

The practical design rule is to separate energy from peak. Backlight and standby determine how many days the handset lasts away from the cradle. Ringing and transmit bursts determine whether the contact system, protection board and cell tab can deliver the current without a voltage dip.


| Event | Current | Duration | Energy per event |
| --- | --- | --- | --- |
| Backlight on | 20–40 mA | 10–20 s | 0.06–0.22 mAh |
| Ringer and vibration | 100–180 mA | 2 s | 0.06–0.10 mAh |
| Speaker at high volume | 40–80 mA peaks | during call | part of talk average |
| Keypad scan and display refresh | 2–5 mA | continuous when active | small but persistent |
| 40 backlight events/day | 30 mA | 15 s each | 5.0 mAh/day |



## The charging cradle is part of the load profile

A cordless handset is unusual because its normal resting place is a charger. The pack is therefore not optimised for the longest possible discharge; it is optimised for surviving daily partial discharge and a long, warm top-up. A 700 mAh pack at 0.2C receives about 140 mA, and a full charge from empty takes roughly six to seven hours with normal charging efficiency.

After the fast-charge phase, the cradle either terminates and switches to a low trickle, or continues with a timer-limited top-up. A trickle of 0.02–0.05C (14–35 mA) is enough to keep the pack full without excessive heating. Higher trickle currents in a closed handset are a common cause of electrolyte loss, increased internal resistance and a pack that is flat after two years.

The cradle also couples heat into the pack through the bottom of the handset. The cell temperature during charge can be 8–15 °C above room temperature. That is why the charge-control method and the thermal path deserve as much attention as the cell capacity.


| Charge phase | Typical current | Duration | Battery concern |
| --- | --- | --- | --- |
| Fast charge | 0.15–0.25C (105–175 mA) | 5–8 h from empty | Heat, overcharge if termination is late |
| Top-up | 0.05C (35 mA) | 1–2 h | Temperature rise in a closed handset |
| Trickle | 0.02–0.05C (14–35 mA) | continuous on cradle | Electrolyte loss and positive-electrode oxidation |
| Standby on cradle | ≈ 0 mA from battery | most of the day | Calendar ageing still proceeds |



## Daily energy budget for a typical household

A useful way to size a DECT pack is to build a daily energy table rather than quote a single standby number. The example below assumes 10 minutes of talk, 20 minutes of backlight, ten ringing events and the rest in paging standby. The total is about 34 mAh per day, which is only 5% of a 700 mAh pack.

That sounds generous until the handset is left off the cradle. With 80% usable capacity, a 700 mAh pack gives about 16 days at this load; a 1000 mAh AA pack gives about 23 days. If the user takes the handset to a garden or a second home and leaves the cradle behind, the difference between a standard and a low-self-discharge cell becomes visible.

The table is also a diagnostic tool. If a returned handset measures 60 mA in standby instead of 0.7 mA, the fault is in the firmware or a stuck backlight, not in the cell. If it measures 0.7 mA but the pack loses charge on the shelf, the fault is self-discharge or a leaky protection board.


| Daily load | Calculation | mAh/day |
| --- | --- | --- |
| Standby paging | 0.7 mA × 24 h | 16.8 |
| Talk | 42 mA × 10 min ÷ 60 | 7.0 |
| Backlight | 30 mA × 20 min ÷ 60 | 10.0 |
| Ringing | 150 mA × 2 s × 10 ÷ 3600 | 0.8 |
| Total | — | 34.6 |
| Days on 700 mAh × 80% | 560 ÷ 34.6 | ≈ 16 days |
| Days on 1000 mAh × 80% | 800 ÷ 34.6 | ≈ 23 days |



## Temperature, age and self-discharge

NiMH capacity falls in the cold, but a DECT handset is mostly an indoor product, so the cold case matters mainly for handsets used in unheated rooms, garages and outbuildings. At 0 °C a good cell delivers about 90% of its 25 °C capacity; at −10 °C about 80%; at −20 °C about 65%. The voltage also sags under the transmit burst, which can trigger a premature low-battery indication.

Self-discharge is the quieter loss. A standard NiMH cell loses roughly 3% of its capacity per month at 20 °C; a low-self-discharge cell loses about 1% per month, and the best consumer cells claim 0.5%. On a 700 mAh pack, 3% per month is 21 mAh, or 0.7 mAh per day. That is small compared with the 16.8 mAh/day paging load, but it matters for a spare pack on a shelf.

Ageing is dominated by temperature and overcharge. A pack that sits at 45 °C on a cradle for eight hours a day will lose capacity and increase in internal resistance faster than one that is charged at 25 °C and removed. The cell datasheet cycle-life figure is usually measured at 20–25 °C with a controlled charge; it is not a promise for a hot cradle.


| Condition | Effect on available capacity | Design response |
| --- | --- | --- |
| 25 °C | 100% (reference) | Normal specification |
| 0 °C | ≈ 90% | Allow 10% cold margin |
| −10 °C | ≈ 80% | Raise low-battery threshold or add margin |
| −20 °C | ≈ 65% | Do not promise full talk time |
| Standard NiMH self-discharge | ≈ 3%/month | 0.7 mAh/day on a 700 mAh pack |
| Low-self-discharge NiMH | ≈ 1%/month | 0.23 mAh/day on a 700 mAh pack |
| 45 °C cradle, daily | Faster capacity fade and resistance rise | Lower trickle, improve ventilation |



## Where NiMH fits and where Li-ion is the honest choice

DECT is one of the few consumer product categories where NiMH is still the default rather than the compromise. Two AAA cells in series give 2.4 V, which matches the handset's 2.4–3.0 V rail and allows a simple linear regulator. NiMH tolerates the cradle's trickle charge, has no shipping restriction under UN 3496, and can be replaced by the user in many models.

Li-ion is used in some high-end handsets because it packs more energy into a thin battery compartment and supports fast charging. It also brings a protection board, a more complex charge algorithm and transport rules. For a mainstream DECT handset, the extra energy density rarely pays for the added cost and safety review.

The honest summary is that NiMH wins on system simplicity, abuse tolerance and replaceability; Li-ion wins on volume and weight. A pack supplier should be able to say which trade-off the customer is buying, rather than claim that one chemistry is universally better.


| Option | Energy at 2.4 V | Best use | Main penalty |
| --- | --- | --- | --- |
| 2 × AAA NiMH, 600–800 mAh | 1.44–1.92 Wh | Mainstream DECT handset | Lower energy density; user-replaceable cell quality varies |
| 2 × AA NiMH, 1000–1300 mAh | 2.40–3.12 Wh | Long-standby or feature-rich handset | Larger battery compartment |
| 3 × AAA NiMH, 600–800 mAh | 2.16–2.88 Wh | Handsets that need a 3.6 V rail | One more cell to balance and monitor |
| Li-ion 1S, 3.7 V | 3.7–7.4 Wh typical | Slim high-end handset | Protection board, charge algorithm, transport rules |

## Syndication and live links

- Canonical Ueeshop article: https://weijiangpower.com/news/dect-cordless-handset-battery-load-profile-standby-paging-talk-bursts-backlight-ringing-charging-dock-heat
- GitHub note: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH61-W02A.md
- Blogger: pending
- LinkedIn company page: https://www.linkedin.com/company/weijiang-power
- Facebook brand page: https://www.facebook.com/61593945272969
- WhatsApp channel: https://whatsapp.com/channel/0029Vb9GVbiADTO7kZ926F3e
- Pinterest board: NiMH Battery Design Notes
- Reddit: pending
- Full series index: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH61-INDEX.md

All capacities are design values. Verify the actual handset load profile, cradle temperature and charge termination before production.

