# Llama Chatbot

A small local chatbot web app built with Flask, LangChain, and Ollama. It uses the
`llama3` model and keeps the conversation context in the browser.

## Features

- Browser-based chat interface
- Flask JSON API
- Local inference through Ollama
- Simple terminal chat mode
- Conversation context sent with each request

## Requirements

- Windows 10 or Windows 11
- Python 3.10 or newer
- [Ollama](https://ollama.com/)

## Local setup

### 1. Clone the repository

```powershell
git clone https://github.com/FathimaMinhaZain/llamaChatbot.git
cd llamaChatbot
```

If you already downloaded the project, open PowerShell in the project folder.

### 2. Install Ollama and download the model

Install Ollama, then open a terminal and run:

```powershell
ollama pull llama3
```

Verify that Ollama is available:

```powershell
ollama list
```

### 3. Create and activate a virtual environment

```powershell
py -m venv venv
.\venv\Scripts\Activate.ps1
```

If PowerShell blocks script execution, allow activation for the current process:

```powershell
Set-ExecutionPolicy -Scope Process -ExecutionPolicy Bypass
.\venv\Scripts\Activate.ps1
```

### 4. Install Python dependencies

```powershell
python -m pip install --upgrade pip
python -m pip install flask langchain-core langchain-ollama
```

## Run the web app

With the virtual environment activated and Ollama running:

```powershell
python app.py
```

Open <http://127.0.0.1:5000> in a browser.

The app listens on `0.0.0.0:5000` and has Flask debug mode enabled.

## Run in the terminal

```powershell
python main.py
```

Type `exit` to stop the terminal chat.

## API

### `POST /api/chat`

Request body:

```json
{
  "question": "What is Python?",
  "context": ""
}
```

Response body:

```json
{
  "reply": "Python is...",
  "context": "\nUser: What is Python?\nBot: Python is..."
}
```

## Project structure

```text
app.py             Flask application and /api/chat endpoint
main.py            Ollama/LangChain model setup and terminal chat
templates/         HTML template
static/css/        Page styles
static/js/         Browser chat and context handling
venv/              Existing local virtual environment
chatbot/           Existing local virtual environment
```

## Troubleshooting

- **`ollama` is not recognized:** Reopen the terminal after installing Ollama.
- **Model is missing:** Run `ollama pull llama3`.
- **Cannot connect to Ollama:** Start Ollama and confirm `ollama list` succeeds.
- **Port 5000 is in use:** Stop the process using it or change the `port` value in `app.py`.
- **Module import error:** Confirm the virtual environment is activated and dependencies are installed.
