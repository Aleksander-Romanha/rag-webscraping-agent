import streamlit as st
import os
from services.scraping import ScrapingService
from services.rag import RAGService
from pathvalidate import sanitize_filename
from app import main_page

def show():
    st.header("🔍 Web Scraping")

    scraper = ScrapingService()

    with st.form('scraping_form'):
        url = st.text_input("Site URL:", placeholder="https://example.com")
        collection_name = st.text_input("Collection Name:", placeholder="my-collection")
        submitted = st.form_submit_button("Run Scraping")

        if submitted and url and collection_name:
            with st.spinner("Extracting content..."):
                collection_name = collection_name.replace(' ', '_')
                collection_name = sanitize_filename(collection_name)
                result = scraper.scrape_website(url, collection_name)

                if result["success"]:
                    st.success(f"✅ {result['files']} files saved!")
                else:
                    st.error(f"❌ Error: {result['error']}")
            with st.spinner("Creating vector store..."):
                result = RAGService.load_collection(collection_name)

                if result["success"]:
                    st.success(f"✅ Vector store created!")
                else:
                    st.error(f"❌ Failed to create vector store: {result['error']}")

