import streamlit as st

def render_about():
    st.markdown("""
        <div style='background: rgba(255, 255, 255, 0.9); 
                    padding: 2rem; border-radius: 1rem; 
                    margin-bottom: 1.5rem; text-align: center;'>
            <h1>About MindfulAI</h1>
            <p style='font-size: 1.2rem;'>
                Your Intelligent Mental Wellness Companion
            </p>
        </div>
    """, unsafe_allow_html=True)

    # Core Features Section
    st.markdown("""
        <div style='background: rgba(255, 255, 255, 0.8); 
                    padding: 2rem; border-radius: 1rem; 
                    margin-bottom: 1.5rem;'>
            <h2>🎯 Core Features</h2>
            
            <h3>1. AI Chat Support</h3>
            <ul>
                <li>Real-time emotional support and guidance</li>
                <li>Video chat with facial emotion detection</li>
                <li>Personalized responses based on your emotional state</li>
                <li>24/7 availability for continuous support</li>
            </ul>

            <h3>2. Mood Analytics</h3>
            <ul>
                <li>Track your emotional patterns over time</li>
                <li>Interactive visualizations of mood trends</li>
                <li>AI-powered insights and recommendations</li>
                <li>Progress monitoring and goal setting</li>
            </ul>

            <h3>3. Mindfulness Journal</h3>
            <ul>
                <li>Guided journaling prompts</li>
                <li>Emotion and mood tracking</li>
                <li>Progress visualization</li>
                <li>Export and review capabilities</li>
            </ul>

            <h3>4. Resource Center</h3>
            <ul>
                <li>Emergency contact information</li>
                <li>Self-help tools and exercises</li>
                <li>Educational materials</li>
                <li>Community support resources</li>
            </ul>
        </div>
    """, unsafe_allow_html=True)

    # How It Works Section
    st.markdown("""
        <div style='background: rgba(255, 255, 255, 0.8); 
                    padding: 2rem; border-radius: 1rem; 
                    margin-bottom: 1.5rem;'>
            <h2>🔄 How It Works</h2>
            
            <h3>1. User Authentication</h3>
            <p>Secure login system to protect your privacy and maintain session continuity.</p>

            <h3>2. AI Integration</h3>
            <p>Advanced natural language processing for understanding and responding to your needs.</p>

            <h3>3. Data Analysis</h3>
            <p>Real-time processing of emotional patterns and user interactions.</p>

            <h3>4. Privacy & Security</h3>
            <p>End-to-end encryption and secure data storage for your peace of mind.</p>
        </div>
    """, unsafe_allow_html=True)

    # Technology Stack
    st.markdown("""
        <div style='background: rgba(255, 255, 255, 0.8); 
                    padding: 2rem; border-radius: 1rem;'>
            <h2>💻 Technology Stack</h2>
            <ul>
                <li>Frontend: Streamlit</li>
                <li>AI Model: Ollama with deepseek-r1</li>
                <li>Video Processing: OpenCV</li>
                <li>Data Visualization: Plotly</li>
                <li>Database: SQLite</li>
            </ul>
        </div>
    """, unsafe_allow_html=True)
