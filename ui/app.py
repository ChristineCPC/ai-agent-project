
#Remember to run vscode as adminstrtor or code will not work
import streamlit as st

import sys, os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from agent_build.agent import SpeechCoachAgent
from agent_build.memory import Memory

agent = SpeechCoachAgent()
memory = Memory()

st.title("AI Agent Project Demo")
uploaded_file = st.file_uploader("Upload a .wav audio file", type=["wav"])

if st.button("Start Analysis"):
    if not uploaded_file:
        st.error("Please upload a .wav audio file before starting the analysis.")
        st.stop()

    with open("temp.wav", "wb") as f:
        f.write(uploaded_file.read())

    output = agent.run_agent("temp.wav")

    st.subheader("Transcrpt: ")
    st.write(output["transcript"])
    st.subheader("Pronunciation Metrics: ")
    st.json(output["metrics"])
    st.subheader("Feedback: ")
    st.write(output["feedback"])
    
    memory.session(output)
    st.success("Session data saved to memory.")
