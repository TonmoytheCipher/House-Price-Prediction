from flask import Flask,request,jsonify
from flask import render_template
from predictor import predict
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
    price = predict(size,bedrooms,floors,age)
    return jsonify({'price': price})

if __name__ == '__main__':
    app.run(debug=True, port=5001)


