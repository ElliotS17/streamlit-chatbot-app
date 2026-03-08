import streamlit as st
import google.generativeai as genai
import requests
import time

# This file is for the Gemini Chatbot

baseUrl = 'https://officeapi.akashrajpurohit.com/'
genai.configure(api_key=st.secrets["key"])

@st.cache_data
def get_seasons():
    seasonsJSON = []
    for n in range(1,10):
        try:
            r = requests.get(f"{baseUrl}season/{n}")
            data = r.json()
        except Exception as e:
            st.write(f'{e}')
            data = {}
        seasonsJSON.append(data)
        time.sleep(2)
    return seasonsJSON
seasonsJSON = get_seasons()

if not "chat_history" in st.session_state:
    st.session_state.chat_history = []
    with st.chat_message("assistant"):
        if len(seasonsJSON) == 9:
            st.write("Hey, I'm our in-house The Office expert! Ask me anything about The Office!")
else:
    with st.chat_message("assistant"):
        if len(seasonsJSON) == 9:
            st.write("Hey, I'm our in-house The Office Expert! Ask me something about The Office!")
    for message in st.session_state.chat_history:
        if message['role'] == 'gemini_assistant':
            with st.chat_message('assistant'):
                st.write(message['message'])
        elif message['role'] == 'user':
            with st.chat_message('user'):
                st.write(message['message'])
        

    
model = genai.GenerativeModel("gemini-2.5-flash")
chatPrompt = st.chat_input("Type prompt here")

if chatPrompt:
    with st.chat_message("user"):
        st.write(chatPrompt)
    try:
        bot_response = model.generate_content(f"You are an expert on the American show The Office. Using the information about The Office provided here in json format: {seasonsJSON}, create a brief and natural conversational response to the following input: conversation history in Python data structure here: {st.session_state.chat_history},User query here:{chatPrompt}")
        success = True
    except Exception as e:
        success = False
        st.error('Sorry, something went wrong. Please ask a different question...')
    if success:
        with st.chat_message("assistant"):
            st.write(bot_response.text)
        st.session_state.chat_history.append({'role':'user', 'message': chatPrompt})
        st.session_state.chat_history.append({'role':'gemini_assistant', 'message': bot_response.text})
