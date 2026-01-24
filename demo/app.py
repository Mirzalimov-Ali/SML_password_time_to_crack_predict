import pandas as pd
import gradio as gr
import requests

# ===============================
# FASTAPI BACKEND URL
# ===============================
API_URL = "http://127.0.0.1:8000/predict"

# ===============================
# PREDICT VIA API
# ===============================
def predict_password(password: str):
    payload = {
        "id": 1,
        "password": password
    }

    response = requests.post(API_URL, json=payload, timeout=5)
    response.raise_for_status()
    result = response.json()

    return (
        result["predicted_time"],
        result["min_time"],
        result["max_time"],
        f"{result['strength_score']}/100",
        result["security_assessment"]
    )


# ===============================
# CUSTOM CSS
# ===============================
CUSTOM_CSS = """
body {
    display: flex;
    justify-content: center;
    align-items: center;
    height: 100vh; /* 100% высоты окна */
    margin: 0;
}

.gr-box {
    background: rgba(255, 255, 255, 0.05);
    backdrop-filter: blur(12px);
    border-radius: 20px;
    border: 1px solid rgba(255,255,255,0.08);
    padding: 30px;
    max-width: 500px;
    width: 100%;
    box-sizing: border-box;
}

h1 {
    text-align: center;
    font-size: 42px;
    font-weight: 800;
    margin-bottom: 20px;
    margin-top: 30px;
}

.gradient-text {
    background: linear-gradient(to right, #38bdf8, #22c55e);
    -webkit-background-clip: text;
    color: transparent;
}

.emoji {
    color: initial !important;
    margin-right: 8px;
}

button {
    background: linear-gradient(135deg, #22c55e, #38bdf8) !important;
    color: black !important;
    font-size: 20px !important;
    font-weight: 700 !important;
    border-radius: 14px !important;
    height: 60px !important;
    width: 100%;
    margin-bottom: 40px;
    margin-top: 10px;
}

label span,
.gr-label span {
    background: transparent !important;
    box-shadow: none !important;
    padding: 0 !important;
}

.gr-row, .gr-column {
    display: flex;
    justify-content: center;
    align-items: center;
    flex-direction: column;
}

footer { 
    display: none !important; 
}
"""

# ===============================
# UI
# ===============================
with gr.Blocks(css=CUSTOM_CSS, theme=gr.themes.Soft()) as demo:

    gr.Markdown("""
    <h1>
        <span class="emoji">🔐</span>
        <span class="gradient-text">Password Crack Time Predictor</span>
    </h1>
    """)

    with gr.Row():
        with gr.Column(scale=2):
            gr.Markdown("### 📝 Enter Password")
            password_input = gr.Textbox(label="Password", placeholder="Type your password here...")

    predict_btn = gr.Button("🚀 Predict")

    with gr.Row():
        predicted_time = gr.Textbox(label="Predicted Crack Time")
        min_time = gr.Textbox(label="Minimum Crack Time")
        max_time = gr.Textbox(label="Maximum Crack Time")

    with gr.Row():
        strength_score = gr.Textbox(label="Strength Score")
        security_assessment = gr.Textbox(label="Security Assessment")

    predict_btn.click(
        predict_password,
        inputs=[password_input],
        outputs=[predicted_time, min_time, max_time, strength_score, security_assessment]
    )


if __name__ == "__main__":
    demo.launch(
        css=CUSTOM_CSS,
        theme=gr.themes.Soft()
    )