# LangChain API Server

A FastAPI-based server that provides AI text generation endpoints using OpenAI and Ollama (Llama2) models.

## Features

- **Essay Generation**: Create essays on any topic using OpenAI
- **Poem Generation**: Generate poems using Ollama (Llama2)
- **RESTful API**: Clean, documented endpoints
- **Streamlit Frontend**: User-friendly web interface

## Files

- `app.py` - FastAPI server with AI endpoints
- `client.py` - Streamlit web application frontend

## Setup

### Prerequisites
- Python 3.10+
- Virtual environment
- OpenAI API key (for essay generation)
- Ollama installed and running (for poem generation)

### Installation
```bash
# Activate virtual environment
.\venv\Scripts\Activate.ps1

# Install dependencies
pip install -r requirements.txt

# Install Ollama (if not already installed)
# Download from https://ollama.ai
```

### Start Ollama Service
```bash
# Start Ollama service
ollama serve

# Pull Llama2 model
ollama pull llama2
```

## 🚀 Running the Application

### 1. Start FastAPI Server
```bash
cd api
python app.py
```
Server runs on: http://localhost:8000

### 2. Start Streamlit Client (in new terminal)
```bash
cd api
streamlit run client.py
```
Frontend runs on: http://localhost:8501

## 📡 API Endpoints

### POST `/essay`
Generate an essay on a given topic using OpenAI.

**Request:**
```json
{
  "topic": "artificial intelligence"
}
```

**Response:**
```json
{
  "response": "Generated essay content..."
}
```

### POST `/poem`
Generate a poem on a given topic using Ollama (Llama2).

**Request:**
```json
{
  "topic": "nature"
}
```

**Response:**
```json
{
  "response": "Generated poem content..."
}
```

### GET `/docs`
Interactive API documentation (Swagger UI)

### GET `/`
Welcome message

## 🔧 Configuration

- Set your OpenAI API key in `.env` file:
  ```
  OPENAI_API_KEY=your_api_key_here
  ```

## 📱 Usage

1. Open http://localhost:8501 in your browser
2. Enter a topic in the essay input field
3. Enter a topic in the poem input field
4. View generated content

## 🐛 Troubleshooting

- **Connection Error**: Ensure FastAPI server is running on port 8000
- **Ollama Error**: Make sure Ollama service is running and llama2 model is pulled
- **OpenAI Error**: Verify your API key is set correctly

## 📚 Dependencies

- FastAPI
- Uvicorn
- LangChain
- OpenAI
- Ollama
- Streamlit
- Requests
- Python-dotenv

