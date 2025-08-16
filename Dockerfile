FROM python:3.11-slim

WORKDIR /app

COPY . /app

RUN pip install --no-cache-dir --upgrade pip \
    && pip install --no-cache-dir python-telegram-bot[webhook] python-dotenv

ENV PORT=8080

CMD ["python", "main.py"]