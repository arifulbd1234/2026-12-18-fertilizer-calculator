# Day 73 - 2026-12-18
# Fertilizer Calculator
# Practical everyday tool: jomir poriman ar proti shotangsho (decimal) e
# koto kg shar lagbe seta dile mot shar, koto bosta kinte hobe ar khoroch
# ber kore dey. Shar er dose ta nijer fosol / sthanio poramorsho onujayi
# nije dite hobe - ei tool kono dose recommend kore na.

import argparse
import math


def fertilizer_needed(area_decimal, dose_kg_per_decimal):
    """Mot koto kg shar lagbe."""
    if area_decimal <= 0:
        raise ValueError("jomir poriman 0 er beshi hote hobe")
    if dose_kg_per_decimal <= 0:
        raise ValueError("dose 0 er beshi hote hobe")
    return area_decimal * dose_kg_per_decimal


def bags_needed(total_kg, bag_kg=50):
    """Koto bosta kinte hobe (puro bosta hishebe, upore round)."""
    if bag_kg <= 0:
        raise ValueError("bostar ojon 0 er beshi hote hobe")
    return math.ceil(total_kg / bag_kg)


def fertilizer_summary(area_decimal, dose_kg_per_decimal,
                       bag_kg=50, price_per_bag=None):
    total_kg = fertilizer_needed(area_decimal, dose_kg_per_decimal)
    bags = bags_needed(total_kg, bag_kg)
    leftover_kg = bags * bag_kg - total_kg
    result = {
        "area_decimal": area_decimal,
        "dose_kg_per_decimal": dose_kg_per_decimal,
        "total_kg": round(total_kg, 2),
        "bags": bags,
        "bag_kg": bag_kg,
        "leftover_kg": round(leftover_kg, 2),
    }
    if price_per_bag is not None:
        result["total_cost_taka"] = round(bags * price_per_bag, 2)
        result["cost_per_decimal_taka"] = round(
            bags * price_per_bag / area_decimal, 2)
    return result


def bigha_to_decimal(bigha):
    """1 bigha = 33 shotangsho (decimal) dhora hoyeche."""
    return bigha * 33


def acre_to_decimal(acre):
    """1 acre = 100 shotangsho (decimal)."""
    return acre * 100


def run_tests():
    # 33 decimal (1 bigha), dose 1.5 kg/decimal -> 49.5 kg, 1 bosta (50 kg)
    s = fertilizer_summary(33, 1.5, price_per_bag=1350)
    assert s["total_kg"] == 49.5
    assert s["bags"] == 1
    assert s["leftover_kg"] == 0.5
    assert s["total_cost_taka"] == 1350
    # 100 decimal (1 acre), dose 2 kg/decimal -> 200 kg, 4 bosta
    s = fertilizer_summary(acre_to_decimal(1), 2)
    assert s["total_kg"] == 200
    assert s["bags"] == 4
    assert s["leftover_kg"] == 0
    # 66 decimal (2 bigha), dose 1.2 -> 79.2 kg, 2 bosta, 20.8 kg baki
    s = fertilizer_summary(bigha_to_decimal(2), 1.2)
    assert s["total_kg"] == 79.2
    assert s["bags"] == 2
    assert s["leftover_kg"] == 20.8
    # choto bosta: 25 kg kore hole 49.5 kg er jonno 2 bosta
    assert bags_needed(49.5, bag_kg=25) == 2
    print("All tests passed.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description="Fertilizer Calculator")
    parser.add_argument("--test", action="store_true", help="run tests")
    args = parser.parse_args()

    if args.test:
        run_tests()
    else:
        print("Fertilizer Calculator - jomir jonno mot shar ar bosta hisab")
        print("(dose ta nijer fosol onujayi dite hobe, tool dose bole na)")
        examples = [
            ("1 bigha (33 decimal), dose 1.5 kg/decimal, bosta 1350 taka",
             fertilizer_summary(33, 1.5, price_per_bag=1350)),
            ("1 acre (100 decimal), dose 2 kg/decimal",
             fertilizer_summary(acre_to_decimal(1), 2)),
            ("2 bigha (66 decimal), dose 1.2 kg/decimal, bosta 1350 taka",
             fertilizer_summary(bigha_to_decimal(2), 1.2,
                                price_per_bag=1350)),
        ]
        for label, s in examples:
            print(f"\n{label}:")
            print(f"  Mot shar lagbe: {s['total_kg']} kg")
            print(f"  Bosta kinte hobe: {s['bags']} ta ({s['bag_kg']} kg kore)")
            print(f"  Baki thakbe: {s['leftover_kg']} kg")
            if "total_cost_taka" in s:
                print(f"  Mot khoroch: {s['total_cost_taka']} taka "
                      f"(proti decimal e {s['cost_per_decimal_taka']} taka)")
