import streamlit as st
import ollama

# Login system
if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if not st.session_state.logged_in:
    st.title("🔐 Login to Chatbot")
    username = st.text_input("Username")
    password = st.text_input("Password", type="password")
    if st.button("Login"):
        if username == "admin" and password == "1234":
            st.session_state.logged_in = True
            st.success("Login successful! 🎉")
        else:
            st.error("Invalid username or password")
    st.stop()

# Chat UI
st.title("💬 Chatbot ")

if "history" not in st.session_state:
    st.session_state.history = []

# Sidebar history
with st.sidebar:
    st.subheader("📜 Chat History")
    for q, a in st.session_state.history:
        st.markdown(f"**You:** {q}\n\n🤖 **Bot:** {a}\n---")
    if st.button("🗑️ Clear History"):
        st.session_state.history = []

# Main input
question = st.text_input("Enter your question:")

if st.button("Get Answer"):
    if question.strip():
        response = ollama.chat(model="llama3.2:1b", messages=[{"role": "user", "content": question}])
        answer = response["message"]["content"]
        st.session_state.history.append((question, answer))
        st.write("### Answer:")
        st.write(answer)
    else:
        st.warning("⚠️ Please enter a question.")
