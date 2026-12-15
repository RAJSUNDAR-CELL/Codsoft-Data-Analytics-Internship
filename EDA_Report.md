# Exploratory Data Analysis (EDA) Report

## 1. Dataset Summary
* **Total Records Analyzed:** 18 unique orders across 9 cities and 7 product categories.
* **Total Revenue:** $6,355.00
* **Average Order Value (Mean):** $353.06 | **Median Order Value:** $85.00
* **Customer Age Range:** 22 to 50 years (Mean: 33.1 years).

## 2. Key Business Insights
* **Top Revenue Driver:** **Laptops** generated **$4,700.00** (74% of total revenue) across just 4 orders, followed by **Monitors** at **$910.00**.
* **Top Performing Cities:** **New York** led all markets with **$2,345.00** in sales (3 orders), followed by **Chicago** (**$1,400.00**) and **Miami** (**$1,180.00**).
* **Age vs. Spending Relationship:** Customer age and order price show a weak negative correlation (**r = -0.30**), indicating younger customers (ages 25–33) purchased the highest-ticket items (laptops).

## 3. Outliers & Unusual Patterns
* **High-Value Price Outliers:** Using the IQR method (upper threshold: **$680.62**), all **4 Laptop orders** ($1,100–$1,250) register as statistical outliers compared to accessory purchases ($25–$320), pulling the mean order price ($353.06) well above the median ($85.00).
* **Data Quality Notes:** 1 record has a missing order date (`NaT` from an invalid entry in raw data), and 3 categorical fields (`2` cities, `1` product) carry `'Unknown'` labels from missing raw inputs.
