# Testing and Certifying NiMH Packs for Solar Driveway Alarms: EN 50131-2-2, EN 300 220, EN 301 489, IEC 62133-1, IP65 and the Outdoor Walk Test

**Series:** Solar Driveway Alarm NiMH Power · S11C · C · Test and certification  
**Canonical:** https://weijiangpower.com/news/testing-certifying-nimh-packs-solar-driveway-alarms-en-50131-2-2-en-300-220-en-301-489-iec-62133-1-ip65-outdoor-walk-test  
**Publisher:** Weijiang Power (Huizhou Shenzhou Super Power Technology)  
**Scope:** NiMH cells and packs. Lithium is mentioned only as a boundary, not as a product claim.

A driveway alarm is tested as a detector, as a radio and as a battery, often by three different laboratories. The detector standard asks whether the PIR sees a person at the rated range and ignores a dog; the radio standard asks whether the transmitter stays inside its band and its duty cycle; the battery standard asks whether the pack survives overcharge, short circuit and a hot post.

This is the test and certification paper of the solar driveway alarm series. It maps the standards, lists what each one asks of the pack, and closes with the outdoor walk test and the 90-day soak that no laboratory can replace.


## Key facts at a glance

The standards below are the ones a battery-powered PIR driveway transmitter with a 433 or 868 MHz link is normally tested against in the EEA and the UK, with the US route noted where it differs. Editions and clauses change; confirm the current edition with the test house before a test programme is booked.

- Three test houses: EN 50131-2-2 for the PIR detector, EN 300 220 and EN 301 489 for the radio and EMC, IEC 62133-1 and IEC 61951-2 for the NiMH cell and pack, and IP65 for the post.
- EN 50131-2-2 is a system detector standard: it sets detection performance, masking detection, walk-test requirements, environmental classes and the grades of alarm systems the detector can be used in.
- 433 and 868 MHz are both EN 300 220: the transmitter power, bandwidth, duty cycle and frequency error are measured at the top and bottom of the battery voltage range.
- EN 301 489-1 and -3 cover EMC: the transmitter, the charger and the solar panel cable are tested for radiated and conducted emissions and immunity.
- The pack is tested at cell and pack level: IEC 62133-1:2026 for abuse and IEC 61951-2 for capacity, charge acceptance, retention and endurance.
- IP65 and IK08 for the post: dust-tight and water-jet protected, and impact resistant to a ball or a stone; the enclosure also sees UV and frost.
- The walk test is the system test: detection at 8-12 m, pet immunity at 20-25 kg, 30 days of false alarms, and a -20 C walk test with the pack at 20% state of charge.
- Evidence chain: cell safety, pack safety, PIR detection, radio and EMC, ingress and climate, then a 90-day outdoor soak with the chime in service.


## Detection, radio and battery are three test houses

The product is a detector that is also a radio transmitter that is also a battery pack. Each of those three functions has its own standard, and each standard tests the other two as a condition. The detector test runs with the radio transmitting and the battery at its extremes; the radio test runs at 3.0 V and 4.2 V; the battery test runs the pack in the enclosure at the post temperature. The test matrix is therefore three-dimensional: standard, function and battery condition.

The practical consequence is that the pack has to be specified early. If the PIR detector is tested with a laboratory supply and the pack is chosen later, the radio frequency error at 3.0 V and the detection range at -20 C are untested. The table is the map: standard, function and what it asks of the pack.


| Standard | Function | What it asks of the pack |
| --- | --- | --- |
| EN 50131-2-2 | PIR detector | supply range, walk test at low battery |
| EN 300 220 | 433 or 868 MHz transmitter | power and frequency at 3.0 V and 4.2 V |
| EN 301 489-1 and -3 | EMC | immunity and emissions with the panel cable |
| IEC 62133-1 | cell and pack safety | overcharge, short circuit, thermal |
| IEC 61951-2 | NiMH performance | capacity, charge acceptance, retention |
| IEC 60529 IP65 | enclosure | dust and water jet |
| IEC 62262 IK08 | impact | pack mechanical hold |



## EN 50131-2-2 for the PIR detector

EN 50131-2-2 is the intrusion and hold-up standard for passive infrared detectors. It defines the detection performance, the walk test, the masking and sabotage detection, the environmental classes and the grades of alarm system the detector can be used in. A driveway transmitter is not always certified as a system detector, but the standard is the reference a designer uses for the detection claims, the range and the pet immunity.

For the pack, the standard asks for operation across the declared supply voltage range and for the detection performance to hold at the end of the battery life. That means the walk test has to pass with the pack at the low-battery threshold, at -20 C, with the radio transmitting on each detection. The PIR amplifier gain drifts with temperature and with supply voltage; the design has to leave enough margin that the detection range at -20 C and low battery is still at least the claimed range.

The environmental class matters to the post. Class IV, the outdoor class, runs from -25 C to +60 C with rain and solar radiation; a detector certified to Class II for indoor use cannot be sold for a fence post. The table lists the main EN 50131-2-2 items and the battery condition for each.


| EN 50131-2-2 item | Typical demand | Battery condition |
| --- | --- | --- |
| Detection range | 8-12 m at walking speed | low-battery threshold |
| Walk test | defined number of steps | 3.0 V and -20 C |
| Pet immunity | 20-25 kg | room temperature and -10 C |
| Masking detection | covered lens detected | low-battery threshold |
| Supply range | declared range | 3.0-4.2 V |
| Environmental class | Class IV outdoor | -25 to +60 C |



## EN 300 220 at 433 and 868 MHz

EN 300 220 is the radio standard for short-range devices below 1 GHz. It sets the transmitter power, the channel bandwidth, the duty cycle or LBT requirement and the frequency error for the band used. At 433.05-434.79 MHz the limit is 10 mW ERP with narrowband channels; at 868.0-868.6 MHz it is 25 mW with a 1% duty cycle; at 868.7-869.2 MHz 25 mW with 0.1% duty cycle. A driveway transmitter fits all three comfortably because its bursts are tens of milliseconds and its messages are rare.

The battery enters through the frequency error and the power. A crystal-driven transmitter drifts with temperature and with supply voltage; the test is run at 3.0 V and at 4.2 V, at -20 C and at +55 C, and the frequency error has to stay inside the band. A transmitter with a 3.0 V cutoff and no regulator can pull its crystal at the top of a cold burst; a regulated 2.5 V rail for the radio, or a crystal with a low temperature coefficient, is the usual fix.

The table lists the radio tests and the battery condition that must be run.


| EN 300 220 test | Condition | Battery state | Pass criterion |
| --- | --- | --- | --- |
| Transmit power | conducted or radiated | 3.0 V, 3.6 V, 4.2 V | within the band limit |
| Frequency error | cold and hot | -20 C and +55 C | inside the channel |
| Bandwidth | modulated signal | 3.6 V | inside the channel |
| Duty cycle or LBT | bursts and repeats | worst-case firmware | inside the limit |
| Spurious emissions | 30 MHz-1 GHz | 3.0 V and 4.2 V | below the limit |
| Transient power | burst start | 3.0 V, -20 C | no overshoot |



## EN 301 489 EMC and the receiver

EN 301 489-1 is the common EMC standard for radio equipment and EN 301 489-3 is the specific part for short-range devices. Together they cover the emitted and conducted disturbances of the transmitter and the immunity of the product to the RF fields and the transients it will meet. The solar panel cable is the long conductor that makes this test interesting: it carries the charger current and it is the antenna for any disturbance.

The transmitter test is usually quiet because the bursts are short and the radio is small. The immunity test is where the pack matters: a 10 V/m field, an ESD event on the panel frame or a burst on the panel cable must not cause a false trigger, a reset or a lost message. The charger input needs a TVS and an LC filter; the PIR amplifier needs a screened guard ring and a ground plane; and the pack must not be the return path for ESD current.

The receiver in the house is tested as a separate product under the same standard, with a mains supply and with its own emissions and immunity. If it has a battery backup, the backup pack is tested at its low-battery threshold as well.


| EN 301 489 test | Level or condition | Path | Battery condition |
| --- | --- | --- | --- |
| Radiated emissions | 30 MHz-1 GHz | transmitter and panel cable | transmitting |
| Conducted emissions | 0.15-30 MHz | charger input | charging at peak sun |
| Radiated immunity | 80 MHz-2.7 GHz, 10 V/m | housing and panel cable | standby, and alarm event |
| ESD | 8 kV contact, 15 kV air | panel frame, housing | standby |
| Fast transient | 1-2 kV | panel cable | charging |
| Surge | 0.5-1 kV | panel cable | charging |



## IEC 62133-1:2026 for the pack

IEC 62133-1 is the safety standard for sealed nickel-metal hydride cells and batteries. Its cell tests cover overcharge, forced discharge, external short circuit, impact, drop, thermal abuse, crush and vibration; its battery tests cover overcharge of the pack with its charger, external short circuit and, where the pack has protection, the temperature and fault behaviour of that protection. For a driveway alarm the pack is small, the currents are low and the main risk is the charger, not the load.

The overcharge test is run with the charger as supplied, at the highest panel input voltage and with the clamp failed, and the pack must not vent, leak, rupture or ignite. The short-circuit test is run on the pack terminals with the PTC in place and the PTC has to trip before the cell is damaged. The temperature tests are run at the post temperature extremes, and the pack must survive the thermal cycling that the post sees every day.

The cell certificate covers the cell; the pack maker covers the pack. A datasheet that cites IEC 62133-1 for the cell only is not enough for a product that goes to a detector test house, because the test house will ask for the pack report and the charger report together.


| IEC 62133-1 test | Level | Condition | What it means for the driveway pack |
| --- | --- | --- | --- |
| Overcharge | cell and pack | charger as supplied, clamp failed | no vent, leak, rupture or fire |
| Forced discharge | cell | forced current | cell selection |
| External short circuit | cell and pack | pack terminals, PTC in circuit | PTC trip time |
| Impact and drop | cell | mechanical shock | welded tabs, not a holder |
| Thermal abuse | cell | hot post | separator and seal |
| Temperature cycling | pack | -20 C to +60 C | protection and welds |



## IEC 61951-2 and the low-rate discharge

IEC 61951-2 is the performance standard for sealed nickel-metal hydride cells. It defines the rated capacity at a 0.2C discharge, the low-rate discharge at 0.02C, the high-rate discharge, the charge acceptance at 20 C and 40 C, the charge retention after storage and the endurance cycling test. For a driveway alarm the low-rate discharge and the retention are the two that matter: the product discharges at 0.25 mA average, which is 0.0001C on a 2.0 Ah cell, and it may sit for a hundred days on the reserve.

The standard tests are run at 20 C. The post runs from -20 C to +60 C, so the datasheet figures are a starting point and the design has to derate them: capacity at -20 C is 70-75% of rated, charge acceptance at 40 C is 85-95%, and retention at 60 C falls several times faster than at 20 C. The pack datasheet should state the derated capacity at the post temperature, not only the 20 C figures.

The table maps the IEC 61951-2 tests onto the driveway load and the post temperature.


| IEC 61951-2 test | Condition | Typical result for LSD AA | Use in sizing |
| --- | --- | --- | --- |
| Rated capacity | 0.2C at 20 C | 1.9-2.2 Ah | rated energy |
| Low-rate discharge | 0.02C at 20 C | 98-102% of rated | 0.25 mA standby load |
| High-rate discharge | 1C to 3C | 85-95% of rated | 50 mA transmit burst |
| Charge acceptance | 0.1C at 20 C and 40 C | 95-100% / 85-95% | hot-post reserve |
| Charge retention | stored at 20 C | 70-85% after 1 year | dark spell |
| Endurance | cycles to 60% | 500-1,000 | 8-16 cycles in service |



## IP65, IK08, UV and the outdoor panel

The transmitter is an outdoor product, so the enclosure is tested to IEC 60529 for dust and water: IP65 means dust-tight and protected against water jets from a nozzle, which is the right rating for a post that is strimmed and hosed. IK08 under IEC 62262 is an impact of 5 J, roughly a ball or a stone at speed. The panel and the housing also see UV, frost and temperature cycling, and the plastic has to survive five to ten years of it without becoming brittle.

The pack sits behind the same seal. Condensation is the enemy: a sealed housing that breathes with temperature swings pulls moist air in through the cable gland and condenses it on the cold pack at night. The design answer is a breather membrane, a desiccant sachet or a fully potted pack; the test answer is a damp-heat and temperature-cycling run with the pack instrumented for insulation resistance. A pack that reads 10 MΩ to the case when new and 100 kΩ after cycling has a moisture path that will fail in year three.

The solar panel has its own environmental tests if it is sold as part of the product: UV ageing, hail and thermal cycling under IEC 61215 for the module, and a salt-mist or a corrosion test for the frame and the cable gland if the site is coastal.


| Test | Standard | Condition | Pack check |
| --- | --- | --- | --- |
| Dust and water jets | IEC 60529 IP65 | dust, 12.5 mm jet | no water in the pack bay |
| Impact | IEC 62262 IK08 | 5 J | pack hold and tabs |
| Damp heat | IEC 60068-2-78 | +40 C, 93% RH | insulation resistance |
| Temperature cycling | IEC 60068-2-14 | -20 to +60 C | welds, seals, connector |
| UV ageing | ISO 4892-2 | 1,000 h | housing and cable |
| Panel hail | IEC 61215 | 25 mm at 23 m/s | glass and frame |



## The system test: walk test, false alarms and the 90-day soak

The standards test the parts; the walk test tests the product. A person walks across the drive at the claimed range, first at room temperature with a full pack, then at -20 C with the pack at 20% state of charge, then with a dog, then with a car; the chime has to respond to every valid event and to none of the invalid ones. The test is repeated on a sunny day with the panel charging and on a cloudy day with the panel dark, because a charger that couples noise into the PIR amplifier can double the false-alarm rate.

The false-alarm count is the other system metric. Thirty days in service with a log of every event, checked against a camera, gives the real event rate and the real false-trigger rate: a good PIR post sees under two false events a day from wind, insects and thermal steps, and a bad one sees twenty. False triggers cost little energy but they cost the user's trust, and a firmware that adds a longer confirmation window is the cheapest fix in the product.

The last link is the 90-day soak: pack voltage, charge current, event count, false-trigger count and a weekly walk test, logged on the post. The soak is what proves the panel is pointed at the winter sun, the pack is shaded, the charger wakes on a cloudy morning and the connector is not creeping up in resistance.


| Stage | Standard or method | Test house | Pack evidence |
| --- | --- | --- | --- |
| Cell safety | IEC 62133-1 cell | cell maker | cell certificate |
| Cell performance | IEC 61951-2 | cell maker | capacity and retention |
| Pack safety | IEC 62133-1 pack | pack maker or lab | pack report |
| PIR detection | EN 50131-2-2 | detector lab | walk test at low battery |
| Radio and EMC | EN 300 220, EN 301 489 | radio lab | power and frequency at 3.0 V |
| Ingress and climate | IP65, IK08, IEC 60068 | environment lab | damp heat and cycling |
| Walk test and soak | internal | site | 30 days false alarm log, 90-day soak |

## Syndication and live links

- Canonical Ueeshop article: https://weijiangpower.com/news/testing-certifying-nimh-packs-solar-driveway-alarms-en-50131-2-2-en-300-220-en-301-489-iec-62133-1-ip65-outdoor-walk-test
- GitHub note: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH67-S11C.md
- Series index: https://github.com/sakuraweijiang-debug/nimh-battery-pack-design-notes/blob/main/BATCH67-INDEX.md
- LinkedIn company page: https://www.linkedin.com/company/weijiang-power
- Facebook brand page: https://www.facebook.com/profile.php?id=61593945272969
- WhatsApp channel: https://whatsapp.com/channel/0029Vb9GVbiADTO7kZ926F3e

All currents, energies and runtimes are design values. Verify the actual PIR sleep current, transmit burst length, event rate and local winter solar yield before production.

