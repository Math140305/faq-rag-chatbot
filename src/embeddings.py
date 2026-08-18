from langchain_community.embeddings import HuggingFaceEmbeddings

def create_embeddings():
    return HuggingFaceEmbeddings(
        model_name="paraphrase-multilingual-MiniLM-L12-v2",
        model_kwargs={"device": "cpu"}
    )