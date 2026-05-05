from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings
from app.ingest import load_structured_data, load_unstructured_data


def build_vector_store():
    docs = load_structured_data() + load_unstructured_data()

    embeddings = OpenAIEmbeddings()

    db = FAISS.from_texts(docs, embeddings)

    db.save_local("faiss_index")