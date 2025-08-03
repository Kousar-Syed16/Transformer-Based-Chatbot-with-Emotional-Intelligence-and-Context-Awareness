# welcome.py
import streamlit as st

def render_welcome():
    st.markdown("""
        <style>
        .welcome-header {
            text-align: center;
            padding: 2rem;
            background: rgba(255, 255, 255, 0.9);
            border-radius: 1rem;
            margin-bottom: 2rem;
        }
        .feature-card {
            background: rgba(255, 255, 255, 0.8);
            padding: 1.5rem;
            border-radius: 1rem;
            margin: 1rem 0;
            transition: transform 0.3s;
        }
        .feature-card:hover {
            transform: translateY(-5px);
        }
        </style>
    """, unsafe_allow_html=True)

    # Welcome Header
    st.markdown("""
        <div class='welcome-header'>
            <h1>🌟 Welcome to MindfulAI</h1>
            <p style='font-size: 1.2rem;'>Your AI-Powered Mental Wellness Companion</p>
        </div>
    """, unsafe_allow_html=True)

    # Quick Start Guide
    col1, col2, col3 = st.columns(3)

    with col1:
        st.markdown("""
            <div class='feature-card'>
                <h3>🎯 Start Your Journey</h3>
                <p>Login or create an account to begin your wellness journey with personalized support.</p>
            </div>
        """, unsafe_allow_html=True)

    with col2:
        st.markdown("""
            <div class='feature-card'>
                <h3>💭 AI Companion</h3>
                <p>Chat with our empathetic AI that learns and adapts to your emotional needs.</p>
            </div>
        """, unsafe_allow_html=True)

    with col3:
        st.markdown("""
            <div class='feature-card'>
                <h3>📊 Track Progress</h3>
                <p>Monitor your emotional well-being with interactive analytics and insights.</p>
            </div>
        """, unsafe_allow_html=True)

    # Key Features
    st.markdown("""
        <div style='background: rgba(255, 255, 255, 0.8); padding: 2rem; border-radius: 1rem; margin-top: 2rem;'>
            <h2>✨ Why Choose MindfulAI?</h2>
            <ul style='list-style-type: none; padding: 0;'>
                <li style='margin: 1rem 0;'>🤖 Advanced AI Understanding: Deep emotional comprehension and personalized responses</li>
                <li style='margin: 1rem 0;'>📸 Photo Chat Support: Face-to-face interaction with emotion detection</li>
                <li style='margin: 1rem 0;'>📝 Journaling Tools: Guided self-reflection and mood tracking</li>
                <li style='margin: 1rem 0;'>🔒 Privacy Focus: Secure and confidential environment</li>
            </ul>
        </div>
    """, unsafe_allow_html=True)

    # Get Started Button
    st.markdown("""
        <div style='text-align: center; margin-top: 2rem;'>
            <h2>Ready to Begin?</h2>
        </div>
    """, unsafe_allow_html=True)
    if 'current_screen' not in st.session_state:
        st.session_state['current_screen'] = 'login'
