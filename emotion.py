import streamlit as st
import ollama
import cv2
import numpy as np
from datetime import datetime
import pandas as pd
import plotly.express as px
from PIL import Image

# Initialize session state
if 'current_screen' not in st.session_state:
    st.session_state['current_screen'] = 'Chat'
if 'chat_history' not in st.session_state:
    st.session_state['chat_history'] = []
if 'video_state' not in st.session_state:
    st.session_state['video_state'] = False
if 'mood_history' not in st.session_state:
    st.session_state['mood_history'] = []
if 'session_notes' not in st.session_state:
    st.session_state['session_notes'] = []

# Load face detection model
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

def process_frame(frame):
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.1, 4)
    for (x, y, w, h) in faces:
        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
    return frame

def detect_emotion(text):
    emotion_prompt = f"Analyze the emotion in this message: '{text}'. Return one of ['happy', 'neutral', 'sad', 'angry', 'suicidal']."
    
    try:
        response = ollama.chat(model='deepseek-r1', messages=[{"role": "user", "content": emotion_prompt}])
        emotion = response.get('message', {}).get('content', 'neutral').strip().lower()
    except Exception as e:
        st.error(f"Emotion detection failed: {str(e)}")
        emotion = 'neutral'

    st.session_state['mood_history'].append({
        'timestamp': datetime.now(),
        'emotion': emotion
    })
    return emotion

def stream_response(prompt):
    try:
        response = ollama.chat(model='deepseek-r1', messages=[{"role": "user", "content": prompt}])
        return response.get('message', {}).get('content', "I'm not sure how to respond.")
    except Exception as e:
        st.error(f"AI response failed: {str(e)}")
        return "Error processing your request."

# Sidebar Navigation
st.sidebar.title("Navigation")
screen = st.sidebar.radio("Go to", ['Chat', 'Mood Analytics', 'Journal', 'Resource Center'])
st.session_state['current_screen'] = screen

if screen == 'Chat':
    st.title("AI Therapy Chat")

    col1, col2 = st.columns(2)
    
    with col1:
        video_input = st.camera_input("Start Video")  # Uses Streamlit's built-in camera capture
        if video_input:
            frame = Image.open(video_input)
            frame = np.array(frame)
            processed_frame = process_frame(frame)
            st.image(processed_frame, channels="BGR")

    with col2:
        user_input = st.text_input("Message:", key="chat_input")
        if st.button("Send"):
            if user_input.strip():
                emotion = detect_emotion(user_input)
                response = stream_response(user_input)
                st.session_state['chat_history'].append({
                    "role": "user",
                    "content": user_input,
                    "emotion": emotion,
                    "timestamp": datetime.now()
                })
                st.session_state['chat_history'].append({
                    "role": "assistant",
                    "content": response,
                    "timestamp": datetime.now()
                })
                st.experimental_rerun()  # Clears input after sending

        for chat in st.session_state['chat_history']:
            if chat['role'] == 'user':
                st.write(f"**You ({chat['emotion']}):** {chat['content']}")
            else:
                st.write(f"**AI:** {chat['content']}")

elif screen == 'Mood Analytics':
    st.title("Mood Analytics")
    if st.session_state['mood_history']:
        df = pd.DataFrame(st.session_state['mood_history'])

        if 'timestamp' in df.columns and 'emotion' in df.columns:
            df['timestamp'] = pd.to_datetime(df['timestamp'])
            df['emotion_code'] = df['emotion'].astype("category").cat.codes  # Convert emotions to numbers
            
            fig = px.line(df, x='timestamp', y='emotion_code', title='Emotion Trends')
            st.plotly_chart(fig)

            emotions_count = df['emotion'].value_counts()
            fig2 = px.pie(values=emotions_count.values, names=emotions_count.index, title='Emotion Distribution')
            st.plotly_chart(fig2)
    else:
        st.warning("No mood data available.")

elif screen == 'Journal':
    st.title("Therapeutic Journal")
    journal_entry = st.text_area("Write your thoughts:")
    if st.button("Save Entry"):
        if journal_entry.strip():
            st.session_state['session_notes'].append({
                'timestamp': datetime.now(),
                'entry': journal_entry
            })
            st.success("Journal entry saved!")
            st.experimental_rerun()
    
    if st.session_state['session_notes']:
        st.write("### Previous Entries")
        for note in reversed(st.session_state['session_notes']):
            st.write(f"**{note['timestamp'].strftime('%Y-%m-%d %H:%M')}**")
            st.write(note['entry'])
            st.write("---")
    else:
        st.warning("No journal entries found.")

else:  # Resource Center
    st.title("Mental Health Resource Center")
    
    st.header("Emergency Contacts")
    st.write("National Crisis Hotline: 988")
    st.write("Local Emergency: 911")
    
    st.header("Self-Help Resources")
    resources = {
        "Meditation Guide": "Learn basic meditation techniques",
        "Breathing Exercises": "Simple breathing exercises for anxiety",
        "Crisis Management": "Steps to handle emotional crisis",
        "Sleep Hygiene": "Tips for better sleep"
    }
    
    selected_resource = st.selectbox("Select a resource:", list(resources.keys()))
    st.write(resources[selected_resource])
    
    st.header("Download Resources")
    if st.session_state['chat_history']:
        chat_df = pd.DataFrame(st.session_state['chat_history'])
        st.download_button(
            label="Download Chat History",
            data=chat_df.to_csv(index=False),
            file_name="chat_history.csv",
            mime="text/csv"
        )
    else:
        st.warning("No chat history available for download.")
