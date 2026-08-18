from langchain_community.vectorstores import Chroma
from src.embeddings import create_embeddings

def build_vector_store(chunks, persist_dir="data/chroma"):
    embeddings = create_embeddings()
    vectorstore = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory=persist_dir
    )
    return vectorstore