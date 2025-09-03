# Loan Prediction using Machine Learning

## 📌 Project Overview
This project was developed as part of **CMP SCI 4200 – Python for Scientific Computing & Data Science (Spring/Summer 2025)**.  
It focuses on solving a **binary classification problem**: predicting whether a loan application will be approved (`Yes/No`) based on applicant and financial details.

The goal is to apply the **data science pipeline**—data exploration, feature engineering, model training, and evaluation—while comparing results with existing approaches from Kaggle.

---

## 📂 Project Structure

```
.
├── Loan_Prediction.ipynb      # Main Jupyter Notebook (code + analysis)
├── train_u6lujuX_CVtuZ9i.csv  # Training dataset
├── test_Y3wMUE5_7gLdaTN.csv   # Test dataset
└── README.md                  # Project documentation
```

---

## 🗄️ Dataset
- Source: [Kaggle Loan Prediction Dataset](https://www.kaggle.com/)  
- Files:
  - **`train_u6lujuX_CVtuZ9i.csv`** – includes applicant details and loan approval status
  - **`test_Y3wMUE5_7gLdaTN.csv`** – evaluation dataset without labels  

Key features include:
- Applicant income, coapplicant income
- Loan amount, loan term
- Credit history
- Gender, marital status, education, property area
- Target variable: `Loan_Status` (`Y`/`N`)

---

## ⚙️ Setup Instructions

### 1. Requirements
Install dependencies via pip:
```bash
pip install pandas numpy scikit-learn matplotlib seaborn
```

### 2. Running the Notebook
Launch Jupyter Notebook:
```bash
jupyter notebook
```
Open `Loan_Prediction.ipynb` and run all cells sequentially.

Alternatively, use **Google Colab**:
- Upload the notebook and datasets.
- Run directly without local setup.

---

## 🚀 Features Implemented

1. **Exploratory Data Analysis (EDA)**  
   - Distribution plots, missing values check, correlation heatmap

2. **Data Cleaning & Feature Engineering**  
   - Handling missing values
   - Encoding categorical variables
   - Scaling/normalization (where needed)

3. **Model Training**  
   - Logistic Regression  
   - Decision Tree  
   - Random Forest  
   *(originally planned: SVM with GridSearchCV)*

4. **Model Evaluation**  
   - Accuracy, Precision, Recall, F1-score  
   - Confusion Matrix  
   - Cross-validation

5. **Comparison with Kaggle Benchmarks**  
   - Results are compared to baseline models from Kaggle discussions.

---

## 📊 Results (Summary)
- Random Forest achieved the **highest overall performance** on validation data.  
- Logistic Regression gave a **strong baseline** with interpretable coefficients.  
- Decision Tree offered **good interpretability** but risked overfitting.  

---

## 📜 Deliverables
According to the course requirements:
- **Jupyter Notebook** (`Loan_Prediction.ipynb`) – source code & results  
- **Written Report (PDF)** – analysis, methodology, and conclusions  
- **PowerPoint Presentation** – summary of problem, methods, and results  

---

## 👨‍💻 Author
- **Thanh Dat Nguyen**  
  University of Missouri–St. Louis  
  Course: CMP SCI 4200 – Python for Scientific Computing & Data Science  
  Instructor: Prof. Mainali  
