
# ShopLane – Data Analysis & Engineering Pipeline

## Project Overview

ShopLane is an e-commerce data analysis project focused on data cleaning, quality assessment, exploratory data analysis, and business insights.

The project processes raw order data, removes duplicates, standardizes inconsistent values, handles missing data, and generates a cleaned dataset.

## Project Objectives

- Inspect raw e-commerce data.
- Identify and handle data quality issues.
- Build a reproducible data cleaning pipeline.
- Generate business insights through charts.
- Develop an interactive Streamlit dashboard.

## Project Structure

```text
shoplane-pipeline/
│
├── data/
│   ├── raw/
│   │   └── orders_raw.csv
│   └── clean/
│       └── orders_clean.csv
│
├── notebooks/
│   └── 01_data_exploration.ipynb
│
├── pipeline.py
├── app.py
├── requirements.txt
└── README.md
```

## Data Cleaning

The pipeline performs the following operations:

1. Removes duplicate order IDs.
2. Standardizes city names and product categories.
3. Handles invalid quantity values.
4. Replaces invalid ratings with missing values.
5. Converts prices into numeric format.
6. Standardizes order dates.
7. Handles missing prices and delivery days using median values.
8. Calculates order value.

## Data Quality Results

- Original records: 5,120
- Cleaned records: 5,000
- Duplicate records removed: 120
- Missing customer IDs retained: 38
- Missing ratings retained: 755

## Key Business Findings

1. Karachi recorded the highest number of orders: 1,298 out of 5,000 (25.96%).
2. Fashion was the most popular category: 1,189 out of 5,000 orders (23.78%).
3. Cash on Delivery was the most used payment method: 2,721 out of 5,000 orders (54.42%).

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Plotly
- Streamlit
- Jupyter Notebook

## Installation

Install the required libraries:

```bash
pip install -r requirements.txt
```

## Run the Data Pipeline

```bash
python pipeline.py
```

## Run the Dashboard

```bash
streamlit run app.py
```

## Dashboard Features

- Total orders and revenue metrics
- City and category filters
- Orders by city
- Category distribution
- Payment method analysis
- Daily revenue trend
- Interactive order records table

## Conclusion

This project demonstrates a reproducible data cleaning workflow and uses exploratory analysis to generate actionable insights from e-commerce order data.
