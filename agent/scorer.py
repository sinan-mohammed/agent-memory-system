import math
import time

def recency_score(last_access, decay):
    return math.exp(-(time.time() - last_access) / decay)

def usefulness_score(mem):
    return (
        0.35 * mem["relevance"] +
        0.25 * mem["recency"] +
        0.20 * mem["frequency"] +
        0.20 * mem["success"]
    )
