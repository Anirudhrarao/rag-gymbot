from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface.embeddings import HuggingFaceEmbeddings


def chunk_documents(documents, chunk_size = 500, chunk_overlap = 100):
    """ 
    Splits large LangChain Document objects into smaller chunks.
    chunk_overlap ensures we don't accidentally cut a sentence in half.
    """
    if not documents:
        print("No documents to chunk!")
        return []
    
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        separators=["\n\n", "\n", " ", ""]
    )

    chunks = text_splitter.split_documents(documents)
    print(f"Split {len(documents)} pages into {len(chunks)} smaller chunks.")

    return chunks 

def get_embedding_model():
    """
    Downloads and loads the free HuggingFace embedding model.
    It turns our text chunks into mathematical vectors.
    """
    print("Loading embedding model...")

    embeddings = HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")
    print("Model loaded!")
    return embeddings

# Testing
if __name__ == "__main__":
    from data_loader import load_gym_documents

    # Loading documents
    docs = load_gym_documents("./backend/data")

    # Chunking the documents into smaller size chunks
    chunks = chunk_documents(docs)

    # Load the embedding model
    embedding_model = get_embedding_model()

    if chunks:
        print("\n--- Sample Chunk ---")
        print(chunks[0].page_content)