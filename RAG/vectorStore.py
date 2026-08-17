import numpy as np

class vectorStore:
    def __init__(self):
        self.chunks=[]
        self.embeddings=[]

    def add(self,chunks,emd):
        self.chunks.extend(chunks)
        self.embeddings.extend(emd)

    def cosine_similarity(self,vect_a,vect_b):
        a,b=np.array(vect_a),np.array(vect_b)

        result=np.dot(a,b)/(np.linalg.norm(a)*np.linalg.norm(b))
        return result

    def search(self,query_embd,k=3):
        scored=[]
        for chunk ,embd in zip(self.chunks,self.embeddings):
            score=self.cosine_similarity(query_embd,embd)
            scored.append((score,chunk))
        scored.sort(key=lambda x:x[0],reverse=True)
        return scored[:k]
    
    