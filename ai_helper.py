from groq import Groq

MODEL_NAME = "openai/gpt-oss-20b"

# The prompt is stored here so it can be copied to prompts/prompts.md
ANALYSIS_PROMPT = """You are a helpful used-car buying assistant.
You will receive a verdict and a small table of comparable cars.
The verdict was already calculated by a rule. Do not change it.

Rules you MUST follow:
1. Use only facts that appear in the data below. Do not mention sale prices, owner counts, ages, mileage, or trends unless they are in the table, and do not claim a car was sold.
2. Do not claim anything about the car's condition. The data does not show it.
3. Say that this is an estimate, not a valuation.

Verdict: {verdict}
Asking price (lakhs): {asking_price}
Median price of comparables (lakhs): {median}
Fuel type: {fuel}
Car age (years): {age}

Comparable cars (CSV):
{comparables_csv}

Write your answer in exactly this format:

EXPLANATION:
(2 to 3 short sentences explaining the verdict in simple English.)

CHECKLIST:
(5 short bullet points tailored to the fuel type and car age.)

NEGOTIATION POINTS:
1. (first point, using only the data above)
2. (second point, using only the data above)
3. (third point, using only the data above)
"""
def build_prompt(verdict, asking_price, median, fuel, age, comparables_df):
    """Fill the template with only the rows and columns the AI needs."""
    small_table = comparables_df[["car_id", "year", "km_driven", "fuel", "owners", "price_lakhs"]]
    return ANALYSIS_PROMPT.format(
        verdict=verdict,
        asking_price=asking_price,
        median=median,
        fuel=fuel,
        age=age,
        comparables_csv=small_table.to_csv(index=False),
    )


def ask_groq(api_key, prompt):
    """
    Send the prompt to Groq.
    Returns (text, error_message). If error_message is None, the text is usable.
    """
    try:
        client = Groq(api_key=api_key)
        response = client.chat.completions.create(
            model=MODEL_NAME,
            messages=[{"role": "user", "content": prompt}],
            max_tokens=4000,
        )
    except Exception as error:
        return None, f"The AI service could not be reached: {error}"

    text = response.choices[0].message.content
    if not text or not text.strip():
        return None, "The AI sent an empty reply. Please try again."

    return text.strip(), None


# Test block: runs only when you run this file directly
if __name__ == "__main__":
    import tomllib
    from data_utils import load_and_validate
    from price_logic import find_comparables, median_price
    from verdict_logic import get_verdict

    with open(".streamlit/secrets.toml", "rb") as file:
        api_key = tomllib.load(file)["GROQ_API_KEY"]

    df, error = load_and_validate("data/used_cars.csv")
    car = df[df["car_id"] == "CAR001"].iloc[0]
    comps = find_comparables(df, "CAR001")
    median = median_price(comps)
    verdict, _ = get_verdict(7.00, comps)   # test a High price

    prompt = build_prompt(verdict, 7.00, median, car["fuel"], 2026 - int(car["year"]), comps)
    text, error = ask_groq(api_key, prompt)

    if error:
        print("Error:", error)
    else:
        print(text)