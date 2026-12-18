import pandas as pd

df = pd.read_csv("data/used_cars.csv")

# 1. Count cars per brand + model
counts = df.groupby(["brand", "model"]).size().reset_index(name="cars")
print("Cars per model:")
print(counts.to_string(index=False))

# 2. Rare models (fewer than 3 cars)
rare = counts[counts["cars"] < 3]
print("\nRare models (fewer than 3 cars):")
print(rare.to_string(index=False) if not rare.empty else "None found")

# 3. Cars with 0 km driven
zero_km = df[df["km_driven"] == 0]
print("\nCars with 0 km driven:")
print(zero_km.to_string(index=False) if not zero_km.empty else "None found")

# 4. Price spread inside each model (high and low candidates)
spread = df.groupby(["brand", "model"])["price_lakhs"].agg(["min", "median", "max"])
spread["max_vs_median_%"] = ((spread["max"] - spread["median"]) / spread["median"] * 100).round(1)
spread["min_vs_median_%"] = ((spread["min"] - spread["median"]) / spread["median"] * 100).round(1)
print("\nPrice spread per model:")
print(spread.to_string())