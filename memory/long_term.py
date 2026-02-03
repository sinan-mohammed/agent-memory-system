import chromadb
from sentence_transformers import SentenceTransformer
import uuid
import time

class LongTermMemory:
    def __init__(self):
        self.client = chromadb.Client()
        self.collection = self.client.get_or_create_collection("agent_memory")
        self.embedder = SentenceTransformer("all-MiniLM-L6-v2")

    def add(self, text):
        emb = self.embedder.encode(text).tolist()
        mem_id = str(uuid.uuid4())

        self.collection.add(
            documents=[text],
            embeddings=[emb],
            ids=[mem_id]
        )
        return mem_id

    def delete(self, mem_id):
        self.collection.delete(ids=[mem_id])
