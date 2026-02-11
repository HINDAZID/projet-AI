import numpy as np

def retrieve(question, index, chunks, model, k=3):
    q_emb = model.encode([question])
    _, ids = index.search(np.array(q_emb), k)
    return [chunks[i] for i in ids[0]]

def generate_answer(context, question):
    return f"Selon le document : {context}"
