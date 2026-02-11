import numpy as np
import faiss
from sentence_transformers import SentenceTransformer

model = SentenceTransformer('all-MiniLM-L6-v2')

def create_index(chunks):
    embeddings = model.encode(chunks)
    index = faiss.IndexFlatL2(embeddings.shape[1])
    index.add(np.array(embeddings))
    return index

def retrieve(question, index, chunks, model=model, k=3):
    q_emb = model.encode([question])
    _, ids = index.search(np.array(q_emb), k)
    return [chunks[i] for i in ids[0]]
