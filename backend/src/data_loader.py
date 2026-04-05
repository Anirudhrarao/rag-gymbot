import os 
import glob
from langchain_community.document_loaders import PyPDFLoader

def load_gym_documents(data_dir: str = "data"):
    """
    Scans the data directory for PDFs and loads them into LangChain Document objects.
    """

    documents = []

    pdf_files = glob.glob(os.path.join(data_dir, "*.pdf"))

    if not pdf_files:
        print(f"No PDFs found in the '{data_dir}' folder!")
        return documents
    
    print(f"Found {len(pdf_files)} PDFs. Loading")

    for file_path in pdf_files:
        try:
            loader = PyPDFLoader(file_path)

            docs = loader.load()

            documents.extend(docs)
            print(f"Loaded: {os.path.basename(file_path)} ({len(docs)} pages)")
        except Exception as e:
            print(f"Error loading {os.path.basename(file_path)}: {e}") 

    return documents

# Testing
if __name__ == "__main__":
    test_docs = load_gym_documents("./backend/data")
    print(f"\nTotal pages loaded: {len(test_docs)}")
    if test_docs:
        print(test_docs[0].page_content[:250])