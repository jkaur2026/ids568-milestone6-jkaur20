from pathlib import Path
from sentence_transformers import SentenceTransformer
from sklearn.neighbors import NearestNeighbors
import ollama

documents = []
documents_folder = Path("docs")

for file_path in documents_folder.glob("*.txt"):
    text = file_path.read_text(encoding="utf-8").strip()
    if text:
        documents.append({
            "source": file_path.name,
            "text": text
        })

print("Loaded documents:", len(documents))


def split_into_chunks(text, chunk_size=1000, overlap=200):
    chunks = []
    start = 0

    while start < len(text):
        end = start + chunk_size
        chunk_text = text[start:end]
        if chunk_text.strip():
            chunks.append(chunk_text)
        start += chunk_size - overlap

    return chunks


document_chunks = []

for document in documents:
    chunks = split_into_chunks(document["text"])

    for chunk_number, chunk_text in enumerate(chunks):
        document_chunks.append({
            "source": document["source"],
            "chunk_id": chunk_number,
            "text": chunk_text
        })

print("Total chunks:", len(document_chunks))


embedding_model = SentenceTransformer("all-MiniLM-L6-v2")

chunk_text_list = [chunk["text"] for chunk in document_chunks]
chunk_embeddings = embedding_model.encode(chunk_text_list)

print("Embeddings created:", len(chunk_embeddings))


vector_index = NearestNeighbors(n_neighbors=3, metric="cosine")
vector_index.fit(chunk_embeddings)

print("Vector index size:", len(chunk_embeddings))


def retrieve_chunks(query, k=3):
    query_embedding = embedding_model.encode([query])

    distances, indices = vector_index.kneighbors(query_embedding, n_neighbors=k)

    retrieved_results = []

    for rank, chunk_index in enumerate(indices[0], start=1):
        retrieved_results.append({
            "rank": rank,
            "source": document_chunks[chunk_index]["source"],
            "chunk_id": document_chunks[chunk_index]["chunk_id"],
            "text": document_chunks[chunk_index]["text"],
            "distance": float(distances[0][rank - 1])
        })

    return retrieved_results


def generate_response(query, k=3):
    retrieved_results = retrieve_chunks(query, k=k)

    context = "\n\n".join([
        f"[Source: {result['source']} | Chunk {result['chunk_id']}]\n{result['text']}"
        for result in retrieved_results
    ])

    prompt = f"""
Use only the context below to answer the question.
If the answer is not in the context, say: "Insufficient information in the provided documents."

Context:
{context}

Question:
{query}
"""

    response = ollama.chat(
        model="mistral",
        messages=[{"role": "user", "content": prompt}]
    )

    return {
        "query": query,
        "retrieved_results": retrieved_results,
        "answer": response["message"]["content"]
    }


if __name__ == "__main__":
    user_query = input("Enter query: ")
    output = generate_response(user_query, k=3)

    print("\nTOP RETRIEVED CHUNKS:")
    for result in output["retrieved_results"]:
        print(f"\nRank: {result['rank']}")
        print(f"Source: {result['source']}")
        print(f"Chunk ID: {result['chunk_id']}")
        print(f"Distance: {result['distance']}")
        print(result["text"][:300])

    print("\nFINAL ANSWER:\n")
    print(output["answer"])
