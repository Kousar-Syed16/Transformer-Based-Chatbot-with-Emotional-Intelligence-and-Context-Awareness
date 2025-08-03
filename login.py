import streamlit as st
import hashlib
import sqlite3
from datetime import datetime

# Initialize database
def init_db():
    conn = sqlite3.connect('mindfulai.db')
    c = conn.cursor()
    c.execute('''CREATE TABLE IF NOT EXISTS users
                 (username TEXT PRIMARY KEY, 
                  password TEXT,
                  email TEXT,
                  created_at TIMESTAMP)''')
    conn.commit()
    conn.close()

# Hash function for password security
def hash_password(password):
    return hashlib.sha256(password.encode()).hexdigest()

# Register a new user
def register_user(username, password, email):
    if not username or not email or not password:
        return "All fields are required."
    
    if len(password) < 6:
        return "Password must be at least 6 characters long."

    conn = sqlite3.connect('mindfulai.db')
    c = conn.cursor()
    
    try:
        hash_pw = hash_password(password)
        c.execute("INSERT INTO users VALUES (?, ?, ?, ?)", 
                 (username, hash_pw, email, datetime.now()))
        conn.commit()
        return "success"
    except sqlite3.IntegrityError:
        return "Username already exists."
    finally:
        conn.close()

# Validate login credentials
def login_user(username, password):
    conn = sqlite3.connect('mindfulai.db')
    c = conn.cursor()
    
    hash_pw = hash_password(password)
    c.execute("SELECT * FROM users WHERE username=? AND password=?", 
             (username, hash_pw))
    result = c.fetchone()
    conn.close()
    
    return result is not None

# Render the login/register page
def render_login():
    init_db()  # Ensure the database is set up

    st.markdown("""
        <div style='background: rgba(255, 255, 255, 0.9); 
                    padding: 2rem; border-radius: 1rem; 
                    max-width: 500px; margin: 0 auto;'>
            <h1 style='text-align: center;'>🔐 Login / Register</h1>
        </div>
    """, unsafe_allow_html=True)

    tab1, tab2 = st.tabs(["Login", "Register"])

    # Login tab
    with tab1:
        st.markdown("<div style='padding: 1.5rem; border-radius: 1rem;'>", unsafe_allow_html=True)
        
        username = st.text_input("Username", key="login_username")
        password = st.text_input("Password", type="password", key="login_password")
        
        if st.button("Login", key="login_button"):
            if username and password:
                if login_user(username, password):
                    st.session_state['logged_in'] = True
                    st.session_state['username'] = username
                    st.success("✅ Login successful!")
                    st.session_state['current_screen'] = 'chat'  # Navigate to chat
                else:
                    st.error("❌ Invalid username or password.")
            else:
                st.warning("⚠️ Please fill in all fields.")
        
        st.markdown("</div>", unsafe_allow_html=True)

    # Registration tab
    with tab2:
        st.markdown("<div style='padding: 1.5rem; border-radius: 1rem;'>", unsafe_allow_html=True)
        
        new_username = st.text_input("Choose Username", key="reg_username")
        new_password = st.text_input("Choose Password", type="password", key="reg_password")
        confirm_password = st.text_input("Confirm Password", type="password", key="reg_confirm")
        email = st.text_input("Email", key="reg_email")
        
        if st.button("Register", key="register_button"):
            if new_username and new_password and confirm_password and email:
                if new_password != confirm_password:
                    st.error("❌ Passwords do not match.")
                else:
                    result = register_user(new_username, new_password, email)
                    if result == "success":
                        st.success("✅ Registration successful! Please login.")
                        st.session_state['current_screen'] = 'login'  # Navigate to login
                    else:
                        st.error(f"❌ {result}")
            else:
                st.warning("⚠️ Please fill in all fields.")
        
        st.markdown("</div>", unsafe_allow_html=True)

    # Password Recovery Link
    st.markdown("""
        <div style='text-align: center; margin-top: 1rem;'>
            <a href='#' style='color: #4A5568;'>Forgot Password?</a>
        </div>
    """, unsafe_allow_html=True)
