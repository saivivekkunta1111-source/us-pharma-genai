from dotenv import load_dotenv
from app.vector_store import build_vector_store

load_dotenv()

build_vector_store()

print("FAISS index created successfully")