# 🌾 Crop Recommendation System: Precision Agriculture AI

[![Python Version](https://img.shields.io/badge/python-3.8%2B-blue)](https://www.python.org/)
[![Framework](https://img.shields.io/badge/framework-Flask-lightgrey)](https://flask.palletsprojects.com/)
[![ML Model](https://img.shields.io/badge/Model-Random%20Forest%20Classifier-green)](https://scikit-learn.org/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

## 📌 Project Overview
In modern agriculture, selecting the wrong crop for a specific soil type leads to significant financial loss and soil degradation. This project provides a **Data-Driven Decision Support System** that recommends the optimal crop to plant based on soil composition and environmental conditions.

By bridging **Food Technology** principles with **Machine Learning**, this application helps farmers and agricultural consultants maximize yield and sustainability through precise data analysis.

---

## 🧪 Data Science Workflow

### 1. The Dataset
The model was trained on an agricultural dataset consisting of 2,200 records with 7 key features:
* **Soil Nutrients:** Nitrogen (N), Phosphorous (P), Potassium (K)
* **Climatic Factors:** Temperature, Humidity, Rainfall
* **Soil Chemistry:** pH level

### 2. Model Selection: Random Forest Classifier
After evaluating multiple algorithms (including SVC and XGBoost), the **Random Forest Classifier** was selected as the production model. 

**Why Random Forest?**
* **Non-Linear Relationships:** Agricultural data is complex; Random Forest excels at capturing the non-linear boundaries between soil pH, moisture, and crop health.
* **High Robustness:** By using an ensemble of decision trees, the model is highly resistant to noise and outliers in soil sensor data.
* **Explainability:** It allows for "Feature Importance" analysis, showing exactly which nutrients are driving the recommendations.

### 3. Performance Metrics
The model achieved near-perfect scores, ensuring reliable recommendations across 22 different crop categories.

| Metric | Score |
| :--- | :--- |
| **Accuracy** | **99%** |
| **Precision (Weighted)** | **0.99** |
| **Recall (Weighted)** | **0.99** |
| **F1-Score** | **0.99** |

---

## 🛠️ Tech Stack & Architecture
* **Backend:** Python, Flask
* **Machine Learning:** Scikit-learn (Random Forest, StandardScaler)
* **Data Processing:** Pandas, NumPy
* **Frontend:** HTML5, CSS3 (Modern Glassmorphism Design), Bootstrap 5
* **Model Deployment:** Joblib for model serialization

---

## 🚀 Getting Started

### Prerequisites
* Python 3.8 or higher
* pip (Python package manager)

### Installation & Setup
1. **Clone the repository:**
   ```bash
   git clone [https://github.com/Shaikhhuzefa59/crop-recommendation-system]
   cd Crop-Recommendation-ML-App
