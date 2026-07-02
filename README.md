# Advanced SQL Customer Segmentation & RFM Analytics Dashboard

An interactive customer analytics dashboard built using SQL, SQLite, Python, Pandas, Plotly, and Streamlit.

## Project Overview

This project performs customer segmentation using RFM analysis:
- Recency: How recently a customer purchased
- Frequency: How often a customer purchased
- Monetary Value: How much the customer spent

## Key Features

- RFM customer analysis
- VIP, loyal, regular, at-risk, and lost customer segmentation
- Customer lifetime value analysis
- State-wise customer revenue
- Segment-wise revenue analysis
- Top customer identification
- Interactive dashboard filters
- Downloadable customer segmentation data

## Technologies Used

- SQL
- SQLite
- Python
- Pandas
- Plotly
- Streamlit
- Faker

## How to Run Locally

```bash
pip install -r requirements.txt
python generate_dataset.py
python create_database.py
streamlit run dashboard/app.py