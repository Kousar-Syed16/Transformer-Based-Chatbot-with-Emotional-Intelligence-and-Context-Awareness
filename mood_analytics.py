import streamlit as st
import pandas as pd
import plotly.express as px
from datetime import datetime, timedelta
import ollama

def get_mood_insights(mood_history):
    if not mood_history:
        return "No mood data available yet."
    
    df = pd.DataFrame(mood_history)
    
    if 'emotion' not in df.columns:
        return "Mood data is not properly formatted."

    dominant_mood = df['emotion'].mode().iloc[0]
    mood_changes = len(df['emotion'].unique())

    prompt = f"""Based on this mood data:
    - Dominant mood: {dominant_mood}
    - Number of mood changes: {mood_changes}

    Provide a brief supportive insight and suggestion. Keep it under 100 words."""
    
    response = ollama.chat(model='deepseek-r1', messages=[{"role": "user", "content": prompt}])
    
    if 'message' in response and 'content' in response['message']:
        return response['message']['content']
    return "Unable to generate insights at this time."

def handle_mood_query(query, mood_history):
    if not mood_history:
        context = "User has no recorded mood history."
    else:
        recent_moods = [m['emotion'] for m in mood_history[-5:] if 'emotion' in m]
        context = f"User's recent moods: {', '.join(recent_moods)}" if recent_moods else "No recent moods recorded."

    prompt = f"""Context: {context}
    User query: {query}
    Provide a supportive, therapeutic response focused on emotional well-being. Keep it concise."""
    
    response = ollama.chat(model='deepseek-r1', messages=[{"role": "user", "content": prompt}])

    if 'message' in response and 'content' in response['message']:
        return response['message']['content']
    return "I'm here to support you, but I couldn't process your request right now."

def render_analytics():
    st.title("📊 Mood Insights & Support")
    
    col1, col2 = st.columns([2, 1])
    
    with col1:
        st.markdown("""<div style='background-color: rgba(255, 255, 255, 0.7); padding: 20px; border-radius: 15px;'>""", unsafe_allow_html=True)

        if st.session_state.get('mood_history'):
            df = pd.DataFrame(st.session_state['mood_history'])

            if 'timestamp' in df.columns:
                df['timestamp'] = pd.to_datetime(df['timestamp'])  # Ensure proper datetime format

                time_filter = st.selectbox(
                    "Time Range",
                    ["Last 24 Hours", "Last Week", "Last Month", "All Time"]
                )

                now = datetime.now()
                if time_filter == "Last 24 Hours":
                    df = df[df['timestamp'] > (now - timedelta(days=1))]
                elif time_filter == "Last Week":
                    df = df[df['timestamp'] > (now - timedelta(days=7))]
                elif time_filter == "Last Month":
                    df = df[df['timestamp'] > (now - timedelta(days=30))]

                if not df.empty:
                    fig = px.line(df, x='timestamp', y='emotion',
                                  title='Emotion Journey', template='seaborn')
                    st.plotly_chart(fig, use_container_width=True)

                    emotions_count = df['emotion'].value_counts()
                    fig2 = px.pie(values=emotions_count.values, names=emotions_count.index,
                                  title='Emotion Distribution', template='seaborn')
                    st.plotly_chart(fig2, use_container_width=True)

                    insight = get_mood_insights(st.session_state['mood_history'])
                    st.info(f"💡 AI Insight: {insight}")
                else:
                    st.info("No mood records found in the selected time range.")
            else:
                st.warning("Mood data does not contain timestamps.")
        else:
            st.info("Start chatting to build your mood analytics!")

        st.markdown("</div>", unsafe_allow_html=True)
    
    with col2:
        st.markdown("""
            <div style='background-color: rgba(255, 255, 255, 0.7); padding: 20px; border-radius: 15px;'>
            <h3>💭 Mood Support Chat</h3>
        """, unsafe_allow_html=True)

        if 'mood_chat_history' not in st.session_state:
            st.session_state['mood_chat_history'] = []

        for chat in st.session_state['mood_chat_history']:
            if chat['role'] == 'user':
                st.markdown(f"""
                    <div style='background-color: #E6FFFA; padding: 10px; border-radius: 10px; margin: 5px;'>
                        <b>You:</b> {chat['content']}
                    </div>
                """, unsafe_allow_html=True)
            else:
                st.markdown(f"""
                    <div style='background-color: #EBF8FF; padding: 10px; border-radius: 10px; margin: 5px;'>
                        <b>AI:</b> {chat['content']}
                    </div>
                """, unsafe_allow_html=True)

        user_input = st.text_input("Ask about your mood patterns...", key="mood_input")

        if st.button("Send", key="mood_send"):
            if user_input.strip():
                st.session_state['mood_chat_history'].append({"role": "user", "content": user_input})
                
                response = handle_mood_query(user_input, st.session_state['mood_history'])
                
                st.session_state['mood_chat_history'].append({"role": "assistant", "content": response})
                
                st.experimental_rerun()

        st.markdown("</div>", unsafe_allow_html=True)
