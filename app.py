import streamlit as st
from rag import build_vector_store, get_answer

st.set_page_config(page_title="Khyber Tuition Academy", page_icon=":speech_balloon:")

# --- Simple access gate ---
# Set APP_PASSWORD in Streamlit Cloud "Secrets" (not in .env, not in code).
# This keeps random visitors from burning through your free API quota.
def check_password():
    def password_entered():
        if st.session_state.get("password_input") == st.secrets.get("APP_PASSWORD", ""):
            st.session_state.authenticated = True
            del st.session_state["password_input"]
        else:
            st.session_state.authenticated = False

    if st.session_state.get("authenticated"):
        return True

    st.title("Khyber Tuition Academy")
    st.text_input(
        "Enter access code to continue",
        type="password",
        on_change=password_entered,
        key="password_input",
    )
    if st.session_state.get("authenticated") is False:
        st.error("Incorrect access code")
    return False

if not check_password():
    st.stop()

st.title("Khyber Tuition Academy")
st.caption("Ask a question about our courses, fees, or services. Answers are based only on our internal data.")

# Build the vector store once per session (data loads once, not on every question)
if "vector_store" not in st.session_state:
    with st.spinner("Loading company data..."):
        st.session_state.vector_store = build_vector_store()

# Keep chat history across reruns
if "messages" not in st.session_state:
    st.session_state.messages = []

# Replay previous messages
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# New user input
user_question = st.chat_input("Ask a question...")

if user_question:
    st.session_state.messages.append({"role": "user", "content": user_question})
    with st.chat_message("user"):
        st.markdown(user_question)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            try:
                answer = get_answer(st.session_state.vector_store, user_question)
            except Exception as e:
                error_text = str(e).lower()
                if "quota" in error_text or "rate" in error_text or "429" in error_text:
                    answer = (
                        "This chatbot has hit its free-tier usage limit for now. "
                        "Please try again in a minute."
                    )
                else:
                    answer = "Something went wrong answering that. Please try again."
            st.markdown(answer)

    st.session_state.messages.append({"role": "assistant", "content": answer})