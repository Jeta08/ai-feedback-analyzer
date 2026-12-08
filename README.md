# AI Customer Feedback Analyzer

## NSSA-102 – AI & Contemporary Computing Final Project

### Project Overview

The AI Customer Feedback Analyzer is an AI-powered service designed to help businesses automatically classify customer feedback as positive or negative.

### AI Model

- Model: distilbert/distilbert-base-uncased-finetuned-sst-2-english
- Task: Sentiment analysis
- Hardware: CPU

### Technologies Used

- Python 3.12
- Hugging Face Transformers
- PyTorch
- Gradio
- Docker
- Docker Hub
- GitHub
- Railway

### Safety and Privacy

- Maximum input length of 1,000 characters.
- Empty inputs are rejected.
- Users are advised not to enter personal or confidential information.
- The application does not intentionally store customer feedback.
- Analytics and flagging are disabled.

### How to Run the Application

Run the following command:

`docker run -p 7860:7860 jetarecica/feedback-analyzer:v1`

Open http://localhost:7860 in your browser.

### Docker Hub

https://hub.docker.com/r/jetarecica/feedback-analyzer

### Public URL

https://feedback-analyzer-production-95c74ea5.up.railway.app/

### Limitations

The model is designed for English-language text and classifies feedback as positive or negative. It may struggle with sarcasm, neutral statements and mixed opinions.

### CONTRIBUTIONS

Jeta Recica - Python development, Hugging Face model integration, Gradio interface, Docker image creation and cloud deployment through Railway.
Alena Blakaj - AI model research, sentiment analysis testing, accuracy evaluation, safety and privacy testing, and documentation of model limitations.
Tuana Haskuka - GitHub documentation, research on the problem and target audience, PowerPoint preparation, system architecture explanation and public website testing.
