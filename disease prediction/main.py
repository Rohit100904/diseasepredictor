import os
import pickle
import streamlit as st
from streamlit_option_menu import option_menu

# Set page configuration
st.set_page_config(page_title="Health Assistant",
                   layout="wide",
                   page_icon="🧑‍⚕️")

@st.cache_resource
def load_models():
    """Load and cache machine learning models."""
    diabetes_model = pickle.load(open(r"C:\Users\User\Downloads\diabetes_model.sav", 'rb'))
    heart_disease_model = pickle.load(open(r"C:\Users\User\Downloads\heart_disease_model.sav", 'rb'))
    parkinsons_model = pickle.load(open(r"C:\Users\User\Downloads\parkinsons_model.sav", 'rb'))
    return diabetes_model, heart_disease_model, parkinsons_model

diabetes_model, heart_disease_model, parkinsons_model = load_models()

# Sidebar for navigation
with st.sidebar:
    selected = option_menu('Multiple Disease Prediction System',
                           ['Diabetes Prediction', 'Heart Disease Prediction', 'Parkinsons Prediction'],
                           menu_icon='hospital-fill',
                           icons=['activity', 'heart', 'person'],
                           default_index=0)

# Function to convert input to float and handle invalid inputs
def convert_to_float(value):
    try:
        return float(value)
    except ValueError:
        return None

# Diabetes Prediction Page
if selected == 'Diabetes Prediction':
    st.title('Diabetes Prediction using ML')

    # Input fields
    Pregnancies = st.number_input('Number of Pregnancies', min_value=0, format="%d")
    Glucose = st.number_input('Glucose Level', min_value=0)
    BloodPressure = st.number_input('Blood Pressure value', min_value=0)
    SkinThickness = st.number_input('Skin Thickness value', min_value=0)
    Insulin = st.number_input('Insulin Level', min_value=0)
    BMI = st.number_input('BMI value', min_value=0.0)
    DiabetesPedigreeFunction = st.number_input('Diabetes Pedigree Function value', min_value=0.0)
    Age = st.number_input('Age of the Person', min_value=0, format="%d")

    # Prediction
    if st.button('Diabetes Test Result'):
        user_input = [Pregnancies, Glucose, BloodPressure, SkinThickness, Insulin, BMI, DiabetesPedigreeFunction, Age]
        if None in user_input:
            st.error("Please provide valid inputs for all fields.")
        else:
            diab_prediction = diabetes_model.predict([user_input])
            diab_diagnosis = 'The person is diabetic' if diab_prediction[0] == 1 else 'The person is not diabetic'
            st.success(diab_diagnosis)

# Heart Disease Prediction Page
elif selected == 'Heart Disease Prediction':
    st.title('Heart Disease Prediction using ML')

    # Input fields
    age = st.number_input('Age', min_value=0, format="%d")
    sex = st.selectbox('Sex', [0, 1])
    cp = st.selectbox('Chest Pain types', [0, 1, 2, 3])
    trestbps = st.number_input('Resting Blood Pressure', min_value=0)
    chol = st.number_input('Serum Cholestoral in mg/dl', min_value=0)
    fbs = st.selectbox('Fasting Blood Sugar > 120 mg/dl', [0, 1])
    restecg = st.selectbox('Resting Electrocardiographic results', [0, 1, 2])
    thalach = st.number_input('Maximum Heart Rate achieved', min_value=0)
    exang = st.selectbox('Exercise Induced Angina', [0, 1])
    oldpeak = st.number_input('ST depression induced by exercise', min_value=0.0)
    slope = st.selectbox('Slope of the peak exercise ST segment', [0, 1, 2])
    ca = st.selectbox('Major vessels colored by flourosopy', [0, 1, 2, 3])
    thal = st.selectbox('thal: 0 = normal; 1 = fixed defect; 2 = reversable defect', [0, 1, 2])

    # Prediction
    if st.button('Heart Disease Test Result'):
        user_input = [age, sex, cp, trestbps, chol, fbs, restecg, thalach, exang, oldpeak, slope, ca, thal]
        heart_prediction = heart_disease_model.predict([user_input])
        heart_diagnosis = 'The person is having heart disease' if heart_prediction[0] == 1 else 'The person does not have any heart disease'
        st.success(heart_diagnosis)

# Parkinson's Prediction Page
elif selected == "Parkinsons Prediction":
    st.title("Parkinson's Disease Prediction using ML")

    # Input fields
    fo = st.number_input('MDVP:Fo(Hz)')
    fhi = st.number_input('MDVP:Fhi(Hz)')
    flo = st.number_input('MDVP:Flo(Hz)')
    Jitter_percent = st.number_input('MDVP:Jitter(%)')
    Jitter_Abs = st.number_input('MDVP:Jitter(Abs)')
    RAP = st.number_input('MDVP:RAP')
    PPQ = st.number_input('MDVP:PPQ')
    DDP = st.number_input('Jitter:DDP')
    Shimmer = st.number_input('MDVP:Shimmer')
    Shimmer_dB = st.number_input('MDVP:Shimmer(dB)')
    APQ3 = st.number_input('Shimmer:APQ3')
    APQ5 = st.number_input('Shimmer:APQ5')
    APQ = st.number_input('MDVP:APQ')
    DDA = st.number_input('Shimmer:DDA')
    NHR = st.number_input('NHR')
    HNR = st.number_input('HNR')
    RPDE = st.number_input('RPDE')
    DFA = st.number_input('DFA')
    spread1 = st.number_input('spread1')
    spread2 = st.number_input('spread2')
    D2 = st.number_input('D2')
    PPE = st.number_input('PPE')

    # Prediction
    if st.button("Parkinson's Test Result"):
        user_input = [fo, fhi, flo, Jitter_percent, Jitter_Abs, RAP, PPQ, DDP, Shimmer, Shimmer_dB, APQ3, APQ5,
                      APQ, DDA, NHR, HNR, RPDE, DFA, spread1, spread2, D2, PPE]
        parkinsons_prediction = parkinsons_model.predict([user_input])
        parkinsons_diagnosis = "The person has Parkinson's disease" if parkinsons_prediction[0] == 1 else "The person does not have Parkinson's disease"
        st.success(parkinsons_diagnosis)
