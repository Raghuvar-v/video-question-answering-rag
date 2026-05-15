# RAG-Based Video Retrieval Assistant

A Retrieval-Augmented Generation (RAG) system that enables intelligent question answering over video content by leveraging audio transcription, semantic embeddings, and LLM-based response generation.

---

## Overview

This project allows users to query video content using natural language. It processes videos by extracting audio, transcribing it, generating embeddings, and retrieving the most relevant information to generate accurate answers.

---

## Tech Stack

- **Python**
- **Whisper (base)**
- **bge-m3 embeddings**
- **Cosine similarity**
- **Joblib**
- **LLaMA 3.2**

##  How It Works

1. *Audio Extraction*
   - Extract audio from video files and convert to .mp3

2. *Transcription*
   - Use Whisper (base) to convert audio into text (JSON format)

3. *Chunking*
   - Split transcripts into smaller chunks

4. *Embedding Generation*
   - Generate embeddings using bge-m3

5. *Storage*
   - Store embeddings using joblib in embeddings.joblib

6. *Query Processing*
   - Convert user query into embedding

7. *Similarity Search*
   - Use cosine similarity to retrieve top 5 relevant chunks

8. *Response Generation*
   - Pass retrieved chunks to LLaMA 3.2 for final answer

---

##  Installation

```bash
git clone https://github.com/your-username/video-rag-assistant.git
cd video-rag-assistant

paste this in terminal:
    irm https://ollama.com/install.ps1 | iex 
or download from this link https://ollama.com/download/windows

paste this in terminal:
    ollama run llama3.2
    ollama pull bge-m3

pip install git+https://github.com/openai/whisper.git 
pip install -r requirements.txt
```

## Usage

1. Extract Audio
Bash
python src/video_to_mp3.py --input data/videos/

2. Transcribe Audio
Bash
python mp3_to_json.py --input data/audio/

3. Generate Embeddings
Bash
python read_json.py --input data/jsons/

4. Ask Questions
Bash
python process_json.py --query "Your question here"

---

## Example

### Input Query:

What is the main topic of the video?

### Output:

The video discusses ...

---



## Features
- Audio-based video understanding
- Semantic search
- Context-aware answers
- Fast retrieval
- Precomputed embeddings

---

## Future Improvements

- Add FAISS / Pinecone
- Improve chunking with timestamps
- Build UI (Streamlit / React)
- Add multilingual support

---

## Contributing
Pull requests are welcome. For major changes, open an issue first.
---
