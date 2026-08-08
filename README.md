# PDF Q&A Bot

## 1. Project Overview

PDF Q&A Bot is a Retrieval-Augmented Generation (RAG) based application that allows users to upload a PDF document and ask questions about its content.

The application extracts text from the uploaded PDF, divides the text into smaller chunks, generates embeddings for those chunks, and stores them in ChromaDB. When a user asks a question, the system performs semantic similarity search to retrieve the most relevant content and provides that context to Google Gemini for answer generation.

The application is developed using Flask for the backend and HTML/CSS for the frontend.

---

## 2. Project Objectives

The main objectives of this project are:

- Extract useful information from PDF documents.
- Divide large PDF content into manageable text chunks.
- Convert text into vector embeddings.
- Store and retrieve document embeddings using ChromaDB.
- Perform semantic search based on the user's question.
- Generate context-aware answers using Google Gemini.
- Provide a simple web interface for PDF upload and question answering.

---

## 3. Key Features

- PDF document upload
- PDF text extraction
- Text chunking
- Embedding generation
- ChromaDB vector storage
- Semantic similarity search
- Context-based answer generation
- Google Gemini integration
- Flask backend
- HTML/CSS frontend
- Current-document-based retrieval

---

## 4. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Application development |
| Flask | Backend web framework |
| HTML | Frontend structure |
| CSS | Frontend styling |
| pypdf | PDF text extraction |
| Google Gemini | Answer generation |
| Google GenAI SDK | Gemini API integration |
| ChromaDB | Vector database |
| Embeddings | Semantic search |
| python-dotenv | Environment variable management |

---

## 5. System Architecture

```text
                    PDF Q&A Bot
                         |
                         v
                  PDF Upload
                         |
                         v
                PDF Text Extraction
                         |
                         v
                   Text Chunking
                         |
                         v
                Embedding Generation
                         |
                         v
                    ChromaDB
                         |
                         |
              User asks a question
                         |
                         v
                Question Embedding
                         |
                         v
                Semantic Similarity
                     Search
                         |
                         v
                Relevant PDF Chunks
                         |
                         v
                  Google Gemini
                         |
                         v
                   Final Answer