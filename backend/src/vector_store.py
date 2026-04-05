import os
from langchain_community.vectorstores import FAISS

def build_and_save_vector_store(chunks, embedding_model, save_path="../vector_store"):
    """
    Takes the text chunks, embeds them, creates a FAISS database, 
    and saves it to your local folder.
    """
    if not chunks:
        print("No chunks provided. Cannot build vector store.")
        return None 
    
    print("Building FAISS Vector Store...")

    # Create the faiss database in memory
    vectore_store = FAISS.from_documents(chunks, embedding_model)

    # Save the db in hard disk
    vectore_store.save_local(save_path)
    print(f"Vector store successfully saved to '{save_path}'!")

    return vectore_store

def load_vector_store(embedding_model, load_path = "../vector_store"):
    """ 
    Loads a previously saved FAISS database from your hard drive.
    """
    print(f"Loading FAISS Vector Store from '{load_path}'. ")
    
    if not os.path.exists(load_path) or not os.listdir(load_path):
        print(f"No vector store found at {load_path}. You need to build it first!")
        return None
    
    vector_store = FAISS.load_local(
        load_path, 
        embedding_model, 
        allow_dangerous_deserialization=True
    )

    print("Vector store loaded successfully!")
    return vector_store


# Testing

if __name__ == "__main__":
    from data_loader import load_gym_documents
    from embedding import chunk_documents, get_embedding_model

    # Loading documents
    docs = load_gym_documents("./backend/data")

    # Chunking into small size of chunks
    chunks = chunk_documents(docs)

    # Load embedding model
    embedding_model = get_embedding_model()

    # Build and save the vector store
    if chunks and embedding_model:
        db = build_and_save_vector_store(chunks, embedding_model, "./backend/vector_store")

    if db:
        query = "What is the policy for freezing a membership?"
        print(f"\nTesting Search Query: '{query}'")

        # Get top 2 results
        results = db.similarity_search(query, k=2)

        print("\n--- Top Result Found ---")
        print(results[0].page_content)  
