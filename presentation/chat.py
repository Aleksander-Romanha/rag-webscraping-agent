import streamlit as st
from services.rag import RAGService

def show():
    st.header("💬 Chat with Documentation")

    if "collection" not in st.session_state or not st.session_state.collection:
        st.warning("Select an available collecction or create one in the Scraping section")
        return

    st.success(f"📁 Active Collection: {st.session_state.collection}")
    if "rag_service" not in st.session_state:
        st.session_state.rag_service = RAGService(st.session_state.collection)

    for message in st.session_state.messages:
        with st.chat_message(message['role']):
            st.markdown(message['content'])

    if prompt := st.chat_input("Ask something about the documentation:"):
        new_message = {'role': 'user', 'content': prompt}
        chat = st.chat_message(new_message['role'])
        chat.markdown(new_message['content'])
        st.session_state.messages.append(new_message)

        with st.chat_message('assistant'):
            with st.spinner("Thinking..."):
                response = st.session_state.rag_service.ask_question(prompt, debug=True)
                st.markdown(response)
        new_message = {'role': 'user', 'content': response}
        st.session_state.messages.append({'role': 'assistant', 'content': response})