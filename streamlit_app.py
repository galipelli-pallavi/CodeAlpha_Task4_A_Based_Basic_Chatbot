import streamlit as st
import random

st.set_page_config(
    page_title="Python Chatbot",
    page_icon="🤖"
)

st.title("🤖 Python Basic Chatbot")
st.write("Hello! I am your virtual assistant. Let's chat!")

# Predefined responses
responses = {
    "hello": ["Hi! How can I help you?", "Hello! Nice to meet you!"],
    "hi": ["Hello!", "Hi there!"],
    "how are you": ["I am fine, thank you!", "Doing great! How about you?"],
    "what is your name": ["I am a Python chatbot."],
    "good morning": ["Good morning! Have a great day!"],
    "good afternoon": ["Good afternoon! How can I help you?"],
    "good evening": ["Good evening! Nice to meet you!"],
    "good night": ["Good night! Sweet dreams!"],
    "what can you do": ["I can answer simple questions and chat with you!"],
    "thank you": ["You're welcome!", "Happy to help!"],
    "bye": ["Goodbye! Have a nice day!"]
}

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = [
        {"role": "assistant",
         "content": "Hello! Type 'help' to see what I can answer."}
    ]

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.write(message["content"])

# User input
if prompt := st.chat_input("Type your message here..."):
    st.session_state.messages.append(
        {"role": "user", "content": prompt}
    )

    user_message = prompt.lower().strip()

    if user_message == "help":
        reply = (
            "You can ask me:\n"
            "- Hello\n"
            "- How are you?\n"
            "- What is your name?\n"
            "- Thank you\n"
            "- Bye"
        )
    elif user_message in responses:
        reply = random.choice(responses[user_message])
    else:
        reply = "Sorry, I don't understand. Type 'help' to see what I can answer."

    st.session_state.messages.append(
        {"role": "assistant", "content": reply}
    )

    st.rerun()

# Clear chat button
if st.button("Clear Chat"):
    st.session_state.messages = []
    st.rerun()
