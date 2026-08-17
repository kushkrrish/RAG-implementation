

def query_index(index,model,query,k=3):
    query_embeddings=list(model.embed([query]))[0]
    results=index.search(query_embeddings,k=k)
    return results