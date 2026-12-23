
import streamlit as st
import os
from groq import Groq
from dotenv import load_dotenv

load_dotenv()

# Page configuration
st.set_page_config(
    page_title="AI Customer Support",
    page_icon="🎧",
    layout="centered"
)

# Initialize Groq
api_key = os.getenv("GROQ_API_KEY")

if not api_key:
    st.error("Groq API key not found. Please check your .env file.")
    st.stop()

client = Groq(api_key=api_key)

# System prompt
SYSTEM_PROMPT = """
You are a professional AI Customer Support Assistant.

Your responsibility is to help customers with:

1. Order status
2. Delivery information
3. Returns and exchanges
4. Refund policies
5. Product information
6. Payment issues
7. General customer support

Instructions:

- Be polite, friendly and professional.
- Give simple and understandable answers.
- Keep responses short and helpful.
- Ask for an order ID when necessary.
- Never invent order status, tracking details,
  refund confirmations or company policies.
- If you do not have access to actual order
  information, clearly explain that.
- If a problem requires human assistance,
  recommend contacting customer support.
- Do not ask customers for passwords,
  OTPs or complete card details.
"""

# UI design
st.title("🎧 AI Customer Support Assistant")

st.write(
    "Welcome! I am your AI support assistant. "
    "How can I help you today?"
)

st.divider()

# Initialize chat history
if "messages" not in st.session_state:
    st.session_state.messages = []

# Sidebar
with st.sidebar:
    st.header("Customer Support")

    st.write("I can help you with:")

    st.write("📦 Order Status")
    st.write("🚚 Delivery Information")
    st.write("🔄 Returns")
    st.write("💰 Refunds")
    st.write("🛍️ Product Information")
    st.write("💳 Payment Issues")

    if st.button("Clear Chat"):
        st.session_state.messages = []
        st.rerun()

# Display previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# Customer input
user_input = st.chat_input("Ask your question here...")

if user_input:

    # Display user message
    st.session_state.messages.append(
        {"role": "user", "content": user_input}
    )

    with st.chat_message("user"):
        st.markdown(user_input)

    # Generate AI response
    with st.chat_message("assistant"):

        with st.spinner("Finding the best answer..."):

            try:
                response = client.chat.completions.create(
                  model="openai/gpt-oss-120b",
                    messages=[
                        {
                            "role": "system",
                            "content": SYSTEM_PROMPT
                        }
                    ] + st.session_state.messages,
                    temperature=0.5,
                    max_tokens=500
                )

                answer = response.choices[0].message.content

                st.markdown(answer)

                st.session_state.messages.append(
                    {
                        "role": "assistant",
                        "content": answer
                    }
                )

            except Exception as e:
                st.error(f"Something went wrong: {e}")
