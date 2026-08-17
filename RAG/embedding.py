from fastembed import TextEmbedding

def get_embedding_model():
    """load the embedding model once"""
    return TextEmbedding(model_name="BAAI/bge-small-en-v1.5")


def embed_chunks(model,chunks):
    """
    Convert each text chunk into a vector (list of floats).
    model.embed() returns a generator, so we materialize it into a list.
    """
    embeddings=list(model.embed(chunks))
    return embeddings