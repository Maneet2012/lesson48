import streamlit as st
from google import genai
from google.genai import types
from PIL import Image
from io import BytesIO
import config
from config import GEMINI_API_KEY

cliet = genai.Client(api_key=GEMINI_API_KEY)

def run_ai_learning():
    st.set_page_config(page_title="AI Teaching Assistant", layout="centered")
    st.title("🤖 AI Teaching Assistant")
    st.write("Ask me anything about various subjects, and I'll provide an insightful answer.")
    if "history" not in st.session_state:
        st.session_state.history = []

    # Buttons in a horizontal layout: Clear and Export
        col_clear, col_export = st.columns([1, 2])
        with col_clear:
            if st.button("🧹 Clear Conversation"):
                st.session_state.history = []
            st.rerun()
            with col_export:
                if st.session_state.history:
                    export_text = ""
            for idx, qa in enumerate(st.session_state.history, start=1):
                export_text += f"Q{idx}: {qa['question']}\n"
                export_text += f"A{idx}: {qa['answer']}\n\n"

            bio = io.BytesIO()
            bio.write(export_text.encode("utf-8"))
            bio.seek(0)

            st.download_button(
                label="📥 Export Chat History",
                data=bio,
                file_name="AI_Teaching_Assistant_Conversation.txt",
                mime="text/plain",
            )
            
            user_input = st.text_input("Enter your question here:")
            if st.button("Submit"):
                if user_input.strip():
                    with st.spinner("Generating AI response..."):
                        response = generate_response(user_input.strip())
                        st.session_state.history.append({"question": user_input.strip(), "answer": response})
                else:
                    st.warning("⚠️ Please enter a question before clicking Ask.")
    st.markdown("### Conversation History")
    st.markdown(
        """
        <style>
        .history-box {
            max-height: 400px;
            overflow-y: auto;
            border: 1px solid #ddd;
            padding: 12px;
            background-color: #f9f9f9;
            border-radius: 6px;
            font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
        }
        .question {
            font-weight: 600;
            color: #0a6ebd;
            margin-top: 12px;
            margin-bottom: 4px;
        }
        .answer {
            margin-bottom: 16px;
            white-space: pre-wrap;
            color: #333;
        }
        </style>
        """,
        unsafe_allow_html=True,
    )

    history_html = '<div class="history-box">'
    for idx, qa in enumerate(st.session_state.history, start=1):
        q = qa["question"]
        a = qa["answer"]
        history_html += f'<div class="question">Q{idx}: {q}</div>'
        history_html += f'<div class="answer">A{idx}: {a}</div>'
    history_html += '</div>'
    st.markdown(history_html, unsafe_allow_html=True)

#stroy generater
def run_safe_ai_imagea_Generator():
    st.title("safe Ai story generator")
    st.write('Give the situtaion, and the AI will generate a safe, creative description or visual plan for it.')
    if "history_img" not in st.session_state:
        st.session_state.history_img=[]
    col_clear, col_export=st.columns([1,2])
    with col_clear:
        if st.button("clear Histroy" , key="clear_img"):
            st.session_state.history_img=[]
    with col_export:
        if st.session_state.history_img:
            export_text=""
            for idx, entry in enumerate(st.session_state.history_img,start=1):
                export_text+=f"Prompt {idx}: {entry['prompt']}\n AI description {idx}: {entry["description"]}\n\n\n"
                bio = BytesIO()
                bio.write(export_text.encode("utf-8"))
                bio.seek(0)
                st.download_button("Export Descriptions", data=bio,file_name="Safe_ai_image_generator.txt",mime="text.plain")
    st.markdown("### Prompt Input") 
    user_prompt=st