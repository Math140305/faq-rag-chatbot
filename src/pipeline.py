from src.document_loader import load_documents, split_documents
from src.vector_store import build_vector_store
from src.retriever import create_retriever, retrieve_documents
from src.generator import create_generator, generate_answer
from dotenv import load_dotenv

load_dotenv()

class RAGPipeline:
    def __init__(self, data_dir="data/raw"):
        print("Carregando documentos...")
        docs = load_documents(data_dir)
        chunks = split_documents(docs)
        print(f"{len(chunks)} chunks criados.")

        print("Construindo vector store...")
        self.vectorstore = build_vector_store(chunks)
        self.retriever = create_retriever(self.vectorstore, chunks)

        print("Inicializando LLM...")
        self.llm = create_generator()
        print("Pipeline pronto!")

    def ask(self, question):
        docs = retrieve_documents(self.retriever, question)
        answer = generate_answer(self.llm, question, docs)
        return {
            "answer": answer,
            "sources": [
                {"content": doc.page_content[:200],
                 "source": doc.metadata.get("source", "unknown")}
                for doc in docs
            ]
        }