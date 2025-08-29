from flask import Flask, request, jsonify
import pickle

app = Flask(__name__)

# Load the models
def load_models():
    diabetes_model = pickle.load(open('path_to_your_diabetes_model.sav', 'rb'))
    heart_disease_model = pickle.load(open('path_to_your_heart_disease_model.sav', 'rb'))
    parkinsons_model = pickle.load(open('path_to_your_parkinsons_model.sav', 'rb'))
    return diabetes_model, heart_disease_model, parkinsons_model

diabetes_model, heart_disease_model, parkinsons_model = load_models()

@app.route('/predict-diabetes', methods=['POST'])
def predict_diabetes():
    data = request.json
    user_input = [float(data[key]) for key in ['pregnancies', 'glucose', 'blood-pressure', 'skin-thickness', 'insulin', 'bmi', 'pedigree', 'age']]
    prediction = diabetes_model.predict([user_input])
    diagnosis = 'The person is diabetic' if prediction[0] == 1 else 'The person is not diabetic'
    return jsonify({'diagnosis': diagnosis})

@app.route('/predict-heart-disease', methods=['POST'])
def predict_heart_disease():
    data = request.json
    user_input = [float(data[key]) for key in ['age-heart', 'sex', 'cp', 'trestbps', 'chol', 'fbs', 'restecg', 'thalach', 'exang', 'oldpeak', 'slope', 'ca', 'thal']]
    prediction = heart_disease_model.predict([user_input])
    diagnosis = 'The person is having heart disease' if prediction[0] == 1 else 'The person does not have any heart disease'
    return jsonify({'diagnosis': diagnosis})

@app.route('/predict-parkinsons', methods=['POST'])
def predict_parkinsons():
    data = request.json
    user_input = [float(data[key]) for key in ['fo', 'fhi', 'flo', 'jitter-percent', 'jitter-abs', 'rap', 'ppq', 'ddp', 'shimmer', 'shimmer-db', 'apq3', 'apq5', 'apq', 'dda', 'nhr', 'hnr', 'rpde', 'dfa', 'spread1', 'spread2', 'd2', 'ppe']]
    prediction = parkinsons_model.predict([user_input])
    diagnosis = "The person has Parkinson's disease" if prediction[0] == 1 else "The person does not have Parkinson's disease"
    return jsonify({'diagnosis': diagnosis})

if __name__ == '__main__':
    app.run(debug=True)
