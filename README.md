# Used Car Price Insight Assistant

A Streamlit web app that helps a buyer judge whether a used car's asking price is fair compared with similar cars.

**Live app:** (https://used-car-price-assistant-cafurhkbjzqh76ejhqfgb3.streamlit.app/)

## Problem and Dataset Source

Buyers often don't know if an asking price is fair. This app finds comparable cars (same brand and model, within ±2 years and ±20,000 km), calculates their median price, and gives a Fair, High, or Low verdict.

The dataset `data/used_cars.csv` has 152 rows and 8 columns. It is **synthetic**: the brand and model names are real, but the cars, prices, and listings were invented for this project. It contains no real personal or confidential data.

## AI Workflow

1. **Upload or choose the CSV.** The app validates the required columns and shows a clear error for a wrong or empty file.
2. **Pick a car.** Pandas finds the comparables and the median price.
3. **Verdict (pandas only).** A price more than 10% above the median is High, more than 10% below is Low, and anything else is Fair. Fewer than 3 comparables shows "Not enough data."
4. **AI explanation (Groq).** Only the selected car's row and its comparable rows are sent to the model. The AI writes an explanation, a checklist, and three negotiation points. It does not calculate the verdict or any numbers.

Prompts are stored in `ai_helper.py` and copied to `prompts/prompts.md`.

## Model Used

`openai/gpt-oss-20b` via the Groq API.

## Test Results Summary

Ten required tests plus one extra test were run on the live app, recorded in `test-log.md`.
- **Pass:** 9 of 10 required tests (verdicts, "Not enough data," 0 km cases, and clear error messages for wrong and empty files).
- **Fail:** Test 10 (AI explanation). The first run made claims not supported by the data.

## Prompt Improvement and Re-test

We tightened rule 1 so the AI may use only facts from the table and may not mention sale prices, owner counts, age, or market trends. This removed the "sold" and "1–3 years old" claims, but the AI still gave a wrong petrol price range and one unsupported claim. The change partly helped, and test 10 is still a Fail.

## Responsible AI Checks

- **Estimate, not valuation:** The app says this on every page.
- **No condition claims:** The data does not show a car's condition, and the app does not claim it.
- **Pandas decides, AI explains:** Counts, medians, and verdicts are calculated by pandas.
- **Limited data sent:** Only the needed rows and columns go to the AI, never the whole CSV.
- **Secrets protected:** The Groq key is stored in Streamlit Secrets and a local `.streamlit/secrets.toml`, which is not uploaded.
- **No real personal data:** All sample data is synthetic.

## Known Limits

- The AI can still make small wording or numeric errors, so treat its text as a guide, not a fact.
- The dataset is synthetic, so the prices are not real market values.
- Comparables use only brand, model, year, and kilometres, not condition, location, or accident history.

## Run Locally

1. Install Python 3.9 or newer.
2. Run `python -m venv .venv`, then `.venv\Scripts\activate` on Windows.
3. Run `pip install -r requirements.txt`.
4. Create `.streamlit/secrets.toml` with `GROQ_API_KEY = "your_key"`. Never upload this file.
5. Run `streamlit run app.py`.
