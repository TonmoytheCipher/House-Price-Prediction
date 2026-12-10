import numpy as np

params = np.load('model_params.npz')
w, b, mu, st = params['w'], params['b'], params['mu'], params['st']

def predict(size_sqft, bedrooms, floors, age):
    x = np.array([size_sqft, bedrooms, floors, age])
    x_norm = (x - mu) / st
    return float(np.dot(x_norm, w) + b)

print(predict(960, 3, 1, 51))