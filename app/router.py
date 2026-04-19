import chromadb
from app.utils import embed, cosine_similarity
from app.personas import personas

client = chromadb.Client()
collection = client.create_collection(name="personas")

for bot_id, text in personas.items():
    collection.add(
        documents=[text],
        embeddings=[embed(text)],
        ids=[bot_id]
    )

def route_post_to_bots(post_content, threshold=0.5):
    post_embedding = embed(post_content)
    results = collection.get(include=["embeddings"])

    matched = []
    for i, bot_id in enumerate(results["ids"]):
        sim = cosine_similarity(post_embedding, results["embeddings"][i])
        if sim > threshold:
            matched.append((bot_id, round(sim, 3)))

    return matched