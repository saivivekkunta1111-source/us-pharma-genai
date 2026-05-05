from dotenv import load_dotenv

from langchain_community.vectorstores import FAISS
from langchain_openai import OpenAIEmbeddings, ChatOpenAI

load_dotenv()


def ask_question(question):
    embeddings = OpenAIEmbeddings()

    db = FAISS.load_local(
        "faiss_index",
        embeddings,
        allow_dangerous_deserialization=True
    )

    docs = db.similarity_search(question, k=5)

    context = "\n".join([d.page_content for d in docs])

    prompt = f"""
You are a pharma commercial analytics assistant.

Use only the provided context.

Context:
{context}

Question:
{question}
"""

    llm = ChatOpenAI(model="gpt-4o-mini")

    response = llm.invoke(prompt)

    return response.content