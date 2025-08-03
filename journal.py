import streamlit as st
from datetime import datetime
import pandas as pd

# Initialize session state variable if not already set
if 'session_notes' not in st.session_state:
    st.session_state['session_notes'] = []

def render_journal():
    st.title("📔 Mindfulness Journal")
    
    st.markdown(
        """
        <div style='background-color: rgba(255, 255, 255, 0.7); 
                    padding: 20px; border-radius: 15px;'>
        """, 
        unsafe_allow_html=True
    )
    
    # Prompts for journaling
    prompts = [
        "How are you feeling right now?",
        "What's one thing you're grateful for today?",
        "What's challenging you at the moment?",
        "What's one small win you had today?",
        "Write freely..."
    ]
    
    selected_prompt = st.selectbox("Choose a prompt:", prompts)
    
    journal_entry = st.text_area(
        "Your thoughts...",
        height=200,
        help="Write freely. This is your safe space."
    )
    
    mood_scale = st.slider(
        "Rate your mood (1-10):",
        1, 10, 5,
        help="1 = Very low, 10 = Excellent"
    )
    
    col1, col2 = st.columns(2)
    
    with col1:
        if st.button("💫 Save Entry"):
            if journal_entry.strip():
                st.session_state['session_notes'].append({
                    'timestamp': datetime.now(),
                    'prompt': selected_prompt,
                    'entry': journal_entry,
                    'mood_score': mood_scale
                })
                st.success("Journal entry saved! 🌟")
    
    with col2:
        if st.button("📥 Export Journal"):
            if st.session_state['session_notes']:
                df = pd.DataFrame(st.session_state['session_notes'])
                csv = df.to_csv(index=False).encode('utf-8')  # Ensure correct encoding
                st.download_button(
                    label="Download Journal",
                    data=csv,
                    file_name="mindfulness_journal.csv",
                    mime="text/csv"
                )
    
    if st.session_state['session_notes']:
        st.markdown("### 📚 Previous Entries")
        for note in reversed(st.session_state['session_notes']):
            st.markdown(f"""
                <div style='background-color: rgba(255, 255, 255, 0.8); 
                            padding: 15px; border-radius: 10px; margin: 10px 0;'>
                    <p style='color: #4A5568; font-size: 0.9em;'>
                        {note['timestamp'].strftime('%Y-%m-%d %H:%M')}
                    </p>
                    <p style='color: #2D3748;'><b>Prompt:</b> {note['prompt']}</p>
                    <p style='color: #2D3748;'><b>Mood Score:</b> {note['mood_score']}/10</p>
                    <p style='color: #2D3748;'>{note['entry']}</p>
                </div>
            """, unsafe_allow_html=True)
    
    st.markdown("</div>", unsafe_allow_html=True)