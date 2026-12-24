# Solar Emergency Call Box Load Profile: A Cellular Radio That Waits, a Three-Minute Call and a Beacon That Has to Be Seen

**Series:** Solar Emergency Call Box NiMH Power · S15A · A · Load profile and principles  
**Canonical:** https://weijiangpower.com/news/solar-emergency-call-box-load-profile-cellular-standby  
**Publisher:** Weijiang Power (Huizhou Shenzhou Super Power Technology)  
**Scope:** NiMH cells and packs. Lithium is mentioned only as a boundary, not as a product claim.

A help point is a radio that is almost never used and must never be late. It stands on a pole at the edge of a car park, a campus path, a greenway or a rural junction, with a button under a hinged cover and a beacon on top. In a normal week it draws a few tens of milliamperes a day from a cellular module that is waiting for a call, and then one afternoon somebody presses the button, a voice channel opens within seconds, and for three minutes the box draws a full ampere from a 12 V battery while it talks and flashes.

This is the load-profile paper of the solar emergency call box series. It breaks the box into the cellular standby that keeps it reachable, the voice-call event, the speaker amplifier and beacon, and the self-discharge of a 12 V pack, and it shows where a 10S NiMH string fits and where a LiFePO4 pack is the honest answer. The next two papers cover pack selection and the test and certification route.


## Key facts at a glance

The values below are representative of a pole-mounted solar help point with an LTE Cat-1 module, a 3 W class-D speaker amplifier, a 2 W LED beacon and a 12 V pack. They are illustrative of a product class, not measurements of one model.

- LTE Cat-1 standby with eDRX and a 30-minute keepalive: about 5 mA at 3.8 V, 38-45 mAh a day at 12 V through an 88% buck.
- NB-IoT or Cat-M1 with PSM: about 0.05 mA average, under 1 mAh a day at 12 V; the box becomes unreachable for the PSM sleep window.
- Voice call event: module 400 mA at 3.8 V plus 3 W speaker and 2 W beacon, about 28 mAh at 12 V for a three-minute call.
- Transmit peak: 2 A at 3.8 V for 1 ms subframes, equal to 0.7-0.8 A at 12 V through the buck, plus the speaker and beacon.
- 10S NiMH 4.5 Ah, 54 Wh: 0.4-0.6 Ω, about 40 days of Cat-1 standby with one daily call; 10S D 10 Ah, 120 Wh: 90-130 days.
- LiFePO4 12.8 V 8 Ah, 102 Wh: 50-100 mΩ, 60-90 days, and the honest choice when a camera or a 4G router is added.
- Panel: 15-25 W at 12 V for Cat-1; the December yield at 50 °N is about 8-14 Wh a day, 10-15 times the standby load.
- Standards that apply: EN 50136 for alarm transmission, EN 50518 for the receiving centre, EN 50130-4 and -5 for EMC and climate, IEC 62368-1 for safety, IP65 or IP66, IK10, EN 301 908 for LTE.


## What an emergency call box is asked to do

A solar emergency call box is a fixed outdoor help point: a weatherproof pillar or wall-mounted box with a large button, a speaker and microphone, a beacon that shows where it is, and a cellular link to an alarm receiving centre or a caretaker's phone. It is found in car parks, university campuses, hospital grounds, parks and greenways, highway lay-bys and remote industrial sites. Unlike a burglar alarm, it is a communication product: its performance is measured by whether a person in distress gets a voice channel, quickly, on the first press, in the rain, at night, in winter.

That framing sets the load profile. The standby has to be low enough for a modest panel and pack, but the module has to be reachable in seconds, which means the cellular chip cannot be in a deep power-save mode that takes minutes to wake. The event has to be loud, bright and sustained, because a call may last several minutes and the beacon is the thing that lets a responder find the box. And the whole product has to keep working after a week of cloud and rain, possibly with no sun at all.

The standards treat the box as an alarm transmission system with a voice path: EN 50136 for the transmission equipment, EN 50518 for the receiving centre, EN 50130-4 and -5 for immunity and climate, IEC 62368-1 for electrical safety, and the ETSI EN 301 908 series for the LTE radio. The battery is not named in any of those standards, but every one of them has a clause that a battery has to make true: time to transmission, sustained voice, beacon visibility and standby duration.


| Function | What good looks like | Load consequence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| P | r | e | s | s | - | t | o | - | c | a | l | l |  | t | i | m | e |
| v | o | i | c | e |  | c | h | a | n | n | e | l |  | i | n |  | u | n | d | e | r |  | 1 | 0 |  | s |
| m | o | d | u | l | e |  | c | a | n | n | o | t |  | b | e |  | i | n |  | a |  | d | e | e | p |  | P | S | M |  | s | l | e | e | p |



## The standby: a cellular radio that must stay reachable

The cellular module dominates standby current and its mode decides everything else. An LTE Cat-1 module registered and idle draws 2-6 mA in eDRX with a 20-40 s cycle, and each keepalive or TAU exchange every 10-30 minutes grabs 100-400 mA for a second or two. A Cat-M1 or NB-IoT module in power-save mode averages 20-100 µA, but while it is asleep the network cannot reach it and the box cannot initiate a call until the next wake window; many designs use PSM for telemetry and switch to connected mode when the button is pressed, which is acceptable because the box is an originating device, not a called one.

The practical choice is therefore a trade between reachability and standby. A box that dials out when the button is pressed does not need to be reachable inbound, so it can use a deep-sleep mode between a button press and the next scheduled wake; the module wakes, attaches, places the call. That works with NB-IoT and Cat-M1 and cuts standby to under 1 mAh a day at 12 V, but the call setup can take 5-15 s and the network must support VoLTE or a fallback voice path. A box that offers inbound calls or a fast LTE Cat-1 voice channel with a 300-500 ms setup needs the module connected, and then the standby is 40-60 mAh a day at 12 V.

The other standby loads are small but not zero: the microcontroller and watchdog, the buck converter's quiescent current, the charger's own consumption, the button backlight if fitted, and the LED indicator. A careful design keeps all of them below 5 mA at 12 V in total; a careless one leaves a 10 mA router board or a stray LED on and triples the daily load. The table compares the three cellular modes on the 12 V rail.


| Mode | Average at 3.8 V | Daily at 12 V | Call setup | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L | T | E |  | C | a | t | - | 1 | , |  | e | D | R | X |  | p | l | u | s |  | k | e | e | p | a | l | i | v | e |
| 5 |  | m | A |
| 3 | 8 | - | 4 | 5 |  | m | A | h |
| 0 | . | 3 | - | 1 |  | s |
| f | a | s | t | e | s | t | , |  | h | i | g | h | e | s | t |  | s | t | a | n | d | b | y |



## The event: a three-minute call at a full ampere

A voice call is a sustained load, not a burst. The LTE module draws 350-450 mA at 3.8 V on average while it transmits and receives voice, with 2 A peaks on the 1 ms subframe boundary, so a 3.8 V to 12 V buck stage at 88% efficiency presents roughly 0.72 A of peaks and 0.14-0.16 A of average to the 12 V rail. The speaker amplifier adds its own share: 3 W into a 4 Ω horn at 85% class-D efficiency is 0.29 A at 12 V while the caller speaks, and the beacon adds 0.17 A if it is a 2 W LED.

For a three-minute call the charge works out to about 28 mAh at 12 V: 7-8 mAh for the module, 12-13 mAh for the speaker and 8 mAh for the beacon. That is less than a day of Cat-1 standby, which is the counter-intuitive part of the budget: the call is loud and bright but it is short. What matters is not the milliampere-hours but the peak current, because the 2 A subframe pulses pass through the pack and its wiring, and the buck converter's input capacitor only smooths the microsecond edge, not the millisecond envelope.

The peak current design is where 10S NiMH packs are made or broken. A 10S AA or 4/3A string at 0.5 Ω drops 0.5-0.6 V at 1.2 A, which is just acceptable on a 12 V rail; a 10S D string at 0.2-0.3 Ω drops half that. A lead-acid 7 Ah block has 25-40 mΩ and no problem at all, which is one reason the classic help point uses sealed lead-acid. The NiMH and LiFePO4 designs must add a 2,200-4,700 µF bulk capacitor at the buck input and, if the beacon is LED, a soft-start so the three loads do not all come on at the same millisecond.


| Load | At 12 V | 3-min call charge | Peak |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L | T | E |  | m | o | d | u | l | e |  | v | o | i | c | e | , |  | v | i | a |  | b | u | c | k |
| 0 | . | 1 | 4 | - | 0 | . | 1 | 6 |  | A |  | a | v | g | , |  | 0 | . | 7 | 2 |  | A |  | p | e | a | k |
| 7 | - | 8 |  | m | A | h |
| 0 | . | 7 | 2 |  | A |



## The daily budget in three architectures

The first architecture is a fast LTE Cat-1 box that stays connected: 43 mAh a day of standby, one call a day at 28 mAh, and 0.74 Wh a day at 12 V. A 10S 4/3A 4.5 Ah pack holds 54 Wh and gives about 40 days at 90% depth of discharge without a single hour of sun; a 10S D 10 Ah pack at 120 Wh gives 90-130 days. A 20 W panel at 50 °N delivers about 11 Wh a day in December, fifteen times the daily load, so the panel is sized by the worst week and the local shading rather than by the average.

The second architecture is an NB-IoT or Cat-M1 box that sleeps between presses: standby falls to 1-2 mAh a day, the call dominates the budget, and the daily total with one call is about 30 mAh. The pack can be half the size, but the design now has to prove that the wake and attach sequence meets the press-to-call time that the product promises, and that a network that does not support voice over NB-IoT is not chosen by accident.

The third architecture is the one that appears when the customer asks for a camera or an LTE router: standby jumps to 200-500 mA at 12 V, the daily load to 5-10 Ah, and the pack becomes a 12.8 V LiFePO4 20-50 Ah with a 100-200 W panel. At that point the product is no longer a solar help point; it is a solar-powered communications cabinet. The honest boundary for a NiMH 12 V pack is the voice-only box with a Cat-1 or Cat-M1 module and a 1-2 W beacon.


| Architecture | Daily load at 12 V | Pack for 30 days | Panel | Verdict |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| L | T | E |  | C | a | t | - | 1 |  | c | o | n | n | e | c | t | e | d | , |  | 1 |  | c | a | l | l | / | d | a | y |
| 7 | 0 |  | m | A | h |  | p | l | u | s |  | 0 | . | 7 | 4 |  | W | h |
| 1 | 0 | S |  | 4 | / | 3 | A |  | 4 | . | 5 |  | A | h | , |  | 5 | 4 |  | W | h |
| 2 | 0 |  | W |
| N | i | M | H |  | w | o | r | k | s |



## The beacon, the speaker and the other optional loads

The beacon is a security load rather than a communication load, and it is often the brightest thing on the pole. A 2 W LED at 12 V draws 0.17 A, and a strobe that flashes 1 W at 50% duty draws half that; a steady beacon left on all night would draw 40 mAh a night, which is half a day's standby and should be limited to the call duration or to a motion trigger. The beacon's inrush is real: a cold LED driver can draw three to five times its steady current for a few milliseconds, so the driver needs a soft-start or a series inductor.

The speaker is the second load that is easy to underestimate. A horn loudspeaker rated at 3 W is not 3 W of average power for speech; speech peaks at 5-8 W and averages 0.5-1 W, but the amplifier's supply current follows the peaks, and the 12 V rail sees 0.5-0.8 A transients at syllabic rate. A 1,000 µF capacitor local to the amplifier, plus a separate buck for the module, keeps the module's 2 A subframe pulses out of the audio and the audio out of the module.

Everything else is small: the microphone bias, the button backlight if fitted, the tamper switch and the SD card or flash log. The one that must not be forgotten is the heater. An outdoor box in a cold climate may carry a 5-10 W heater to keep the battery above 0 °C for charging and the electronics above -20 °C, and a 10 W heater at 50% duty is 10 Ah a day, which dwarfs everything else. A heater is legitimate, but it turns the box into a different sizing exercise and it should be a deliberate decision, not an afterthought.


| Optional load | At 12 V | Daily if used | Note |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| B | e | a | c | o | n |  | 2 |  | W | , |  | o | n |  | f | o | r |  | c | a | l | l |  | o | n | l | y |
| 0 | . | 1 | 7 |  | A |
| 8 |  | m | A | h |  | p | e | r |  | c | a | l | l |
| s | o | f | t | - | s | t | a | r | t |  | d | r | i | v | e | r |



## Cold, heat and the pole the box is bolted to

A help point sits on a pole in an open space, which means it sees the worst of both ends. In winter the pack is cold, its capacity drops to 70-80% at -10 °C and its internal resistance doubles, which turns a 0.5 V sag into 1.0 V during a call. The cellular module also prefers a temperature above -20 °C, and some LTE modems will not attach below -40 °C; a -25 °C rated box usually keeps the module warm with a small heater or the module's own dissipation.

In summer the pole-mounted box bakes. A dark die-cast housing in direct sun at 35 °C ambient reaches 60-70 °C inside, which is where NiMH self-discharge climbs and where a charger that is not temperature-inhibited will cook the pack. The panel beside it reaches 70-80 °C and loses 15-25% of its power, which matters in the month when the box is most likely to be used.

The installation also decides the reserve. A pole in a car park has a panel facing south with little shade and a 15 W panel is generous; a pole under trees on a greenway might see two hours of sun a day and needs 30-40 W or a larger pack. The energy model should be run with the customer's monthly irradiance and shade data, not with a textbook annual average, because the box's promise is that it works in the worst week of the year.


| Condition | Effect | Design answer |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| - | 1 | 0 |  | ° | C |
| c | a | p | a | c | i | t | y |  | 7 | 0 | - | 8 | 0 | % | , |  | r | e | s | i | s | t | a | n | c | e |  | d | o | u | b | l | e | s |
| s | a | g |  | b | u | d | g | e | t |  | o | f |  | 1 | . | 0 |  | V | , |  | 1 | 0 | S |  | o | r |  | 1 | 1 | S |  | s | t | r | i | n | g |



## What the load profile forces on the pack and the panel

Three numbers come out of the profile: 30-70 mAh a day at 12 V, a 1.2 A peak for three minutes, and a 30-90 day reserve. The pack has to be a 10S string at 12 V nominal, 4.5-10 Ah, with a pack resistance low enough for a 0.6 V sag at 1.2 A and a bulk capacitor to absorb the subframe pulses. The charger has to be a buck or boost-charger from a 18-36 V panel, current-limited to 0.1 C, with temperature inhibit and a proper NiMH termination.

The panel has to be 15-30 W at 12 V nominal with a proper MPPT or at least a PWM controller that does not pull the panel below its Vmp. That is a large panel by the standards of this series, and it is the reason the help point sits at the boundary between the NiMH 12 V world and the LiFePO4 12.8 V world. The next paper compares the two on the same 28 mAh call and the same 40-day reserve.

The last output is the low-battery policy. A help point that cannot complete a call is worse than no help point, so the warning threshold should be at a state of charge that still guarantees three full call attempts, and the box should report a low-battery condition to the centre on its next keepalive rather than silently dying.


| Design output | Number | Fixes |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| D | a | i | l | y |  | l | o | a | d |
| 3 | 0 | - | 7 | 0 |  | m | A | h |  | a | t |  | 1 | 2 |  | V |
| p | a | c | k |  | 5 | 4 | - | 1 | 2 | 0 |  | W | h | , |  | p | a | n | e | l |  | 1 | 5 | - | 3 | 0 |  | W |



## Three things to remember about this load profile

The cellular mode is the whole standby budget. A Cat-1 box that stays connected pays 43 mAh a day; a Cat-M1 box that sleeps pays one. The choice is a product decision about call setup time, not an engineering detail.

The call is loud but short: 28 mAh for three minutes, less than a day of Cat-1 standby. The design pressure is the 1.2 A peak and the 0.72 A subframe pulses, which are handled with a bulk capacitor and a low-resistance pack, not with extra capacity.

The panel is 15-30 W, which is the biggest in this solar security series, and the reserve is 30-90 days. That is where a 10S 12 V NiMH pack and a 12.8 V LiFePO4 pack overlap, and the next paper is about how to choose between them honestly.


| Takeaway | Number | Consequence |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| C | e | l | l | u | l | a | r |  | m | o | d | e |  | s | e | t | s |  | s | t | a | n | d | b | y |
| 4 | 3 |  | v | s |  | 1 |  | m | A | h | / | d | a | y |
| c | o | n | n | e | c | t | - | t | i | m | e |  | d | e | c | i | s | i | o | n |  | d | r | i | v | e | s |  | t | h | e |  | p | a | c | k |

## Syndication and live links

- Canonical Ueeshop article: https://weijiangpower.com/news/solar-emergency-call-box-load-profile-cellular-standby
- GitHub note: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH68-S15A.md
- Series index: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH68-INDEX.md
- LinkedIn company page: https://www.linkedin.com/company/weijiang-power
- Telegram channel: https://t.me/weijiangpower
- WhatsApp channel: https://whatsapp.com/channel/0029Vb9GVbiADTO7kZ926F3e

All currents, energies and runtimes are design values. Verify the actual cellular standby current, transmit peak, speaker and beacon load, and local winter solar yield before production.

