# Copyright (c) 2026 Aelsha Innovations. MIT License. Agentic AI Engineering from A to Z.
# An example to read for special S07. Not built and not deployed by us: we compared it with Docker's page.
# Its real name is Dockerfile. It expects an app.py and a requirements.txt of your own, which are not in this folder.
FROM python:3.13-slim
WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
# The next line copies everything in your folder. First make a file .dockerignore (see dockerignore.example).
# Without it, your .env with the keys goes into the box, too.
COPY . .
RUN useradd --create-home stella
USER stella
CMD exec uvicorn app:app --host 0.0.0.0 --port ${PORT:-8080}
