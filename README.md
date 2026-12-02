# Insurance Document Q&A Assistant (RAG)

**Student:** Pratik Sawant · **Class:** TYDS  
**Competition:** Foslipy Generative AI Bootcamp

An educational RAG application that answers questions using text retrieved from an uploaded insurance policy PDF.

## Features
- PDF upload and page-aware text extraction with PyMuPDF.
- Overlapping text chunking.
- Sentence Transformers (`all-MiniLM-L6-v2`) embeddings.
- FAISS similarity search.
- Google Gemini answers grounded in retrieved passages.
- Display retrieved passages and page numbers.
- Not-found response when retrieval confidence is low.
- API keys are kept outside source control.

## Architecture
PDF → PyMuPDF → chunks → embeddings → FAISS → top passages → Gemini → Streamlit.

## Setup (Windows PowerShell)
Python 3.10 or 3.11 is recommended.

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
```

Edit `.env` and add your Gemini key as `GEMINI_API_KEY=...`. Get a key from https://aistudio.google.com/app/apikey. Never upload `.env` or show the key in your demo.

Run:
```powershell
streamlit run app.py
```

## Competition demo
1. Upload an insurance policy PDF you are permitted to use.
2. Ask three questions whose answers are actually in that policy.
3. Expand retrieved text to show the matching passages and page numbers.
4. Ask one question not covered by the policy and show the not-found response.
5. Explain loading, chunking, embeddings, FAISS, retrieval, Gemini and Streamlit.

## Example questions
Only use questions that your selected policy actually answers:
- What is the sum insured?
- What is the waiting period for pre-existing diseases?
- Which hospital expenses are covered?
- What exclusions are listed?
- What documents are needed for a claim?

## Project structure
```text
Insurance-RAG-Assistant/
├── app.py
├── requirements.txt
├── .env.example
├── .gitignore
├── README.md
├── src/
│   ├── __init__.py
│   └── rag_pipeline.py
├── docs/
│   ├── PROJECT_DOCUMENTATION.md
│   └── TEST_PLAN.md
└── tests/
    └── test_chunking.py
```

## Limitations
- Scanned/image-only PDFs are not OCR processed.
- Similarity threshold is a heuristic and needs evaluation.
- Always verify important answers against the original policy.
- This is an educational prototype, not professional insurance, legal or financial advice.
- Gemini API quotas, pricing and availability may apply.

**Author:** Pratik Sawant · TYDS
