# Insurance Document Q&A Assistant (RAG)

## Project Overview
The Insurance Document Q&A Assistant is a Generative AI-based application that allows users to upload insurance policy PDF documents and ask questions about their contents using Retrieval-Augmented Generation (RAG).

## Problem Statement
Insurance policy documents contain lengthy and complex information about coverage, benefits, waiting periods, exclusions and claim procedures. Finding specific information manually can be time-consuming.

## Objectives
- Upload and process insurance policy PDF documents.
- Extract text and divide it into smaller chunks.
- Generate embeddings using Sentence Transformers.
- Store document embeddings in a FAISS vector database.
- Retrieve relevant information based on user questions.
- Generate answers using Google Gemini.
- Display answers and supporting document information through an interactive interface.

## Technologies Used
- Python
- PyMuPDF
- Sentence Transformers
- FAISS
- Google Gemini API
- Gradio
- Google Colab

## Project Workflow
PDF Upload → Text Extraction → Text Chunking → Embeddings → FAISS Vector Database → Information Retrieval → Gemini Answer Generation.

## Expected Outcome
A working AI-powered assistant that helps users understand insurance policies and quickly find relevant information from uploaded documents.

## Student Details
**Name:** Pratik Sawant  
**Class:** TY BSc Data Science  
**Competition:** Foslipy Generative AI Bootcamp

## Project Status
Development in progress.
