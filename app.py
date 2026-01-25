import gradio as gr
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.impute import SimpleImputer

import utils.transport
import utils.session
# Load and prepare data
data = pd.read_csv('water_potability.csv')
X = data.drop('Potability', axis=1)
y = data['Potability']

# Handle missing values
imputer = SimpleImputer(strategy='mean')
X_imputed = pd.DataFrame(imputer.fit_transform(X), columns=X.columns)

# Train model
X_train, X_test, y_train, y_test = train_test_split(X_imputed, y, test_size=0.2, random_state=42)
best_model = RandomForestClassifier(n_estimators=100, random_state=42)
best_model.fit(X_train, y_train)

def predict_water(
    ph, Hardness, Solids, Chloramines, Sulfate,
    Conductivity, Organic_carbon, Trihalomethanes, Turbidity
):
    input_data = pd.DataFrame([[
        ph, Hardness, Solids, Chloramines, Sulfate,
        Conductivity, Organic_carbon, Trihalomethanes, Turbidity
    ]], columns=X.columns)
    
    prediction = best_model.predict(input_data)[0]
    return "Drinkable" if prediction == 1 else "Not Drinkable"

interface = gr.Interface(
    fn=predict_water,
    inputs=[gr.Number(label=col) for col in X.columns],
    outputs="text",
    title="Water Potability Prediction",
    description="Predict whether water is safe to drink"
)

interface.launch(share=True)