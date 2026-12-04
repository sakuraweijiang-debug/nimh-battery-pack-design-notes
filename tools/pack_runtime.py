#!/usr/bin/env python3
"""NiMH pack sizing and runtime estimator.

No dependencies. Example:

    python pack_runtime.py --series 10 --parallel 2 --capacity 2500 --load 0.8
"""

import argparse

TEMP_FACTOR = {-20: 0.55, -10: 0.70, 0: 0.85, 10: 0.95, 25: 1.00, 40: 0.95, 45: 0.90}


def nearest_temp_factor(temp_c):
    key = min(TEMP_FACTOR, key=lambda t: abs(t - temp_c))
    return TEMP_FACTOR[key]


def main():
    parser = argparse.ArgumentParser(description="Estimate NiMH pack voltage and runtime")
    parser.add_argument("--series", type=int, default=1)
    parser.add_argument("--parallel", type=int, default=1)
    parser.add_argument("--capacity", type=int, default=2000, help="cell capacity in mAh")
    parser.add_argument("--load", type=float, default=0.5, help="average load in A")
    parser.add_argument("--temp", type=float, default=25, help="operating temperature in C")
    args = parser.parse_args()

    volts = args.series * 1.2
    capacity = args.parallel * args.capacity
    energy = volts * capacity / 1000.0
    factor = nearest_temp_factor(args.temp)
    hours = capacity * factor / 1000.0 / args.load

    print(f"Configuration      : {args.series}S{args.parallel}P")
    print(f"Nominal voltage    : {volts:.1f} V")
    print(f"Pack capacity      : {capacity} mAh")
    print(f"Pack energy        : {energy:.1f} Wh")
    print(f"Temperature factor : {factor:.2f} ({args.temp:g} C)")
    print(f"Estimated runtime  : {hours:.2f} h ({hours * 60:.0f} min)")
    print()
    print("Notes:")
    print("- 1.2 V is nominal; a fresh cell rests near 1.4 V.")
    print("- Cut-off is typically 1.0 V per cell under load.")
    print("- Charging at 0.1-0.3C is gentle; above 0.5C needs temperature cut-off.")
    print("- Verify estimates with a discharge test at your load.")


if __name__ == "__main__":
    main()
