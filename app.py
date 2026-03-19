import streamlit as st
from pypdf import PdfReader
from dotenv import load_dotenv
import os

# LangChain imports
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.embeddings import HuggingFaceEmbeddings
from langchain_community.vectorstores import FAISS
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate

load_dotenv()

#st.title("AI Resume Interview Copilot 🤖")
st.set_page_config(page_title="AI Resume Copilot", page_icon="🤖")
st.markdown("""
## 🤖 AI Resume Interview Copilot
Upload your resume and get AI-powered interview help
""")
uploaded_file = st.file_uploader("Upload your resume (PDF)", type=["pdf"])

if uploaded_file is not None:
    from pypdf import PdfReader

    reader = PdfReader(uploaded_file)
    text = ""
    for page in reader.pages:
        text += page.extract_text()

    # Split text
    from langchain_text_splitters import RecursiveCharacterTextSplitter
    splitter = RecursiveCharacterTextSplitter(chunk_size=500, chunk_overlap=50)
    chunks = splitter.split_text(text)

    # Embeddings
    from langchain_community.embeddings import HuggingFaceEmbeddings
    embeddings = HuggingFaceEmbeddings()

    # Create FAISS DB
    from langchain_community.vectorstores import FAISS
    db = FAISS.from_texts(chunks, embeddings)

    # ✅ Store in session
    st.session_state["db"] = db

    st.success("Resume processed successfully!")

if "db" in st.session_state:
    db = st.session_state["db"]
    llm = ChatGroq(
        groq_api_key=os.getenv("GROQ_API_KEY"),
        model_name="llama-3.1-8b-instant"
    )
    st.subheader("🚀 Quick Actions")
    if st.button("Generate Interview Questions"):
        docs = db.similarity_search("interview questions")
        context = " ".join([doc.page_content for doc in docs])

        prompt = f"""
        Based on this resume:
        {context}

        Generate 5 technical interview questions.
        """

        response = llm.invoke(prompt)
        st.write(response.content)

    st.markdown("---")
    st.subheader("🎤 Mock Interview Mode")

    user_answer = st.text_area("Answer: Tell me about yourself")

    if st.button("Evaluate Answer"):
        docs = db.similarity_search("candidate background")
        context = " ".join([doc.page_content for doc in docs])

        prompt = f"""
        Based on this resume:
        {context}

        Evaluate this answer:
        {user_answer}

        Give:
        - Score out of 10
        - Strengths
        - Improvements
        """

        response = llm.invoke(prompt)
        st.write(response.content)

    st.markdown("---")
    st.subheader("📊 Resume Analysis")

    if st.button("Analyze My Resume"):
        docs = db.similarity_search("skills experience projects")
        context = " ".join([doc.page_content for doc in docs])

        prompt = f"""
        Based on this resume:
        {context}

        Provide:
        - Key Strengths
        - Weaknesses
        - Suggestions to improve for interviews
        """

        response = llm.invoke(prompt)
        st.write(response.content)

# Load Groq LLM
llm = ChatGroq(
    groq_api_key=os.getenv("GROQ_API_KEY"),
    model_name="llama-3.1-8b-instant"
)

# Create retriever
#retriever = db.as_retriever()

# Create QA chain
#qa_chain = RetrievalQA.from_chain_type(
    #llm=llm,
    #retriever=retriever
#)

# User input
query = st.text_input("Ask something about your resume:")

if query:
    if "db" not in st.session_state:
        st.warning("Please upload resume first!")
    else:
        db = st.session_state["db"]

        docs = db.similarity_search(query)
        context = " ".join([doc.page_content for doc in docs])

        from langchain_groq import ChatGroq
        import os

        llm = ChatGroq(
            groq_api_key=os.getenv("GROQ_API_KEY"),
            model_name="llama-3.1-8b-instant"
        )

        prompt = f"""
        Based on this resume:
        {context}

        Answer this:
        {query}
        """

        response = llm.invoke(prompt)

        st.subheader("AI Response:")
        st.write(response.content)