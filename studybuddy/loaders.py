
from pathlib import Path

from langchain_community.document_loaders import (
    PyPDFLoader,
    TextLoader
)


def load_all(folder="data"):
    """
    Load all PDF and text files from the given folder.

    Returns a list of LangChain Document objects.
    """

    folder_path = Path(folder)

    if not folder_path.exists():
        raise FileNotFoundError(
            f"Data folder not found: {folder_path}"
        )

    documents = []

    # Find all PDF and TXT files
    files = sorted(
        file for file in folder_path.rglob("*")
        if file.is_file() and file.suffix.lower() in [".pdf", ".txt"]
    )

    # Load each file
    for file in files:

        if file.suffix.lower() == ".pdf":
            loader = PyPDFLoader(str(file))
            loaded_docs = loader.load()

        elif file.suffix.lower() == ".txt":
            loader = TextLoader(
                str(file),
                encoding="utf-8"
            )
            loaded_docs = loader.load()

        documents.extend(loaded_docs)

    return documents
