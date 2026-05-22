# MarketPriceIR

**MarketPriceIR** is a Flask-based web app that helps farmers/marketers pick the best market to sell a crop by estimating **total profit** using local datasets.

It compares candidate markets using inputs for **crop**, **location** and **quantity (quintals)**, factoring in:
- Market selling **price**
- **Transport cost** and **distance**
- Market **trend** bonus (e.g., *Increasing*)
- **Demand** bonus (High/Medium)

---

## Features

- Clean web UI (index page + results + comparison table)
- Best-market recommendation based on calculated **total profit**
- Market comparison ranked by profit

---

## How the profit score is computed

For each eligible market row:

**Profit (per quintal) =** `price - transport + trend_bonus + demand_bonus`

**Total Profit =** `Profit (per quintal) * quantity`

Trend and demand bonuses are applied as follows:
- `trend_bonus = 100` if trend is **Increasing**, else `0`
- `demand_bonus = 100` if **High**, `50` if **Medium**, else `0`

---

## Project structure

- `app.py` — Flask application and the comparison logic
- `templates/`
  - `index.html` — input form (crop + location keywords, quantity)
  - `result.html` — best-market details + ranked comparison table
  - `compare.html` — comparison view (table)
- `static/`
  - `style.css` — styling
- `data/`
  - `market_data.csv` — crop/market price, unit, demand, district, etc.
  - `transport_data.csv` — transport cost and distance by farmer location + market
  - `historical_prices.csv` — crop trend classification
- `requirements.txt` — Python dependencies

---

## Setup & run

### 1) Create and activate a virtual environment

```bat
python -m venv venv
venv\Scripts\activate
```

### 2) Install dependencies

```bat
pip install -r requirements.txt
```

### 3) Start the server

```bat
python app.py
```

Open your browser to:
- http://127.0.0.1:5000

---

## Usage

1. Enter keywords like:
   - `onion mysore`
   - `tomato bangalore`
   - `rice mandya`
2. Enter **quantity** in **quintals**
3. Submit to see the recommended best market and the ranked comparison table.

---

## Notes / limitations

- The app currently recognizes crops and locations from predefined lists in `app.py`:
  - crops: `onion`, `tomato`, `rice`
  - locations: `mysore`, `bangalore`, `mandya`
- If the input doesn’t match available data combinations, the UI shows a **NO MATCH** state.

---

## License

Add a license file if needed (e.g., MIT).
