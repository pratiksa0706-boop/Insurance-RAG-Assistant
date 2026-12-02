# Project Documentation

## Introduction
Insurance policies contain details about coverage, benefits, waiting periods, exclusions and claims. Manually locating clauses can be time-consuming. This project demonstrates Retrieval-Augmented Generation (RAG): retrieve relevant policy passages first, then generate an answer grounded in those passages.

## Problem statement
A general chatbot may produce information not present in a particular insurance policy. This assistant searches the uploaded policy and instructs the language model to answer only from retrieved evidence.

## Objectives
1. Upload an insurance policy PDF.
2. Extract page text and retain page references.
3. Split text into overlapping chunks.
4. Generate semantic embeddings.
5. Retrieve relevant chunks with FAISS.
6. Generate grounded answers using Gemini.
7. Show supporting text and abstain when evidence is missing.

## Technologies
| Component | Tool | Purpose |
|---|---|---|
| Language | Python | Application |
| PDF loading | PyMuPDF | Page text extraction |
| Chunking | Python | Overlapping chunks |
| Embeddings | Sentence Transformers | Vector representation |
| Vector database | FAISS | Similarity search |
| Generative AI | Google Gemini API | Grounded answer |
| Interface | Streamlit | User interaction |

## Methodology
PDF upload → page-wise extraction → chunking → embedding generation → FAISS indexing → question embedding → top-k retrieval → relevance check → Gemini response → answer and evidence display.

## Expected outcome
A working prototype that answers questions about a selected insurance PDF and displays evidence passages with page numbers. Unsupported questions should receive a not-found response.

## Future scope
OCR for scanned documents, retrieval evaluation, multi-document comparison, secure authentication, document-level access controls and stronger citation verification.

## Conclusion
The project demonstrates how semantic retrieval can ground generative answers in a selected document and why evidence display and abstention are important.
