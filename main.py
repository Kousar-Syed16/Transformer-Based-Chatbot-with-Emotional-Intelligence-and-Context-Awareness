
import streamlit as st
from chat_module import render_chat
from mood_analytics import render_analytics
from journal import render_journal
from resources import render_resources
from welcome import render_welcome
from login import render_login
from about import render_about
import base64
import os

def add_bg_from_local(image_file):
    """Adds background image from local file."""
    if os.path.exists(image_file):
        with open(image_file, "rb") as f:
            encoded_string = base64.b64encode(f.read()).decode()
        st.markdown(
            f"""
            <style>
            .stApp {{
                background-image: url(data:image/png;base64,{encoded_string});
                background-size: cover;
            }}
            
            .css-1d391kg {{
                background-color: rgba(255, 255, 255, 0.85);
                border-radius: 15px;
                padding: 20px;
                backdrop-filter: blur(5px);
            }}
            
            .stButton>button {{
                background-color: #90CDF4;
                color: #2D3748;
                border: none;
                border-radius: 10px;
                padding: 10px 20px;
                transition: all 0.3s;
            }}
            
            .stButton>button:hover {{
                background-color: #63B3ED;
                transform: translateY(-2px);
            }}
            </style>
            """,
            unsafe_allow_html=True,
        )

def init_session_state():
    """Initializes session state variables."""
    session_defaults = {
        'current_screen': 'welcome',
        'logged_in': False,
        'username': None,
        'chat_history': [],
        'video_state': False,
        'mood_history': [],
        'session_notes': []
    }
    
    for key, value in session_defaults.items():
        if key not in st.session_state:
            st.session_state[key] = value

def main():
    """Main function to control navigation."""
    init_session_state()
    add_bg_from_local("peaceful_bg.jpg")

    if st.session_state['logged_in']:
        st.sidebar.title(f"👋 Welcome, {st.session_state['username']}")
        screen = st.sidebar.radio(
            "Navigation",
            ['💭 Chat', '📊 Mood Analytics', '📔 Journal', 
             '🎯 Resource Center', 'ℹ️ About', '🚪 Logout']
        )
        
        if screen == '🚪 Logout':
            st.session_state['logged_in'] = False
            st.session_state['username'] = None
            st.session_state['current_screen'] = 'welcome'
            st.rerun()

        screen_mapping = {
            '💭 Chat': 'chat',
            '📊 Mood Analytics': 'mood_analytics',
            '📔 Journal': 'journal',
            '🎯 Resource Center': 'resource_center',
            'ℹ️ About': 'about'
        }
        
        st.session_state['current_screen'] = screen_mapping.get(screen, 'welcome')

    else:
        if st.session_state['current_screen'] not in ['welcome', 'login', 'about']:
            st.session_state['current_screen'] = 'welcome'
        
        st.sidebar.title("🌟 MindfulAI")
        screen = st.sidebar.radio("Navigation", ['Welcome', 'Login', 'About'])
        st.session_state['current_screen'] = screen.lower()

    # Render appropriate screen
    screen_render_map = {
        'welcome': render_welcome,
        'login': render_login,
        'about': render_about,
        'chat': render_chat if st.session_state['logged_in'] else lambda: st.warning("Please login to access this feature"),
        'mood_analytics': render_analytics if st.session_state['logged_in'] else lambda: st.warning("Please login to access this feature"),
        'journal': render_journal if st.session_state['logged_in'] else lambda: st.warning("Please login to access this feature"),
        'resource_center': render_resources if st.session_state['logged_in'] else lambda: st.warning("Please login to access this feature")
    }
    
    screen_render_map.get(st.session_state['current_screen'], render_welcome)()

if __name__ == "__main__":
    st.set_page_config(
        page_title="MindfulAI",
        page_icon="🌟",
        layout="wide",
        initial_sidebar_state="expanded"
    )
    main()
