import streamlit as st
import cv2
import ollama
from datetime import datetime
from deepface import DeepFace
import numpy as np


# Initialize session state variables if they do not exist
if 'video_state' not in st.session_state:
    st.session_state['video_state'] = False
if 'chat_history' not in st.session_state:
    st.session_state['chat_history'] = []
if 'mood_history' not in st.session_state:
    st.session_state['mood_history'] = []

def detect_emotion(text):
    response = ollama.chat(model='deepseek-r1', messages=[{
        "role": "user", 
        "content": f"Analyze emotion: '{text}'. Return: ['happy', 'neutral', 'sad', 'angry', 'suicidal']"
    }])
    return response['message']['content'].strip().lower()

def stream_response(prompt):
    response = ollama.chat(model='deepseek-r1', 
                          messages=[{"role": "user", "content": prompt}])
    return response['message']['content']

def process_frame(frame):
    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')
    gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)
    faces = face_cascade.detectMultiScale(gray, 1.1, 4)

    for (x, y, w, h) in faces:
        face_roi = frame[y:y+h, x:x+w]
        try:
            analysis = DeepFace.analyze(face_roi, actions=['emotion'], enforce_detection=False)
            emotion = analysis[0]['dominant_emotion']
        except Exception:
            emotion = "Unknown"

        cv2.rectangle(frame, (x, y), (x+w, y+h), (0, 255, 0), 2)
        cv2.putText(frame, emotion, (x, y-10), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0, 255, 0), 2)

    return frame

def render_chat():
    st.title("💭 Mindful Chat")

    col1, col2 = st.columns(2)

    with col1:
        st.markdown("<div style='background-color: rgba(255, 255, 255, 0.7); padding: 20px; border-radius: 15px;'>",
                    unsafe_allow_html=True)

        start_button = st.button("📸 Take Photo")
        
        if start_button:
            st.session_state['video_state'] = not st.session_state['video_state']

        if st.session_state['video_state']:
            uploaded_frame = st.camera_input("Capture your face for emotion detection")
            if uploaded_frame:
                frame = cv2.imdecode(np.frombuffer(uploaded_frame.read(), np.uint8), cv2.IMREAD_COLOR)
                processed_frame = process_frame(frame)
                st.image(cv2.cvtColor(processed_frame, cv2.COLOR_BGR2RGB))

        st.markdown("</div>", unsafe_allow_html=True)

    with col2:
        st.markdown("<div style='background-color: rgba(255, 255, 255, 0.7); padding: 20px; border-radius: 15px;'>",
                    unsafe_allow_html=True)

        user_input = st.text_input("Share your thoughts...", key="chat_input")

        if st.button("Send 💌"):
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

                st.session_state['mood_history'].append({
                    'timestamp': datetime.now(),
                    'emotion': emotion
                })

        for chat in st.session_state['chat_history']:
            if chat['role'] == 'user':
                st.markdown(f"""
                    <div style='background-color: #E6FFFA; padding: 10px; border-radius: 10px; margin: 5px;'>
                        <b>You ({chat['emotion']}):</b> {chat['content']}
                    </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                    <div style='background-color: #EBF8FF; padding: 10px; border-radius: 10px; margin: 5px;'>
                        <b>AI:</b> {chat['content']}
                    </div>
                """, unsafe_allow_html=True)

        st.markdown("</div>", unsafe_allow_html=True)
