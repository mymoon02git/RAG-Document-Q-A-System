# 📄 RAG Document Q&A System

### AI-Powered PDF Question Answering using Retrieval-Augmented Generation

## 📌 Project Overview

The **RAG Document Q&A System** is an AI-powered application that allows users to upload PDF documents and ask questions based on their content. It combines Retrieval-Augmented Generation (RAG), semantic search, keyword-based retrieval and Generative AI to provide relevant, context-aware answers.

The system extracts text from PDF documents, processes the content into smaller chunks, generates embeddings and stores them in a FAISS vector database. It also implements BM25 keyword retrieval to improve document searching.

A hybrid retrieval mechanism combines semantic and keyword-based search results. The retrieved context is then passed to Gemini AI to generate answers based on the uploaded document.

The application provides an interactive interface using Streamlit.

## 🎯 Objectives

- Develop an AI-powered document question-answering system.
- Extract and preprocess information from PDF documents.
- Implement semantic search using Sentence Transformers and FAISS.
- Implement keyword-based retrieval using BM25.
- Combine semantic and keyword retrieval through hybrid search.
- Integrate Gemini AI for context-aware answer generation.
- Evaluate retrieval performance using Hit@K metrics.
- Develop an interactive Streamlit application.

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Google Colab | Development and experimentation |
| PyPDF | PDF text extraction |
| Sentence Transformers | Text embedding generation |
| FAISS | Vector database and similarity search |
| BM25 | Keyword-based information retrieval |
| Gemini AI | Answer generation |
| Streamlit | Web application development |
| Pickle | Saving processed RAG components |
| Ngrok | Public application access |
| Pandas & NumPy | Data processing and evaluation |

## ⚙️ System Architecture

```mermaid
flowchart TD
    A[PDF Document Upload] --> B[PDF Text Extraction]
    B --> C[Text Cleaning]
    C --> D[Text Chunking]
    D --> E[Embedding Generation]
    E --> F[FAISS Vector Database]
    D --> G[BM25 Keyword Index]
    H[User Question] --> I[Hybrid Retrieval]
    F --> I
    G --> I
    I --> J[Relevant Context Retrieval]
    J --> K[Gemini AI]
    K --> L[Context-Aware Answer]
    L --> M[Streamlit Interface]
```

## 🔍 Methodology

### 1. PDF Text Extraction
Users upload PDF documents, and text is extracted from individual pages using PyPDF.

### 2. Text Preprocessing
The extracted text is cleaned to remove unnecessary characters and formatting issues.

### 3. Text Chunking
The document content is divided into smaller overlapping chunks to preserve contextual information and improve retrieval.

### 4. Semantic Search using FAISS
Sentence Transformer models generate numerical embeddings for text chunks. FAISS stores these embeddings and retrieves semantically similar content based on user queries.

### 5. Keyword Retrieval using BM25
BM25 identifies relevant document passages by matching important keywords in the user's query with the document content.

### 6. Hybrid Retrieval
The system combines FAISS semantic retrieval and BM25 keyword retrieval to identify relevant document chunks.

### 7. Answer Generation using Gemini AI
The retrieved document context and user question are provided to Gemini AI. The model generates an answer grounded in the retrieved information.

### 8. Retrieval Evaluation
The retrieval system is evaluated using Hit Rate, Hit@3 and Hit@5 metrics to measure whether relevant information appears in the retrieved results.

### 9. Streamlit Application
A user-friendly interface allows users to upload documents, enter questions and view AI-generated answers.

## ✨ Key Features

- PDF document upload and processing.
- Automatic text extraction and preprocessing.
- Overlapping text chunk generation.
- Semantic search using FAISS.
- Keyword search using BM25.
- Hybrid information retrieval.
- Gemini AI-powered answer generation.
- Context-based question answering.
- Retrieval performance evaluation.
- Interactive Streamlit interface.

## 📊 Evaluation Metrics

The retrieval system uses the following evaluation metrics:

**Hit Rate:** Measures whether a relevant document is retrieved for a query.

**Hit@3:** Checks whether at least one relevant result appears within the top three retrieved results.

**Hit@5:** Checks whether at least one relevant result appears within the top five retrieved results.

These metrics help evaluate the effectiveness of the hybrid retrieval mechanism.

## 📁 Project Structure

```text
RAG-Document-QA-System/
│
├── Document_QA_RAG_Project.ipynb
├── app.py
├── requirements.txt
├── README.md
├── .gitignore
│
└── screenshots/
    ├── home.png
    ├── document_upload.png
    └── answer_generation.png
```

## 🚀 Installation and Execution

### Step 1: Clone the Repository

```bash
git clone https://github.com/YOUR_USERNAME/RAG-Document-QA-System.git
```

### Step 2: Navigate to the Project Folder

```bash
cd RAG-Document-QA-System
```

### Step 3: Install Dependencies

```bash
pip install -r requirements.txt
```

### Step 4: Configure API Credentials

Configure your Gemini API key securely using environment variables. Do not hardcode API keys in the source code.

### Step 5: Run the Application

```bash
streamlit run app.py
```

The Streamlit application will open in your browser.

## 💡 Expected Output

1. Upload a PDF document through the Streamlit interface.
2. The system extracts and processes the document content.
3. Enter a question related to the uploaded document.
4. Hybrid retrieval identifies relevant document passages.
5. Gemini AI generates an answer using the retrieved context.
6. The answer is displayed through the Streamlit interface.

## 🔮 Future Enhancements

- Support for multiple PDF documents.
- Conversation history and follow-up questions.
- Source page references and document citations.
- Support for additional document formats.
- Improved retrieval ranking and evaluation.
- Deployment through a cloud hosting platform.
- Multilingual document question answering.

## 🏁 Conclusion

The RAG Document Q&A System demonstrates the integration of semantic search, keyword-based retrieval and Generative AI to build an intelligent document question-answering application. By combining FAISS and BM25 through hybrid retrieval, the system improves the identification of relevant document information. Gemini AI uses the retrieved context to generate meaningful answers, while Streamlit provides an interactive interface for users. This project demonstrates the practical application of Retrieval-Augmented Generation in document understanding and information retrieval.

## 👩‍💻 Author

**MYMOON RAKSHANA S**

GitHub: [@mymoon02git](https://github.com/mymoon02git)

---

⭐ If you find this project useful, consider giving the repository a star!