"""Document loading, chunking & ChromaDB indexing."""
import os
from langchain_community.document_loaders import DirectoryLoader, PyPDFLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_chroma import Chroma
from src.config import settings

def ingest_documents() -> Chroma:
    if not os.path.exists(settings.data_dir):
        os.makedirs(settings.data_dir)
        print(f"Created {settings.data_dir}. Add PDF or TXT files and re-run.")
        return None

    # Load PDFs and TXT files
    pdf_loader = DirectoryLoader(settings.data_dir, glob="**/*.pdf", loader_cls=PyPDFLoader)
    txt_loader = DirectoryLoader(settings.data_dir, glob="**/*.txt", loader_cls=TextLoader)
    
    docs = pdf_loader.load() + txt_loader.load()
    if not docs:
        print("No documents found to ingest.")
        return None

    # Split into semantic chunks
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=1000,
        chunk_overlap=150,
        separators=["\n\n", "\n", ".", " ", ""]
    )
    chunks = text_splitter.split_documents(docs)

    # Embed and persist to ChromaDB
    embeddings = GoogleGenerativeAIEmbeddings(
    model=settings.embedding_model,
    google_api_key=settings.google_api_key,
)
    vectorstore = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=settings.chroma_persist_dir
    )
    print(f"Successfully ingested {len(chunks)} chunks into {settings.chroma_persist_dir}.")
    return vectorstore

if __name__ == "__main__":
    ingest_documents()