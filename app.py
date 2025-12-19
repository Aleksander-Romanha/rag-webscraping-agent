import streamlit as st
import os
import shutil
from dotenv import load_dotenv

from presentation import scraping, chat
from services.rag import RAGService

load_dotenv()

st.set_page_config(page_title="RAG WebScraping Agent", page_icon="📚", layout="wide")
st.title("📚 RAG WebScraping Agent")

COLLECTIONS_DIR = "data/collections"

def update_session(collection):
    st.session_state.messages = []
    st.session_state.collection = collection
    st.session_state.rag_service = RAGService(st.session_state.collection)

def del_collection(collection):
    if os.path.exists(collection_dir := os.path.join(COLLECTIONS_DIR, collection)):
        shutil.rmtree(collection_dir)

@st.dialog("Delete Confirmation")
def del_confirmation(collection):
    st.warning(f"Please confirm you want to delete all scraped data and vector store for collection \"{collection}\"")
    col1, col2 = st.columns(2)
    with col1:
        if st.button("Cancel", key=f"cancel_del"):
            st.rerun()
    with col2:
        if st.button("Delete", key=f"confirm_del", type='primary'):
            del_collection(collection)
            st.rerun()

def main_page():
    with st.sidebar:
        st.header("Collections")
        mode = st.radio("Mode:", ["Chat", "Scraping"])

        st.divider()
        st.subheader("Available Collections")

        if os.path.exists(COLLECTIONS_DIR):
            collections = [d for d in os.listdir(COLLECTIONS_DIR)
                        if os.path.isdir(os.path.join(COLLECTIONS_DIR, d))]

            for collection in collections:
                col1, col2, col3 = st.columns([2, 1, 1])
                with col1:
                    st.write(f"📁 {collection}")
                with col2:
                    if st.button("Select", key=f"select_{collection}"):
                        update_session(collection)
                        st.rerun()
                with col3:
                    if st.button("Delete", key=f"delete_{collection}", type='primary'):
                        del_confirmation(collection)
    if mode == "Scraping":
        scraping.show()
    else:
        chat.show()

def init():
    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "collection" not in st.session_state:
        st.session_state.collection = None


def main():
    init()
    main_page()

if __name__ == '__main__':
    main()