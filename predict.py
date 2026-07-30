import joblib
import pandas as pd
import numpy as np

# Load saved files
model = joblib.load("house_price_model.pkl")
preprocessor = joblib.load("preprocessor.pkl")


def predict_house_price(data):

    # Convert input into dataframe
    df = pd.DataFrame([data])

    # Apply same preprocessing
    transformed_data = preprocessor.transform(df)

    # Predict log price
    log_price = model.predict(transformed_data)

    # Convert back to original price
    price = np.expm1(log_price)

    return price[0]

sample_house = {
    "latitude": 24.8607,
    "longitude": 67.0011,
    "bedrooms": 4,
    "baths": 3,
    "Area_Marla": 20,
    "property_type": "House",
    "location": "DHA Defence",
    "city": "Karachi",
    "Area Type": "Marla",
    "Area Category": "0-5 Marla"
}


prediction = predict_house_price(sample_house)

print("Predicted Price:", prediction)