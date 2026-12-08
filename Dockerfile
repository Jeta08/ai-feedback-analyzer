
FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir torch==2.8.0 --index-url https://download.pytorch.org/whl/cpu

RUN pip install --no-cache-dir -r requirements.txt

COPY download_model.py .

RUN python download_model.py

COPY app.py .

ENV HF_HUB_OFFLINE=1
ENV GRADIO_ANALYTICS_ENABLED=False

EXPOSE 7860

CMD ["python", "app.py"]
