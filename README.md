# 🏠 HOMI - House Price Predictor

A Machine Learning based house price prediction system that estimates property prices using real-world housing data. The project focuses on analyzing property features, understanding market patterns, performing data preprocessing, and building a predictive model capable of providing reliable price estimations.

The goal of this project is not only to predict prices but also to demonstrate a complete end-to-end Machine Learning workflow — from raw data analysis to model deployment.

---

## 📌 Project Overview

Buying or selling a house involves many factors such as location, area size, property type, number of bedrooms, bathrooms, and market trends. Estimating a fair price manually can be difficult because property prices vary greatly depending on multiple factors.

**HOMI solves this problem by using Machine Learning techniques to learn patterns from historical property data and predict estimated prices based on user-provided information.**

---

## 🌐 Live Demo

Try the deployed application here:

🔗 **HOMI House Price Predictor:**  
YOUR_STREAMLIT_DEPLOYMENT_LINK

---

# 🎯 Project Objectives

* Build a complete Machine Learning pipeline for house price prediction.
* Analyze real-world property data and discover important pricing factors.
* Perform data cleaning and feature engineering.
* Train and evaluate predictive models.
* Create a user-friendly prediction system.
* Deploy a model that can generate house price estimates.

---

# 📊 Dataset Analysis

The dataset used in this project contains real estate listings with multiple property-related features.

### Dataset Size

* **Total Records:** 168,446 properties
* **Total Features:** 18 columns

### Important Features

| Feature       | Description                           |
| ------------- | ------------------------------------- |
| Property Type | House, Flat, Portion, Farm House etc. |
| Location      | Area where property is located        |
| City          | Property city                         |
| Area Size     | Property size                         |
| Area Unit     | Marla / Kanal                         |
| Bedrooms      | Number of bedrooms                    |
| Baths         | Number of bathrooms                   |
| Purpose       | Sale or Rent                          |
| Price         | Target variable                       |

---

# 🔍 Exploratory Data Analysis (EDA)

Before building the model, detailed analysis was performed to understand the dataset.

### Key Findings:

### 1. Location Importance

Location showed a strong relationship with property prices.

Examples of highly represented locations:

* DHA Defence
* Bahria Town
* Gulistan-e-Jauhar
* Gulshan-e-Iqbal
* North Nazimabad

Since different areas have different market values, location was treated as an important feature.

---

### 2. Property Size Analysis

Property area was originally stored in mixed formats:

Examples:

```
4 Marla
5.6 Marla
2 Kanal
1.6 Kanal
```

The area feature was transformed into:

* Numerical size value
* Area unit category

This helped the model understand property size more effectively.

---

### 3. Property Type Analysis

The dataset contained multiple property categories:

* House
* Flat
* Upper Portion
* Lower Portion
* Farm House
* Penthouse

Each property type has different pricing patterns, so this feature was preserved.

---

# 🧹 Data Cleaning & Preprocessing

Several preprocessing steps were performed:

### Removed unnecessary columns

Columns removed:

* Property ID
* Location ID
* URL
* Other identifier columns

Reason:

These columns do not represent actual property characteristics and can introduce noise.

---

### Missing Value Handling

Missing values in:

* Agency
* Agent

were handled carefully because they contained incomplete information.

---

### Duplicate Analysis

Duplicate records were identified and analyzed before model training.

---

# ⚙️ Feature Engineering

Important transformations:

### Area Feature

Converted:

```
"5 Marla"
```

into:

```
Area Size = 5
Area Unit = Marla
```

---

### Categorical Encoding

Machine Learning models cannot directly understand text values.

Therefore categorical features were transformed using encoding techniques.

Examples:

```
DHA Defence → Numerical Representation
House → Numerical Representation
```

---

# 🤖 Machine Learning Pipeline

The project follows a structured ML pipeline:

```
Raw Dataset
      ↓
Data Cleaning
      ↓
Feature Engineering
      ↓
Encoding
      ↓
Model Training
      ↓
Model Evaluation
      ↓
Prediction
```

---

# 🛠️ Technologies Used

## Programming Language

* Python

## Data Analysis

* Pandas
* NumPy

## Visualization

* Matplotlib
* Seaborn

## Machine Learning

* Scikit-learn

## Model Deployment

* Streamlit

## Version Control

* Git
* GitHub
* Git LFS

---

# 📂 Project Structure

```
Homi-House-Price-Predictor

│
├── app.py
├── predict.py
├── House_Price_Predictor.ipynb
├── house_price_model.pkl.gz
├── requirements.txt
├── README.md
├── .gitignore
└── .gitattributes
```

---

# 🚀 How To Run The Project

### 1. Clone Repository

```bash
git clone YOUR_REPOSITORY_LINK
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Run Application

```bash
streamlit run app.py
```

---

# 📈 Model Performance

The model was trained and evaluated using proper Machine Learning evaluation techniques.

Evaluation focused on:

* Prediction accuracy
* Error reduction
* Generalization ability

The final model was saved using:

```
pickle (.pkl.gz)
```

for efficient loading during prediction.

---

# 💡 Challenges Faced & Solutions

## Challenge 1: Large Dataset

The dataset contained more than 168k records.

Solution:

* Efficient preprocessing
* Proper feature selection
* Optimized model pipeline

---

## Challenge 2: Mixed Area Formats

Problem:

```
5 Marla
2 Kanal
```

Solution:

Separated numerical values and units.

---

## Challenge 3: Large Model File

Problem:

GitHub has limitations for large binary files.

Solution:

Used:

```
Git Large File Storage (Git LFS)
```

for storing the trained model.

---

# 🔮 Future Improvements

Possible improvements:

* Add more advanced models like XGBoost and LightGBM.
* Add live property market data.
* Improve location-based prediction using geographical features.
* Create mobile application.
* Add recommendation system for buyers.

---

# 👩‍💻 Author

**Faiza Nisar**

Software Engineering Student
Machine Learning & AI Enthusiast


---



