

import streamlit as st
import pandas as pd
import pickle
import numpy as np

# load model
model = pickle.load(open('LinearRegressionModel.pkl','rb'))
car = pd.read_csv('Cleaned_Car_data.csv')

st.title("Car Price Predictor")

# dropdowns
company = st.selectbox("Select Company", sorted(car['company'].unique()))
car_model = st.selectbox("Select Model", sorted(car['name'].unique()))
year = st.selectbox("Select Year", sorted(car['year'].unique(),reverse=True))
fuel_type = st.selectbox("Select Fuel Type", car['fuel_type'].unique())

kms_driven = st.number_input("Kilometers Driven")

if st.button("Predict Price"):

    input_df = pd.DataFrame(
        [[car_model, company, year, kms_driven, fuel_type]],
        columns=['name','company','year','kms_driven','fuel_type']
    )

    prediction = model.predict(input_df)

    st.success(f"Predicted Price: ₹ {round(prediction[0],2)}")