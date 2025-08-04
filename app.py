import numpy as np
import streamlit as st
import tensorflow as tf
from tensorflow.keras.datasets import imdb
from tensorflow.keras.preprocessing import sequence
from tensorflow.keras.models import load_model


word_idx= imdb.get_word_index()
reversed_word_idx= {value: key for key, value in word_idx.items()}
model= load_model('IMDB-RNN-Model.h5')

# fn to decode reviews
def decode(encoded_review):
    return ' '.join([reversed_word_idx.get(i-3, '?') for i in encoded_review])

# fn to preprocess the user input
def preprocess(text):
    words= text.lower().split()
    encoded_review= [word_idx.get(word, 2) + 3 for word in words]
    padded_review= sequence.pad_sequences([encoded_review], maxlen=500)
    return padded_review

# prediction fn
def predict(review):
    preprocessed_input= preprocess(review)
    prediction= model.predict(preprocessed_input)
    sentiment= 'Positive 😀' if prediction[0][0] > 0.5 else 'Negative 😞'
    return sentiment, round(prediction[0][0] * 100)


# StreamLit UI

st.title("🎬 Movie Review Sentiment Analysis")
st.write("Enter a movie review to classify it as Positive or Negative")

# User Input

user_input = st.text_input("Enter your review:")

if st.button('Classify'):
    if user_input:
        # Make the prediction
        sentiment, prediction = predict(user_input)
        # Display the result
        st.header(f"Sentiment: {sentiment}")
        st.header(f"Prediciton Score: {prediction}%")
    else:
        st.warning("⚠️ Please enter a review before clicking Classify!")



st.markdown(
    """
    <style>
        .footer {
            position: fixed;
            left: 0;
            bottom: 5px;
            width: 100%;
            text-align: center;
            font-size: 13px;
            opacity: 0.4;
        }
    </style>
    <div class="footer">
        Babuaa ;)
    </div>
    """,
    unsafe_allow_html=True
)