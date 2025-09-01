# Customer Churn Prediction Pipeline

**Author:** Lakshay Naresh Ramchandani – MS Data Science, University of Pennsylvania  
**Tech Stack:** Python, Pandas, Scikit-learn, XGBoost, GitHub Actions for CI/CD

This repository contains an end-to-end machine learning pipeline to predict customer churn. It uses a synthetic dataset that mimics real-world telecommunications customer data and follows best practices for code modularity, reproducibility, and automated testing via Continuous Integration.

## 🚀 Features

- **End-to-End ML Workflow:** A complete pipeline covering data preprocessing, feature engineering, model training, and evaluation.
- **Multiple Classifiers:** Implements and compares several powerful models, including Logistic Regression, Random Forest, and XGBoost.
- **Modular & Reusable Code:** The project is structured with a `src/` directory containing clean, documented, and reusable functions for each stage of the ML pipeline.
- **Automated CI/CD Pipeline:** Includes a Continuous Integration (CI) workflow with GitHub Actions (`.github/workflows/ci.yml`) that automatically runs the entire training pipeline on every push and pull request to ensure code reliability and model performance.
- **Reproducible Environment:** The `requirements.txt` file is pinned with specific versions to guarantee that the project runs consistently across different environments.
- **Analytical Notebook:** A clean Jupyter notebook is provided for data exploration, visualization, and a step-by-step walkthrough of the modeling process.

<!-- ## 📂 Project Structure

A clean and scalable project structure designed for clarity and maintainability.

customer-churn-ml/
├── .github/
│   └── workflows/
│       └── ci.yml            # Automated CI/CD pipeline workflow
├── .gitignore                # Standard file to ignore Python artifacts
├── README.md                 # You are here!
├── requirements.txt          # Project dependencies
├── data/
│   └── customers.csv         # Synthetic customer churn data
├── notebooks/
│   └── churn_analysis.ipynb  # Notebook for EDA and model workflow
├── results/
│   └── metrics.json          # Model performance metrics
└── src/
├── init.py
├── data_preprocessing.py # Data loading and feature engineering
└── pipeline.py           # Main training and evaluation pipeline script -->


## ⚡ Setup & Installation

1.  **Clone the repository:**
    ```bash
    git clone <your-repo-url>
    cd customer-churn-ml
    ```

2.  **Create and activate a virtual environment (recommended):**
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows, use `venv\Scripts\activate`
    ```

3.  **Install the required dependencies from `requirements.txt`:**
    ```bash
    pip install -r requirements.txt
    ```

## ▶️ How to Run the ML Pipeline

You can run the full training pipeline from the command line, which will preprocess the data, train the model, and save the evaluation metrics to the `results/` folder.

#### **Run the Main Pipeline Script:**
```bash
python src/pipeline.py
After running, an updated metrics.json file will be created in the results/ folder.

Interactive Analysis in Jupyter:
Start the Jupyter Notebook server:

Bash

jupyter notebook
Open the analysis notebook:
Navigate to notebooks/churn_analysis.ipynb to explore the data and see a step-by-step execution of the modeling workflow.

💡 Project Motivation
This project was built to create a robust, production-ready blueprint for a common and high-impact business problem: customer churn prediction. It demonstrates how to structure a machine learning project with a focus on automation, reproducibility, and maintainability—key principles in MLOps and professional data science. This repository serves as a practical example of how to move from a simple script to a reliable, automated ML pipeline.

📝 Author: Lakshay Naresh Ramchandani

