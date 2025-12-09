# train_model.py

import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.model_selection import train_test_split
import pickle
import os

# 1. Load Dataset
df = pd.read_csv("dataset/sample_rainfall_dataset.csv")

# 2. Clean Data
df = df[df['Humidity'] <= 100]  # Optional: Remove bad data
df = df.fillna(method='ffill')  # Fill missing values
# 3. Features & Target
X = df[['Temperature', 'Humidity', 'WindSpeed', 'Pressure']]
y = df['RainTomorrow']  # 0 or 1

# 4. Split Data
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42)

# 5. Train Model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

# 6. Save the Model
os.makedirs("model", exist_ok=True)
with open("model/rainfall_model.pkl", "wb") as f:
    pickle.dump(model, f)

print("✅ Model trained and saved to model/rainfall_model.pkl")
