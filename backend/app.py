from flask import Flask, jsonify, request
from flask_cors import CORS
import joblib
import random
import os
from datetime import datetime

app = Flask(__name__)
CORS(app)

# Indian states and UTs
STATES = [
    'Andhra Pradesh', 'Arunachal Pradesh', 'Assam', 'Bihar', 'Chhattisgarh',
    'Goa', 'Gujarat', 'Haryana', 'Himachal Pradesh', 'Jharkhand',
    'Karnataka', 'Kerala', 'Madhya Pradesh', 'Maharashtra', 'Manipur',
    'Meghalaya', 'Mizoram', 'Nagaland', 'Odisha', 'Punjab',
    'Rajasthan', 'Sikkim', 'Tamil Nadu', 'Telangana', 'Tripura', 'Uttar Pradesh', 'Uttarakhand', 'West Bengal',
    'Andaman and Nicobar Islands', 'Chandigarh', 'Dadra and Nagar Haveli and Daman and Diu', 
    'Delhi', 'Jammu and Kashmir', 'Ladakh', 'Lakshadweep', 'Puducherry'
]

BASE_PRICES = {state: round(random.uniform(5.0, 8.5), 2) for state in STATES}

# Load trained models
try:
    lr_model = joblib.load('lr_model.joblib')
    rf_model = joblib.load('rf_model.joblib')
    print("Models loaded successfully")
except:
    print("Models not found. Run 'python model.py' to train models.")
    lr_model = None
    rf_model = None

@app.route('/live_prices', methods=['GET'])
def live_prices():
    current_prices = {}
    for state in STATES:
        # Simulate fluctuation ±0.2 every call
        base = BASE_PRICES[state]
        fluctuation = random.uniform(-0.2, 0.2)
        price = round(max(4.0, min(10.0, base + fluctuation)), 2)
        current_prices[state] = price
    return jsonify(current_prices)

@app.route('/predict_price', methods=['POST'])
def predict_price():
    data = request.json
    state = data['state']
    month = data['month']
    temperature = data['temperature']
    weather = data['weather']
    demand = data['demand']
    
    # Encode categorical variables
    weather_map = {'Sunny': 0, 'Rainy': 1, 'Cloudy': 2}
    demand_map = {'Low': 0, 'Medium': 1, 'High': 2}
    
    state_idx = STATES.index(state) / len(STATES)
    weather_code = weather_map.get(weather, 0)
    demand_code = demand_map.get(demand, 1)
    
    # Lazy import INSIDE predict_price route
    import numpy as np
    
    # Prepare features [state_idx, month, temperature, weather_code, demand_code]
    features = np.array([[state_idx, month, temperature, weather_code, demand_code]])
    
    if lr_model is None or rf_model is None:
        # Fallback prediction (random realistic price)
        predicted_price = round(random.uniform(5.5, 8.0), 2)
    else:
        try:
            # Use Random Forest for prediction
            predicted_price = rf_model.predict(features)[0]
            predicted_price = round(float(predicted_price), 2)
        except Exception as e:
            print(f"ML Error: {e} - Using fallback")
            predicted_price = round(random.uniform(5.5, 8.0), 2)
    
    # Generate last 12 months trend for this state
    base_trend = BASE_PRICES[state]
    last_year_prices = []
    for i in range(12):
        trend = base_trend + random.uniform(-0.5, 0.8) + (i * 0.03)
        last_year_prices.append(round(max(4.0, min(10.0, trend)), 2))
    
    return jsonify({
        'state': state,
        'predicted_price': predicted_price,
        'last_year_prices': last_year_prices
    })

if __name__ == '__main__':
    app.run(debug=True, port=5000)
