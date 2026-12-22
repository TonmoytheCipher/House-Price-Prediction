from flask import Flask,request,jsonify,render_template
from predictor import predict
import numpy as np

# params = np.load('model_params.npz')
# lo,hi = params['lo'], params['hi']
# print(lo,hi)
limits = {
        'size_sqft' : (788,3190),
        'bedrooms' : (0,4),
        'floors' : (1,2),
        'age' : (12,107),
    }
app = Flask(__name__)
@app.route('/')
def home():
    return render_template('index.html')

@app.route('/predict' , methods=['POST'])
def predict_route():
    data = request.get_json()
    size = data['size_sqft']
    bedrooms =data['bedrooms'] 
    floors= data['floors']
    age=data['age']
    
    # if(size == None or size < 788 or size > 3190): 
    #     return jsonify({'error' : 'size must be between 788 and 3190'})
    
    for feature,(low,high) in limits.items():
        value = data[feature]
        if(value < low or value > high):
            return jsonify({'error' : f'{feature} must be between {low} and {high}'}), 400
    
    price = predict(size,bedrooms,floors,age)
    return jsonify({'price': price})

if __name__ == '__main__':
    app.run(debug=True, port=5001)

