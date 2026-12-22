import numpy as np

def load_model(path):
    p = np.load(path)
    return {key: p[key] for key in p.files}

def predict(model,values):
    x = np.array([values[name] for name in model['features']])
    # x = np.array([size_sqft, bedrooms, floors, age])
    x_norm = (x - model['mu']) / model['st']
    return float(np.dot(x_norm, model['w']) + model['b'])

if __name__ == '__main__':
    m1 = load_model('model_params.npz')
    print(predict(m1, {'size_sqft': 960, 'bedrooms': 3, 'floors': 1, 'age': 51}))
    m2 = load_model('model2_params.npz')
    print(m2['lo'], m2['hi'])
    house = {
    'area': 7500,
    'bedrooms': 4,
    'bathrooms': 2,
    'stories': 2,
    'mainroad': 1,
    'guestroom': 0,
    'basement': 1,
    'hotwaterheating': 0,
    'airconditioning': 1,
    'parking': 3,
    'prefarea': 1,
    'furnishingstatus_semi-furnished': 0,
    'furnishingstatus_unfurnished': 0,
    }
    print(predict(m2,house))
