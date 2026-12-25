# Customer Churn Prediction

## Project Overview
This project uses Machine Learning to predict whether a customer is likely to leave a telecommunications company.

The goal is to identify customers who may leave so businesses can take steps to improve customer retention.

## Dataset
- Dataset: IBM Telco Customer Churn
- Original records: 7,043
- Cleaned records: 7,032
- Features: 19
- Target variable: Churn

## Technologies Used
- Python
- Pandas
- NumPy
- Matplotlib
- Seaborn
- Scikit-learn
- Google Colab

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

## Model Results

| Model | Accuracy | Churn Recall |
|---|---:|---:|
| Logistic Regression | 80.38% | 57% |
| Random Forest | 78.18% | 48% |
| Logistic Regression (0.40 threshold) | 78.39% | 68.45% |

The Logistic Regression model with a 0.40 threshold was selected as the preferred approach for identifying more potential churn customers.

ROC-AUC: **83.59%**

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
- `customer_churn_threshold.pkl` – Selected threshold

## Conclusion
This project demonstrates how Machine Learning can help businesses identify customers at risk of leaving and support
