
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma

# Configuration for document chunking
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200

# Hugging Face embedding model
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

# Chroma database configuration
COLLECTION_NAME = "studybuddy"
PERSIST_DIRECTORY = "./chroma_db"


def split_docs(docs):
    """
    Split documents into smaller chunks
    for efficient information retrieval.
    """
    splitter = RecursiveCharacterTextSplitter(
        chunk_size=CHUNK_SIZE,
        chunk_overlap=CHUNK_OVERLAP
    )

    chunks = splitter.split_documents(docs)
    return chunks


def get_embeddings():
    """
    Load the Hugging Face embedding model
    to convert text into numerical vectors.
    """
    embeddings = HuggingFaceEmbeddings(
        model_name=EMBEDDING_MODEL
    )

    return embeddings


def build_index(docs):
    """
    Create a Chroma vector store.
    Add documents only when the store is empty.
    """

    store = Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=get_embeddings(),
        persist_directory=PERSIST_DIRECTORY
    )

    # Check whether the vector store is empty
    if not store.get(limit=1)["ids"]:

        chunks = split_docs(docs)

        store.add_documents(chunks)

        print(f"Added {len(chunks)} chunks to Chroma.")

    else:
        print("Chroma index already exists. Skipping indexing.")

    return store


def get_retriever(k=4, search_type="similarity"):
    """
    Return a retriever for searching relevant document chunks.
    Supports similarity search and MMR.
    """

    store = Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=get_embeddings(),
        persist_directory=PERSIST_DIRECTORY
    )

    retriever = store.as_retriever(
        search_type=search_type,
        search_kwargs={"k": k}
    )

    return retriever
