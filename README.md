# 🚀 Superstore Data Science & Analytics Pipeline

An end-to-end Machine Learning and Data Analytics pipeline designed to process Superstore sales records, clean data irregularities, and predict business profitability. Built using Object-Oriented Programming (OOP) principles in Python.

---

## 🏗️ Project Architecture & Modules

The pipeline is split into modular components for scalability and clean code separation:

*   **`data_loader.py`**: Handles safe data ingestion from CSV and Excel sources.
*   **`data_cleaner.py`**: Processes missing data, removes duplicates, and standardizes formats.
*   **`feature_engineer.py`**: Generates business metrics (e.g., profit margins, time-based features).
*   **`model_builder.py`**: Core ML module implementing **KNN Classifier** for profitability classification and **Linear Regression** for sales forecasting.
*   **`main.py`**: The central orchestrator that runs the entire pipeline from scratch.

---

## 🛠️ Technologies Used

*   **Python 3** (Core Logic & OOP Architecture)
*   **Scikit-Learn** (Machine Learning Algorithms)
*   **Pandas & NumPy** (Data Manipulation & Pipelines)
*   **Git & GitHub** (Version Control)

---

## 📊 Key Highlights & Analysis

1.  **Modular Pipeline**: Instead of a messy single script, the project uses enterprise-grade modular python files.
2.  **AI Predictions**: Uses the K-Nearest Neighbors (KNN) algorithm to predict whether a specific order will result in a profit or loss based on historical data.

