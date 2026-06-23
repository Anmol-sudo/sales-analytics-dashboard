# 📊 Sales Analytics Dashboard

An interactive Sales Analytics Dashboard built with Streamlit and Pandas.

The application allows users to upload a sales dataset and explore business insights through KPIs, charts, and interactive data exploration.

## Features

### KPI Dashboard

- Total Revenue
- Total Orders
- Average Order Value
- Top Performing Product

### Visual Analytics

- Revenue Trend Analysis
- Revenue by Category
- Top 10 Products by Revenue

### Data Exploration

- Upload custom sales CSV files
- Preview uploaded data
- View raw dataset
- Explore summary statistics

## Dataset Format

The dashboard expects the following columns:

| Column   | Description             |
| -------- | ----------------------- |
| Order_ID | Unique order identifier |
| Date     | Order date              |
| Product  | Product name            |
| Category | Product category        |
| Quantity | Units sold              |
| Price    | Price per unit          |
| Revenue  | Total revenue generated |

## Tech Stack

- Python
- Streamlit
- Pandas

## Installation

```bash
git clone https://github.com/yourusername/sales-analytics-dashboard.git
cd sales-analytics-dashboard

pip install -r requirements.txt

streamlit run app.py
```

## Screenshots

![Dashboard Overview](screenshots/loaded-dataframe-with-kpi.png)

![Revenue Trend Analysis](screenshots/daily-revenue-trend-and-by-category.png)

![Top Products by Revenue](screenshots/top-10-products-and-sales-data.png)

## Future Improvements

- Date range filters
- Product filters
- Category filters
- Monthly revenue aggregation
- Download reports
- Interactive Plotly visualizations

## Author

Anmol Sharma

AI/ML Student & Aspiring Machine Learning Engineer
