# 2026 Christmas Solar String Lights Load Profile: Eight-Hour Nights, Cloudy Weeks and the NiMH Pack Behind the Glow

**Series:** 2026 Christmas Solar String Lights NiMH Power · X26A · A · Load profile and principles  
**Canonical:** https://weijiangpower.com/news/2026-christmas-solar-string-lights-load-profile-nimh  
**Publisher:** Weijiang Power (Huizhou Shenzhou Super Power Technology)  
**Scope:** NiMH cells and packs for solar string lights. Lithium is mentioned only as a boundary, not as a product claim.

Christmas solar string lights look like a decoration and behave like an off-grid power system. The panel has one short winter day to collect energy, the controller has eight to ten hours of darkness to spend it, and the NiMH pack sits between a low-angle sun and a cold night. A set that is bright on a sunny afternoon in the shop can be dark by the third evening of a cloudy Christmas week.

This is the load-profile paper of the 2026 Christmas solar string light series. It breaks the product into LED load, boost and controller standby, charge efficiency and battery capacity, with worked numbers for 100, 200 and 300 LED strings. The next two papers cover NiMH pack selection and the test and certification route.


## Key facts at a glance

The figures below are representative design targets for a 3.6 V, 3S NiMH solar string light with warm-white LEDs, a 3-6 W solar panel and a waterproof outdoor controller. They are illustrative engineering values, not measurements of one model.

- 100 warm-white LEDs at 3.6 V average 90-110 mA in steady mode; 200 LEDs average 170-210 mA; 300 LEDs average 260-300 mA.
- A 100 LED string at 100 mA for 8 hours draws 800 mAh per night, or 2.88 Wh at 3.6 V.
- PWM dimming and 8-mode controllers save 20-35% against a fixed resistor, but a fast flash mode can double peak LED current.
- December panel yield at 40 degrees north is only 0.8-1.5 peak-sun hours per day; a 5 W panel returns roughly 4-7.5 Wh per day before charge loss.
- A 3S2P AA low-self-discharge NiMH pack at 4.0 Ah gives about 5 nights at 800 mAh/night, or about 3.5 nights at 80% depth of discharge.
- NiMH capacity at -10 degrees Celsius is typically 70-80% of its 25 degrees Celsius rating, and charge acceptance below 0 degrees Celsius is the real winter limit.
- Boost efficiency from 3.6 V to a 4.2 V LED rail is 88-93%; the controller's own standby load is 0.1-0.5 mA.
- A 3.0-6.0 V panel with a simple PWM or on-off charger needs a blocking diode and reverse-current protection; a 3.6 V pack cannot absorb a 6 V panel directly without charge control.


## What a Christmas solar string light is really asked to do

A Christmas solar string light is a seasonal outdoor product. Its user expects it to switch on at dusk, run for six to ten hours, survive rain, frost and wind, and do the same thing again for four to six weeks without a mains cable. The panel is often mounted on a wall, a fence, a porch rail or a tree, where the sun is low and partly blocked. The battery is inside a sealed controller box under the LEDs, where it is cold and cannot be serviced.

Those conditions define the engineering problem. The panel must collect enough energy on a grey December day. The pack must carry the difference across several cloudy days. The controller must charge the NiMH pack safely, drive the LEDs with a regulated current, and protect the pack from over-discharge. A product that only passes a sunny-day demo is not a Christmas product; it is a summer prototype.

The load profile starts with the user's habits, not with the LED count. Eight hours of evening light matches a typical dusk-to-bedtime schedule. Ten hours suits a shop front or a porch where the lights are left on overnight. A flashing or chasing mode reduces average current but raises peak current and can stress the boost stage. The designer should pick the default mode, then size the panel and pack for that default, and treat every brighter mode as a shorter-runtime mode.


| Requirement | Typical 2026 product target | What it means for the pack |
| --- | --- | --- |
| Evening runtime | 6-10 h per night, default 8 h | 800 mAh/night for a 100 LED string at 100 mA |
| Outdoor life | 4-6 week season, -10 to +45 C | low-temperature capacity and rainproof enclosure |
| Panel location | wall, fence, porch or tree | partial shading and low winter sun angle |
| Modes | steady, gentle fade, 8-mode flash | PWM average current and peak current both matter |
| Charging | solar only, no mains cable | charge control, reverse-current blocking and cold limit |



## The LED load: brightness, modes and PWM

A warm-white LED has a forward voltage near 2.8-3.2 V and is normally driven by a linear resistor or a small constant-current stage. On a 3.6 V NiMH pack, a single LED with a series resistor wastes the excess voltage as heat; a boost stage to 4.2 V or a series-parallel LED arrangement reduces that waste. The apparent brightness depends on peak current and duty cycle, so a 100 LED string at 20 mA peak with 50% PWM draws the same average current as one at 10 mA continuous, but the LEDs see a higher peak.

A steady 100 LED string consumes roughly 90-110 mA at 3.6 V including the boost loss. A 200 LED string is not exactly twice that figure because the LED bin, wire resistance and controller topology change; budget 170-210 mA. A 300 LED string needs about 260-300 mA. Use measured LED current at the pack terminals, not the label's wattage, because label power is often quoted at the LED rail and ignores converter loss.

Flashing modes are a trap for sizing. A controller that flashes all LEDs at 4 Hz with a 50% duty cycle has an average current near half of steady mode, so it looks easy on the energy budget. But the peak current is full steady current, and the input capacitor of the boost stage sees a fast square-wave load. A pack with high internal resistance and cold cells will sag on each pulse, and the controller may reset. Specify both average current and peak current for the pack supplier, and test the brightest mode at -10 C.


| String | LED rail | Average current at 3.6 V | Peak current | Charge per 8 h night |
| --- | --- | --- | --- | --- |
| 100 LEDs, steady | 4.2 V boost | 90-110 mA | 110-130 mA | 0.72-0.88 Ah |
| 100 LEDs, slow fade | 4.2 V boost | 65-85 mA | 90-110 mA | 0.52-0.68 Ah |
| 200 LEDs, steady | 4.2 V boost | 170-210 mA | 210-250 mA | 1.36-1.68 Ah |
| 200 LEDs, flashing 4 Hz | 4.2 V boost | 110-140 mA | 210-250 mA | 0.88-1.12 Ah |
| 300 LEDs, steady | 4.2 V boost | 260-300 mA | 310-360 mA | 2.08-2.40 Ah |



## Controller, boost and standby

The controller is a small DC-DC and battery-management box. It contains a solar input stage, a charge switch, a boost converter for the LEDs, a microcontroller, a light sensor and usually a remote receiver. The solar input sees a panel whose open-circuit voltage can reach 6-7 V in cold bright weather, while the NiMH pack sits at 3.0-4.3 V. A blocking diode prevents reverse discharge at night, and a PWM or linear charge controller stops overcharge.

The boost stage is where the LED current is created. At 3.6 V in and 4.2 V out, a small inductor-based boost can reach 88-93% efficiency at 100-300 mA. Cheap controllers use a charge-pump or a simple transistor oscillator with 75-85% efficiency; that difference is 10-15% of daily energy and should not be ignored in a winter design. Use measured efficiency at 3.3 V, 3.6 V and 4.0 V because the pack spends most of the night near 3.6 V.

Standby is small in milliamps but not in a Christmas product, because the controller is awake all dark hours. A microcontroller with a light sensor and remote receiver can consume 0.1-0.5 mA continuously, which is 2.4-12 mAh per day. Add a remote receiver that is always listening at 0.3 mA and the standby line can reach 1% of the LED load. Use a wake-on-light or a polled receiver where possible, and measure standby at 3.6 V, not at 5 V.


| Block | Typical value | Effect on the load | Design note |
| --- | --- | --- | --- |
| Solar blocking diode | 0.2-0.4 V drop | 2-6% of panel energy lost | use a Schottky or ideal-diode switch |
| Charge controller | PWM, 90-95% | 5-10% loss at low sun | set charge limit to 1.45-1.50 V/cell |
| Boost converter | 88-93% at 100-300 mA | 7-12% of LED energy lost | measure at 3.3 V and 3.6 V input |
| MCU plus light sensor | 0.1-0.3 mA | 2.4-7.2 mAh/day | sleep between samples |
| Remote receiver | 0.1-0.5 mA | 2.4-12 mAh/day | poll or wake on burst if possible |



## A December night on the charge ledger

Take a 100 LED steady string running eight hours at 100 mA average. That is 800 mAh out of the pack. With a 90% boost stage and 98% wiring and connector efficiency, the pack supplies about 907 mAh, or 3.27 Wh at 3.6 V. Add 5 mAh of controller standby for the night and the total is about 912 mAh. A 4.0 Ah 3S2P AA pack therefore supplies about 4.4 nights at 100% depth of discharge, or about 3.5 nights at the 80% limit that protects cycle life.

The same arithmetic for 200 LEDs doubles the load to about 1.82 Ah per night and cuts the 4.0 Ah pack to about 1.8 nights at 80% depth. That is why a 200 LED product needs either a larger pack (6-8 Ah) or a shorter default runtime. A 300 LED product with a 4.0 Ah pack is a one-night product and should not be sold for a cloudy Christmas market.

The charge ledger should also include self-discharge. Low-self-discharge NiMH loses about 2-3% per month at 20 C, which is 1-2 mAh per day on a 4.0 Ah pack, negligible against an 800 mAh nightly load. Standard NiMH at 15-20% per month would lose 20-27 mAh per day and is the wrong cell for a product that may sit in a box for eleven months before December.


| Item, 100 LED steady | Current or rate | Time | Charge |
| --- | --- | --- | --- |
| LED load at pack terminals | 100 mA | 8 h | 800 mAh |
| Boost and wiring loss | 10% | 8 h | 80 mAh |
| Controller standby | 0.6 mA | 16 h dark | 10 mAh |
| Self-discharge, LSD NiMH | 2.5%/month | 1 day | 3 mAh |
| Total nightly drain |  |  | 893 mAh |
| Runtime on 4.0 Ah pack at 80% DoD |  |  | 3.6 nights |



## The cloudy-week problem and panel yield

A solar panel is rated at standard test conditions: 1000 W/m2 and 25 C cell temperature. In December at 40 degrees north, a fixed panel tilted for winter may see 0.8-1.5 peak-sun hours on a clear day, and much less under cloud. A 5 W panel therefore returns roughly 4-7.5 Wh per day in clear December weather, or 1-3 Wh on a heavily overcast day. After charge loss and blocking diode drop, the pack receives perhaps 60-80% of that.

Compare that with the 3.27 Wh nightly load of the 100 LED string. A 5 W panel breaks even on a clear December day and falls short on a cloudy one, so the pack has to carry a deficit of 1-2 Wh per cloudy day. A four-day cloudy spell costs 4-8 Wh, which is the entire 3S 4.0 Ah pack (14.4 Wh nominal, about 11.5 Wh at 80% depth). A 100 LED product in a northern market needs a 6-8 W panel or a larger pack; a 200 LED product needs both.

Panel mounting matters as much as panel wattage. A panel lying flat on a snowy roof or shaded by a fence can lose 30-60% of its yield. The product should include a bracket or a cable long enough to place the panel in the best available light, and the manual should tell the user to keep snow and leaves off the panel. A 10 W panel in shade is worse than a 5 W panel in the open.


| Condition, 5 W panel | Peak-sun hours | Panel output | Charge into pack | Net versus 3.27 Wh load |
| --- | --- | --- | --- | --- |
| Clear December, 40 N | 1.2 h | 6.0 Wh | 4.5 Wh | +1.2 Wh |
| Hazy December day | 0.8 h | 4.0 Wh | 3.0 Wh | -0.3 Wh |
| Heavy overcast | 0.35 h | 1.75 Wh | 1.3 Wh | -2.0 Wh |
| Rain or snow cover | 0.1 h | 0.5 Wh | 0.35 Wh | -2.9 Wh |
| Summer reference | 4.5 h | 22.5 Wh | 17 Wh | +13.7 Wh |



## Cold weather and NiMH capacity

NiMH cells lose usable capacity as temperature falls. A typical low-self-discharge AA cell delivers 90-95% of its 25 C capacity at 0 C, 75-85% at -10 C and 60-70% at -20 C at a moderate discharge rate. The loss is partly from slower kinetics and higher internal resistance, so a 4.0 Ah pack that looks comfortable at 20 C may act like a 3.2 Ah pack on a frosty night, and its voltage sag under a 1 A LED pulse is larger.

Charging is the more serious cold limit. NiMH cells should not be fast-charged below 0 C because the oxygen recombination reaction cannot keep up and pressure rises. A solar controller should include an NTC thermistor or at least a temperature threshold that inhibits charging below 0 C and resumes when the pack warms. The controller can still discharge the pack to run the LEDs; it just cannot refill it on a freezing morning. That makes the panel and pack sizing more conservative, not less.

The enclosure should keep the pack out of standing water and direct snow, but it should not be a sealed oven. A sealed IP67 box with no thermal path can reach 50-60 C in summer sun, which shortens NiMH life. Use a light-coloured, UV-stable housing, a breathable pressure-equalisation vent and a temperature sensor bonded to the cell stack or placed close to it. If the pack is potted, choose a thermally conductive potting compound or leave a serviceable battery compartment.


| Temperature | Capacity versus 25 C | Internal resistance | Charge allowed | Design action |
| --- | --- | --- | --- | --- |
| +25 C | 100% | 1.0x | yes | reference |
| 0 C | 90-95% | 1.4x | limited, temperature check | normal winter operation |
| -10 C | 75-85% | 2.0-2.5x | inhibit below 0 C | derate pack 20-25% |
| -20 C | 60-70% | 3.0-4.0x | inhibit | avoid charging; derate 30-40% |
| +45 C in enclosure | 95-100% | 1.0x | charge only with thermal margin | vent and light colour |



## Sizing the pack for 100, 200 and 300 LEDs

A practical sizing rule for a December product is to cover three cloudy nights at 80% depth of discharge, then check that a clear day can refill the pack. For a 100 LED steady string with an 893 mAh nightly drain, three nights is 2.68 Ah; at 80% depth that requires a 3.35 Ah pack, so a 3S2P AA pack at 4.0 Ah is a sensible minimum and 4.5-5.0 Ah gives margin for cold and aging. A 200 LED string at 1.82 Ah per night needs 6.8 Ah, so 3S3P or 4S2P high-capacity AA cells or a sub-C pack.

A 300 LED string is a different product class. At 2.4-2.8 Ah per night, a three-night reserve needs 9-10.5 Ah at 3.6 V. That is a 12-15 Ah pack if cold derating and aging are included, which is heavy for a wall-mounted decoration. Most 300 LED solar strings in 2026 either run a shorter default night, dim the LEDs, or use a larger separate battery box. The supplier should say which compromise the product makes instead of quoting a three-night runtime from a 4.0 Ah pack.

Pack voltage choice also matters. A 3S NiMH pack gives 3.6 V nominal and 3.0 V end-of-discharge, which suits a boost to 4.2 V and gives more power for the same current than a 2S pack. A 2S pack (2.4 V) needs a larger boost ratio, higher input current and thicker wires; it is common in cheap 50-100 LED sets but is a poor choice for 200-300 LEDs. A 1S pack is only sensible for a few low-power LEDs and a simple boost.


| String and mode | Nightly drain at pack | 3-night reserve at 80% DoD | Suggested 3S pack | Panel, December |
| --- | --- | --- | --- | --- |
| 100 LED, steady | 0.89 Ah | 3.35 Ah | 3S2P AA 4.0 Ah | 5-6 W |
| 100 LED, slow fade | 0.65 Ah | 2.45 Ah | 3S2P AA 3.0 Ah | 4-5 W |
| 200 LED, steady | 1.82 Ah | 6.8 Ah | 3S3P AA 6.0 Ah | 8-10 W |
| 200 LED, flashing | 1.22 Ah | 4.6 Ah | 3S2P AA 5.0 Ah | 6-8 W |
| 300 LED, steady | 2.60 Ah | 9.75 Ah | 3S4P AA 8.0 Ah or larger | 12-15 W |



## Design rules and what to ask a pack supplier

The first rule is to measure the load at the pack, not at the LED label. Record average and peak current in every mode, at 3.3 V, 3.6 V and 4.0 V. The second rule is to size for the December sun and the cold night, not the June datasheet. The third rule is to keep the charge and discharge limits inside the cell maker's window, with an NTC on the pack and a controller that stops charging below 0 C.

When asking a NiMH pack supplier for a Christmas solar string light, send the LED count and power, the nightly runtime, the panel wattage and chemistry, the enclosure dimensions, the expected minimum temperature and the target season length. Ask for the cell datasheet, the pack drawing, the thermistor type, the wire gauge and connector, the cycle-life test at the intended depth of discharge, and the shipping documents. A good supplier will ask about the charge controller before quoting a pack, because the charger and the pack are one system.

Weijiang Power designs and manufactures custom NiMH battery packs for solar lighting, security and industrial devices, including low-self-discharge AA, AAA and sub-C cells and 3S packs with NTC and connector options. For a 2026 Christmas solar string light project, contact Jorgen at +86 138 2991 8525 with your LED count, runtime target and panel size, and we will return a pack proposal with the charge and discharge assumptions stated.


| Question to the supplier | Good answer | Why it matters |
| --- | --- | --- |
| Which cell and grade? | named model, LSD or standard, capacity tolerance | self-discharge and cold performance |
| What is the pack voltage? | 3S or 2S with end-of-discharge limit | boost ratio and input current |
| Is there an NTC? | 10 kOhm B3950 or equivalent, position stated | charge inhibit below 0 C |
| What is the wire and connector? | gauge, length, IP rating, strain relief | voltage drop and outdoor reliability |
| What is the cycle-life basis? | DoD, temperature, charge rate, end condition | whether 4.0 Ah really lasts the season |
| What shipping documents? | UN 3496 test summary, SDS, packing certificate | customs and carrier acceptance |

## Syndication and live links

- Canonical Ueeshop article: https://weijiangpower.com/news/2026-christmas-solar-string-lights-load-profile-nimh
- GitHub note: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH69-X26A.md
- Series index: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH69-X26-INDEX.md
- LinkedIn company page: https://www.linkedin.com/company/weijiang-power
- Telegram channel: https://t.me/weijiangpower
- WhatsApp channel: https://whatsapp.com/channel/0029Vb9GVbiADTO7kZ926F3e

All currents, energies and runtimes are design values. Verify the actual LED current, flashing duty, controller standby, panel yield and local winter temperature on the production sample before freezing a pack specification.

