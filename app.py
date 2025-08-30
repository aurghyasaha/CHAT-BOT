import streamlit as st
from chatterbot import ChatBot
from chatterbot.trainers import ChatterBotCorpusTrainer

# Set up the chatbot
chatbot = ChatBot("WebBot", read_only=True)
trainer = ChatterBotCorpusTrainer(chatbot)
trainer.train("chatterbot.corpus.english")

# Streamlit UI
st.title("🤖 WebBot Chat")
st.markdown("Talk to your chatbot below:")

if "history" not in st.session_state:
    st.session_state.history = []

# Display chat history
for sender, message in st.session_state.history:
    if sender == "user":
        st.chat_message("user").markdown(message)
    else:
        st.chat_message("assistant").markdown(message)

# Get user input
user_input = st.chat_input("You:")
if user_input:
    st.session_state.history.append(("user", user_input))
    response = chatbot.get_response(user_input)
    st.session_state.history.append(("assistant", str(response)))
    st.experimental_rerun()
