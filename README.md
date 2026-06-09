# FinanceIQ 2024 — Financial Analytics Dashboard

A comprehensive, interactive financial analytics dashboard built with Python and Streamlit.
Designed to provide deep insights into transaction data, spending behaviour, income patterns,
and financial health across multiple users.

---

## Overview

FinanceIQ 2024 transforms raw transaction records into actionable intelligence through a
suite of interactive charts, KPI indicators, anomaly detection, and automated executive
summaries. The dashboard supports real-time filtering by date, user, transaction type,
amount range, and more.

---

## Features

- **Key Performance Indicators** — Total spend, income, net cashflow, transaction count,
  anomaly rate, and average account balance at a glance.
- **Spending & Income Overview** — Category-level donut chart and grouped bar comparison
  across users and transaction types.
- **Account Balance Trend** — Full-width line chart with Combined, Separate, and
  Individual User view modes using weekly-averaged smoothing.
- **Rolling Averages** — 7-day and 30-day rolling average spend trends for identifying
  behavioural patterns over time.
- **Correlation Analysis** — Scatter plot of Transaction Amount vs Financial Health Score,
  available in Grouped (by category and user) or Individual (sampled) display mode.
- **Financial Health Gauges** — Per-user gauge indicators showing average financial health
  scores across the filtered dataset.
- **Anomaly Detection** — Highlights flagged transactions and visualises anomaly
  distribution across categories and users.
- **Executive Summary** — On-demand narrative report segmented by All Transactions,
  Debit (Spend), or Credit (Income), covering volume, value, behavioural insights, and
  top counterparties.
- **Transaction Explorer** — Paginated, searchable, filterable data table with export
  support.

---

## Technology Stack

| Layer       | Technology                  |
|-------------|-----------------------------|
| Language    | Python 3.10+                |
| Framework   | Streamlit                   |
| Visualisation | Plotly Express / Graph Objects |
| Data        | Pandas                      |
| Styling     | Custom CSS (Dark Theme)     |
| Fonts       | Inter (Google Fonts)        |

---

## Project Structure

```
Dataanalysis/
├── streamlit_app.py        # Main application entry point
├── transactions.csv        # Transaction dataset (or equivalent data file)
├── requirements.txt        # Python dependencies
├── .gitignore
└── README.md
```

---

## Getting Started

### Prerequisites

- Python 3.10 or higher
- pip package manager

### Installation

```bash
# Clone the repository
git clone https://github.com/pmb20/Dataanalysis.git
cd Dataanalysis

# Install dependencies
pip install -r requirements.txt
```

### Running the Dashboard

```bash
streamlit run streamlit_app.py
```

The app will open in your browser at `http://localhost:8501`.

---

## Requirements

```
streamlit
pandas
plotly
```

Install all at once:

```bash
pip install streamlit pandas plotly
```

---

## Usage

1. Launch the app using the command above.
2. Use the **sidebar** to filter by date range, users, transaction type, category,
   payment mode, and amount range.
3. Navigate through the dashboard sections: KPIs, charts, correlation analysis,
   health gauges, and the transaction table.
4. In the **Executive Summary** section, select a segment (All / Debit / Credit)
   and click **Generate Summary** to produce a narrative financial report.

---

## Data Format

The application expects a CSV file with the following columns:

| Column                  | Description                          |
|-------------------------|--------------------------------------|
| `transaction_id`        | Unique transaction identifier        |
| `date`                  | Transaction date (YYYY-MM-DD)        |
| `user_name`             | Name of the account holder           |
| `merchant_name`         | Merchant or counterparty name        |
| `category`              | Spending / income category           |
| `amount`                | Transaction amount (INR)             |
| `transaction_type`      | Debit or Credit                      |
| `payment_mode`          | Payment channel (UPI, Card, etc.)    |
| `account_balance`       | Account balance after transaction    |
| `financial_health_score`| Score from 0–100                     |
| `is_anomaly`            | Boolean flag for anomalous activity  |

---

## Author

**pmb20**  
Email: 23eg107b48@anurag.edu.in  
GitHub: [github.com/pmb20](https://github.com/pmb20)

---

## License

This project is intended for academic and educational purposes.
