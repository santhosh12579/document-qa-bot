# Document Q&A Bot using RAG

## Overview

This project implements a Retrieval-Augmented Generation (RAG) pipeline that allows users to ask natural language questions about a collection of documents.

## Features

* PDF and DOCX document ingestion
* Text chunking with overlap
* ChromaDB vector storage
* Semantic retrieval
* Gemini-powered answer generation
* Source citations

## Tech Stack

* Python 3.11
* ChromaDB
* Google Gemini API
* PyPDF
* python-docx

## Architecture

Document -> Chunking -> ChromaDB -> Retrieval -> Gemini -> Answer

## Run

### Index Documents

python src/ingest.py

### Ask Questions

python src/query.py

## Sample Questions

* What is Artificial Intelligence?
* Explain Machine Learning.
* What are Intelligent Agents?
* What is Deep Learning?
* Explain Supervised Learning.

## Limitations

* Retrieval quality depends on chunk size.
* Large documents increase indexing time.
* Gemini API quota limits may apply.
