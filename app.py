import streamlit as st
from rag_pipeline import build_knowledge_base, answer_question
from langchain_ollama import ChatOllama
import os
from dotenv import load_dotenv

load_dotenv()

st.title("📚 DocuMind - AI Knowledge Assistant")

# Store vector database in session
if 'vector_store' not in st.session_state:
    st.session_state.vector_store = None
    
# pdf upload

upload_files = st.file_uploader(
    "Upload pdf documents",
    type = ["pdf"],
    accept_multiple_files = True
)

if upload_files and st.button("Build Knowledge Base"):
    
    file_paths = []
    
    for file in upload_files:
        file_path = f"data/{file.name}"
        
        with open(file_path, "wb") as f:
            f.write(file.getbuffer())
            
        file_paths.append(file_path)
        
    st.info("Processing documents...")
    
    vector_store = build_knowledge_base(file_paths)
    
    st.session_state.vector_store = vector_store
    
    st.success("Knowledge base created!")
    
    # Question Input
query = st.text_input("Ask a question about your documents")
    
if query and st.session_state.vector_store:
    
    llm = ChatOllama(model="mistral")
    
    answer = answer_question(
        st.session_state.vector_store,
        query,
        llm
    )
    
    st.write("## Answer") 
    st.write(answer.content)