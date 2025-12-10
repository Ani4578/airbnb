
# Airbnb Price Insights — Power BI Project

This repository is a complete starter project to build a Power BI dashboard that analyzes Airbnb pricing and supply across cities and neighborhoods.

## What you get
- `data/airbnb_listings_synthetic.csv` — synthetic listing-level data (1000 rows)
- `data/agg_by_city.csv` — pre-aggregated city metrics (quick import)
- `data/agg_by_neighbourhood.csv` — aggregated neighbourhood metrics
- `data/monthly_price_trend.csv` — simulated last-24-month average prices per city
- `data_prep.py` — Python script to clean and prepare the dataset
- `README.md` — this file with step-by-step Power BI instructions

---

## Goal of the Dashboard
Create an interactive Power BI report to help stakeholders:
- Explore average prices and supply by city and neighbourhood
- Identify high/low price pockets and potential pricing opportunities
- Monitor price trends over time and seasonality
- Provide actionable insights for hosts or property managers

---

## Recommended Power BI workflow (step-by-step)

1. **Open Power BI Desktop** (free).
2. **Get Data → Text/CSV** and import:
   - `data/airbnb_listings_cleaned.csv` (or `airbnb_listings_synthetic.csv` to run data_prep.py first)
   - `data/monthly_price_trend.csv`
   - `data/agg_by_city.csv` (optional for faster visuals)
3. **Data Model:**
   - Create a Date table from `monthly_price_trend[month]` (use "Transform data" → "Add new table" or DAX).
   - Ensure relationships: `monthly_price_trend[city]` -> `airbnb_listings_synthetic[city]`.
4. **Suggested visuals (Report pages):**
   - **Overview Page**
     - Card visuals: Total listings, Avg price (overall), Avg review score.
     - Map visual: listings by location (use latitude/longitude).
     - Bar chart: Avg price by city.
   - **Neighbourhood Drilldown**
     - Hierarchical bar chart: City -> Neighbourhood -> Avg price.
     - Table with conditional formatting (Avg price, Listings count).
   - **Price Trend**
     - Line chart: monthly average price per city (use `monthly_price_trend.csv`).
     - Slicer: City, Room Type, Min Nights.
   - **Host Insights**
     - Distribution histogram: host_response_rate.
     - Scatter plot: price vs. review_score, sized by number_of_reviews.
   - **Map + Clustering**
     - Bubble map with avg_price and listings_count.
5. **Important DAX measures to create**
   - `Total Listings = COUNT('airbnb_listings_synthetic'[id])`
   - `Avg Price = AVERAGE('airbnb_listings_synthetic'[price])`
   - `Avg Review = AVERAGE('airbnb_listings_synthetic'[review_scores_rating])`
   - `Occupancy Est = 1 - AVERAGE('airbnb_listings_synthetic'[availability_365]) / 365`
   - `Price per Review = DIVIDE(SUM('airbnb_listings_synthetic'[price]), 1 + SUM('airbnb_listings_synthetic'[number_of_reviews]))`
6. **Tooltips & Drillthrough**
   - Create a tooltip page showing `avg_price`, `avg_review`, `listings_count` when hovering over a neighbourhood bar.
   - Drillthrough from city to neighbourhood details.
7. **Formatting tips**
   - Use consistent color palette, add meaningful titles and axis labels.
   - Use bookmarks for story-telling (e.g., "Top Cities", "Pricing Opportunities").
8. **Publish**
   - Publish to Power BI Service to share with stakeholders.
   - Use scheduled refresh if you store data in OneDrive/SharePoint.

---

## How to run data_prep.py (optional)
Requires Python and pandas:
```
python -m pip install pandas
python data_prep.py
```
This saves a cleaned CSV at `data/airbnb_listings_cleaned.csv` for direct import into Power BI.

---

## Resume-ready bullets (use on your GitHub/Resume)
- Built an interactive Power BI dashboard analyzing Airbnb pricing and supply across 5 cities, including map clustering, neighborhood drilldowns, and time-series price trends.
- Implemented data preprocessing scripts (Python/pandas) to clean and aggregate listing data and generated DAX measures to support advanced KPI reporting (Avg Price, Occupancy Est, Price per Review).
- Provided actionable recommendations for hosts and property managers using data-driven insights.

