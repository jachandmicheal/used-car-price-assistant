from price_logic import find_comparables, median_price

MIN_COMPARABLES = 3      # fewer than this = "Not enough data"
PRICE_BAND = 0.10        # ±10% around the median


def get_verdict(asking_price, comparables):
    """
    Return (verdict, percent_vs_median).
    verdict is "Fair", "High", "Low", or "Not enough data".
    percent_vs_median is None when there is no verdict.
    """
    if len(comparables) < MIN_COMPARABLES:
        return "Not enough data", None

    median = median_price(comparables)
    high_limit = round(median * (1 + PRICE_BAND), 4)
    low_limit = round(median * (1 - PRICE_BAND), 4)

    percent_vs_median = round((asking_price - median) / median * 100, 1)

    if asking_price > high_limit:
        return "High", percent_vs_median
    if asking_price < low_limit:
        return "Low", percent_vs_median
    return "Fair", percent_vs_median


# Test block: runs only when you run this file directly
if __name__ == "__main__":
    from data_utils import load_and_validate

    df, error = load_and_validate("data/used_cars.csv")
    if error:
        print("Error:", error)
    else:
        comps = find_comparables(df, "CAR001")   # median 5.75
        print("CAR001 at 5.75 ->", get_verdict(5.75, comps))
        print("CAR001 at 7.00 ->", get_verdict(7.00, comps))
        print("CAR001 at 4.50 ->", get_verdict(4.50, comps))
        print("CAR001 at 6.325 ->", get_verdict(6.325, comps))
        print("CAR001 at 6.33 ->", get_verdict(6.33, comps))

        comps_new = find_comparables(df, "CAR151")
        print("CAR151 at 13.20 ->", get_verdict(13.20, comps_new))