import pickle
import pandas as pd

# Load model
with open("models/fraud_model.pkl", "rb") as f:
    model = pickle.load(f)

# Load encoders
with open("models/encoders.pkl", "rb") as f:
    label_encoders = pickle.load(f)


def preprocess_input(input_data: dict):
    df = pd.DataFrame([input_data])

    # Drop unused columns if present
    drop_cols = ["_c39", "policy_number", "policy_bind_date", "incident_date"]
    df = df.drop(columns=[col for col in drop_cols if col in df.columns], errors="ignore")

    # Apply same label encoding
    for column in df.select_dtypes(include=["object"]).columns:
        if column in label_encoders:
            le = label_encoders[column]

            # Replace unseen values with first known class
            df[column] = df[column].apply(
                lambda x: x if x in le.classes_ else le.classes_[0]
            )

            df[column] = le.transform(df[column])

    # Ensure feature columns match those used during training
    feature_names = getattr(model, "feature_names_in_", None)
    if feature_names is not None:
        # Add any missing columns with 0, and drop unexpected ones
        for col in feature_names:
            if col not in df.columns:
                df[col] = 0
        df = df[list(feature_names)]

    return df


def predict_fraud(input_data: dict):
    processed_data = preprocess_input(input_data)

    prediction = model.predict(processed_data)[0]
    probability = model.predict_proba(processed_data)[0].max()

    return prediction, probability