# NiMH Battery Pack Design Notes

Practical notes for designing, charging, and maintaining nickel-metal hydride (NiMH) battery packs for consumer and industrial electronics.

## 1. Basic electrical characteristics

- Nominal cell voltage: **1.2 V**
- Typical charging voltage: approximately **1.4–1.5 V per cell**, depending on current, temperature, and charger logic
- Chemistry: NiMH, not NiCd
- NiCd contains cadmium and is largely obsolete; NiMH is the common rechargeable 1.2 V alternative

## 2. Pack configuration

### Series

Series connections increase voltage:

- 3S = 3.6 V nominal
- 4S = 4.8 V nominal
- 10S = 12 V nominal

### Parallel

Parallel connections increase capacity and current capability. Cells used in parallel should be matched for capacity, internal resistance, and open-circuit voltage.

### Cell matching

For reliable pack life, use cells from the same production batch and match:

- Capacity
- Internal resistance
- Voltage
- Charge acceptance

## 3. Charging

Use a charger designed for NiMH/NiCd chemistry and configure it for NiMH. Do not use a lithium-ion charging profile.

Common termination methods include:

- Negative delta voltage (**-ΔV**)
- Temperature rise or absolute temperature cutoff
- Safety timer
- Zero or reduced delta voltage detection for low-rate charging

Fast charging requires temperature monitoring. Slow charging is simpler, but the charger still needs a controlled cutoff or timer.

## 4. Protection and safety checks

Pack design should consider:

- Reverse polarity protection
- Over-discharge prevention
- Cell reversal prevention in multi-cell packs
- Short-circuit protection
- Temperature monitoring during fast charge
- Mechanical retention and vibration resistance for automotive or industrial use

## 5. Storage and maintenance

- Store in a cool, dry location
- Avoid prolonged storage at full discharge or full charge
- Avoid prolonged deep discharge; cell reversal can cause permanent damage
- Periodically check capacity and internal resistance for standby or backup packs
- Recharge packs after storage before use

## 6. Typical applications

NiMH packs are used where safety, cycle life, and mature chemistry are important:

- Automotive T-Box and eCall backup power
- Medical equipment
- AGV/AMR systems
- Portable electronics
- Backup power systems
- Consumer rechargeable devices

## 7. Design review checklist

Before releasing a custom pack, confirm:

1. Required nominal voltage and capacity
2. Maximum continuous and pulse current
3. Charge current and charging time
4. Operating and storage temperature
5. Connector type and polarity
6. Protection requirements
7. Mechanical dimensions and mounting method
8. Certification or compliance requirements

## 8. Cell reference data

[`data/nimh-cell-reference.csv`](data/nimh-cell-reference.csv) lists nominal voltage, fresh open-circuit voltage, cut-off, capacity range, cycle life and self-discharge for AA/AAA/C/D/9V NiMH cells, plus alkaline, lithium FR6 and NiCd for comparison.

## 9. Sizing and runtime estimator

[`tools/pack_runtime.py`](tools/pack_runtime.py) is a dependency-free script for series/parallel packs:

```
python tools/pack_runtime.py --series 10 --parallel 2 --capacity 2500 --load 0.8 --temp 25
```

It reports nominal voltage, pack capacity, pack energy, a temperature-derated runtime and the assumptions behind them. Confirm estimates with a discharge test at the actual load profile.

## Further reading

- [How many volts is a AA battery: 1.5 V vs 1.2 V](https://www.weijiangpower.com/news/how-many-volts-is-a-aa-battery)
- [Custom NiMH battery pack sourcing guide](https://www.weijiangpower.com/news/custom-nimh-battery-pack-sourcing-guide)
- [AA NiMH cells](https://www.weijiangpower.com/catalog/aa-nimh-cells)

## Reference

https://www.weijiangpower.com/

## Application notes

- [Batch 58 index — nine agriculture, livestock and greenhouse notes](BATCH58-INDEX.md): one page per paper, each linking the English original and all 14 localized editions.
- [Batch 58 syndication and external links](BATCH58-DISTRIBUTION.md): Blogger full-text mirrors plus the WhatsApp, Facebook, Pinterest, Reddit, Instagram, Threads, Medium and YouTube channels.
- [Agricultural, livestock and greenhouse NiMH pack notes — batch 58](AGRI-LIVESTOCK-BATCH58.md): aggregate source file with load profiles, sizing and test requirements for livestock ear tags, automatic feeders and greenhouse climate nodes.- [Batch 63 index — solar perimeter siren and strobe NiMH notes](BATCH63-INDEX.md): load profile, pack selection and test/certification for 10S 12 V and 20S 24 V outdoor siren packs.
- [BATCH63-S04A](BATCH63-S04A.md) · [BATCH63-S04B](BATCH63-S04B.md) · [BATCH63-S04C](BATCH63-S04C.md): the three linked notes.
