import pandas as pd

YEAR_WINDOW = 2          # ±2 years
KM_WINDOW = 20000        # ±20,000 km


def find_comparables(df, selected_car_id):
    """
    Return the cars similar to the selected car.
    Same brand and model, within ±2 years, within ±20,000 km.
    The selected car itself is never included.
    """
    selected_rows = df[df["car_id"] == selected_car_id]
    if selected_rows.empty:
        return df.iloc[0:0]  # empty table with the same columns

    car = selected_rows.iloc[0]

    same_model = df[(df["brand"] == car["brand"]) & (df["model"] == car["model"])]
    close_year = same_model["year"].between(car["year"] - YEAR_WINDOW, car["year"] + YEAR_WINDOW)
    close_km = same_model["km_driven"].between(car["km_driven"] - KM_WINDOW, car["km_driven"] + KM_WINDOW)
    not_self = same_model["car_id"] != selected_car_id

    return same_model[close_year & close_km & not_self]


def median_price(comparables):
    """Return the median asking price in lakhs, or None if there are no comparables."""
    if comparables.empty:
        return None
    return round(float(comparables["price_lakhs"].median()), 2)


# Test block: runs only when you run this file directly
if __name__ == "__main__":
    from data_utils import load_and_validate

    df, error = load_and_validate("data/used_cars.csv")
    if error:
        print("Error:", error)
    else:
        for car_id in ["CAR001", "CAR021", "CAR151", "CAR016"]:
            comps = find_comparables(df, car_id)
            print(f"{car_id}: {len(comps)} comparables, median = {median_price(comps)} lakhs")