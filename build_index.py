import json
import faiss
from sentence_transformers import SentenceTransformer
import numpy as np

# Load nenet
with open("nenet.json", "r", encoding="utf-8") as f:
    nenet = json.load(f)

texts = [n["text"] for n in nenet]

model = SentenceTransformer("sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2")

embeddings = model.encode(texts, show_progress_bar=True)

embeddings = np.array(embeddings).astype("float32")

dim = embeddings.shape[1]
index = faiss.IndexFlatL2(dim)
index.add(embeddings)

faiss.write_index(index, "nenet.index")

print("Index u krijua.")
print("Nr. vektoreve:", index.ntotal)
print("Dimensioni:", dim)
