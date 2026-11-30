import streamlit as st
from backend import ask_gpt


st.set_page_config(
    page_title="Ask GPT",
    layout="centered"
)

models = [
    "gpt-5",
    "gpt-5-mini",
    "gpt-4.1",
    "gpt-4.1-mini",
    "gpt-4o",
    "gpt-4o-mini"
]

selected_model = st.selectbox(
    "Select GPT Model",
    models
)

user_input = st.text_area(
    "Enter your question",
    placeholder="Ask Something...",
    height=150
)

if st.button("ASK"):
    with st.spinner("Thinking..."):
        response = ask_gpt(selected_model,user_input)
        st.markdown(response, unsafe_allow_html=True)


# footer
st.markdown("""
    <div class=""footer">
         Powered by openAI
    </div>
    """, unsafe_allow_html=True)
