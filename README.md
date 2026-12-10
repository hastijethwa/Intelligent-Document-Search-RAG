# Intelligent Document Search System using RAG

An AI-powered document search system that uses **Retrieval-Augmented Generation (RAG)** to help users retrieve relevant information from documents through intelligent search and natural-language queries.

## 📌 Project Overview

The Intelligent Document Search System aims to make document searching faster and more efficient by combining Natural Language Processing (NLP), semantic search, vector embeddings, and Large Language Model (LLM) integration.

Instead of manually searching through lengthy documents, users can retrieve relevant information using natural-language queries.

## ✨ Key Features

- **Intelligent Document Search:** Retrieve relevant information from documents.
- **Retrieval-Augmented Generation (RAG):** Combine document retrieval with AI-generated responses.
- **Document Processing:** Extract and process document content.
- **Text Chunking:** Divide documents into smaller, manageable chunks.
- **Semantic Search:** Find relevant content based on meaning rather than exact keywords.
- **Vector Search:** Store and retrieve document embeddings using FAISS.
- **AI Integration:** Support for LLM-based response generation.
- **Search Utilities:** Document retrieval, indexing, and search management.

## 🛠️ Technologies Used

| Category | Technologies |
|---|---|
| Programming Language | Python |
| AI / ML | Machine Learning, NLP |
| RAG Framework | Retrieval-Augmented Generation |
| Embedding Model | Sentence Transformers |
| Vector Database | FAISS |
| LLM Integration | Gemini API / LLM configuration |
| Configuration | Python, Environment Variables |

## 🏗️ Project Structure

```text
Intelligent-Document-Search-RAG/
│
├── tests/                  # Project testing modules
│
├── ui/                     # User interface components
│
├── utils/                  # Utility and processing modules
│   ├── chunking.py
│   ├── embeddings.py
│   ├── retriever.py
│   ├── search_engine.py
│   ├── vector_store.py
│   └── ...
│
├── vector_db/              # Vector database files
│
├── config.py               # Project configuration
├── index_document.py       # Document indexing
├── list_models.py          # Model-related utilities
├── requirements.txt        # Project dependencies
└── .gitignore
```

## ⚙️ How It Works

1. **Document Processing:** Documents are loaded and their text content is extracted.
2. **Text Chunking:** Extracted text is divided into smaller chunks.
3. **Embedding Generation:** Text chunks are converted into numerical vector representations.
4. **Vector Storage:** Embeddings are stored for efficient similarity-based retrieval.
5. **User Query:** Users submit questions in natural language.
6. **Information Retrieval:** Relevant document chunks are retrieved using semantic similarity.
7. **Response Generation:** Retrieved information is used as context for generating relevant responses.

## 🔐 API Configuration

This project uses environment variables to manage API credentials.

Create a `.env` file in the project root and add the required API key:

```env
GOOGLE_API_KEY=your_api_key_here
GEMINI_API_KEY=your_api_key_here
```

**Important:** Replace the placeholder values with your own API credentials. Never upload your actual `.env` file or API keys to GitHub.

## 🚀 Future Enhancements

- Support for additional document formats.
- Improved semantic search accuracy.
- Enhanced document management.
- Search history and analytics.
- Improved user interface.
- More advanced LLM integration.

## 🎯 Project Objective

The primary objective of this project is to develop an intelligent document retrieval solution that reduces manual searching effort and makes information access more efficient through AI, NLP, and Retrieval-Augmented Generation.

## 👩‍💻 Developer

**Hasti Jethwa**

B.Tech – Computer Science and Engineering

[GitHub Profile](https://github.com/hastijethwa)

---

⭐ If you find this project interesting, feel free to explore the repository!
