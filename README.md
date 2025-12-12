# Marketing Text Generation API
A FastAPI based service that generates short marketing descriptions using Ollama Cloud models. It provides a simple REST endpoint for text generation with request level logging, correlation IDs, modular architecture, and dockerized deployment.
## Overview
This service acts as a lightweight orchestration layer between client applications and Ollama’s cloud hosted large language models. It handles request validation, prompt templating, logging, and upstream model calls. The API is designed for digital marketing tools that need short, high quality product descriptions on demand.
## Features
- FastAPI backend with async request handling
- Modular Ollama client for clean separation of concerns
- Structured logging with correlation IDs
- Docker and docker compose support
- Environment based configuration
- Simple REST endpoint for text generation
## Architecture
The service is structured into clear modules:
```
app/
  main.py                 FastAPI entrypoint and middleware
  config.py               Environment variable loading (Pydantic BaseSettings)
  logging_config.py       Logging setup and request correlation
  api/
    routes_description.py Route definitions for text generation
  services/
    ollama_client.py      Upstream request logic for Ollama Cloud
  models/
    description_request.py  Input schema
    description_response.py Output schema
```
Each layer has a single responsibility. Routes stay thin, business logic lives in the service layer, and configuration stays isolated.
## API Endpoint
### POST /v1/generate-description
Request body:
```
{
  "productName": "USB Hub",
  "tone": "Informative"
}
```
Response:
```
{
  "description": "Streamline your workstation with our high‑performance USB hub, delivering lightning‑fast data transfer and reliable power across seven ports while maintaining a sleek, compact design. Optimize productivity and eliminate clutter with plug‑and‑play simplicity."
}
```
If the upstream model fails, the service returns a `502 Bad Gateway` with a clear error message.
## Environment Variables
Environment variables must be supplied at runtime. They are not included inside the Docker image.
```
OLLAMA_API_URL=https://ollama.com
OLLAMA_API_KEY=your-api-key
MODEL_NAME=llama3.1:70b-cloud
```
These values can be supplied through `docker.env`, docker compose, or your production orchestrator.
## Running Locally
Install dependencies:
```
pip install -r requirements.txt
```
Start the server
```
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```
Open API docs:
```
http://localhost:8000/docs
```
## Docker Setup
Build the image
```
docker build -t product-description-api .
```
Run the container
```
docker run -p 8000:8000 \
  -e OLLAMA_API_URL=https://api.ollama.com \
  -e OLLAMA_API_KEY=your-key \
  -e MODEL_NAME=llama3.1:70b-cloud \
  marketing-llm-api

```
## Docker Compose
docker.env
```
OLLAMA_API_URL=https://ollama.com
OLLAMA_API_KEY=your-key
MODEL_NAME=llama3.1:70b-cloud
```
Start the service:
```
docker compose up --build
```
## Common Issues
### 502 Bad Gateway
Usually caused by:
- Missing or empty environment variables
- Incorrect model name
- Invalid Ollama API key
- No network access to Ollama Cloud
Check logs:
```
docker compose logs -f api
```