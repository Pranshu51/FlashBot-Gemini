from dotenv import load_dotenv
load_dotenv()

import streamlit as st 
import os
import google.generativeai as genai

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

#function to load gemini-1.5-Flash model adn get repsonse
model = genai.GenerativeModel("gemini-1.5-flash")

chat = model.start_chat(history=[])

def get_gemini_response(question):
    response = chat.send_message(question,stream=True)
    return response

#Initialize our steamlit app

st.set_page_config(page_title="q&a Demo")

st.header("Gemini LLM Application")

##Initialize the session state for chat history if it doesn't exist
if 'chat_history' not in st.session_state:
    st.session_state['chat_history'] = []

input=st.text_input("Input: ",key="input")
submit=st.button("Ask The Question")

if submit and input:
    response = get_gemini_response(input)

    # Collect the full response
    full_response = ""
    for chunk in response:
        if chunk.text:
            full_response += chunk.text

    ## Add user query and response to session chat history
    st.session_state['chat_history'].append(("You", input))
    st.subheader("The Response is")
    st.write(full_response)  # Display full response at once
    st.session_state['chat_history'].append(("Bot", full_response))

st.subheader("The Chat History is:")
for user, text in st.session_state['chat_history']:
    st.write(f"{user}: {text}")