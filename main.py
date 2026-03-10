import os
import uvicorn
from dotenv import load_dotenv
from fastapi import FastAPI
from pydantic import BaseModel
from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

load_dotenv()
BASE_URL = os.getenv("URL")
API_KEY = os.getenv("KEY")
app = FastAPI()

COMPANY_CONTEXT = "Gemini was founded in 1111."

def get_rag_chain():
    llm = ChatOpenAI(
        model="gemini-2.0-flash",
        openai_api_key=API_KEY,
        openai_api_base=BASE_URL,
        temperature=0.7
    )

    prompt = ChatPromptTemplate.from_template("""
    You are a professional assistant. Please answer the user's question strictly based on the background information provided below.
    If the background information does not mention the relevant content, please honestly answer, "Sorry, I do not have sufficient information to answer this question."

    Background Information：
    {context}

    User's question：{question}
    """)

    chain = prompt | llm | StrOutputParser()
    return chain

rag_chain = get_rag_chain()


class QuestionRequest(BaseModel):
    question: str

@app.post("/ask")
async def ask_ai(request: QuestionRequest):
    try:
        response = rag_chain.invoke({
            "context": COMPANY_CONTEXT,
            "question": request.question
        })

        return {"answer": response}

    except Exception as e:
        return {"error": f"Error：{str(e)}"}

uvicorn.run(app, host="0.0.0.0", port=8000)