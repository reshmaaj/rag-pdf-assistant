import faiss
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")


def create_vector_store(chunks):
    texts = [chunk["text"] for chunk in chunks]
    embeddings = model.encode(texts).astype("float32")

    index = faiss.IndexFlatL2(embeddings.shape[1])
    index.add(embeddings)

    return index


def search_chunks(query, chunks, index, top_k=3):
    query_embedding = model.encode([query]).astype("float32")
    distances, indices = index.search(query_embedding, top_k)

    # FAISS returns -1 when there are fewer than top_k chunks
    return [chunks[i] for i in indices[0] if i >= 0]
