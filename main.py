import streamlit as st
import joblib
st.title("BBC News Classifier")
input_text =  st.text_area("Enter the news article text :")
if st.button("Predict Category"):
    model = joblib.load('bbc_news_classifier.pkl')
    Prediction = model.predict([input_text])
    st.write(f'The predicted Category is :{Prediction[0]}')