# Water Potability Prediction using Machine Learning

This project is part of the Machine Learning Final Exam. The objective is to build, evaluate, and deploy a machine learning model that predicts whether water is potable (safe to drink) based on its chemical properties.

The complete workflow includes data preprocessing, model training, hyperparameter tuning, evaluation, and deployment using a web-based interface.

---

## Problem Statement

Access to safe drinking water is essential for public health. This project uses a supervised machine learning approach to classify water samples as either:

- Drinkable (Potable)
- Not Drinkable (Not Potable)

based on physicochemical water quality parameters.

---

## Dataset

- Source: Kaggle  
- Dataset Name: Water Potability Dataset  
- Link: https://www.kaggle.com/datasets/adityakadiwal/water-potability/data  

### Features
- pH
- Hardness
- Solids
- Chloramines
- Sulfate
- Conductivity
- Organic Carbon
- Trihalomethanes
- Turbidity

### Target
- Potability (0 = Not Drinkable, 1 = Drinkable)

---

## Machine Learning Approach

- Problem Type: Binary Classification
- Model Used: Random Forest Classifier

### Why Random Forest?
- Handles non-linear feature relationships effectively
- Robust to noise and outliers
- Performs well on tabular datasets
- Reduces overfitting using ensemble learning

---

## Data Preprocessing Steps

1. Handling missing values using mean imputation
2. Feature scaling using StandardScaler
3. Feature and target separation
4. Train-test split with stratification
5. Pipeline creation to prevent data leakage

---

## Model Evaluation

- Cross-validation used to assess robustness
- Hyperparameter tuning performed using GridSearchCV
- Final evaluation metrics:
  - Accuracy
  - Precision
  - Recall
  - F1-score
  - Confusion Matrix

---

## Web Application

A user-friendly web interface is built using Gradio.  
Users can input water quality parameters and receive real-time predictions.

### Live Deployed Model
Hugging Face Space:  
https://huggingface.co/spaces/anower77/water-potability-model

---

## Test Cases

You can use the following sample inputs to test the deployed model:

### Test Case 1
``` c++
ph: 7.2
Hardness: 204
Solids: 18630
Chloramines: 7.1
Sulfate: 333
Conductivity: 425
Organic Carbon: 10.3
Trihalomethanes: 66
Turbidity: 3.2
```

### Test Case 2
```c++
ph: 5.4
Hardness: 310
Solids: 61200
Chloramines: 9.8
Sulfate: 120
Conductivity: 720
Organic Carbon: 22.5
Trihalomethanes: 98
Turbidity: 6.9
```

Note: The model predictions are based on learned patterns from the dataset and may not always align with traditional chemical thresholds.

---

## Project Links

- Dataset:  
  https://www.kaggle.com/datasets/adityakadiwal/water-potability/data

- Google Colab Notebook:  
  https://colab.research.google.com/drive/1-sxa3Qv-h8TNX_cN4LHwMdyk5cMIqcPO?usp=sharing

- Live Model Deployment (Hugging Face):  
  https://huggingface.co/spaces/anower77/water-potability-model

---

## Technologies Used

- Python
- Pandas
- NumPy
- Scikit-learn
- Gradio
- Hugging Face Spaces

---



