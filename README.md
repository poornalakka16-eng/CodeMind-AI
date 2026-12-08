# CodeMind AI – AI Codebase Assistant

## About the Project
CodeMind AI is an AI-powered codebase assistant designed to help developers understand and explore Python repositories using natural-language questions. It uses Retrieval-Augmented Generation (RAG) and a Large Language Model (LLM) to provide context-aware answers based on repository source code.

## Features
- **GitHub Repository Integration:** Analyze public GitHub repositories using their URLs.
- **ZIP File Upload:** Upload repository ZIP files for code analysis.
- **Python Code Scanning:** Identify and process Python source files.
- **Code Chunking:** Divide source code into smaller chunks for efficient retrieval.
- **Repository Question Answering:** Ask natural-language questions about the uploaded codebase.
- **AI-Powered Responses:** Generate answers using the Groq API and an LLM.
- **Interactive Interface:** Use a Streamlit-based application.

## Technologies Used
- Python
- Streamlit
- Git and GitPython
- Groq API
- Large Language Models (LLMs)
- Retrieval-Augmented Generation (RAG)

## Project Workflow
1. Provide a public GitHub repository URL or upload a ZIP file.
2. Extract or clone the repository.
3. Scan and identify Python files.
4. Split source code into smaller chunks.
5. Retrieve relevant code chunks based on the user's question.
6. Send the retrieved context to the Groq-hosted LLM.
7. Display the generated response through the Streamlit interface.

## Installation and Setup

### 1. Clone the Repository
```bash
git clone https://github.com/poornalakka16-eng/CodeMind-AI.git
cd CodeMind-AI
```

### 2. Create a Virtual Environment
```bash
python -m venv venv
```

### 3. Activate the Environment

Windows:
```bash
venv\Scripts\activate
```

### 4. Install Dependencies
```bash
pip install -r requirements.txt
```

### 5. Configure the API Key

Create a `.env` file in the project directory and add your Groq API key:

```env
GROQ_API_KEY=your_groq_api_key
```

Keep your API key private. Never upload your `.env` file to GitHub.

### 6. Run the Application
```bash
streamlit run app.py
```

## Project Repository
[CodeMind AI – GitHub](https://github.com/poornalakka16-eng/CodeMind-AI)

## Author
**Poorna Chandra**  
GitHub: https://github.com/poornalakka16-eng
