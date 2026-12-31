import math
import re
from collections import Counter


def _tf_vector(text: str) -> Counter[str]:
    tokens = re.findall(r"[a-zA-Z0-9+#.]{2,}", text.lower())
    return Counter(tokens)


def cosine_similarity_score(text_a: str, text_b: str) -> float:
    """Compute cosine similarity (0-100) between two texts."""
    vec_a = _tf_vector(text_a)
    vec_b = _tf_vector(text_b)
    if not vec_a or not vec_b:
        return 0.0
    common = set(vec_a.keys()) & set(vec_b.keys())
    dot = sum(vec_a[t] * vec_b[t] for t in common)
    norm_a = math.sqrt(sum(v * v for v in vec_a.values()))
    norm_b = math.sqrt(sum(v * v for v in vec_b.values()))
    if norm_a == 0 or norm_b == 0:
        return 0.0
    return round((dot / (norm_a * norm_b)) * 100.0, 2)
