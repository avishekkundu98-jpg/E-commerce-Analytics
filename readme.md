# End-to-End E-Commerce Data Analytics Pipeline

An automated ETL, SQL analytics, Exploratory Data Analysis (EDA), and Business Intelligence (BI) project built using Python, MySQL, Google Colab, and Power BI.

## Project Overview

This project extracts raw e-commerce product data from the [DummyJSON Products API](https://dummyjson.com/products?limit=0), normalizes and validates the data through 
an automated Python ETL pipeline, loads it into a relational MySQL database, and delivers actionable business insights through SQL queries, Python visualizations, 
and a 3-page interactive Power BI dashboard.

## Architecture & Workflow

```text
DummyJSON API ──▶ extract.py (Raw JSON) ──▶ transform.py (Normalized CSVs) ──▶ validate.py (Data Quality Checks) ──▶ load.py (MySQL DB)
                                                                                                                           │
      ┌────────────────────────────────────────────────────────────────────────────────────────────────────────────────────┘
      ▼
MySQL (`ecommerce_analytics`) ──┬──▶ SQL Business Analysis 
                                ├──▶ Google Colab EDA (Matplotlib & Seaborn)
                                └──▶ Power BI Dashboard (3 Interactive Pages)
```
*Automation: The 4-step Python ETL pipeline is scheduled to run automatically via **Windows Task Scheduler**.*

## Tech Stack

* **Programming & Scripting:** Python (`requests`, `pandas`, `mysql-connector` )
* **Database:** MySQL
* **EDA & Visualization:** Google Colab, Matplotlib, Seaborn
* **Business Intelligence:** Power BI
* **Automation:** Windows Task Scheduler

## Repository Structure

```text
├── data/
│   ├── raw/                  # Raw JSON extracted from API
│   └── processed/            # Cleaned CSVs (products.csv, category.csv, reviews.csv)
├── scripts/
│   ├── extract.py            # Fetches raw product data from DummyJSON API
│   ├── transform.py          # Normalizes nested reviews/categories & handles missing values
│   ├── validate.py           # Enforces schema, data types, and business logic rules
│   └── load.py               # Creates MySQL schema and loads validated CSVs
├── sql/
│   └── sql_analysis.sql  # analytical SQL queries
├── notebooks/
│   └── ecommerce_analytics_EDA.ipynb    # Google Colab notebook for statistical EDA
├── dashboard/
│   ├── Ecommerce_analytics.pbix  # 3-page Power BI report
│   └── screenshots/          # Dashboard preview images
└── README.md
```

## Key Analytical Insights

* **Catalog Concentration:** Across **194 total products** and **24 categories**, just 5 categories—*Kitchen Accessories, Groceries, Sports Accessories, Smartphones, and Mobile Accessories*—account for nearly half of the entire catalog.
* **Pricing & Stock Baseline:** Nearly 90% of products are priced under **$3,700**, with an overall catalog average price of **$1.57K** (ranging from **$0.79** to **$37.00K**). Over half of the catalog maintains healthy inventory levels above 52 units, with **90.72% of items in stock**, **7.22% low stock**, and **2.06% out of stock**.
* **High-Demand Inventory Alert:** Identified **9 standout high-value products** priced below average with ratings above 4.0 (e.g., *Boxed Blender, Apple, Nike Air Jordan, Vivo X21*) that face stockout risk and require immediate inventory monitoring.
* **Category-Specific Correlations:** While global correlations between price, discount percentage, rating, and stock appear weak at the catalog level, segmenting by individual categories reveals distinct pricing and rating patterns.
* **Customer Satisfaction Opportunities:** The overall average catalog rating is **3.80 / 5.0**, with 75% of categories having a median rating below 4.0—highlighting specific high-ticket items with low ratings (such as *Charger SXT RWD* and *Dodge Hornet GT Plus*) that require quality or pricing review.

## Pipeline Breakdown

### 1. ETL Pipeline (`scripts/`)
* **Extract (`extract.py`):** Connects to the DummyJSON Products API and saves the raw response as a local JSON file.
* **Transform (`transform.py`):** 
  * Unpacks nested review dictionaries per product into a standalone `reviews.csv` linked via `product_id`.
  * Extracts unique product categories into `categories.csv`.
  * Handles and imputes missing (`NA`) values across datasets, outputting `products.csv`.
* **Validate (`validate.py`):** Performs automated data quality checks prior to database ingestion:
  * Verifies column data types.
  * Ensures `price > 0` and `stock >= 0`.
  * Confirms `rating` is between `1` and `5`.
  * Confirms `discount_percentage` is `>= 0` and `< 100`.
* **Load (`load.py`):** Connects Python to MySQL, initializes the `ecommerce_analytics` database, creates the relational schema, and inserts records from the three CSV files.

### 2. Database Schema (`ecommerce_analytics`)
The data is modeled into three normalized relational tables:
* **`categories`**: Stores unique category details (`category_id` as **Primary Key**).
* **`products`**: Stores core product attributes (`product_id` as **Primary Key**, `category_id` as **Foreign Key** referencing `categories`).
* **`reviews`**: Stores individual customer reviews (`product_id` as **Foreign Key** referencing `products`).

### 3. SQL Data Analysis (`sql/analysis_queries.sql`)
Contains analytical queries utilizing aggregations, `GROUP BY`, `JOIN`s, subqueries, and window functions:
* Category-level metrics: Product count, average price, average stock, average rating, and average discount by category.
* Inventory & demand alerts: Identifying high-rated products with low stock levels.
* Review vs. product rating analysis: Comparing products by average customer review rating.
* Ranking & benchmarking: Top-rated and highest-priced products within each category using window functions.
* Pricing anomalies: Flagging products with below-average ratings paired with above-average prices.

### 4. Exploratory Data Analysis (`notebooks/eda_analysis.ipynb`)
[![Open In Colab](https://google.com)](https://colab.research.google.com/drive/1NwOW_OVj_-fVtIDT-TuYWPvAbXDV7gbM?usp=sharing)
Executed in Google Colab connected directly to the MySQL database using `Matplotlib` and `Seaborn`:
* **Univariate Distributions:** Plotted distributions for `price`, `rating`, `discount_percentage`, and `stock`.
* **Multivariate Correlation:** Analyzed relationships between price, rating, stock, and discount using scatter plots across both global and category-level views.

## Power BI Dashboard (`dashboard/ecommerce_analytics.pbix`)


### Page 1: Executive Overview
* **Highlights:** Displays top-level KPIs (**194 Total Products**, **24 Total Categories**, **$1.57K Average Price**, **3.80 Average Rating**, and **9.78K Total Stock**), product distribution by category, and availability breakdown (**In Stock vs. Low Stock vs. Out of Stock**).
* ![Executive Overview](power_bi/screenshots/executive_overview.png)

### Page 2: Pricing & Discount Analysis
* **Highlights:** Tracks **10.56% Average Discount**, price spread (**$0.79 Lowest** to **$37.00K Highest**), average price by category (led by *Vehicles* and *Watches*), and average discount percentage by category (led by *Skin-Care* and *Women's Dresses*).
* ![Pricing and Discount Analysis](power_bi/screenshots/pricing&discount.png)

### Page 3: Inventory & Rating Analysis
* **Highlights:** Visualizes average stock levels by category, product distribution across rating tiers (`2–3`, `3–4`, `4–5`), a watchlist of **High-Rating / Low-Stock** products, and a breakdown of **Low-Rating / Expensive** products.
* ![Inventory and Rating Analysis](power_bi/screenshots/Inventory&rating.png)