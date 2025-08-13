import requests

API_URL = "https://api.reccobeats.com/v1/analysis/audio-features"

def get_audio_features_from_streamlit(uploaded_file):
    try:
        files = {
            "audioFile": (uploaded_file.name, uploaded_file, "audio/mpeg")
        }
        response = requests.post(API_URL, files=files)

        if response.status_code == 200:
            return response.json()
        else:
            print(f"API request failed: {response.status_code} - {response.text}")
            return None
    except Exception as e:
        print(f"Error calling API: {e}")
        return None
