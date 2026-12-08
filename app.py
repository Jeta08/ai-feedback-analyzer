
import gradio as gr
from transformers import pipeline

classifier = pipeline(
    "sentiment-analysis",
    model="./model",
    tokenizer="./model",
    device=-1
)

def analyze_feedback(text):

    if not text or not text.strip():
        return "Please enter some feedback."

    if len(text) > 1000:
        return "Input is too long. Maximum 1000 characters."

    result = classifier(
        text,
        truncation=True,
        max_length=512
    )[0]

    label = result["label"]
    confidence = result["score"] * 100

    return (
        f"Sentiment: {label}\n"
        f"Confidence: {confidence:.2f}%"
    )

demo = gr.Interface(
    fn=analyze_feedback,

    inputs=gr.Textbox(
        lines=5,
        label="Customer Feedback",
        placeholder="Enter an English customer review..."
    ),

    outputs=gr.Textbox(
        label="Analysis Result"
    ),

    title="AI Customer Feedback Analyzer",

    description=(
        "Analyze customer feedback using AI. "
        "Maximum 1000 characters. "
        "Do not enter personal or confidential information."
    ),

    examples=[
        ["The service was excellent!"],
        ["The product arrived broken."],
        ["I really enjoyed my experience."]
    ],

    flagging_mode="never",
    analytics_enabled=False
)

if __name__ == "__main__":
    demo.launch(
        server_name="0.0.0.0",
        server_port=7860,
        share=False
    )
