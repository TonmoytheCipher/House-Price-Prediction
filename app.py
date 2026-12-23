from flask import Flask, request, jsonify, render_template
from predictor import predict, load_model
from model_config import MODELS, to_features


app = Flask(__name__)

loaded = {mid: load_model(cfg['file']) for mid, cfg in MODELS.items()}
@app.route('/')
def home():
    return render_template('index.html')


@app.route('/models')
# def models():
#     public = {mid: {'name': cfg['name'],'fields'= cfg['fields']}
#               for mid,cfg in MODELS.iteam()}

def models():
    public = {mid: {'name': cfg['name'], 'fields': cfg['fields']}
              for mid, cfg in MODELS.items()}
    return jsonify(public)   
@app.route('/predict' , methods=['POST'])
def predict_route():
    data = request.get_json()
    model_id = data.get('model')
    if model_id not in MODELS:
        return jsonify({'error': 'Unknown Model ! '}),400
    model = loaded[model_id]
    form = data.get('values',{})

    try:
        values = to_features(MODELS[model_id]['fields'], form)
    except (KeyError, ValueError, TypeError):
        return jsonify({'error': 'Missing or Invalid input'}), 400


    labels = {f['key']: f['label'] for f in MODELS[model_id]['fields']}
    for name,low,high in zip(model['features'],model['lo'],model['hi']):
        value = values[name]
        if(value < low or value > high):
            return jsonify({'error':f'{labels.get(name,name)} must be between {low:g} and {high:g}'}),400
    price=predict(model,values)
    return jsonify({'price':round(price,2)})

if __name__ == '__main__':
    app.run(debug=True, port=5001)

