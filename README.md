# 📊 Sales Forecasting System

An end-to-end Machine Learning project designed to analyze historical sales data and predict future sales using a trained regression model. The project includes exploratory data analysis, data preprocessing, model development, and a REST API built with FastAPI and containerized using Docker.

## 🚀 Project Overview

The Sales Forecasting System aims to leverage historical sales information to generate sales predictions and support data-driven business decisions.

This project demonstrates a practical Machine Learning deployment workflow, from data exploration and model training to API development and Docker containerization.

## 🎯 Project Objectives

- Explore and understand historical sales data.
- Perform exploratory data analysis (EDA).
- Clean and preprocess data for Machine Learning.
- Build and train a sales prediction model.
- Save the trained model for future use.
- Develop a REST API using FastAPI.
- Containerize the application using Docker.
- Create a reproducible deployment environment.

## 🛠️ Technologies Used

| Technology       | Purpose                            |
| ---------------- | ---------------------------------- |
| Python           | Core programming language          |
| Pandas           | Data manipulation                  |
| NumPy            | Numerical computing                |
| Matplotlib       | Data visualization                 |
| Seaborn          | Statistical visualization          |
| Scikit-learn     | Machine Learning and preprocessing |
| Joblib           | Model serialization                |
| FastAPI          | REST API development               |
| Uvicorn          | ASGI server                        |
| Docker           | Application containerization       |
| Jupyter Notebook | Exploratory analysis               |

## 📁 Project Structure

```text
sales-forecasting/
│
├── artifacts/
│   └── model.joblib
│
├── notebooks/
│   └── 01_EDA.ipynb
│
├── src/
│   └── api/
│       └── main.py
│
├── .dockerignore
├── .gitignore
├── .python-version
├── Dockerfile
├── pyproject.toml
├── requirements.txt
├── uv.lock
└── README.md
```

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/YOUR_USERNAME/Sales-Forecasting_System.git
```

### 2. Navigate to the project directory

```bash
cd Sales-Forecasting_System
```

### 3. Create a virtual environment

```bash
python -m venv .venv
```

Activate it:

**Linux/macOS:**

```bash
source .venv/bin/activate
```

**Windows:**

```bash
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

## 🐳 Running with Docker

Docker provides a consistent environment for running the application.

### 1. Build the Docker image

```bash
docker build -t sales-forecast-api .
```

### 2. Run the Docker container

```bash
docker run --rm -p 8000:8000 sales-forecast-api
```

### 3. Access the API

Once the application starts, open:

- **API Documentation:** http://localhost:8000/docs
- **Alternative Documentation:** http://localhost:8000/redoc

## 🔌 API Usage

The application exposes endpoints through FastAPI.

Visit the interactive Swagger documentation:

```text
http://localhost:8000/docs
```

Use the documentation to inspect available endpoints, provide prediction inputs, and test API responses.

> Note: Refer to `src/api/main.py` for the exact endpoint names, input schema, and prediction requirements.

## 📈 Exploratory Data Analysis

The exploratory analysis is available in:

```text
notebooks/01_EDA.ipynb
```

It provides the notebook-based analysis and visualization workflow used to understand the dataset.

## 🧠 Machine Learning Model

The trained model is stored at:

```text
artifacts/model.joblib
```

The model is loaded by the FastAPI application using Joblib.

**Important:** The scikit-learn and other relevant dependency versions used during model training should match the deployment environment to maintain model compatibility.

## 🔮 Future Improvements

- Add model evaluation metrics and performance reporting.
- Implement automated model retraining.
- Add input validation and improved error handling.
- Integrate experiment tracking.
- Add automated testing and CI/CD using GitHub Actions.
- Deploy the API to a cloud platform.
- Add monitoring for prediction performance.

## 👨‍💻 Author

**Mengistu**

Aspiring Machine Learning Engineer | Data Science Enthusiast

GitHub: https://github.com/mengety

## 📄 License

This project is intended for educational and portfolio purposes. Add an appropriate open-source license if you decide to distribute it under specific reuse terms.

---

⭐ If you find this project interesting, feel free to explore the repository and its implementation.
