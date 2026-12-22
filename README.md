# RAG-Based Customer Support Agent

An interactive customer support agent for **TechKart** that uses **Retrieval-Augmented Generation (RAG)** to answer customer questions based on a company policy document.

The agent retrieves relevant policy passages from a local FAISS vector database and sends the retrieved context to an LLM to generate accurate responses. It is designed to answer questions using the company policy and avoid generating unsupported information.

## Features

- Interactive conversational customer support interface
- Policy document loading and text chunking
- Semantic search using vector embeddings
- Retrieval of the top 3 relevant policy chunks
- Context-based responses using an LLM
- Local FAISS vector database for efficient similarity search
- OpenAI-compatible model access through OpenRouter
- Friendly fallback when the policy does not contain an answer

## Project Structure

```text
RAG-Based-Customer-Support-Agent/
│
├── build_vector_db.py
├── exp9.py
├── company_policy.txt
│
├── vector_db/
│   ├── index.faiss
│   └── index.pkl
│
└── README.md
```

## File Description

| File | Description |
|---|---|
| `build_vector_db.py` | Loads, splits, embeds and stores the company policy |
| `exp9.py` | Runs the interactive RAG customer support agent |
| `company_policy.txt` | Contains TechKart's customer service policies |
| `vector_db/index.faiss` | FAISS similarity-search index |
| `vector_db/index.pkl` | Stores serialized document metadata |
| `README.md` | Project documentation |

## How It Works

1. The `company_policy.txt` file is loaded using LangChain's TextLoader.
2. The policy document is divided into smaller chunks of 300 characters with a 50-character overlap.
3. Each chunk is converted into a vector embedding using `sentence-transformers/all-MiniLM-L6-v2`.
4. The generated embeddings are stored in a local FAISS vector database.
5. When a customer asks a question, the question is converted into a vector.
6. FAISS retrieves the three most relevant policy chunks using similarity search.
7. The retrieved context and customer question are passed to the LLM.
8. The LLM generates a concise answer based on the retrieved policy information.

## RAG Workflow

```text
Customer Question
       |
       v
Question Embedding
       |
       v
FAISS Similarity Search
       |
       v
Retrieve Top 3 Policy Chunks
       |
       v
Retrieved Context + Customer Question
       |
       v
LLM (GPT-4o Mini)
       |
       v
Customer Support Answer
```

## Technologies Used

- Python 3
- LangChain
- LangChain Community
- LangChain Text Splitters
- FAISS
- Hugging Face Sentence Transformers
- OpenAI Python SDK
- OpenRouter API
- GPT-4o Mini
- Python-dotenv

## Installation

Open a terminal inside the project directory.

### 1. Create a virtual environment

```bash
python -m venv .venv
```

Activate it on Windows:

```bash
.venv\Scripts\activate
```

### 2. Install dependencies

```bash
pip install langchain-community langchain-text-splitters langchain-huggingface
pip install faiss-cpu sentence-transformers openai python-dotenv
```

## Configure the API Key

Create a `.env` file in the project folder:

```env
OPENROUTER_API_KEY=your_openrouter_api_key
```

Obtain an API key from OpenRouter.

**Important:** Never commit the `.env` file or expose your API key in source code.

## Build the Vector Database

Run the following command from the project directory:

```bash
python build_vector_db.py
```

A successful execution creates or updates the files inside the `vector_db/` directory.

## Run the Customer Support Agent

After building the vector database, run:

```bash
python exp9.py
```

The interactive agent will start accepting customer questions.

## Example Questions

- What is the return period?
- How can I track my order?
- How long does standard shipping take?
- Is shipping free?
- What should I do if a product arrives damaged?
- Which payment methods are accepted?
- What are your customer support timings?
- How does the warranty work?

## Configuration

| Setting | Value |
|---|---|
| Embedding Model | `sentence-transformers/all-MiniLM-L6-v2` |
| Chunk Size | 300 characters |
| Chunk Overlap | 50 characters |
| Retrieved Chunks | 3 |
| LLM | `openai/gpt-4o-mini` |
| Temperature | 0.3 |
| Vector Database | Local FAISS |

## Limitations

- Answers are limited to the information available in `company_policy.txt`.
- The vector database must be rebuilt whenever the policy document changes.
- An internet connection and a valid OpenRouter API key are required to generate responses.
- The Hugging Face embedding model may be downloaded during its first use.

## License

This project is intended for educational and demonstration purposes.