import time
import json
import yaml
from agent.forgetting_engine import forget
from agent.scorer import recency_score

class MemoryManager:
    def __init__(self, long_term):
        with open("config/thresholds.yaml") as f:
            cfg = yaml.safe_load(f)

        self.long_term = long_term
        self.threshold = cfg["forgetting_threshold"]
        self.decay = cfg["recency_decay_seconds"]
        self.memory_cache = []

    def _log(self, file, data):
        with open(f"logs/{file}", "a") as f:
            f.write(json.dumps(data) + "\n")

    # 🔥 THIS IS THE FUNCTION YOU ASKED FOR
    def add_memory(self, text, low_value=False):
        mem_id = self.long_term.add(text)

        memory = {
            "id": mem_id,
            "text": text,
            "last_access": time.time(),
            "frequency": 0 if low_value else 1,
            "success": 0.0 if low_value else 1.0,
            "relevance": 0.1 if low_value else 0.7,
            "recency": 0.1 if low_value else 1.0
        }

        self.memory_cache.append(memory)

        self._log("memory_created.json", {
            "id": mem_id,
            "text": text,
            "low_value": low_value,
            "timestamp": time.time()
        })

    def retrieve(self, query):
        for mem in self.memory_cache:
            mem["frequency"] += 1
            mem["last_access"] = time.time()
            mem["recency"] = recency_score(mem["last_access"], self.decay)

        self._log("memory_accessed.json", {
            "query": query,
            "timestamp": time.time()
        })

    def cleanup(self):
        keep, delete = forget(self.memory_cache, self.threshold)

        for mem in delete:
            self.long_term.delete(mem["id"])
            self._log("memory_deleted.json", {
                "id": mem["id"],
                "score": mem["score"],
                "reason": "low usefulness",
                "timestamp": time.time()
            })

        self.memory_cache = keep
