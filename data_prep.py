
# data_prep.py
# Simple data preparation script to demonstrate cleaning steps before importing into Power BI.
import pandas as pd
df = pd.read_csv("data/airbnb_listings_synthetic.csv")
print("Rows:", len(df))
# Fill missing host response rate
df['host_response_rate'] = df['host_response_rate'].fillna(df['host_response_rate'].median())
# Convert to numeric
df['host_response_rate'] = pd.to_numeric(df['host_response_rate'])
# Create price per review feature (example)
df['price_per_review'] = df['price'] / (1 + df['number_of_reviews'])
# Export cleaned file
df.to_csv("data/airbnb_listings_cleaned.csv", index=False)
print("Cleaned dataset saved to data/airbnb_listings_cleaned.csv")
