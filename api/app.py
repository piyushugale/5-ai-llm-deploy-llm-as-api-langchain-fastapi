from fastapi import FastAPI
from langchain_core.prompts import ChatPromptTemplate
from langchain_openai import ChatOpenAI
from langchain_ollama import OllamaLLM
from dotenv import load_dotenv
from pydantic import BaseModel
import uvicorn
import os

load_dotenv()

os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")

app = FastAPI(title="Langchain Server", description="Langchain Server", version="1.0.0")

# Define request models
class TopicRequest(BaseModel):
    topic: str

class AIResponse(BaseModel):
    response: str

# Define models for the fastapi app
model_openai = ChatOpenAI()
model_ollama = OllamaLLM(model="llama2")

prompt1 = ChatPromptTemplate.from_template("Write me an essay about {topic}")
prompt2 = ChatPromptTemplate.from_template("Write me a poem about {topic}")

# Define simple API routes
@app.get("/")
async def root():
    return {"message": "Welcome to Langchain Server"}

@app.post("/openai", response_model=AIResponse)
async def openai_endpoint(request: TopicRequest):
    chain = prompt1 | model_openai
    response = chain.invoke({"topic": request.topic})
    return AIResponse(response=response.content)

@app.post("/essay", response_model=AIResponse)
async def essay_endpoint(request: TopicRequest):
    chain = prompt1 | model_openai
    response = chain.invoke({"topic": request.topic})
    return AIResponse(response=response.content)

@app.post("/poem", response_model=AIResponse)
async def poem_endpoint(request: TopicRequest):
    chain = prompt2 | model_ollama
    response = chain.invoke({"topic": request.topic})
    return AIResponse(response=response)


if __name__ == "__main__":
    uvicorn.run(app, host="localhost", port=8000)







