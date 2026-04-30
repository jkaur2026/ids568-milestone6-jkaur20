# RAG Pipeline Diagram

Exercise Documents (doc1.txt - doc10.txt)
        |
        v
Document Loader
(loads all text files from the docs folder)
        |
        v
Chunking Step
(splits documents into chunks for processing)
        |
        v
Embedding Model
(converts text into vector embeddings)
        |
        v
Vector Store (ChromaDB)
(stores embeddings for similarity search)
        |
        v
User Query
        |
        v
Query Embedding
(converts the query into a vector)
        |
        v
Retriever
(finds the most relevant document chunks)
        |
        v
Retrieved Context
(top matching chunks passed to the model)
        |
        v
Generator Model (Mistral via Ollama)
        |
        v
Final Answer
(generated based on retrieved context)
