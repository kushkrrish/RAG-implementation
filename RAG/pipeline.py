from RAG.ingestion import load_document,clean_text
from RAG.chunking import chunk_text
from RAG.embedding import embed_chunks
from RAG.vectorStore import vectorStore

def build_index(filepath,model):
    raw_text=load_document(filepath)
    cleanText=clean_text(raw_text)
    chunks=chunk_text(cleanText,chunk_size=500,overlap=50)
    embeddings=embed_chunks(model,chunks)
    index=vectorStore()
    index.add(chunks,embeddings)

    return index


