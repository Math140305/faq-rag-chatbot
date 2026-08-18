import sys
import os

sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import streamlit as st
from src.pipeline import RAGPipeline
import json
from datetime import datetime

st.set_page_config(page_title="TechHelp FAQ Bot", page_icon="🤖")

st.title("🤖 TechHelp — Assistente de FAQ")
st.write("Faça perguntas sobre nossos produtos, políticas e serviços.")

FEEDBACK_FILE = "data/feedback_log.json"

def log_feedback(question, answer, feedback_type):
    entry = {
        "timestamp": datetime.now().isoformat(),
        "question": question,
        "answer": answer,
        "feedback": feedback_type
    }
    try:
        with open(FEEDBACK_FILE, "r", encoding="utf-8") as f:
            logs = json.load(f)
    except (FileNotFoundError, json.JSONDecodeError):
        logs = []
    logs.append(entry)
    with open(FEEDBACK_FILE, "w", encoding="utf-8") as f:
        json.dump(logs, f, ensure_ascii=False, indent=2)

@st.cache_resource
def init_pipeline():
    return RAGPipeline()

pipeline = init_pipeline()

if "messages" not in st.session_state:
    st.session_state.messages = []

if "feedback_given" not in st.session_state:
    st.session_state.feedback_given = {}

for idx, msg in enumerate(st.session_state.messages):
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])
        if msg["role"] == "assistant":
            already_voted = st.session_state.feedback_given.get(idx, False)
            if not already_voted:
                col1, col2 = st.columns(2)
                with col1:
                    if st.button("👍 Boa resposta", key=f"up_{idx}"):
                        question = st.session_state.messages[idx - 1]["content"]
                        log_feedback(question, msg["content"], "positive")
                        st.session_state.feedback_given[idx] = True
                        st.success("Obrigado pelo feedback!")
                        st.rerun()
                with col2:
                    if st.button("👎 Resposta ruim", key=f"down_{idx}"):
                        question = st.session_state.messages[idx - 1]["content"]
                        log_feedback(question, msg["content"], "negative")
                        st.session_state.feedback_given[idx] = True
                        st.warning("Registrado. Vamos revisar essa resposta.")
                        st.rerun()
            else:
                st.caption("✓ Feedback registrado")

question = st.chat_input("Digite sua pergunta...")

if question:
    st.chat_message("user").markdown(question)
    st.session_state.messages.append({"role": "user", "content": question})

    with st.spinner("Buscando resposta..."):
        result = pipeline.ask(question)

    with st.chat_message("assistant"):
        st.markdown(result["answer"])
        with st.expander("📎 Fontes consultadas"):
            for i, src in enumerate(result["sources"], 1):
                st.write(f"**Fonte {i}:** {src['source']}")
                st.code(src["content"], language="text")

        current_idx = len(st.session_state.messages)
        col1, col2 = st.columns(2)
        with col1:
            if st.button("👍 Boa resposta", key=f"up_{current_idx}"):
                log_feedback(question, result["answer"], "positive")
                st.session_state.feedback_given[current_idx] = True
                st.success("Obrigado pelo feedback!")
                st.rerun()
        with col2:
            if st.button("👎 Resposta ruim", key=f"down_{current_idx}"):
                log_feedback(question, result["answer"], "negative")
                st.session_state.feedback_given[current_idx] = True
                st.warning("Registrado. Vamos revisar essa resposta.")
                st.rerun()

    st.session_state.messages.append({
        "role": "assistant",
        "content": result["answer"]
    })