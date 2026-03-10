# Simple RAG + Langchain API Starter 

A minimalist boilerplate project demonstrating how to build an AI application that answers questions strictly based on provided domain-specific context.

## Project Overview:

This codebase in `main.py` serves as a practical implementation of Retrieval-Augmented Generation (RAG) concepts using the LangChain framework:

1. **Information Retrieval (Context):** Use a simplified retrieval mechanism by providing hardcoded domain knowledge: `COMPANY_CONTEXT = "Gemini was founded in 1111."` In a production environment, this would be replaced with a Vector Database querying mechanism.
2. **Prompt Engineering:** Utilize LangChain's `ChatPromptTemplate` to enforce strict constraints, instructing the LLM to get answers exclusively from the provided background information and decline queries outside this scope.
3. **LangChain Execution Pipeline (LCEL):** Use LangChain Expression Language (`chain = prompt | llm | StrOutputParser()`). It automatically passes the result of one step directly into the next.
4. **API Integration via FastAPI:** expose as a RESTful endpoint (`/ask`) using FastAPI, allowing integration with front-end applications or external services.

---

## 🚀 Quick Start Guide

This project is designed to be easily executable as a starting point for further development.

### 1. Install Dependencies
Ensure you have Python installed, then use pip to install the required packages:
```bash
pip install fastapi uvicorn langchain-openai python-dotenv pydantic
```

### 2. Configure Environment Variables
In the root directory of the project, create a file named `.env` to securely store your API credentials:
```text
URL=your_api_url_here
KEY=your_secret_api_key_here
```

### 3. Initialize the Server
Start the ASGI server using Python:
```bash
python main.py
```
The application will boot and listen for requests on `http://localhost:8000`.

### 4. API Usage Example
You can interact with the API. Send a POST request to:

`http://localhost:8000/ask`

**Request Payload (JSON):**
```json
{
  "question": "When was the company founded?"
}
```

**Response Payload:**
```json
{
  "answer": "Gemini was founded in 1111."
}
```

To observe the prompt constraints in action, try submitting an out-of-scope query (e.g., *"What is the capital of France?"*). The AI will adhere to its instructions and politely decline to provide an answer not found in the injected context.

---

### 🌟 Extensibility
This boilerplate provides a foundational architecture for AI application development. You can replace the static `COMPANY_CONTEXT` variable with a dedicated Vector Database (such as ChromaDB) to enable semantic search across documents.
