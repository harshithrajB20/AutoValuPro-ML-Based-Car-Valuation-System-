# AutoValuPro-ML-Based-Car-Valuation-System-
Machine learning-based car price prediction project using Python, XGBoost, Scikit-learn and Flask, featuring data preprocessing, feature engineering, regression modeling and web application integration.
# Car Price Prediction | Machine Learning & Flask

![Python](https://img.shields.io/badge/Python-3776AB?logo=python&logoColor=white)
![XGBoost](https://img.shields.io/badge/Model-XGBoost-orange)
![Scikit-learn](https://img.shields.io/badge/Scikit--learn-F7931E?logo=scikitlearn&logoColor=white)
![Flask](https://img.shields.io/badge/Flask-000000?logo=flask)
![License](https://img.shields.io/badge/License-MIT-green)

A machine learning project that estimates vehicle manufacturer suggested retail prices (MSRP) from technical specifications and categorical attributes. The repository demonstrates data preparation, feature engineering, regression modeling, model serialization and a prototype web integration.

## Project highlights

| Metric | Result |
| --- | --- |
| Dataset size | 428 vehicle records |
| Model | XGBoost Regressor |
| Encoded input features | 58 |
| Training / test split | 80 / 20 |
| Recorded test R² | 0.9178 |
| Prediction target | MSRP (USD) |

The R² value is from the saved notebook output, not a newly reproduced benchmark. It measures explained variance, not percentage prediction accuracy. The split has no fixed random seed, so results may vary.

## Problem statement

Vehicle prices vary with manufacturer, vehicle category, engine performance, fuel efficiency and other specifications. This project explores how supervised regression can learn relationships between these attributes and listed vehicle prices. MSRP is not equivalent to current used-car resale value.

## Technical implementation

- Clean missing values and convert currency-formatted MSRP and invoice values to numeric data.
- Remove model name and invoice price from the predictor inputs.
- Apply one-hot encoding to manufacturer, vehicle type, origin and drivetrain.
- Train an XGBoost regressor using an 80:20 train-test split.
- Evaluate the model using R² and serialize the model and feature schema with Joblib.
- Explore Flask-based inference through a separate web application prototype.

## Machine learning workflow

```mermaid
flowchart LR
    A[Vehicle dataset] --> B[Data cleaning]
    B --> C[Feature encoding]
    C --> D[Train-test split]
    D --> E[XGBoost regression]
    E --> F[R² evaluation]
    E --> G[Saved model and feature schema]
```

## Dataset and features

The supplied `CARS.csv` contains 428 records and 15 original columns. The model uses eight numerical specifications: engine size, cylinders, horsepower, city MPG, highway MPG, weight, wheelbase and length. Four categorical attributes (make, type, origin and drivetrain) are one-hot encoded. The target is MSRP in US dollars.

## Technology stack

| Area | Tools |
| --- | --- |
| Programming | Python |
| Data processing | Pandas, NumPy |
| Machine learning | XGBoost, Scikit-learn |
| Experimentation | Jupyter Notebook |
| Serialization | Joblib, Pickle |
| Web prototype | Flask, HTML, CSS |
| Deployment configuration | Gunicorn, Procfile |

## Repository guide

| File | Purpose |
| --- | --- |
| `used_car_price_predictor.ipynb` | Model development and recorded evaluation |
| `usedcar.py` | XGBoost training script |
| `CARS.csv` | Vehicle dataset |
| `model.pkl` | Serialized XGBoost model |
| `modelcol.pkl` | Expected feature names and order |
| `app.py` | Separate linear regression Flask prototype |
| `LinearRegressionModel.pkl` | Model loaded by the Flask prototype |
| `home.html` | XGBoost-oriented interface prototype |
| `requirements.txt` | Legacy dependency specifications |
| `Procfile` | Gunicorn startup configuration |
| `LICENSE` | Original MIT license and attribution |

## Getting started

Clone or download the repository and open a terminal in its root directory. Create an isolated Python environment:

```bash
python -m venv .venv
```

Activate it on Windows with `.venv\Scripts\activate` or on macOS/Linux with `source .venv/bin/activate`.

For a fresh training experiment, install the core libraries:

```bash
python -m pip install numpy pandas scikit-learn xgboost joblib
python usedcar.py
```

The original dependency file contains legacy versions. Fresh training with current libraries has not been verified; older serialized models may require the original compatible environment. Training regenerates the model artifacts.

## Application status

The XGBoost training workflow and saved notebook results are available. Web integration is currently a prototype: `app.py` loads a separate linear regression model and expects `index.html` and `result.html`, while the supplied `home.html` is designed around the XGBoost features. These components need to be aligned before the web application can be advertised as operational. The Procfile provides a deployment entry point, but no active deployment is verified.

## Limitations and next steps

- Integrate the XGBoost model with Flask and enforce the exact feature schema at inference time.
- Add input validation, automated tests and reproducible train-test splitting.
- Report MAE, RMSE and cross-validation results alongside R².
- Use transaction data, mileage, age and condition for actual used-car resale estimation.
- Update dependencies, document a tested environment and publish a working demo.

## License and attribution

MIT License. The supplied license identifies Shreyansh Kumar Sinha (2021) as the original copyright holder. Retain the original copyright and license notice when redistributing or adapting this project. Document any personal contributions separately from the original implementation.
