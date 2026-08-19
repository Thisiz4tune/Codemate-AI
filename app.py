import streamlit as st

from assistant import get_response


# -----------------------------
# Page configuration
# -----------------------------

st.set_page_config(
    page_title="CodeMate AI",
    page_icon="💻",
    layout="wide"
)


# -----------------------------
# Custom CSS
# -----------------------------

st.markdown(
    """
    <style>

    .main-title {
        font-size: 42px;
        font-weight: bold;
        margin-bottom: 5px;
    }

    .subtitle {
        color: #888888;
        margin-bottom: 25px;
    }

    .code-box {
        border-radius: 10px;
    }

    </style>
    """,
    unsafe_allow_html=True
)


# -----------------------------
# Header
# -----------------------------

st.markdown(
    '<div class="main-title">💻 CodeMate AI</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">'
    'Local AI Coding Assistant powered by Ollama'
    '</div>',
    unsafe_allow_html=True
)


# -----------------------------
# Sidebar
# -----------------------------

with st.sidebar:

    st.header("⚙️ Settings")

    st.write("### Model")

    st.code("llama3.2:3b")

    st.divider()

    st.write("### Features")

    st.write("💬 Coding Chat")
    st.write("🐛 Debugging")
    st.write("🔧 Code Fixing")
    st.write("📖 Code Explanation")
    st.write("♻️ Refactoring")
    st.write("🧪 Test Generation")

    st.divider()

    if st.button("🗑️ Clear Chat", use_container_width=True):

        st.session_state.messages = []

        st.rerun()

    st.divider()

    st.caption("Running locally with Ollama")
    st.caption("No API key required")


# -----------------------------
# Initialize chat history
# -----------------------------

if "messages" not in st.session_state:

    st.session_state.messages = []


# -----------------------------
# Display previous messages
# -----------------------------

for message in st.session_state.messages:

    with st.chat_message(message["role"]):

        st.markdown(message["content"])


# -----------------------------
# Chat input
# -----------------------------

prompt = st.chat_input(
    "Ask me to write, debug, explain or improve code..."
)


if prompt:

    # Display user message
    with st.chat_message("user"):

        st.markdown(prompt)

    # Save user message
    st.session_state.messages.append(
        {
            "role": "user",
            "content": prompt
        }
    )

    # Generate AI response
    with st.chat_message("assistant"):

        with st.spinner("Thinking..."):

            try:

                response = get_response(
                    st.session_state.messages
                )

                st.markdown(response)

            except Exception as error:

                response = (
                    "❌ I could not connect to Ollama.\n\n"
                    f"Error: `{error}`"
                )

                st.error(response)

    # Save assistant response
    st.session_state.messages.append(
        {
            "role": "assistant",
            "content": response
        }
    )