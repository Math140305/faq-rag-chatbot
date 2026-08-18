from langchain_community.retrievers import BM25Retriever
from langchain_core.documents import Document
import unicodedata

def remove_accents(text):
    nfkd = unicodedata.normalize('NFKD', text)
    return ''.join([c for c in nfkd if not unicodedata.combining(c)])

def create_retriever(vectorstore, chunks, k=10):
    normalized_chunks = []
    for chunk in chunks:
        new_chunk = Document(
            page_content=remove_accents(chunk.page_content.lower()),
            metadata={**chunk.metadata, "original_content": chunk.page_content}
        )
        normalized_chunks.append(new_chunk)
    
    bm25 = BM25Retriever.from_documents(normalized_chunks)
    bm25.k = 15
    
    chroma = vectorstore.as_retriever(
        search_type="mmr",
        search_kwargs={"k": 10, "fetch_k": 30}
    )
    
    return {"bm25": bm25, "chroma": chroma}

def retrieve_documents(retriever, question):
    normalized_question = remove_accents(question.lower())
    bm25_docs = retriever["bm25"].invoke(normalized_question)
    
    restored_docs = []
    for doc in bm25_docs:
        original = doc.metadata.get("original_content", doc.page_content)
        clean_meta = {k: v for k, v in doc.metadata.items() if k != "original_content"}
        restored_docs.append(Document(page_content=original, metadata=clean_meta))
    
    chroma_docs = retriever["chroma"].invoke(question)
    
    seen = set()
    unique_docs = []
    
    for i in range(max(len(restored_docs), len(chroma_docs))):
        if i < len(restored_docs):
            h = hash(restored_docs[i].page_content)
            if h not in seen:
                seen.add(h)
                unique_docs.append(restored_docs[i])
        if i < len(chroma_docs):
            h = hash(chroma_docs[i].page_content)
            if h not in seen:
                seen.add(h)
                unique_docs.append(chroma_docs[i])
    
    return unique_docs