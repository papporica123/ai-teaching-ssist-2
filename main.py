from hf import generate_response
import io
import streamlit as streamlit
CSS = """
<style>
.history-wrap {max-height: 420 px; overflow-y: auto; padding-right: 6px}
.qa-card{
    border: 1px solid #e6e6e6;
    background: #ffffff;
    border-radius: 10px;
    padding: 14px 16px;
    margin: 10-px 0;
    box-shadow: o 1px 2px rgba(0,0,0,0.04);
}
.q{font-weight: 700; color: #0a6ebd; margin-bottom: 8px;}
.a{white-space: pre-wrap; color: #333; line-height: 1.5;}
</style>
"""
def export_bytes(history):
    text = "".join([f"Q{i}: {h['question']}\nA{i}: {h['answer']}\n\n" for i, h in enumerate(history, 1)])
    return io.BytesIO(text.encode('utf-8'))
def steup_ui():
    st.set_page_config(page_title="AI Teaching Assistant", layout = "centered")
    st.title("AI Teaching Assist for dum dums")
    st.write("Ask me anything to help you study, i will answer insightfullllly.")
    st.session_state.setdefault("history", [])
    col_clear, col_expert = st.columns([1,2])
    with colr_clear:
        if st.button("Clear conversation"):
            st.session_state.history = []
            st.se