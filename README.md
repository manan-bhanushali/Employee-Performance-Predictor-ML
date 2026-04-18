# 🚀 Employee Performance Predictor using Data Analytics

## 📌 Overview

This project is an end-to-end Machine Learning solution designed to predict employee performance based on key HR-related factors such as experience, salary, training hours, and department.

It simulates a real-world HR analytics system where data-driven insights help organizations make smarter decisions regarding promotions, training, and workforce planning.

---

## 🎯 Problem Statement

Traditional employee performance evaluation methods are often subjective and inefficient. Organizations need a data-driven approach to:

* Identify high-performing employees
* Detect low-performing employees early
* Improve training and development strategies
* Support fair and unbiased decision-making

This project addresses these challenges using Machine Learning.

---

## 💼 Business Impact

* Enables data-driven HR decisions
* Improves employee productivity
* Reduces bias in performance evaluation
* Helps optimize training programs
* Supports strategic workforce planning

---

## ⚙️ Tech Stack

* **Language:** Python
* **Libraries:** Pandas, NumPy, Scikit-learn
* **Visualization:** Matplotlib, Seaborn
* **Model:** Random Forest Classifier
* **Environment:** Jupyter Notebook / VS Code

---

## 🧠 Machine Learning Workflow

1. Data Generation (Synthetic HR Dataset)
2. Data Preprocessing (Encoding & Cleaning)
3. Exploratory Data Analysis (EDA)
4. Feature Engineering
5. Model Training (Random Forest)
6. Model Evaluation (Accuracy, Confusion Matrix)
7. Visualization & Insights

---

## 📊 Features Used

* Age
* Experience
* Salary
* Training Hours
* Department

---

## 🏗️ Project Structure

```id="zq1m82"
Employee-Performance-Predictor/
│
├── data/              # Dataset (generated automatically)
├── notebooks/         # EDA Notebook
├── src/               # Modular Python scripts
├── models/            # Saved ML model
├── outputs/           # Generated graphs
├── images/            # Screenshots used below
│
├── main.py            # Main execution file
├── requirements.txt   # Dependencies
├── .gitignore         # Ignored files
└── README.md
```

---

## ▶️ How to Run

### 1. Clone Repository

```id="8r3m7r"
git clone <your-repo-link>
cd Employee-Performance-Predictor
```

### 2. Create Virtual Environment

```id="y8c1x2"
python -m venv venv
```

### 3. Activate Environment

* Windows:

```id="t4n9v1"
venv\Scripts\activate
```

* Mac/Linux:

```id="s1k8p3"
source venv/bin/activate
```

### 4. Install Dependencies

```id="k7m4a9"
pip install -r requirements.txt
```

### 5. Run Project

```id="d2w9q1"
python main.py
```

---

## 📈 Results

### 🔹 Model Performance

* The Random Forest model successfully classifies employee performance into categories
* Achieves strong accuracy on test data
* Provides detailed evaluation using confusion matrix and classification report

---

## 📸 Visual Analysis

### 📊 Dataset Preview

![Dataset Preview](images/dataset_preview.png)

---

### 📊 Performance Distribution

![Performance Distribution](images/performance_distribution.png)

---

### 💰 Salary vs Performance

![Salary vs Performance](images/salary_vs_performance.png)

---

### 📈 Experience vs Performance

![Experience vs Performance](images/experience_vs_performance.png)

---

### ⏱️ Training Hours vs Performance

![Training Hours vs Performance](images/training_vs_performance.png)

---

### 🔥 Correlation Heatmap

![Correlation Heatmap](images/correlation_heatmap.png)

---

### 🤖 Model Accuracy Output

![Model Accuracy](images/model_accuracy.png)

---

### 📊 Confusion Matrix

![Confusion Matrix](images/confusion_matrix.png)

---

## 🔍 Key Insights

* Employees with higher training hours tend to perform better
* Experience has a strong influence on performance levels
* Salary shows moderate correlation with performance
* Training and experience are the most impactful features

---

## 🧪 Simulation Approach

Due to lack of access to real HR datasets, this project uses a **synthetic dataset** generated using logical rules that simulate real-world employee behavior.

This ensures:

* Realistic data patterns
* Full control over data generation
* Better explainability during interviews

---

## 📚 Learning Outcomes

* Built a complete Machine Learning pipeline
* Performed Exploratory Data Analysis (EDA)
* Applied classification algorithms
* Evaluated model performance
* Structured a professional GitHub project

---

## 🔮 Future Improvements

* Use real-world HR datasets
* Build interactive dashboard (Streamlit)
* Add employee attrition prediction
* Deploy model as a web application
* Use advanced models like XGBoost

---

## 📌 Conclusion

This project demonstrates how Machine Learning can be applied in HR Analytics to predict employee performance and support strategic decision-making. It highlights the importance of data-driven approaches in modern business environments.
