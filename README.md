# Ollama Flet AI Helpdesk Agent

An AI-powered IT helpdesk chatbot built with Python, Flet, Ollama (Llama 3.1) and SQLite.

## Features

1. Check employee laptop details.
2. Create support tickets.
3. Check existing ticket status.

## Setup

    python -m venv venv
    venv\Scripts\activate          (Windows)
    pip install -r requirements.txt
    ollama pull llama3.1:8b
    ollama serve                   (skip if Ollama is already running)
    python main.py

The SQLite database `helpdesk.db` is created automatically on first run.

## Sample Employee IDs

EMP101, EMP102, EMP103

## Test Messages

1. Show me laptop details for EMP101.
2. Create a high-priority ticket for EMP102. My laptop Wi-Fi is not working.
3. Check the status of ticket 1.
4. Show me laptop details for EMP103.

## Notes

- Requires a recent Flet release (uses `ft.run`). On older Flet, replace it with `ft.app(target=main)`.
- Change the model in `config.py` (`OLLAMA_MODEL`) or set the `OLLAMA_HOST` environment variable.
