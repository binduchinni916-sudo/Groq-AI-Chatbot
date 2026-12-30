
import streamlit as st
import os
from groq import Groq
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

API_KEY = os.getenv("GROQ_API_KEY")

# Streamlit page configuration
st.set_page_config(
    page_title="Groq AI Chatbot",
    page_icon="🤖",
    layout="centered"
)

# Custom CSS
st.markdown("""
<style>
.stApp {
    background-color: #0e1117;
}

h1 {
    text-align: center;
    color: #00d4ff;
}

.stChatMessage {
    border-radius: 12px;
}

</style>
""", unsafe_allow_html=True)

# Check API key
if not API_KEY:
    st.error("Groq API key not found. Check your .env file.")
    st.stop()

# Initialize Groq client
client = Groq(api_key=API_KEY)

# Header
st.title("🤖 Groq AI Chatbot")
st.caption("Powered by Groq | GPT OSS 120B")

st.divider()

# Initialize conversation history
if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "system",
            "content": "You are a helpful, friendly AI assistant. "
                       "Give clear, accurate and useful answers."
        }
    ]

# Sidebar settings
with st.sidebar:
    st.title("⚙️ Settings")

    st.success("Groq API Connected")

    st.write("**Model:** GPT OSS 120B")
    st.write("**Provider:** Groq")

    st.divider()

    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = [
            {
                "role": "system",
                "content": "You are a helpful, friendly AI assistant. "
                           "Give clear, accurate and useful answers."
            }
        ]
        st.rerun()

    st.caption("Built using Python and Streamlit")

# Display chat history
for message in st.session_state.messages:
    if message["role"] == "system":
        continue

    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User input
prompt = st.chat_input("💬 Ask me anything...")

if prompt:

    # Display user message
    with st.chat_message("user"):
        st.markdown(prompt)

    # Save user message
    st.session_state.messages.append({
        "role": "user",
        "content": prompt
    })

    # Generate assistant response
    with st.chat_message("assistant"):

        try:
            with st.spinner("🤔 Thinking..."):

                response = client.chat.completions.create(
                    model="openai/gpt-oss-120b",
                    messages=st.session_state.messages,
                    max_completion_tokens=2048,
                    reasoning_effort="medium"
                )

                answer = response.choices[0].message.content

                if not answer:
                    answer = "Sorry, I couldn't generate a response."

                st.markdown(answer)

                # Save assistant response
                st.session_state.messages.append({
                    "role": "assistant",
                    "content": answer
                })

        except Exception as e:
            st.error(f"Groq API Error: {str(e)}")

            # Remove failed user message
            st.session_state.messages.pop()

