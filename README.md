🤖 AI Resume Interview Copilot

An AI-powered web application that helps users analyze resumes, generate interview questions, and prepare for interviews using advanced Generative AI (RAG architecture).

🚀 Features

📄 Upload Resume (PDF)

🧠 AI-based Resume Understanding

❓ Generate Technical & HR Interview Questions

🎤 Mock Interview Mode with Answer Evaluation

📊 Strength & Weakness Analysis

💬 Ask Questions About Your Resume

⚡ Fast responses using Groq LLM


🏗️ Tech Stack

Frontend: Streamlit

LLM: Groq (LLaMA 3 models)

Embeddings: HuggingFace Transformers

Vector Database: FAISS

Framework: LangChain

🧠 Architecture (RAG Pipeline)
Resume (PDF)
     ↓
Text Extraction
     ↓
Chunking
     ↓
Embeddings (HuggingFace)
     ↓
FAISS Vector Database
     ↓
Retriever (Semantic Search)
     ↓
LLM (Groq)
     ↓
Context-Aware Response

📦 Installation & Setup

1️⃣ Clone the Repository
git clone https://github.com/chaudharyanjali581-svg/ai-resume-copilot.git
cd ai-resume-copilot

2️⃣ Create Virtual Environment
python -m venv venv
Activate (Windows):
venv\Scripts\activate

3️⃣ Install Dependencies
pip install -r requirements.txt

4️⃣ Setup Environment Variables
Create a .env file:
GROQ_API_KEY=your_groq_api_key

5️⃣ Run the Application
streamlit run app.py

🎯 How to Use
1.Upload your resume (PDF)
2.Click on:
  *Generate Interview Questions
  *Analyze Resume
3.Use Mock Interview Mode
4.Ask custom questions about your resume

💡 Key Concepts Implemented
1.Retrieval-Augmented Generation (RAG)
2.Vector Embeddings & Semantic Search
3.Prompt Engineering
4.LLM Integration

🧠 Interview Explanation

This project uses a Retrieval-Augmented Generation (RAG) pipeline where resume data is converted into embeddings and stored in a FAISS vector database. At query time, relevant information is retrieved and passed to a Groq-powered LLM to generate personalized and context-aware responses.

🔐 Security
#API keys stored securely using .env
#.env excluded via .gitignore