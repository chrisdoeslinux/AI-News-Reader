# Dockerfile for cyber_news_personas
FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

ENV PYTHONUNBUFFERED=1 \
    PERSONA_ID=ciso \
    DRY_RUN=""

CMD ["/bin/sh", "-c", "python -m cyber_news_personas.cli --persona ${PERSONA_ID} ${DRY_RUN}"]
