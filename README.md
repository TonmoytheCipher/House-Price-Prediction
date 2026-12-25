# House Price Predictor

A web app that predicts house prices with a choice of two linear regression models. The regression is implemented from scratch with NumPy (no scikit-learn or TensorFlow) and served through a Flask API with an HTML, CSS and JavaScript front end.

## Screenshots

### Model 1: size, bedrooms, floors, age

![Model 1](images/model1.png)◊

### Model 2: 12 house attributes

![Model 2](images/model2.png)

## Features

- Gradient descent and z-score normalization written from scratch
- Two models, selectable from a dropdown
- A form that rebuilds itself for the selected model
- Categorical encoding (yes/no to 1/0, one-hot for furnishing status)
- Input range validation in the backend
- Train/test evaluation with MAE, RMSE and R²

## Models

|                   | Model 1                     | Model 2                                                                                                                                       |
| ----------------- | --------------------------- | --------------------------------------------------------------------------------------------------------------------------------------------- |
| Dataset           | `house_data.csv` (99 rows)  | `housing.csv` (545 rows)                                                                                                                      |
| Inputs            | size, bedrooms, floors, age | area, bedrooms, bathrooms, stories, parking, main road, guest room, basement, hot water heating, air conditioning, preferred area, furnishing |
| Encoded features  | 4                           | 13                                                                                                                                            |
| Train / test rows | 80 / 19                     | 436 / 109                                                                                                                                     |

## Results

| Model   | Set   | MAE   | RMSE   | R²    |
| ------- | ----- | ----- | ------ | ----- |
| Model 1 | Train | 16.20 | 20.71  | 0.966 |
| Model 1 | Test  | 18.16 | 21.70  | 0.886 |
| Model 2 | Train | 757.4 | 1043.3 | 0.688 |
| Model 2 | Test  | 857.8 | 1114.3 | 0.646 |

Errors are in thousands of each dataset's price unit. The two models use different data, so their errors and prices are not directly comparable.

## How it works

1. A training script (`model.py` or `model2.py`) loads the data, encodes it if needed, and splits it 80/20.
2. Features are normalized using the mean and standard deviation of the training rows.
3. Gradient descent learns the weights `w` and bias `b` of `ŷ = w · x + b`.
4. The weights, normalization statistics, feature names and value ranges are saved to an `.npz` file.
5. The Flask app loads both files, validates each request and returns the predicted price.

## Getting started

Requires Python 3.9 or newer.

```bash
git clone https://github.com/TonmoytheCipher/House-Price-Prediction.git
cd House-Price-Prediction

python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

python app.py
```

Open <http://127.0.0.1:5001> in a browser.

The trained parameters are included in the repository. To retrain:

```bash
python model.py     # writes model_params.npz
python model2.py    # writes model2_params.npz
```

## API

`GET /models` returns the available models and their form fields.

`POST /predict` takes a model id and its form values:

```bash
curl -X POST http://127.0.0.1:5001/predict \
  -H "Content-Type: application/json" \
  -d '{"model": "model1", "values": {"size_sqft": 960, "bedrooms": 3, "floors": 1, "age": 51}}'
```

```json
{ "price": 238.02 }
```

Example for model 2:

```json
{
  "model": "model2",
  "values": {
    "area": 7500,
    "bedrooms": 4,
    "bathrooms": 2,
    "stories": 2,
    "parking": 3,
    "mainroad": true,
    "guestroom": false,
    "basement": true,
    "hotwaterheating": false,
    "airconditioning": true,
    "prefarea": true,
    "furnishing": "furnished"
  }
}
```

Invalid requests (unknown model, missing input or a value out of range) return status `400` with an `error` message.

## Project structure

```
.
├── app.py                 # Flask routes
├── model_config.py        # Model registry and form-to-feature conversion
├── predictor.py           # Loads a model and predicts
├── linear_regression.py   # Shared training and evaluation functions
├── model.py               # Trains model 1
├── model2.py              # Trains model 2
├── model_params.npz
├── model2_params.npz
├── house_data.csv
├── housing.csv
├── requirements.txt
├── screenshots/
├── templates/
│   └── index.html
└── static/
    ├── index.js
    └── style.css
```

## Limitations

- Model 1 is trained on a small dataset, so its test metrics are noisy.
- Model 2 tends to underestimate the most expensive houses.
- Both models are linear and only accept values within the range of their data.
