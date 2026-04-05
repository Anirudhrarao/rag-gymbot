import os
from dotenv import load_dotenv
from langchain_groq import ChatGroq
from langchain_core.prompts import PromptTemplate

load_dotenv()

def get_llm():
    """Initializes the Groq LLM."""
    api_key = os.getenv("GROQ_API_KEY")
    if not api_key:
        print("GROQ_API_KEY not found! Please add it to your .env file.")
        return None 
    
    print("Initializing Groq LLM.")

    return ChatGroq(temperature=0, model_name="llama-3.1-8b-instant")

def ask_gymbot(query: str, vectore_store, llm):
    """
    1. Searches the database for the answer.
    2. Gives that answer to the LLM.
    3. The LLM formulates a polite, human-like response.
    """
    print(f"User asks: '{query}'")

    # Search the vector store for the top 2 most relevant chunks
    docs = vectore_store.similarity_search(query, k=2)

    # Combine those chunks into single string
    context = "\n\n".join([doc.page_content for doc in docs])

    if not context:
        return "I'm sorry, I couldn't find any information about that in the gym policies."
    
    # Prompt: this tells your llm how to behave
    template = """
    You are Code Nexus GymBot, a helpful, polite customer support AI for Code Nexus Gym.
    Use ONLY the following pieces of context to answer the user's question. 
    If the answer is not in the context, just say that you don't know. Do not make up information.
    Keep your answer concise and easy to read.

    Context:
    {context}

    Question: {query}
    
    Answer:
    """

    prompt = PromptTemplate.from_template(template)

    # Chain the prompt and llm together
    chain = prompt | llm 

    # Send the data to groq and get the response 
    print("Groq is thinking...")
    response = chain.invoke({"context": context, "query": query})

    return response.content 


# Testing
if __name__ == "__main__":
    from vector_store import load_vector_store
    from embedding import get_embedding_model

    llm = get_llm()
    embedding_model = get_embedding_model()

    if llm and embedding_model:
        db = load_vector_store(embedding_model, "../vector_store")

        if db:
            question = "I need to freeze my membership. How much does it cost, and do I need a doctor's note?"
            answer = ask_gymbot(question, db, llm)
            print("----------------------------")
            print("\nGymBot Response:\n", answer)