MODELS = {
    'model1': {
        'name': 'Model 1: size, bedrooms, floors, age',
        'file': 'model_params.npz',
        'fields': [
            {'key': 'size_sqft', 'label': 'Size (sqft)', 'type': 'number'},
            {'key': 'bedrooms', 'label': 'Bedrooms', 'type': 'number'},
            {'key': 'floors', 'label': 'Floors', 'type': 'number'},
            {'key': 'age', 'label': 'Age (years)', 'type': 'number'},
        ],
    },
    'model2': {
        'name': 'Model 2: 12 house attributes',
        'file': 'model2_params.npz',
        'fields': [
            {'key': 'area', 'label': 'Area', 'type': 'number'},
            {'key': 'bedrooms', 'label': 'Bedrooms', 'type': 'select', 'options': list(range(1, 7))},
            {'key': 'bathrooms', 'label': 'Bathrooms', 'type': 'select', 'options': list(range(1, 5))},
            {'key': 'stories', 'label': 'Stories', 'type': 'select', 'options': list(range(1, 5))},
            {'key': 'parking', 'label': 'Parking spaces', 'type': 'select', 'options': list(range(0, 4))},
            {'key': 'mainroad', 'label': 'Main road', 'type': 'checkbox'},
            {'key': 'guestroom', 'label': 'Guest room', 'type': 'checkbox'},
            {'key': 'basement', 'label': 'Basement', 'type': 'checkbox'},
            {'key': 'hotwaterheating', 'label': 'Hot water heating', 'type': 'checkbox'},
            {'key': 'airconditioning', 'label': 'Air conditioning', 'type': 'checkbox'},
            {'key': 'prefarea', 'label': 'Preferred area', 'type': 'checkbox'},
            {'key': 'furnishing', 'label': 'Furnishing', 'type': 'radio',
             'maps': {
                 'furnished':      {'furnishingstatus_semi-furnished': 0, 'furnishingstatus_unfurnished': 0},
                 'semi-furnished': {'furnishingstatus_semi-furnished': 1, 'furnishingstatus_unfurnished': 0},
                 'unfurnished':    {'furnishingstatus_semi-furnished': 0, 'furnishingstatus_unfurnished': 1},
             }},
        ],
    },
}

def to_features(fields,form):
    values = {}
    for field in fields:
        key = field['key']
        if field['type'] in ('number', 'select'):
            values[key] = float(form[key])
        elif field['type'] == 'checkbox':
            values[key] = int(bool(form[key]))
        elif field['type'] == 'radio':
            values.update(field['maps'][form[key]])
    return values


if __name__ == '__main__':
    from predictor import load_model, predict

    form = {
        'area': 7500, 'bedrooms': 4, 'bathrooms': 2, 'stories': 2, 'parking': 3,
        'mainroad': True, 'guestroom': False, 'basement': True,
        'hotwaterheating': False, 'airconditioning': True, 'prefarea': True,
        'furnishing': 'furnished',
    }
    values = to_features(MODELS['model2']['fields'], form)
    print(values)
    print(predict(load_model(MODELS['model2']['file']), values))