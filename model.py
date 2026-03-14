import pandas as pd
import numpy as np
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.preprocessing import LabelEncoder
import joblib

# Generate synthetic dataset
np.random.seed(42)
states = [
    'Andhra Pradesh', 'Arunachal Pradesh', 'Assam', 'Bihar', 'Chhattisgarh',
    'Goa', 'Gujarat', 'Haryana', 'Himachal Pradesh', 'Jharkhand',
    'Karnataka', 'Kerala', 'Madhya Pradesh', 'Maharashtra', 'Manipur',
    'Meghalaya', 'Mizoram', 'Nagaland', 'Odisha', 'Punjab',
    'Rajasthan', 'Sikkim', 'Tamil Nadu', 'Telangana', 'Tripura', 'Uttar Pradesh', 'Uttarakhand', 'West Bengal',
    'Andaman and Nicobar Islands', 'Chandigarh', 'Dadra and Nagar Haveli and Daman and Diu', 
    'Delhi', 'Jammu and Kashmir', 'Ladakh', 'Lakshadweep', 'Puducherry'
]

n_samples = 10000
data = {
    'date': pd.date_range('2020-01-01', periods=n_samples, freq='D'),
    'state': np.random.choice(states, n_samples),
    'month': np.random.randint(1, 13, n_samples),
    'temperature': np.random.uniform(15, 45, n_samples),
    'weather': np.random.choice(['Sunny', 'Rainy', 'Cloudy'], n_samples),
    'demand': np.random.choice(['Low', 'Medium', 'High'], n_samples),
    'electricity_price': []
}

# Generate realistic prices
for i in range(n_samples):
    state_base = 6.0 + (states.index(data['state'][i]) * 0.1)
    temp_factor = (data['temperature'][i] - 25) * 0.02
    month_factor = np.sin(2 * np.pi * data['month'][i] / 12) * 0.3
    weather_factor = {'Sunny': 0, 'Rainy': -0.1, 'Cloudy': 0.05}[data['weather'][i]]
    demand_factor = {'Low': -0.3, 'Medium': 0, 'High': 0.4}[data['demand'][i]]
    
    price = state_base + temp_factor + month_factor + weather_factor + demand_factor
    price += np.random.normal(0, 0.2)
    data['electricity_price'].append(max(4.0, min(10.0, round(price, 2))))

df = pd.DataFrame(data)

# Save dataset
df.to_csv('data/electricity_prices.csv', index=False)
print("Dataset saved to data/electricity_prices.csv")

# Prepare features
df['state_code'] = pd.Categorical(df['state']).codes / len(states)
weather_le = LabelEncoder()
df['weather_code'] = weather_le.fit_transform(df['weather'])
demand_le = LabelEncoder()
df['demand_code'] = demand_le.fit_transform(df['demand'])

X = df[['state_code', 'month', 'temperature', 'weather_code', 'demand_code']]
y = df['electricity_price']

X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# Train Linear Regression
lr = LinearRegression()
lr.fit(X_train, y_train)
lr_score = lr.score(X_test, y_test)
print(f"Linear Regression R²: {lr_score:.4f}")

# Train Random Forest
rf = RandomForestRegressor(n_estimators=100, random_state=42)
rf.fit(X_train, y_train)
rf_score = rf.score(X_test, y_test)
print(f"Random Forest R²: {rf_score:.4f}")

# Save models
joblib.dump(lr, 'lr_model.joblib')
joblib.dump(rf, 'rf_model.joblib')
print("Models saved: lr_model.joblib, rf_model.joblib")

print("Training completed!")
