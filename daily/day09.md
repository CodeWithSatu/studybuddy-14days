
# Day 09 - Text Splitting and Embeddings

## Overview

On Day 9 of the 14 Days of AI Agents Challenge, I explored how documents can be split into smaller chunks and converted into numerical representations called embeddings.

These techniques are important for building a Retrieval-Augmented Generation (RAG) system, where an AI application retrieves relevant information from documents before generating an answer.

## 1. Why Document Chunking?

Document chunking divides large documents into smaller pieces of text.

It is useful because:
- Smaller chunks are easier to search.
- Relevant information can be retrieved more precisely.
- Smaller text sections fit more easily into an LLM's context window.
- It helps reduce unnecessary information in prompts.

## 2. RecursiveCharacterTextSplitter

I used LangChain's RecursiveCharacterTextSplitter to divide documents into smaller chunks.

It attempts to split text using natural boundaries, such as:
- Paragraphs
- Lines
- Sentences
- Words
- Individual characters when necessary

Two important parameters:

- chunk_size: Maximum target size of each chunk.
- chunk_overlap: Number of characters shared between consecutive chunks.

## 3. Chunking Experiment

I tested three different chunk sizes using my StudyBuddy documents.

Chunk overlap was kept at 200 characters.

| Chunk Size | Total Chunks |
|---|---:|
| 300 | 78 |
| 1000 | 14 |
| 2000 | 9 |

### Observations

**300 characters:**
- Generated 78 chunks.
- Created smaller text sections.
- Provided less surrounding context in each chunk.

**1000 characters:**
- Generated 14 chunks.
- Maintained a balance between context and chunk size.
- Made the document collection easier to manage.

**2000 characters:**
- Generated 9 chunks.
- Preserved larger sections of information.
- Could include more unrelated information during retrieval.

The splitter attempts to preserve natural text boundaries, although sentence boundaries are not guaranteed in every chunk.

### Selected Configuration

I selected:

- Chunk Size: 1000
- Chunk Overlap: 200

Reason:

This configuration provides a reasonable balance between context, retrieval precision and the total number of chunks.

## 4. What Are Embeddings?

Embeddings are numerical representations of text that capture semantic meaning.

They convert sentences or documents into lists of numbers called vectors.

Texts with similar meanings generally have more similar vector representations.

For this experiment, I used the Hugging Face model:

sentence-transformers/all-MiniLM-L6-v2

The model generates 384-dimensional embeddings.

## 5. Cosine Similarity

Cosine similarity measures how similar two numerical vectors are by comparing the angle between them.

Formula:

cosine similarity = (A . B) / (||A|| * ||B||)

Where:
- A and B are embedding vectors.
- A . B represents their dot product.
- ||A|| and ||B|| represent their vector magnitudes.

A higher score generally indicates greater semantic similarity.

## 6. Embedding Experiment

I created six sentences:
- Three related to Artificial Intelligence and Machine Learning.
- Three unrelated sentences about baking, football and transportation.

I generated embeddings for all six sentences and calculated cosine similarity for every unique pair.

Total comparisons: 15

### Similarity Scores

| Sentence Pair | Similarity Score |
|---|---:|
| 1 - 2 | 0.6839 |
| 1 - 3 | 0.3299 |
| 1 - 4 | 0.0963 |
| 1 - 5 | 0.0522 |
| 1 - 6 | 0.0739 |
| 2 - 3 | 0.3554 |
| 2 - 4 | 0.0626 |
| 2 - 5 | 0.1263 |
| 2 - 6 | 0.1281 |
| 3 - 4 | 0.0267 |
| 3 - 5 | 0.0934 |
| 3 - 6 | 0.4888 |
| 4 - 5 | -0.0028 |
| 4 - 6 | 0.0558 |
| 5 - 6 | 0.0925 |

### Interesting Observation

The highest similarity score was 0.6839 between:

"Machine learning enables computers to learn patterns from data."

"AI systems use machine learning models to make predictions."

This was expected because both sentences discuss AI and Machine Learning.

A surprising result was the similarity score of 0.4888 between:

"Supervised learning trains models using labelled datasets."

"Trains transport passengers between different cities."

Although these sentences have unrelated meanings, the embedding model assigned them a relatively high similarity score.

This showed me that embeddings are not perfect and similarity scores should be interpreted carefully.

## 7. Project Implementation

Created:

studybuddy/kb.py

Implemented two functions:

### split_docs(docs)

- Uses RecursiveCharacterTextSplitter.
- Splits loaded documents into smaller chunks.
- Uses a chunk size of 1000 and overlap of 200.

### get_embeddings()

- Loads the Hugging Face embedding model.
- Uses sentence-transformers/all-MiniLM-L6-v2.
- Generates 384-dimensional numerical vectors.

## 8. Testing and Verification

Successfully tested the implementation.

Results:

- Documents loaded: 9
- Total chunks created: 14
- Embedding dimensions: 384
- Document splitting: Successful
- Embedding generation: Successful

## 9. Key Learnings

Through Day 9, I learned:

1. Why large documents need to be divided into smaller chunks.
2. How RecursiveCharacterTextSplitter works.
3. How chunk size and overlap affect document splitting.
4. How embeddings represent the meaning of text numerically.
5. How Hugging Face provides free local embedding models.
6. How cosine similarity helps compare the semantic similarity of sentences.

## Conclusion

Day 9 helped me understand two important building blocks of a RAG application: document chunking and embeddings.

With document splitting and embedding generation implemented, StudyBuddy is one step closer to retrieving relevant information from its own learning materials.
