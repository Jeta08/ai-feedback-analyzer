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

To be added after cloud deployment.

### Limitations

The model is designed for English-language text and classifies feedback as positive or negative. It may struggle with sarcasm, neutral statements and mixed opinions.

### CONTRIBUTIONS

To be completed with the names and actual contributions of each group member.