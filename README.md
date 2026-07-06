# Predicting Enterprise Server Failure Across Global Data Centers Using Machine Learning

## Project Information

**Project Name:** Project 1 – Predicting Enterprise Server Failure Across Global Data Centers

**Submitted By:** Jyoti Rajput

**Organization:** CountryEdu Pvt. Ltd.

---

## Problem Statement

Enterprise organizations manage thousands of servers distributed across multiple global data centers. Unexpected server failures can cause service interruptions, increased maintenance costs, and reduced system reliability.

The objective of this project is to develop a machine learning model that predicts server failures using server monitoring metrics. Early prediction enables preventive maintenance and helps reduce downtime.

---

## Objectives

- Predict server failures before they occur.
- Reduce unexpected server downtime.
- Improve infrastructure reliability.
- Build a machine learning model using server monitoring data.
- Compare multiple machine learning algorithms and select the best-performing model.

---

## Dataset Features

The dataset contains the following attributes:

- Memory Usage
- Disk I/O
- Network Latency
- Error Logs
- Application Crash Logs
- Historical Maintenance Records
- Server Failure (Target Variable)

The dataset contains **10,000 records**.

---

## Project Workflow

1. Dataset Generation
2. Data Preprocessing
3. Handling Missing Values
4. Duplicate Removal
5. Exploratory Data Analysis (EDA)
6. Feature Selection
7. Train-Test Split
8. Model Training
9. Model Comparison
10. Model Evaluation
11. Server Failure Prediction
12. Model Saving

---

## Machine Learning Algorithms Used

- Logistic Regression
- Decision Tree Classifier
- Random Forest Classifier

Random Forest was selected as the final model because it achieved the best performance on the testing dataset.

---

## Evaluation Metrics

The following metrics were used to evaluate the model:

- Accuracy
- Precision
- Recall
- F1-Score
- Confusion Matrix
- ROC Curve
- Feature Importance

---

## Technologies Used

- Python
- Jupyter Notebook
- Pandas
- NumPy
- Matplotlib
- Scikit-learn
- Joblib

---

## Folder Structure

```
Server-Failure-Prediction
│
├── notebook
│   └── Server_Failure_Prediction.ipynb
│
├── data
│   ├── server_logs_10000.csv
│   └── clean_server_logs.csv
│
├── images
│
├── models
│   └── server_failure_model.pkl
│
├── dataset_generator.py
├── requirements.txt
├── README.md
└── LICENSE
```

---

## How to Run the Project

1. Clone the repository.

```
git clone <repository_link>
```

2. Open the project folder.

3. Install the required libraries.

```
pip install -r requirements.txt
```

4. Generate the dataset.

```
python dataset_generator.py
```

5. Open the notebook.

```
jupyter notebook
```

6. Run all notebook cells from top to bottom.

---

## Project Results

- Successfully generated a synthetic enterprise server dataset.
- Performed data preprocessing and exploratory data analysis.
- Trained three machine learning models.
- Selected the Random Forest model based on its performance.
- Predicted server failures using server monitoring metrics.
- Saved the trained model for future use.

---

## Future Scope

- Use real enterprise server monitoring data.
- Deploy the model as a web application.
- Integrate with real-time monitoring systems.
- Improve prediction accuracy using advanced machine learning techniques.

---

## Author

**Jyoti Rajput**

Project 1

CountryEdu Pvt. Ltd.
