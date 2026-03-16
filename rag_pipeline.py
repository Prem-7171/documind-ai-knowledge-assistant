from pdf_loader import load_pdf
from text_chunker import split_documents
from vector_store import create_vector_store
from retriever import retrieve_chunks

def build_knowledge_base(pdf_paths):
    """Build a FAISS vector store from uploaded PDF's"""
    
    all_documents = []
    
    # Load all pdf's
    for path in pdf_paths:
        docs = load_pdf(path)
        all_documents.extend(docs)
        
    # Split documents into chunks
    chunks = split_documents(all_documents)
    
    # Create vector store
    vector_store = create_vector_store(chunks)
    
    return vector_store

def answer_question(vector_store, query, llm):
    """Retrieve relevent chunks and then generate answers"""
    
    # Retrieve top-k chunks
    results = retrieve_chunks(vector_store, query)
    
    # Combine chunk text into context
    context = "\n\n".join([doc.page_content for doc in results])
    
    # Create a prompt
    prompt = f"""
    You are a helpful AI assistant.
    
    Use the following context to answer the question.
    
    Context : 
    {context}
    
    question:
    {query}
    
    Answer based only on the provided content. 
    """
    
    # Generate response
    response = llm.invoke(prompt)
    
    return response