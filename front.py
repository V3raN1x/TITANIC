import streamlit as st
import requests

api_url = 'http://127.0.0.1:8000/predict/'

st.title('Predict price')

p_class = st.number_input('Class: ', value=0)
gender = st.selectbox('Men or girl: ', ['female', 'male'])
age = st.number_input('Age: ', value=0)
sib_sp = st.number_input('Sum rodc: ', value=0)
bath = st.number_input('Sum rod: ', value=0)
fare = st.number_input('Price ticket: ')
embarked = st.selectbox('Port:', ['C', 'S', 'Q'])

data = {
    "p_class": p_class,
    "gender": gender,
    "age": age,
    "sib_sp": sib_sp,
    "bath": bath,
    "fare": fare,
    "embarked": embarked
}

if st.button('Chek result'):

    try:
        answer = requests.post(api_url, json=data, timeout=10)
        if answer.status_code == 200:
            result = answer.json()
            st.error(f'Error: {answer.status_code}')
        else:
            result = answer.json()
            st.success(f'Result: {'1'}')
    except requests.exceptions.RequestException:
        st.error(f'We cant connect API')