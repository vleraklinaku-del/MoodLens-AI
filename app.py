
import gradio as gr
from transformers import pipeline

# Load the emotion classification model on CPU
MODEL = "bhadresh-savani/distilbert-base-uncased-emotion"

classifier = pipeline(
    "text-classification",
    model=MODEL,
    device=-1,
    top_k=None
)

# Maximum allowed input length
MAX_LENGTH = 500


def analyze_emotion(text):

    # Safety and input validation
    if not text or not text.strip():
        raise gr.Error("Please enter some text.")

    if len(text) > MAX_LENGTH:
        raise gr.Error("Please enter a maximum of 500 characters.")

    # Analyze the text
    results = classifier(text, truncation=True)[0]

    # Return emotions and confidence scores
    emotions = {
        result["label"].capitalize(): result["score"]
        for result in results
    }

    return emotions


# Create the web interface
demo = gr.Interface(
    fn=analyze_emotion,
    inputs=gr.Textbox(
        lines=5,
        label="Enter your text",
        placeholder="Write something here..."
    ),
    outputs=gr.Label(
        num_top_classes=6,
        label="Detected Emotions"
    ),
    title="MoodLens AI",
    description=(
        "Discover the emotion behind your words. "
        "Enter English text of up to 500 characters. "
        "Do not enter personal or sensitive information."
    ),
    examples=[
        ["I am so happy that I passed my exam!"],
        ["I really miss my friends."],
        ["I cannot believe how unfair this is!"],
        ["I am nervous about tomorrow."],
        ["I love spending time with my family."],
        ["Wow, I did not expect that!"]
    ],
    theme=gr.themes.Soft(),
    flagging_mode="never",
    analytics_enabled=False
)

# Start the web server
if __name__ == "__main__":
    demo.launch(
        server_name="0.0.0.0",
        server_port=7860
    )
