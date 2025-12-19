import os
import shutil
from langchain_community.document_loaders import DirectoryLoader, UnstructuredMarkdownLoader
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langgraph.checkpoint.memory import InMemorySaver
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import ChatOpenAI
from langchain.tools import tool
from langchain.agents import create_agent


class RAGService:
    def __init__(self, collection_name):
        self.collection_name = collection_name
        self.collection_path = f"data/collections/{self.collection_name}"
        self.vector_store_path = os.path.join(self.collection_path, "vector_store")

        self.llm = ChatOpenAI(
            api_key=os.getenv("OPENAI_API_KEY"),
            model="gpt-5-nano"
        )

        self.embeddings = HuggingFaceEmbeddings(
            model_name="all-MiniLM-L6-v2"
        )

        if os.path.exists(self.vector_store_path):
            self.vector_store = Chroma(
                collection_name=collection_name,
                embedding_function=self.embeddings,
                persist_directory=self.vector_store_path,
            )
        else:
            print(f"No vector store available for {self.collection_name}")
            return None

        @tool
        def retrieve_context(query: str):
            """Retrieve information from documents loaded in a vector store to help answer a query."""
            retrieved_docs = self.vector_store.similarity_search(query, k=5)
            serialized = "\n\n".join(
                (f"Source: {doc.metadata}\nContent: {doc.page_content}")
                for doc in retrieved_docs
            )
            return serialized

        prompt = f"""You have access to a tool capable of retrieving relevant context from the document collection: {self.collection_name}.

When answering user queries:

1. Use the retrieval tool **when the question requires information that is likely contained in the documents**.
   - If the answer can be provided using general knowledge or reasoning, do NOT call the tool.
   - If the question depends on document-specific details, then call the tool to gather helpful context.
2. If the retrieved context does not contain the answer, say “I dont know” — do not fabricate information.
3. Never invent details about the documents. If the information appears to be document-dependent, retrieve it.
4. Provide answers in clear, human-readable language.
5. Use Markdown to improve readability (e.g., headers, bullet points, code blocks, tables).
6. If useful, include short summaries or structured explanations.

Your goal is to give accurate, concise, and well-formatted answers while using retrieval when it adds value.
"""

        self.agent = create_agent(
            model=self.llm,
            system_prompt=prompt,
            tools=[retrieve_context],
            checkpointer=InMemorySaver()
        )

    @staticmethod
    def load_collection(collection_name):
        collection_path = f"data/collections/{collection_name}"
        vector_store_path = os.path.join(collection_path, "vector_store")
        try:
            loader = DirectoryLoader(
                path=collection_path,
                glob="**/*.md",
                loader_cls=UnstructuredMarkdownLoader,
                loader_kwargs={'encoding': 'utf-8'}
            )

            documents = loader.load()

            text_splitter = RecursiveCharacterTextSplitter(
                chunk_size = 1000,
                chunk_overlap = 200
            )
            texts = text_splitter.split_documents(documents)

            embeddings = HuggingFaceEmbeddings(
                model_name="all-MiniLM-L6-v2"
                )

            Chroma.from_documents(
                documents=texts,
                collection_name=collection_name,
                embedding=embeddings,
                persist_directory=vector_store_path,
            )

            return {'success': True}
        except Exception as e:
            if os.path.exists(vector_store_path):
                shutil.rmtree(vector_store_path)
            print(f"Error loading collection: {e}")
            return {'success': False, 'error': e}

    def ask_question(self, question, debug=False):
        try:
            config = {"configurable": {"thread_id": self.collection_name}}
            if debug:
                for step in self.agent.stream({"messages": [{"role": "user", "content": question}]},
                                              config=config, stream_mode='values'):
                    step["messages"][-1].pretty_print()
                return step["messages"][-1].content
            else:
                result = self.agent.invoke({"messages": [{"role": "user", "content": question}]}, config=config)
                return result["messages"][-1].content
        except Exception as e:
            return f"Error processing question: {str(e)}"