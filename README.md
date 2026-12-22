RAG-Based Customer Support Agent
An interactive customer support agent for TechKart that uses Retrieval-Augmented Generation (RAG) to answer questions from a company policy document.

The agent retrieves relevant policy passages from a local FAISS vector database and sends that context to an LLM before generating a response. It is instructed to answer only from the retrieved policy and to avoid inventing information.

Features
Conversational customer support interface
Policy document indexing with text chunking
Semantic search using vector embeddings
Retrieval of the top three relevant policy chunks
Grounded responses from company policy only
Local FAISS vector database
OpenAI-compatible model access through OpenRouter
Friendly fallback when the policy does not contain an answer
Project Structure
RAG_Based_Customer_Support_Agent/
|-- build_vector_db.py
|-- exp.py
|-- company_policy.txt
|-- vector_db/
|   |-- index.faiss
|   `-- index.pkl
`-- README.md
File	Description
build_vector_db.py	Loads, splits, embeds, and stores the company policy
exp.py	Runs the interactive RAG customer support chatbot
company_policy.txt	TechKart's customer service policy document
vector_db/index.faiss	FAISS similarity-search index
vector_db/index.pkl	Serialized document metadata
How It Works
company_policy.txt is loaded with LangChain's TextLoader.
The policy is split into chunks of 300 characters with 50-character overlap.
Each chunk is converted into an embedding using sentence-transformers/all-MiniLM-L6-v2.
The embeddings are stored locally in a FAISS vector database.
A customer question is converted into a vector and matched with the three most relevant policy chunks.
The retrieved context is included in the system prompt sent to the LLM.
The LLM generates a concise answer based only on that context.
Customer Question
      |
      v
Embedding
      |
      v
FAISS Similarity Search
      |
      v
Relevant Policy Chunks
      |
      v
System Prompt + Customer Question
      |
      v
GPT-4o Mini
      |
      v
Customer Support Answer
Technologies Used
Python 3
LangChain
LangChain Community
LangChain Text Splitters
FAISS
Hugging Face Sentence Transformers
OpenAI Python SDK
OpenRouter
OpenAI GPT-4o Mini
python-dotenv
Installation
Open a terminal in the project directory.

1. Create a virtual environment
python -m venv .venv
.venv\Scripts\Activate.ps1
2. Install dependencies
pip install langchain-community langchain-text-splitters langchain-huggingface
pip install faiss-cpu sentence-transformers openai python-dotenv
Configure the API Key
Create a .env file in this project folder:

OPENROUTER_API_KEY=your_openrouter_api_key
Obtain the key from OpenRouter, and do not commit the .env file or expose the key in source code.

Build the Vector Database
Run this command from the project folder:

python build_vector_db.py
A successful run creates or updates the files in vector_db/ and prints:

Vector Database Created Successfully!
Run the Agent
python exp.py
Example session:

Customer: What is the return period?
Agent: Customers can return products within 7 days of delivery if the product
is unused and in its original packaging.
Type exit or quit to end the session.

Example Questions
How can I track my order?
How long does standard shipping take?
Is shipping free?
What should I do if a product arrives damaged?
Which payment methods are accepted?
What are your customer support timings?
How does the warranty work?
Configuration
Setting	Value
Embedding model	sentence-transformers/all-MiniLM-L6-v2
Chunk size	300 characters
Chunk overlap	50 characters
Retrieved chunks	3
LLM	openai/gpt-4o-mini
Temperature	0.3
Vector database	Local FAISS
Limitations
Answers are limited to information in company_policy.txt.
The vector database must be rebuilt after changing the policy document.
An internet connection and valid OpenRouter API key are required to generate responses.
The Hugging Face embedding model may be downloaded on first use.
License
This project is intended for educational and demonstration purposes.