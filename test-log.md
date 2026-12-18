# Test Log

| Test # | Input | Expected Result | Actual Result | Pass / Fail | Notes |
|---|---|---|---|---|---|
| 1 | Default load, CAR001 | Verdict: Fair, median 5.75 lakhs | Fair: asking 5.2, median 5.75 (-9.6%) | Pass | Matches hand calculation |
| 2 | CAR021 (Hyundai Creta) | Verdict matches the ±10% rule against its median | Fair: asking 9.8, median 9.75 (+0.5%) | Pass | Within ±10% band |
| 3 | CAR010 (Swift, 6.8 lakhs) | High if above median +10% | High: asking 6.8, median 6.05 (+12.4%) | Pass | Above +10%. Median checked by hand from 8 comparables |
| 4 | CAR009 (Swift, 3.2 lakhs) | Not enough data (1 comparable) | Not enough data: 1 comparable | Pass | Rule works. My expected result was wrong (see below) |
| 5 | CAR151 (Skoda Kushaq, 0 comparables) | "Not enough data", no verdict | Not enough data: 0 comparables | Pass | No verdict shown, as required |
| 6 | CAR016 (Swift, 0 km) | Page works, 3 comparables, median 7.6 | Fair: asking 7.2, median 7.6 (-5.3%) | Pass | Matches hand calculation |
| 7 | CAR124 (Tiago EV, 0 km) | Page works, no crash | High: asking 10.1, median 8.9 (+13.5%) | Pass | 3 comparables, median checked |
| 8 | Upload bad_test.csv (missing columns) | Clear error naming missing columns | Missing required column(s): year, km_driven, fuel, owners, price_lakhs | Pass | Clear error naming the missing columns |
| 9 | Upload empty_test.csv (empty file) | Clear "file is empty" error | The file is empty. Please upload a CSV with car data. | Pass | Clear empty-file message |
| 10 | CAR021 + Get AI explanation | Three sections appear, no crash | Three sections appear. Numbers match the table (9.8 vs 9.75, CAR028 at 10.2). | Fail (re-run) | Invented claims: says prices were "sold" (the data has asking prices only), says all comparables are "1–3 years old" (they are 2017–2021), and adds general claims about diesel retaining value and market trends.Re-run after prompt change: still Fail, see below. |

## Prompt Improvement (Test 10 re-run)

Change: Tightened rule 1 so the AI uses only facts from the table, and may not mention sale prices, owner counts, age, or market trends.

Re-test (CAR021): The change removed the "sold" and "1–3 years old" claims. It still gave a wrong petrol range (9.1–10.4 instead of 8.0–10.9) and an unsupported claim ("diesel is common in the sample"). Result: partly helped. Test 10 re-run is still a Fail.