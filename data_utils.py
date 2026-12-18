import pandas as pd

# The 8 columns the assignment requires, in any order
REQUIRED_COLUMNS = [
    "car_id", "brand", "model", "year",
    "km_driven", "fuel", "owners", "price_lakhs",
]


def load_and_validate(file_or_path):
    """
    Read a CSV and check it is usable.
    Returns (dataframe, error_message).
    If error_message is None, the dataframe is good to use.
    """
    try:
        df = pd.read_csv(file_or_path)
    except pd.errors.EmptyDataError:
        return None, "The file is empty. Please upload a CSV with car data."
    except Exception as error:
        return None, f"The file could not be read as a CSV: {error}"

    if df.empty:
        return None, "The file has a header but no car rows."

    # Clean up stray spaces in column names, e.g. " brand " becomes "brand"
    df.columns = [str(column).strip() for column in df.columns]

    missing = [column for column in REQUIRED_COLUMNS if column not in df.columns]
    if missing:
        return None, "Missing required column(s): " + ", ".join(missing)

    return df, None


# Test block: runs only when you run this file directly
if __name__ == "__main__":
    good_df, error = load_and_validate("data/used_cars.csv")
    print("Good file ->", "rows:", len(good_df) if good_df is not None else None, "| error:", error)

    # Make a small wrong file to test the missing-column check
    with open("bad_test.csv", "w") as f:
        f.write("car_id,brand,model\nCAR001,Maruti,Swift\n")
    _, error = load_and_validate("bad_test.csv")
    print("Wrong columns ->", error)

    # Make an empty file to test the empty-file check
    open("empty_test.csv", "w").close()
    _, error = load_and_validate("empty_test.csv")
    print("Empty file ->", error)