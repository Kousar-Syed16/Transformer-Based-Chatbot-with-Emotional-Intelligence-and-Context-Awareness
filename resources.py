import streamlit as st
import pandas as pd
from datetime import datetime

def render_resources():
    st.title("🎯 Wellness Resources")

    st.markdown("""
        <div style='background-color: rgba(255, 255, 255, 0.7); 
                    padding: 20px; border-radius: 15px;'>
    """, unsafe_allow_html=True)

    # Emergency Contacts
    st.header("🚨 Emergency Contacts")
    st.markdown("""
        <div style='background-color: #FED7D7; padding: 15px; border-radius: 10px;'>
            <h3>24/7 Crisis Support</h3>
            <p><b>National Crisis Hotline:</b> 988</p>
            <p><b>Emergency:</b> 911</p>
            <p><b>Crisis Text Line:</b> Text HOME to 741741</p>
        </div>
    """, unsafe_allow_html=True)

    # Self-Help Tools
    st.header("🧘‍♀️ Self-Help Tools")

    tools = {
        "Breathing Exercise": {
            "description": "Simple 4-7-8 breathing technique",
            "content": """
                - Inhale for 4 seconds
                - Hold for 7 seconds
                - Exhale for 8 seconds
                - Repeat 4 times
            """
        },
        "Quick Meditation": {
            "description": "5-minute mindfulness meditation",
            "content": """
                - Find a comfortable position
                - Focus on your breath
                - Notice thoughts without judgment
                - Return focus to breathing
            """
        },
        "Grounding Exercise": {
            "description": "5-4-3-2-1 sensory awareness",
            "content": """
                - 5 things you can see
                - 4 things you can touch
                - 3 things you can hear
                - 2 things you can smell
                - 1 thing you can taste
            """
        }
    }

    selected_tool = st.selectbox("Select a tool:", list(tools.keys()))

    st.markdown(f"""
        <div style='background-color: #E6FFFA; padding: 15px; border-radius: 10px;'>
            <h3>{selected_tool}</h3>
            <p><i>{tools[selected_tool]['description']}</i></p>
            <p>{tools[selected_tool]['content']}</p>
        </div>
    """, unsafe_allow_html=True)

    # Educational Resources
    st.header("📚 Educational Resources")

    resources = {
        "Understanding Anxiety": {
            "description": "Learn about anxiety triggers and coping mechanisms",
            "content": """
                - Identify common anxiety triggers.
                - Learn deep breathing and relaxation techniques.
                - Develop coping strategies to manage anxiety symptoms.
            """
        },
        "Depression Management": {
            "description": "Evidence-based strategies for managing depression",
            "content": """
                - Understand symptoms and causes of depression.
                - Learn about Cognitive Behavioral Therapy (CBT) techniques.
                - Develop healthy habits for mental well-being.
            """
        },
        "Stress Reduction": {
            "description": "Practical techniques for reducing daily stress",
            "content": """
                - Time management strategies.
                - Relaxation exercises like progressive muscle relaxation.
                - Journaling and gratitude practices to lower stress.
            """
        },
        "Sleep Hygiene": {
            "description": "Tips for better sleep quality",
            "content": """
                - Maintain a consistent sleep schedule.
                - Avoid caffeine and screen time before bed.
                - Create a relaxing bedtime routine.
            """
        },
        "Mindful Living": {
            "description": "Introduction to mindfulness practices",
            "content": """
                - Understand the benefits of mindfulness.
                - Learn simple mindfulness exercises for daily life.
                - Develop a habit of living in the present moment.
            """
        }
    }

    selected_resource = st.selectbox("Select a topic:", list(resources.keys()))

    st.markdown(f"""
        <div style='background-color: #FFF5E1; padding: 15px; border-radius: 10px;'>
            <h3>{selected_resource}</h3>
            <p><i>{resources[selected_resource]['description']}</i></p>
            <p>{resources[selected_resource]['content']}</p>
        </div>
    """, unsafe_allow_html=True)

    # Export Options
    st.header("📥 Export Options")

    # Ensure chat history exists in session state
    if 'chat_history' not in st.session_state:
        st.session_state['chat_history'] = []

    if st.button("Export Chat History"):
        if st.session_state['chat_history']:
            df = pd.DataFrame(st.session_state['chat_history'])
            csv = df.to_csv(index=False).encode('utf-8')
            st.download_button(
                label="Download Chat History",
                data=csv,
                file_name=f"chat_history_{datetime.now().strftime('%Y%m%d')}.csv",
                mime="text/csv"
            )
        else:
            st.warning("No chat history available to export.")

    st.markdown("</div>", unsafe_allow_html=True)

    # Feedback Section
    st.markdown("""
        <div style='background-color: rgba(255, 255, 255, 0.7); 
                    padding: 20px; border-radius: 15px; margin-top: 20px;'>
            <h2>📝 Feedback</h2>
            <p>Help us improve our support system</p>
        </div>
    """, unsafe_allow_html=True)

    feedback = st.text_area("Share your feedback:")
    if st.button("Submit Feedback"):
        if feedback.strip():
            st.success("Thank you for your feedback! 🙏")

