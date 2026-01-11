def questions(collection, model, question, top_k=1):
    q_embedding = model.encode([question]).tolist()

    results = collection.query(
        query_embeddings=q_embedding,
        n_results=top_k
    )

    return results["documents"][0]
