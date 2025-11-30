FROM python:3.10

WORKDIR /app

RUN apt-get update && apt-get install -y \
    portaudio19-dev \
    && rm -rf /var/lib/apt/lists/*

COPY requirement.text .

RUN pip install --no-cache-dir -r requirement.text

COPY stt.py .
COPY GUI.py .
COPY app.py .

COPY vosk-model-small-en-us-0.15 ./vosk-model-small-en-us-0.15

CMD ["python", "app.py"]
