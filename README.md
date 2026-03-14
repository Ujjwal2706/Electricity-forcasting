# Electricity Price Monitoring and Forecasting System

## Project Overview
A complete web application for monitoring live electricity prices across Indian states and predicting future prices using machine learning.

## Features
- Live electricity price dashboard (updates every 5 seconds)
- ML-based price prediction
- Interactive price trend graphs
- Responsive modern UI

## Tech Stack
**Backend:** Python Flask, Scikit-learn (Linear Regression, Random Forest)
**Frontend:** HTML, CSS, Bootstrap, JavaScript, Chart.js
**Data:** Synthetic electricity price dataset for Indian states

## Quick Start

1. **Install dependencies:**
```bash
pip install -r requirements.txt
```

2. **Train ML models:**
```bash
python model.py
```

3. **Start the backend server:**
```bash
python backend/app.py
```

4. **Open frontend:**
```bash
# Backend runs on http://localhost:5000
# Open frontend/index.html in browser
```

## API Endpoints
- `GET /live_prices` - Live prices for all states
- `POST /predict_price` - Predict electricity price

## Project Structure
```
electricity-price-project/
├── backend/
│   └── app.py
├── model.py
├── data/
│   └── electricity_prices.csv
├── frontend/
│   ├── index.html
│   ├── style.css
│   └── script.js
├── requirements.txt
└── README.md
```

## States Covered
All 28 states + 8 UTs of India
