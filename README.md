# 🧠 AI Notes Memory System

> **Semantic memory for AI agents** — save notes, retrieve them intelligently using vector embeddings and similarity search.

![Python](https://img.shields.io/badge/Python-3.8%2B-blue?style=flat-square&logo=python)
![SentenceTransformers](https://img.shields.io/badge/SentenceTransformers-all--MiniLM--L6--v2-green?style=flat-square)
![FAISS](https://img.shields.io/badge/FAISS-Vector%20Search-orange?style=flat-square)
![NumPy](https://img.shields.io/badge/NumPy-Scientific%20Computing-lightblue?style=flat-square)
![License](https://img.shields.io/badge/License-MIT-yellow?style=flat-square)

---

## 📖 Project Overview

**AI Notes Memory System** is a hands-on implementation of how modern AI systems — including **ChatGPT**, **AI agents**, and **Retrieval-Augmented Generation (RAG) pipelines** — store and retrieve knowledge.

Instead of searching for notes using keywords, this system converts text into **numerical vector embeddings** and retrieves the most semantically relevant notes using **vector similarity search**. The result is a memory system that understands *meaning*, not just matching words.

This project is designed for engineers and learners who want to understand the internals of AI memory — the same mechanisms powering production-grade AI assistants and autonomous agents today.

---

## 💡 Why This Project Matters — AI Memory Explained

One of the most important questions in modern AI engineering is:

> *"How does an AI remember and recall information?"*

Traditional search relies on **keyword matching** — a note containing "cardiovascular health" won't appear if you search "heart exercise tips." AI memory systems solve this with **semantic understanding**.

Here's how this project mirrors real-world AI systems:

| Concept | This Project | Real-World Systems |
|---|---|---|
| Memory storage | JSON + FAISS index | Pinecone, Weaviate, ChromaDB |
| Embedding model | `all-MiniLM-L6-v2` | OpenAI `text-embedding-ada-002`, Cohere |
| Retrieval | Vector similarity (L2) | Cosine similarity, MMR |
| Use case | Personal notes | AI agents, RAG, chatbots |

This architecture is the **backbone of RAG (Retrieval-Augmented Generation)** — the technique that allows LLMs like GPT-4 to answer questions based on your private documents, not just their training data.

---

## ✨ Key Features

- 🗂️ **Semantic Note Storage** — notes are encoded as embeddings, not plain text
- 🔍 **Intelligent Retrieval** — find relevant notes by meaning, not just keywords
- ⚡ **Fast Vector Search** — powered by FAISS (Facebook AI Similarity Search)
- 💾 **Persistent Storage** — notes are saved to a JSON file and survive restarts
- 🧩 **Modular Architecture** — cleanly separated components for easy extension
- 🎓 **Educational Design** — built to teach real-world AI memory concepts
- 🖥️ **Interactive CLI** — simple terminal interface to add and search notes

---

## 🏗️ System Architecture

```
┌─────────────────────────────────────────────────────────────┐
│                        app.py (CLI)                         │
│                   User adds / searches notes                │
└──────────────┬──────────────────────────┬───────────────────┘
               │                          │
               ▼                          ▼
┌─────────────────────────┐   ┌───────────────────────────────┐
│     NotesManager        │   │       EmbeddingModel          │
│  (notes_manager.py)     │   │       (embeddings.py)         │
│                         │   │                               │
│  • Load notes from JSON │   │  • Load SentenceTransformer   │
│  • Save new notes       │   │  • Encode text → vector       │
└────────────┬────────────┘   └──────────────┬────────────────┘
             │                               │
             │         notes.json            │  384-dim float vectors
             │      (persistent store)       │
             │                               ▼
             │                ┌──────────────────────────────┐
             │                │         VectorStore          │
             │                │       (vector_store.py)      │
             │                │                              │
             └───────────────►│  • FAISS IndexFlatL2         │
                              │  • Add embeddings            │
                              │  • Search top-k results      │
                              └──────────────────────────────┘
```

**Data Flow:**
1. A note is entered by the user
2. The note is saved as plain text to `data/notes.json`
3. The note is converted to a 384-dimensional embedding vector
4. The embedding is added to the FAISS index
5. At query time, the search query is also embedded
6. FAISS finds the top-k nearest vectors (most semantically similar notes)
7. The corresponding notes are returned to the user

---

## 🛠️ Technology Stack

| Technology | Role | Details |
|---|---|---|
| **Python 3.8+** | Core language | Application logic and orchestration |
| **Sentence Transformers** | Embedding model | `all-MiniLM-L6-v2` — 384-dim vectors |
| **FAISS** | Vector index | Facebook AI Similarity Search, L2 distance |
| **NumPy** | Array operations | Vector manipulation and type conversion |
| **JSON** | Persistent storage | Human-readable note storage in `data/notes.json` |

---

## 📦 Installation Instructions

### Prerequisites

- Python 3.8 or higher
- `pip` package manager

### 1. Clone the Repository

```bash
git clone https://github.com/MohanGC07/ai-notes-memory.git
cd ai-notes-memory
```

### 2. Create a Virtual Environment (Recommended)

```bash
python -m venv venv

# On macOS/Linux
source venv/bin/activate

# On Windows
venv\Scripts\activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

---

## ⚙️ Project Setup

### `requirements.txt`

```
sentence-transformers
faiss-cpu
numpy
```

> **Note:** On first run, the `all-MiniLM-L6-v2` model (~80MB) will be automatically downloaded from the Hugging Face Hub.

### Directory Structure

```
ai-notes-memory/
│
├── app.py                # Main application entry point
├── embeddings.py         # Embedding model and vector generation
├── vector_store.py       # Vector similarity search logic
├── notes_manager.py      # Save and load notes to/from disk
├── requirements.txt      # Python dependencies
└── data/
    └── notes.json        # Persistent note storage (auto-created)
```

> The `data/notes.json` file is **automatically created** on first run — no manual setup required.

---

## ▶️ How to Run the Application

```bash
python app.py
```

You will see an interactive menu:

```
1. Add Note
2. Search Notes
3. Exit

Choose option:
```

---

## 🖥️ Example Usage

### Adding Notes

```
Choose option: 1
Enter note: Regular aerobic exercise significantly reduces the risk of heart disease.
Note saved!

Choose option: 1
Enter note: Python is a versatile language widely used in data science and machine learning.
Note saved!

Choose option: 1
Enter note: Deep learning models require large datasets to generalise well.
Note saved!
```

### Searching Notes (Semantic Retrieval)

```
Choose option: 2
Search query: tips for keeping my heart healthy

Relevant Notes:

- Regular aerobic exercise significantly reduces the risk of heart disease.
```

Notice that the query **"tips for keeping my heart healthy"** matched the note about **"aerobic exercise and heart disease"** — even though not a single word overlaps. This is the power of semantic similarity.

---

## 📁 Explanation of Each File

### `app.py` — Application Entry Point

The main loop that drives the CLI. It:
- Initialises all three components (`EmbeddingModel`, `NotesManager`, `VectorStore`)
- Loads existing notes and their embeddings on startup
- Handles user input for the **Add Note** and **Search Notes** workflows
- Encodes queries and calls `VectorStore.search()` to retrieve top-3 matching notes

### `embeddings.py` — Embedding Model

Wraps the `all-MiniLM-L6-v2` model. Calling `.encode()` on a list of strings returns a NumPy array of shape `(n, 384)` — one 384-dimensional vector per input string.

### `vector_store.py` — Vector Similarity Search

Uses **FAISS `IndexFlatL2`** — an exact, brute-force index that computes the L2 (Euclidean) distance between the query vector and all stored vectors. Returns the indices of the `k` closest matches.

### `notes_manager.py` — Persistent Storage

Handles all disk I/O. Notes are stored as a plain JSON array, making them human-readable and easy to inspect or migrate to a proper database later.

---

## 🔬 How Embeddings and Vector Similarity Work

### What is an Embedding?

An **embedding** is a numerical representation of text as a point in high-dimensional space. The `all-MiniLM-L6-v2` model maps any sentence to a vector of **384 floating-point numbers**.

```
"I love machine learning"  →  [0.023, -0.451, 0.187, ..., 0.062]  # 384 numbers
"Deep learning is amazing" →  [0.019, -0.438, 0.201, ..., 0.057]  # 384 numbers
"The sky is blue"          →  [-0.312, 0.704, -0.089, ..., 0.421] # 384 numbers
```

The first two sentences are **semantically similar**, so their vectors will be **close together** in 384-dimensional space. The third sentence is unrelated, so its vector will be **far away**.

### How Vector Similarity Search Works

When you search for a query:

1. The query is encoded into a vector: `query_vec = model.encode(["heart health tips"])`
2. FAISS computes the **L2 (Euclidean) distance** between `query_vec` and every stored embedding
3. The notes with the **smallest distances** (closest in semantic space) are returned

```
Distance formula (L2):
d(a, b) = √( Σ (aᵢ - bᵢ)² )

Small distance  →  semantically similar
Large distance  →  semantically different
```

### Visual Intuition

```
         Vector Space (simplified to 2D)
         
         ↑
  heart  │   🟢 "aerobic exercise & heart disease"
  topics │   🟢 "cardio workout benefits"
         │        ← query: "heart health tips" 🔵
         │
         │
         │                         🔴 "Python for data science"
         │                         🔴 "machine learning datasets"
         └─────────────────────────────────────→
```

The query naturally gravitates toward semantically related notes — regardless of the exact words used.

---

## 🔮 Future Improvements

- **🔄 Persistent FAISS Index** — save and load the FAISS index to disk so embeddings don't need to be recomputed on every startup (use `faiss.write_index` / `faiss.read_index`)
- **📊 Cosine Similarity** — switch from L2 distance to cosine similarity (`IndexFlatIP` with normalized vectors) for potentially better semantic ranking
- **🗄️ Vector Database Integration** — replace FAISS with a production vector database such as **ChromaDB**, **Pinecone**, or **Weaviate** for scalability
- **🤖 RAG Pipeline** — integrate an LLM (e.g., via the OpenAI API) to generate answers grounded in retrieved notes, completing a full RAG architecture
- **🌐 REST API** — expose the system as an HTTP API using **FastAPI** so it can serve as a backend memory module for AI agents
- **🏷️ Metadata Filtering** — tag notes with categories, dates, or sources, and support filtered search
- **📈 Relevance Scoring** — display similarity scores alongside results so users can gauge retrieval confidence
- **🖥️ Web Interface** — add a lightweight frontend (e.g., Streamlit) for a more accessible user experience

---

## 🎓 Learning Outcomes

After studying and building this project, you will understand:

- ✅ How **text embeddings** work and why they capture semantic meaning
- ✅ How **vector similarity search** is fundamentally different from keyword search
- ✅ The role of **FAISS** as an in-memory vector index
- ✅ How **RAG (Retrieval-Augmented Generation)** pipelines retrieve context for LLMs
- ✅ How **AI agents** implement long-term memory using vector stores
- ✅ The software architecture pattern of separating **storage**, **embedding**, and **retrieval** concerns
- ✅ How to build a **production-ready foundation** that can be extended with real vector databases and LLMs

---

## 📄 License

This project is licensed under the **MIT License** — see the [LICENSE](LICENSE) file for details.

```
MIT License

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files, to deal in the Software
without restriction, including without limitation the rights to use, copy,
modify, merge, publish, distribute, sublicense, and/or sell copies of the
Software.
```

---

## 🤝 Contributing

Contributions, issues, and feature requests are welcome! Feel free to open an issue or submit a pull request.

---

## 👤 Author

Built with ❤️ to demonstrate how modern AI memory systems work under the hood.

> ⭐ If this project helped you understand AI memory and RAG systems, consider giving it a star!