# 🎓 CampusGPT – AI-Powered Campus Assistant

CampusGPT is an AI-powered campus assistant built using **Retrieval-Augmented Generation (RAG)**. It helps students get accurate and relevant answers to campus-related questions by retrieving information from college documents and generating context-aware responses using a Large Language Model (LLM).

## 🚀 Features

- 🤖 AI-powered campus chatbot
- 📚 PDF document ingestion
- 🔍 Semantic search and information retrieval
- 🧠 Retrieval-Augmented Generation (RAG)
- 🗂️ FAISS-based vector storage
- 🛡️ Guardrails for response validation
- 📊 Retrieval evaluation
- 💬 Interactive Streamlit interface
- ⚡ LLM-powered response generation

## 🛠️ Technologies Used

- **Python** – Core programming language
- **Streamlit** – Interactive chatbot interface
- **LangChain** – RAG application development
- **LangChain Community** – Document loaders and integrations
- **HuggingFace** – Text embedding generation
- **Groq** – LLM inference
- **FAISS CPU** – Vector similarity search
- **Sentence Transformers** – Semantic embeddings
- **PyPDF** – PDF document processing
- **Rank-BM25** – Keyword-based retrieval
- **NumPy & Pandas** – Data processing
- **Python-dotenv** – Environment configuration

## 🏗️ Project Architecture

1. **Document Ingestion:** Load and process campus-related documents.
2. **Text Processing:** Split documents into manageable chunks.
3. **Embedding Generation:** Convert text into vector embeddings.
4. **Vector Storage:** Store embeddings in the vector database.
5. **Retrieval:** Retrieve relevant document chunks based on user queries.
6. **Guardrails:** Apply response validation and safety checks.
7. **Generation:** Generate context-aware answers using an LLM.
8. **Evaluation:** Evaluate retrieval performance.

## 📂 Project Structure

```text
CampusGPT/
│
├── .streamlit/
├── .venv/
├── assets/
├── data/
├── evals/
│
├── src/
│   ├── __init__.py
│   ├── config.py
│   ├── evaluation.py
│   ├── guardrails.py
│   ├── ingestion.py
│   ├── rag.py
│   ├── retrieval.py
│   └── vectorstore.py
│
├── app.py
├── evaluate_retrieval.py
├── data-ingestion-pipeline.svg
├── requirements.txt
├── .env
└── .gitignore
```

## ⚙️ Installation and Setup

### 1. Clone Repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
```

### 2. Navigate to Project

```bash
cd CampusGPT
```

### 3. Create Virtual Environment

```bash
python -m venv .venv
```

### 4. Activate Virtual Environment

Windows:

```bash
.venv\Scripts\activate
```

### 5. Install Dependencies

```bash
pip install -r requirements.txt
```

### 6. Configure Environment Variables

Create a `.env` file in the root directory.

```env
GROQ_API_KEY=your_api_key
GROQ_MODEL=your_supported_model
```

Use the environment variable names and model provider configured in your actual application.

### 7. Run CampusGPT

```bash
python -m streamlit run app.py
```

Open your browser:

```text
http://localhost:8501
```

## 📊 Retrieval Evaluation

To evaluate retrieval performance, run:

```bash
python evaluate_retrieval.py
```

## 🔮 Future Enhancements

- Multiple document format support
- Chat history management
- Student authentication
- Admin document management
- Multilingual support
- Improved retrieval accuracy

## 👨‍💻 Author

**Laga Venkateswarlu**

AI & ML Enthusiast | Python Developer | Generative AI & RAG Learner

---

⭐ If you find this project useful, consider giving it a star!
