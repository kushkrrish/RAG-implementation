

from RAG.pipeline import build_index
from RAG.queryIndex import query_index
from RAG.embedding import get_embedding_model

if __name__=="__main__":
    model=get_embedding_model()

    index=build_index("hr_policy.txt",model=model)
    print(f"Indexed {len(index.chunks)} chunks")

    query = "how many days can do work from home?"
    results = query_index(index, model, query, k=3)

    for score, chunk in results:
        print(f"\nScore: {score:.4f}")
        print(f"Chunk: {chunk[:200]}...")