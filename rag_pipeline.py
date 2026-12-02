import re
import fitz, faiss, numpy as np
from sentence_transformers import SentenceTransformer
from google import genai

EMBEDDING_MODEL="sentence-transformers/all-MiniLM-L6-v2"
GEMINI_MODEL="gemini-2.5-flash"
MIN_SIMILARITY=0.25
_model=None

def get_model():
    global _model
    if _model is None: _model=SentenceTransformer(EMBEDDING_MODEL)
    return _model

def extract_pdf_pages(path):
    pages=[]
    with fitz.open(path) as pdf:
        for n,page in enumerate(pdf,1):
            text=page.get_text("text").strip()
            if text: pages.append({"page":n,"text":text})
    return pages

def split_text(text,chunk_size=900,overlap=150):
    text=re.sub(r"\s+"," ",text).strip()
    if not text: return []
    chunks=[]; start=0
    while start<len(text):
        end=min(start+chunk_size,len(text))
        if end<len(text):
            boundary=max(text.rfind(". ",start,end),text.rfind("; ",start,end),text.rfind(" ",start,end))
            if boundary>start+chunk_size//2: end=boundary+1
        piece=text[start:end].strip()
        if piece: chunks.append(piece)
        if end>=len(text): break
        start=max(end-overlap,start+1)
    return chunks

def build_index(pages):
    chunks=[]
    for page in pages:
        for part in split_text(page["text"]):
            chunks.append({"page":page["page"],"text":part})
    if not chunks: raise ValueError("No text chunks were created.")
    vectors=np.asarray(get_model().encode([c["text"] for c in chunks],normalize_embeddings=True),dtype="float32")
    index=faiss.IndexFlatIP(vectors.shape[1]); index.add(vectors)
    return {"index":index,"chunks":chunks}

def retrieve(data,question,top_k=4):
    q=np.asarray(get_model().encode([question],normalize_embeddings=True),dtype="float32")
    scores,ids=data["index"].search(q,min(top_k,len(data["chunks"])))
    found=[]
    for score,i in zip(scores[0],ids[0]):
        if i>=0:
            item=data["chunks"][int(i)].copy(); item["score"]=float(score); found.append(item)
    return found

def answer_question(data,question,api_key):
    sources=retrieve(data,question)
    if not sources or sources[0]["score"]<MIN_SIMILARITY:
        return "I could not find this information in the uploaded insurance document.",[]
    context="\n\n".join(f"[Page {s['page']}]\n{s['text']}" for s in sources)
    prompt=f"""You are an insurance policy document assistant. Answer ONLY using the excerpts below.
Do not use outside knowledge or invent terms. If the answer is absent or insufficient, reply:
"I could not find this information in the uploaded insurance document."
Use simple language and cite page numbers.

POLICY EXCERPTS:
{context}

QUESTION: {question}"""
    client=genai.Client(api_key=api_key)
    result=client.models.generate_content(model=GEMINI_MODEL,contents=prompt)
    answer=(result.text or "").strip() or "I could not find a supported answer in the uploaded insurance document."
    return answer,sources
