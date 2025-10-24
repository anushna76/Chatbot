import streamlit as st
import google.generativeai as genai
key="AIzaSyDaCgAIuGAFXDLgI8xmeT7cd0M5vwJEoss"
genai.configure(api_key=key)
model=genai.GenerativeModel(model_name='gemini-2.0-flash')
chat=model.start_chat()
st.title("Welcome to my AI Chatbot:")
user_input=st.text_area("Enter your question:")
if st.button('Ask'):
    if user_input:
        reply=chat.send_message(user_input)
        st.subheader("Answer:")
        st.write(reply.text)
