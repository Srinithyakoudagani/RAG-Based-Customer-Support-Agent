from dotenv import load_dotenv
import os
from openai import OpenAI
from langchain_community.vectorstores import FAISS
from langchain_huggingface import HuggingFaceEmbeddings

# Load environment variables
load_dotenv()

# Initialize OpenAI client pointed at OpenRouter
client = OpenAI(
    api_key=os.getenv("OPENROUTER_API_KEY"),
    base_url="https://openrouter.ai/api/v1"
)

# Load the saved Vector Database
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

db = FAISS.load_local(
    "vector_db",
    embeddings,
    allow_dangerous_deserialization=True
)

def retrieve_relevant_context(query: str, k: int = 3) -> str:
    """
    Retrieve top-k relevant chunks from the vector database
    """
    results = db.similarity_search(query, k=k)
    context = "\n\n".join([doc.page_content for doc in results])
    return context


def customer_support_agent(user_query: str) -> str:
    """
    Customer Support Agent using RAG (Retrieval Augmented Generation)
    """
    
    # Step 1: Retrieve relevant policy information
    context = retrieve_relevant_context(user_query)

    # Step 2: Create system prompt with retrieved context
    system_prompt = f"""
You are a polite and helpful Customer Support Agent for TechKart (an online shopping company).

Use ONLY the following company policy information to answer the customer:

{context}

Rules:
- Be polite, professional and concise.
- If the answer is not present in the policy, politely say that you don't have that information and suggest contacting support.
- Do not invent any policy.
"""

    # Step 3: Call the LLM
    response = client.chat.completions.create(
        model="openai/gpt-4o-mini",
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": user_query}
        ],
        temperature=0.3
    )

    return response.choices[0].message.content


# ====================== MAIN PROGRAM ======================
if __name__ == "__main__":
    print("=" * 55)
    print("     TechKart Customer Support Agent (with RAG)")
    print("=" * 55)
    print("Type 'exit' or 'quit' to stop.\n")

    while True:
        query = input("Customer: ")

        if query.lower() in ["exit", "quit"]:
            print("Agent: Thank you for contacting TechKart Support. Have a great day!")
            break

        print("\nThinking...\n")
        answer = customer_support_agent(query)
        print(f"Agent: {answer}\n")
        print("-" * 55 + "\n")