import os
from langchain_community.vectorstores import FAISS
from langchain_community.document_loaders import TextLoader, PyPDFLoader
from langchain_community.embeddings import OpenAIEmbeddings


DATA_PATH = "data/legal_docs"
FAISS_PATH = "faiss_index"


def load_documents():
    documents = []

    for file in os.listdir(DATA_PATH):
        file_path = os.path.join(DATA_PATH, file)

        if file.endswith(".txt"):
            loader = TextLoader(file_path, encoding="utf-8")
            documents.extend(loader.load())

        elif file.endswith(".pdf"):
            loader = PyPDFLoader(file_path)
            documents.extend(loader.load())

    return documents


def split_documents(documents):
    splitter = CharacterTextSplitter(
        chunk_size=500,
        chunk_overlap=50
    )

    return splitter.split_documents(documents)


def create_vector_store():
    print("📄 Loading documents...")
    docs = load_documents()

    print("✂️ Splitting documents...")
    split_docs = split_documents(docs)

    print("🧠 Creating embeddings...")
    embeddings = OpenAIEmbeddings(
        openai_api_key=os.getenv("OPENAI_API_KEY")
    )

    print("📦 Creating FAISS index...")
    db = FAISS.from_documents(split_docs, embeddings)

    print("💾 Saving FAISS index...")
    db.save_local(FAISS_PATH)

    print("✅ Vector store created successfully!")


if __name__ == "__main__":
    create_vector_store()