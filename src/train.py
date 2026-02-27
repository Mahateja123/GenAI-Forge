import pandas as pd
from sklearn.ensemble import RandomForestClassifier
from sklearn.preprocessing import LabelEncoder
import pickle

# Load dataset
df = pd.read_csv("data/insurance_claims.csv")

# Drop unnecessary columns
df = df.drop(columns=["_c39", "policy_number", "policy_bind_date", "incident_date"])

# Drop missing values
df = df.dropna()

# Encode categorical columns
label_encoders = {}

for column in df.select_dtypes(include=['object']).columns:
    le = LabelEncoder()
    df[column] = le.fit_transform(df[column])
    label_encoders[column] = le

# Split features and target
X = df.drop("fraud_reported", axis=1)
y = df["fraud_reported"]

# Train model
model = RandomForestClassifier()
model.fit(X, y)

# Save model
with open("models/fraud_model.pkl", "wb") as f:
    pickle.dump(model, f)

# Save encoders
with open("models/encoders.pkl", "wb") as f:
    pickle.dump(label_encoders, f)

print("Model trained successfully ✅")