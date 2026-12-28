# Customer Churn Prediction

## Project Overview

This project uses Machine Learning to predict whether a customer is likely to leave a telecommunications company.

The main goal is to identify customers who may leave so that businesses can take suitable steps to improve customer retention and customer satisfaction.

## Live Demo

Try the deployed application here:

https://sutartanisha825-blip-customer-churn-prediction-app-uxlcn1.streamlit.app/

## Dataset

- **Dataset:** IBM Telco Customer Churn
- **Original records:** 7,043
- **Cleaned records:** 7,032
- **Features:** 19
- **Target variable:** Churn

## Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Joblib
- Streamlit
- Google Colab
- GitHub

## Project Workflow

1. Data loading and understanding
2. Data cleaning and preprocessing
3. Exploratory Data Analysis (EDA)
4. Feature engineering and encoding
5. Train-test split
6. Logistic Regression
7. Random Forest
8. Model evaluation
9. Threshold tuning
10. Feature importance analysis
11. Model deployment using Streamlit

## Model Results

| Model | Accuracy | Churn Recall |
|---|---:|---:|
| Logistic Regression | 80.38% | 57% |
| Random Forest | 78.18% | 48% |
| Logistic Regression (0.40 threshold) | 78.39% | 68.45% |

The Logistic Regression model with a 0.40 classification threshold was selected as the preferred approach because it identifies more potential churn customers.

**ROC-AUC:** 83.59%

## Threshold Optimization

The default classification threshold was 0.50. Different thresholds were tested to improve churn detection.

A threshold of 0.40 was selected based on the comparison of precision, recall and F1-score.

- Probability below 0.40: Customer is classified as No Churn.
- Probability equal to or above 0.40: Customer is classified as Churn.

## Key Insights

- Month-to-month contract customers showed higher churn.
- Customers with shorter tenure were more likely to churn.
- Customers without technical support showed higher churn.
- Internet service type was associated with differences in churn.

## Project Files

- `Customer_Churn_Prediction.ipynb` – Complete notebook
- `Customer_Churn_Cleaned.csv` – Cleaned dataset
- `customer_churn_model.pkl` – Trained model
- `customer_churn_preprocessor.pkl` – Preprocessing object
- `customer_churn_threshold.pkl` – Selected classification threshold
- `app.py` – Streamlit application
- `requirements.txt` – Project dependencies
- `runtime.txt` – Python runtime configuration

## Deployment

The project is deployed using Streamlit Community Cloud.

The application accepts customer details and displays the predicted churn probability along with the prediction result.

## Conclusion

This project demonstrates how Machine Learning can help telecommunications businesses identify customers who may leave their services.

By using Logistic Regression and threshold optimization, the project aims to improve the identification of potential churn customers and support better customer retention strategies.

This project helped develop practical skills in Python, data preprocessing, exploratory data analysis, machine learning, model evaluation, threshold optimization and application deployment.
