import os
os.environ["HF_HUB_DISABLE_TELEMETRY"] = "1"
os.environ["TRANSFORMERS_VERBOSITY"] = "error"
os.environ["HF_HUB_DISABLE_PROGRESS_BARS"] = "1"

import json
import faiss
import numpy as np
from sentence_transformers import SentenceTransformer

with open("nenet.json", "r", encoding="utf-8") as f:
    nenet = json.load(f)

texts = [n["text"] for n in nenet]

index = faiss.read_index("nenet.index")

model = SentenceTransformer("sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2")

query = input("Shkruaj pyetjen: ").strip()

q_emb = model.encode([query])
q_emb = np.array(q_emb).astype("float32")

k = 5
distances, indices = index.search(q_emb, k)

print("\nTOP REZULTATET (pa duplikate):\n")

shown = set()
rank = 0

for idx in indices[0]:
    n = nenet[idx]
    if n["neni"] in shown:
        continue
    shown.add(n["neni"])
    rank += 1

    print("=" * 60)
    print(f"{rank}) Neni {n['neni']}")
    print(n["text"][:900])

    if rank == 5:
        break