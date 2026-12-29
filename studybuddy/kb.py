
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings


# Configuration for document chunking
CHUNK_SIZE = 1000
CHUNK_OVERLAP = 200

# Hugging Face embedding model
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"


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
