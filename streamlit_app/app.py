import streamlit as st
import sys
import os

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..", "src")))

from api.reccoBeats_client import get_audio_features_from_streamlit
from model.predict import predict_mood

mood_map = {
    0: "Sad",
    1: "Happy",
    2: "Energetic",
    3: "Calm"
}

st.set_page_config(page_title="Music Mood Classifier", layout="centered")

st.title("Music Mood Classifier")
st.write("Upload an MP3 file (size < 5MB, duration ≤ 30s)")

uploaded_file = st.file_uploader("Choose an MP3 file", type=["mp3"])

if uploaded_file:
    st.audio(uploaded_file, format="audio/mp3")
    
    if st.button("Predict"):
        with st.spinner("Extracting features from audio..."):
            features = get_audio_features_from_streamlit(uploaded_file)

        if features:
            with st.spinner("Predicting mood..."):
                mood_numeric = predict_mood(features)

            if mood_numeric is not None:
                predicted_mood_string = mood_map.get(mood_numeric, "Unknown")
                st.success(f"Predicted Mood: **{predicted_mood_string}**")
            else:
                st.error("Mood Prediction Failed")
        else:
            st.error("Feature Extraction Failed from the audio file.")
