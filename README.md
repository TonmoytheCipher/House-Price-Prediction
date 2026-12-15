# House Price Predictor

A house price prediction web app. The regression model is implemented from scratch with NumPy (no scikit-learn or TensorFlow) and served through a Flask API with a simple browser interface.

![Home page](screenshots/home.png)

## Features

- Linear regression trained with gradient descent, written from scratch
- Z-score feature normalization, with the training statistics reused at prediction time
- Train/test split and evaluation with MAE, RMSE and R²
- Flask JSON API (`POST /predict`) with input range validation
- HTML, CSS and JavaScript front end

## How it works

The model takes four features of a house and predicts its price in thousands:

| Feature     | Description             |
| ----------- | ----------------------- |
| `size_sqft` | Floor area in sq ft     |
| `bedrooms`  | Number of bedrooms      |
| `floors`    | Number of floors        |
| `age`       | Age of the house, years |

**Model:** `ŷ = w · x + b`, where `x` is the normalized feature vector.

**Training pipeline** (`model.py`):

1. Load `house_data.csv` and shuffle it with a fixed seed.
2. Split into 80 training rows and 19 test rows.
3. Normalize features with z-score, using the mean and standard deviation of the training rows only.
4. Minimize the mean squared error cost with gradient descent (learning rate 0.01, 1000 iterations).
5. Evaluate on both sets, then save `w`, `b`, `mu` and `st` to `model_params.npz`.

**Serving** (`app.py`, `predictor.py`): the Flask app loads the saved parameters, validates the request, scales the input with the stored training statistics, and returns the predicted price.

## Results

| Set             | MAE   | RMSE  | R²    |
| --------------- | ----- | ----- | ----- |
| Train (80 rows) | 16.20 | 20.71 | 0.966 |
| Test (19 rows)  | 18.16 | 21.70 | 0.886 |

Errors are in thousands. The test set is small, so its metrics vary with the random split.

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

The trained parameters are included in the repository (`model_params.npz`). To retrain the model and regenerate them:

```bash
python model.py
```

## API

`POST /predict`

Request:

```json
{ "size_sqft": 960, "bedrooms": 3, "floors": 1, "age": 51 }
```

Response:

```json
{ "price": 238.02320075788964 }
```

If a value is outside the range seen in the training data, the API returns status `400`:

```json
{ "error": "size_sqft must be between 788 and 3190" }
```

Example with `curl`:

```bash
curl -X POST http://127.0.0.1:5001/predict \
  -H "Content-Type: application/json" \
  -d '{"size_sqft": 960, "bedrooms": 3, "floors": 1, "age": 51}'
```

## Project structure

```
.
├── app.py               # Flask app and /predict endpoint
├── predictor.py         # Loads saved parameters, predict() function
├── model.py             # Training, evaluation, saves model_params.npz
├── model_params.npz     # Trained weights, bias and normalization statistics
├── house_data.csv       # Dataset (99 rows)
├── requirements.txt
├── templates/
│   └── index.html       # Page with the input form
└── static/
    ├── index.js         # Sends the request and shows the result
    └── style.css
```

## Limitations

- The dataset is small (99 rows), so the metrics are noisy.
- A linear model only captures linear relationships between the features and price.
- Predictions for inputs outside the training range are unreliable, which is why the API rejects them.
