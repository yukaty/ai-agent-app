import streamlit as st

from demo.agents import create_chat_agent

st.title("Coffee Guide ☕️")

# Create AI agent once when app starts
if "agent" not in st.session_state:
    with st.spinner("AI is searching..."):
        st.session_state["agent"] = create_chat_agent()

if "messages" not in st.session_state:
    st.session_state["messages"] = []

# Display saved conversation history from oldest to newest
for message in st.session_state["messages"]:
    # Display based on role (user or assistant)
    with st.chat_message(message["role"]):
        st.write(message["content"])

user_input = st.chat_input("Ask about coffee...")

if user_input:
    # Display the user message immediately
    with st.chat_message("user"):
        st.write(user_input)

    st.session_state["messages"].append({"role": "user", "content": user_input})

    # Display the AI response
    with st.chat_message("assistant"):
        with st.spinner("AI is searching..."):
            # Pass full history for context-aware responses
            result = st.session_state["agent"].invoke(
                {"messages": st.session_state["messages"]}
            )

            # Extract the AI's final response from result
            ai_content = result["messages"][-1].content

        st.write(ai_content)

    # Save AI response to history
    st.session_state["messages"].append({"role": "assistant", "content": ai_content})
