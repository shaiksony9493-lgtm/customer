
import streamlit as st
import os
from groq import Groq
from dotenv import load_dotenv

# Load API key
load_dotenv()

api_key = os.getenv("GROQ_API_KEY")

# Check API key
if not api_key:
    st.error("Groq API key not found. Check your .env file.")
    st.stop()

# Initialize Groq
client = Groq(api_key=api_key)

# Page configuration
st.set_page_config(
    page_title="AI Customer Support Chatbot",
    page_icon="🤖",
    layout="centered"
)

# Application title
st.title("🤖 AI Customer Support Chatbot")
st.write("Welcome! How can I help you today?")

# Sidebar
with st.sidebar:
    st.header("Customer Support")
    st.write("Ask me about:")
    st.write("📦 Products")
    st.write("🚚 Delivery")
    st.write("💳 Payments")
    st.write("🔄 Returns")
    st.write("💰 Refunds")

    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()

# System prompt
system_prompt = """
You are a friendly and professional AI Customer
Support Assistant.

Your responsibilities:
1. Answer product-related questions.
2. Explain delivery information.
3. Help with payment-related questions.
4. Explain return and refund policies.
5. Answer general customer queries.

Rules:
- Give clear and simple answers.
- Be polite and professional.
- Never invent order status or payment details.
- Never claim that a refund or return was processed.
- If you do not know something, say so honestly.
"""

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Chat input
user_input = st.chat_input("Ask your question here...")

if user_input:

    # Save user message
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })

    # Display user message
    with st.chat_message("user"):
        st.markdown(user_input)

    # Generate AI response
    with st.chat_message("assistant"):

        with st.spinner("AI is thinking..."):

            try:
                response = client.chat.completions.create(
                    model="openai/gpt-oss-20b",
                    messages=[
                        {
                            "role": "system",
                            "content": system_prompt
                        },
                        *st.session_state.messages
                    ],
                    temperature=0.5,
                    max_tokens=1024
                )

                answer = response.choices[0].message.content

                st.markdown(answer)

                # Save assistant response
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

            except Exception as e:
                st.error(f"Something went wrong: {e}")
