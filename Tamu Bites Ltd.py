import pandas as pd
import numpy as np
import random

# Setup
np.random.seed(42)
random.seed(42)

# 1. Time range
dates = pd.date_range(start="2021-01-01", end="2024-06-01", freq="MS")

# 2. Locations, products, channels
locations = ["Nairobi", "Kisumu", "Mombasa", "Eldoret"]
products = {
    "Chapati": 30,
    "Ugali Beef Combo": 250,
    "Chips & Sausage": 180,
    "Pilau": 200,
    "Soda": 50,
    "Bottled Water": 40,
    "Juice": 120,
    "Mandazi": 25,
    "Samosa": 40
}
channels = ["Dine-In", "Takeaway", "Delivery"]
weather_options = ["Sunny", "Cloudy", "Rainy"]

# 3. Function to generate rows
def simulate_row(date, location, product, base_price):
    channel = random.choice(channels)
    is_promo = np.random.choice([True, False], p=[0.2, 0.8])
    weather = np.random.choice(weather_options, p=[0.5, 0.2, 0.3])

    # Seasonal multiplier (e.g., December sales boost)
    month = date.month
    season_multiplier = 1.2 if month in [12, 4] else 1.0
    rain_penalty = 0.85 if weather == "Rainy" and channel == "Dine-In" else 1.0

    # COVID-like dip in early 2021
    covid_penalty = 0.7 if date < pd.Timestamp("2021-06-01") else 1.0

    # Units sold
    base_units = np.random.randint(300, 1200)
    units_sold = int(base_units * season_multiplier * rain_penalty * covid_penalty)
    
    # Adjust price if on promo
    unit_price = base_price * (0.85 if is_promo else 1.0)
    revenue = units_sold * unit_price

    return {
        "date": date,
        "location": location,
        "product": product,
        "channel": channel,
        "units_sold": units_sold,
        "unit_price": round(unit_price, 2),
        "revenue": round(revenue, 2),
        "promotion": "Yes" if is_promo else "No",
        "weather": weather
    }

# 4. Generate dataset
data = []

for date in dates:
    for location in locations:
        for product, base_price in products.items():
            row = simulate_row(date, location, product, base_price)
            data.append(row)

df = pd.DataFrame(data)

# 5. Save to CSV
df.to_csv("simulated_kenyan_restaurant_sales.csv", index=False)

print("✅ Dataset created: simulated_kenyan_restaurant_sales.csv")
