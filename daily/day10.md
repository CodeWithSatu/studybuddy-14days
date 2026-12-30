# Day 10 - Vector Stores and Semantic Search

## Overview

On Day 10 of the 14 Days of AI Agents Challenge, I explored how vector stores help AI applications store and retrieve information based on semantic meaning.

I used Chroma as the vector database for StudyBuddy and implemented semantic search to retrieve relevant information from my learning documents.

## 1. What Is a Vector Store?

A vector store is a database designed to store and search numerical vector representations of data called embeddings.

It allows an application to retrieve information based on meaning rather than relying only on exact keyword matches.

For StudyBuddy, I used Chroma to store document chunks and their embeddings.

## 2. Chroma Vector Database

Chroma is a vector database that supports storing and searching embeddings.

I configured Chroma with:

- Collection Name: studybuddy
- Persistence Directory: ./chroma_db
- Embedding Model: sentence-transformers/all-MiniLM-L6-v2
- Embedding Dimensions: 384

The `persist_directory` setting allows the vector store to retain its data between application runs.

## 3. Building the Vector Index

I implemented the `build_index()` function in:

studybuddy/kb.py

The function:

- Creates a Chroma vector store.
- Uses the existing document chunks.
- Generates embeddings using the Hugging Face embedding model.
- Adds the chunks to Chroma when the collection is empty.
- Skips indexing when documents are already stored.

### Indexing Results

| Experiment | Result |
|---|---:|
| Documents loaded | 9 |
| Chunks indexed | 14 |
| First indexing | Successful |
| Second indexing | Skipped |
| Duplicate indexing | Prevented |

This confirmed that the vector store persists its data and avoids adding the same documents again when the index already exists.

## 4. Semantic Search Experiment

I tested semantic search using five questions related to Artificial Intelligence and Machine Learning.

The retrieved document chunks were inspected manually to check whether they contained information relevant to each question.

### Questions Tested

1. What is Artificial Intelligence?
2. How does Machine Learning learn from data?
3. What is the difference between supervised and unsupervised learning?
4. What is overfitting in Machine Learning?
5. What are the common applications of AI and ML?

### Observations

- Questions 1, 2, 3 and 4 retrieved clearly relevant passages.
- Question 5 retrieved an application-related passage from the PDF, although it did not retrieve the exact passage listing the common applications from the text file.
- This showed that semantic search can retrieve related information, but the most relevant passage is not guaranteed to appear first.

## 5. Comparing Different Values of k

The parameter `k` determines how many document chunks are returned by the retriever.

I compared semantic search using k = 2 and k = 6.

| Parameter | Number of Retrieved Chunks |
|---|---:|
| k = 2 | 2 |
| k = 6 | 6 |

### Observations

**k = 2:**
- Returned two focused chunks.
- Both results came from the AI/ML text file.
- Provided more focused information for the question.

**k = 6:**
- Returned six chunks from both the text file and PDF.
- Provided broader context.
- Also included some passages that were less directly relevant.

This experiment helped me understand the trade-off between focused retrieval and retrieving a wider range of context.

## 6. Similarity Search vs MMR

I compared two retrieval strategies supported by LangChain.

### Similarity Search

Similarity search retrieves the document chunks that are most similar to the query based on their vector representations.

### Maximum Marginal Relevance (MMR)

MMR balances relevance to the query with diversity among the retrieved results.

It attempts to reduce redundancy by selecting results that provide different information while remaining relevant.

### Experiment Observations

For the same question, I compared similarity search and MMR with k = 4.

- The first three retrieved results were the same.
- The fourth result was different.
- MMR selected a different PDF page, but that passage was less relevant to the question.

This demonstrated that MMR can change the selection of retrieved chunks, but greater diversity does not always mean better relevance.

## 7. Project Implementation

Updated:

studybuddy/kb.py

Implemented two additional functions:

### build_index(docs)

- Creates a Chroma vector store.
- Uses the configured embedding model.
- Splits documents into chunks.
- Adds chunks only when the collection is empty.
- Uses a persistent directory to retain the index.

### get_retriever(k=4, search_type="similarity")

- Loads the existing Chroma vector store.
- Creates a LangChain retriever.
- Supports similarity search and MMR.
- Allows the number of retrieved chunks to be controlled using k.

Also updated `.gitignore` to exclude:

chroma_db/

This keeps the locally generated vector database out of the GitHub repository.

## 8. Key Learnings

Through Day 10, I learned:

1. What vector stores are and why they are useful in RAG applications.
2. How Chroma stores document embeddings.
3. How persistent storage retains indexed data.
4. How semantic search retrieves information based on meaning.
5. How the value of k affects the number and relevance of retrieved chunks.
6. The difference between similarity search and MMR.
7. Why retrieved passages should be manually checked for relevance.

## Conclusion

Day 10 helped me understand how document embeddings can be stored and searched using a vector database.

With Chroma indexing and semantic retrieval implemented, StudyBuddy can now retrieve relevant information from its own learning materials, bringing it another step closer to becoming a complete Retrieval-Augmented Generation (RAG) application.