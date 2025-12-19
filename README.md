# RAG WebScraping Agent

[![Python](https://img.shields.io/badge/Python-3.13+-blue.svg)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.51+-red.svg)](https://streamlit.io/)
[![LangChain](https://img.shields.io/badge/LangChain-1.0+-green.svg)](https://www.langchain.com/)
[![Firecrawl](https://img.shields.io/badge/Firecrawl-4.8+-orange.svg)](https://firecrawl.dev/)
[![OpenAI](https://img.shields.io/badge/OpenAI-GPT--5--nano-black.svg)](https://openai.com/)
[![ChromaDB](https://img.shields.io/badge/ChromaDB-Vector--DB-purple.svg)](https://www.trychroma.com/)

A Retrieval-Augmented Generation (RAG) chatbot agent with integrated web scraping capabilities using a local Firecrawl instance, built for intelligent document analysis and conversational AI interactions.

## 🚀 Features

- **Intelligent Web Scraping**: Automated website crawling and content extraction using local Firecrawl instance
- **Advanced RAG System**: Context-aware conversations powered by vector embeddings and similarity search
- **Modular Architecture**: Clean separation of concerns with dedicated services for scraping, RAG, and UI
- **Vector Database Integration**: Efficient document storage and retrieval using ChromaDB
- **Real-time Chat Interface**: Interactive Streamlit-based UI for seamless user experience
- **Collection Management**: Organized data storage with support for multiple knowledge bases

## 🛠️ Technology Stack

### Core Technologies
- **Python 3.13+**
- **Streamlit**: Reactive web application framework for data science and AI apps

### AI & NLP
- **LangChain**: Comprehensive framework for building LLM applications
- **OpenAI GPT-5-nano**: Language model for conversational AI
- **HuggingFaceEmbeddings**: Pre-trained sentence transformers for text embeddings

### Data & Storage
- **ChromaDB**: High-performance vector database for similarity search
- **Unstructured**: Advanced document processing and parsing
- **Markdown**: Structured text format for scraped content

### Web Scraping
- **Firecrawl (Local)**: Self-hosted web scraping and crawling service
- **Batch Processing**: Efficient handling of multiple web pages simultaneously

## 📋 Prerequisites

- Python 3.13 or higher
- OpenAI API key
- Local Firecrawl instance (cloned and running)
- Docker (for Firecrawl services)

## 🔧 Installation

1. **Clone and setup Firecrawl locally**
   ```bash
   git clone https://github.com/mendableai/firecrawl.git
   cd firecrawl
   # Follow Firecrawl's setup instructions to run it locally
   ```

2. **Clone this repository**
   ```bash
   git clone https://github.com/yourusername/rag-webscraping-agent.git
   cd rag-webscraping-agent
   ```

3. **Install dependencies**

   Using uv (recommended for pyproject.toml):
   ```bash
   uv sync
   ```

   Or using pip with pyproject.toml:
   ```bash
   pip install -e .
   ```

   Or using pip with requirements.txt:
   ```bash
   pip install -r requirements.txt
   ```

4. **Configure environment**
   ```bash
   cp .env.example .env
   # Edit .env with your actual API keys:
   # - OPENAI_API_KEY: Your OpenAI API key
   # - FIRECRAWL_API_URL: Usually http://localhost:3002 for local instance
   # - FIRECRAWL_API_KEY: Your local Firecrawl API key
   ```

5. **Run the application**
   ```bash
   streamlit run app.py
   ```

## 🎯 Usage

### Web Scraping Mode
1. Navigate to the scraping interface
2. Enter target website URL and specify collection name
3. Initiate scraping process and monitor progress

### Chat Mode
1. Select desired data collection
2. Engage in natural language conversations
3. Receive contextually relevant responses based on scraped content

## 📁 Project Structure

```
├── presentation/          # UI components (Streamlit)
│   ├── chat.py           # Chat interface for RAG conversations
│   └── scraping.py       # Web scraping UI controls
├── services/             # Business logic layer
│   ├── rag.py           # RAG implementation
│   └── scraping.py      # Web scraping service
├── data/collections/    # Vector stores and documents (ignored in Git)
└── app.py               # Main application entry point
```

## 🔍 Key Components

### RAG Service
Implements advanced retrieval-augmented generation using document chunking, vector embeddings via HuggingFaceEmbeddings, ChromaDB for persistent storage, and OpenAI integration for conversational responses.

### Scraping Service
Handles comprehensive web data extraction with website mapping, batch scraping via local Firecrawl instance, content processing, and error handling.

### Presentation Layer
Provides intuitive user interfaces with responsive Streamlit components, real-time progress indicators, and collection management controls.
