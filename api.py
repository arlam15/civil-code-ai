import os
os.environ["TRANSFORMERS_VERBOSITY"] = "error"
os.environ["HF_HUB_DISABLE_PROGRESS_BARS"] = "1"

import json
import re
import faiss
import numpy as np
from fastapi import FastAPI
from pydantic import BaseModel
from sentence_transformers import SentenceTransformer
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from fastapi import Request
from fastapi.staticfiles import StaticFiles


with open("nenet.json", "r", encoding="utf-8") as f:
    nenet = json.load(f)

index = faiss.read_index("nenet.index")
model = SentenceTransformer("sentence-transformers/paraphrase-multilingual-MiniLM-L12-v2")

app = FastAPI()
# Templates
templates = Jinja2Templates(directory="templates")

# Static files (CSS, JS)
app.mount("/static", StaticFiles(directory="static"), name="static")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class Query(BaseModel):
    question: str


def clean_text(t: str) -> str:
    if not t:
        return ""

    t = re.sub(
        r"^\s*---\s*PAGE\s*\d+\s*---\s*$",
        "",
        t,
        flags=re.IGNORECASE | re.MULTILINE
    )

    t = re.sub(r"^\s*Kodi\s+Civil\s*$", "", t, flags=re.IGNORECASE | re.MULTILINE)
    t = re.sub(r"^\s*Viti\s+\d{4}\s*$", "", t, flags=re.IGNORECASE | re.MULTILINE)
    t = re.sub(r"^\s*Faqe\|\s*\d+\s*$", "", t, flags=re.IGNORECASE | re.MULTILINE)
    t = re.sub(r"\n{3,}", "\n\n", t).strip()
    return t

@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse(
        "index.html",
        {"request": request}
    )

@app.post("/search")
def search(q: Query):
    question = (q.question or "").strip()
    q_lower = question.lower()

    m = re.search(r"\bneni(?:n|t)?\s*(\d+)\b", q_lower)
    if m:
        target = m.group(1)
        for n in nenet:
            if str(n.get("neni", "")).strip() == target:
                return {
                    "mode": "direct",
                    "results": [{
                        "neni": str(n.get("neni", "")).strip(),
                        "text": clean_text(n.get("text", ""))
                    }]
                }
        return {"mode": "direct", "results": []}

    emb = model.encode([question])
    emb = np.array(emb, dtype="float32")

    distances, indices = index.search(emb, 8)

    results = []
    seen = set()
    for idx in indices[0]:
        n = nenet[int(idx)]
        neni_id = str(n.get("neni", "")).strip()

        if not neni_id or neni_id in seen:
            continue
        seen.add(neni_id)

        results.append({
            "neni": neni_id,
            "text": clean_text(n.get("text", ""))[:1500]
        })

        if len(results) == 5:
            break

    return {"mode": "semantic", "results": results}
