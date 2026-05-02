from langchain_community.vectorstores import FAISS
from langchain_community.embeddings import OpenAIEmbeddings
import os

# Load once (global)
def load_vector_db():
    embeddings = OpenAIEmbeddings(
        openai_api_key=os.getenv("OPENAI_API_KEY")
    )

    try:
        db = FAISS.load_local(
            "faiss_index",
            embeddings,
            allow_dangerous_deserialization=True
        )
        return db
    except Exception as e:
        print(f"Error loading FAISS index: {e}")
        return None


# Load DB globally (IMPORTANT for performance)
db = load_vector_db()


def retrieve_context(query):
    if db is None:
        return "Vector DB not loaded."

    docs = db.similarity_search(query, k=3)

    return "\n".join([doc.page_content for doc in docs])