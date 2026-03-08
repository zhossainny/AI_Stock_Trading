#!/usr/bin/env python
import os
import warnings
import gradio as gr
from myengineeringteam.crew import EngineeringTeam

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

# Ensure output directory exists
os.makedirs("output", exist_ok=True)


def generate_code(requirements: str):
    inputs = {
        "requirements": requirements,
        "module_name": "TBD.py",       # placeholder
        "class_name": "TBDClass",      # placeholder
    }
    result = EngineeringTeam().crew().kickoff(inputs=inputs)
    return f"✅ Code generation complete.\n\n{result}"


# Custom CSS to match the landing page
custom_css = """
:root {
    --primary: #00d4ff;
    --secondary: #00ff94;
    --accent: #ff00d0;
    --dark-bg: #0a1920;
    --dark-bg-light: #142028;
    --text-light: #f1f1f1;
    --text-gray: #b0b0b0;
}

.gradio-container {
    background: linear-gradient(135deg, var(--dark-bg), #203a43, #2c5364) !important;
    color: var(--text-light) !important;
    font-family: 'Segoe UI', Roboto, Arial, sans-serif !important;
    min-height: 100vh;
}

.gr-button {
    background: linear-gradient(to right, var(--primary), var(--secondary)) !important;
    color: var(--dark-bg) !important;
    border: none !important;
    font-weight: bold !important;
    border-radius: 8px !important;
}

.gr-button:hover {
    transform: translateY(-2px);
    box-shadow: 0 5px 15px rgba(0, 212, 255, 0.3) !important;
}

.gr-button:active {
    transform: translateY(0);
}

.chatbot-box {
    background: rgba(255, 255, 255, 0.05) !important;
    border: 1px solid rgba(0, 212, 255, 0.1) !important;
    border-radius: 16px !important;
    padding: 15px !important;
}

.gr-markdown {
    color: var(--text-light) !important;
}

.gr-markdown h1 {
    background: linear-gradient(to right, var(--primary), var(--secondary), var(--accent)) !important;
    -webkit-background-clip: text !important;
    -webkit-text-fill-color: transparent !important;
    text-shadow: 0 0 15px rgba(0, 212, 255, 0.3) !important;
    text-align: center !important;
    margin-bottom: 20px !important;
}

.gr-markdown h3 {
    color: var(--primary) !important;
    margin-bottom: 15px !important;
}

.gr-textbox {
    background: rgba(255, 255, 255, 0.05) !important;
    border: 1px solid rgba(0, 212, 255, 0.1) !important;
    color: var(--text-light) !important;
    border-radius: 8px !important;
    padding: 12px !important;
}

.gr-textbox:focus {
    border-color: var(--primary) !important;
    box-shadow: 0 0 0 2px rgba(0, 212, 255, 0.2) !important;
}

.gr-chatbot .user, .gr-chatbot .assistant {
    padding: 16px !important;
    border-radius: 16px !important;
    margin: 8px 0 !important;
}

.gr-chatbot .user {
    background: rgba(0, 212, 255, 0.1) !important;
    border-left: 4px solid var(--primary) !important;
}

.gr-chatbot .assistant {
    background: rgba(0, 255, 148, 0.1) !important;
    border-left: 4px solid var(--secondary) !important;
}

.file-box {
    background: rgba(255, 255, 255, 0.05) !important;
    border: 1px solid rgba(0, 212, 255, 0.1) !important;
    border-radius: 16px !important;
    color: var(--text-light) !important;
    padding: 15px !important;
    height: 100% !important;
}

.file-box:hover {
    border-color: var(--primary) !important;
}

.clear-btn {
    background: rgba(255, 255, 255, 0.1) !important;
    color: var(--text-light) !important;
    border-radius: 8px !important;
}

.clear-btn:hover {
    background: rgba(255, 255, 255, 0.2) !important;
}

.send-btn {
    background: linear-gradient(to right, var(--primary), var(--secondary)) !important;
}

.gr-interface {
    background: transparent !important;
}

.gr-component {
    background: rgba(255, 255, 255, 0.05) !important;
    border-radius: 16px !important;
    border: 1px solid rgba(0, 212, 255, 0.1) !important;
    padding: 20px !important;
}

.footer {
    text-align: center;
    padding: 20px;
    color: var(--text-gray);
    font-size: 0.9em;
    margin-top: 30px;
    border-top: 1px solid rgba(0, 212, 255, 0.1);
}

.gr-column {
    gap: 20px !important;
}

.gr-row {
    gap: 20px !important;
}
"""

# --- Gradio Chat UI ---
with gr.Blocks(css=custom_css, theme=gr.themes.Default(primary_hue="cyan")) as demo:
    gr.Markdown("""
    <div style='text-align: center;'>
        <h1>🚀 Quant Devin Code Generator</h1>
        <p style='color: #b0b0b0;'>Designer, Backend, FrontEnd, Tester</p>
    </div>
    """)
    
    with gr.Row():
        # Left side = Chatbot (2/3 width)
        with gr.Column(scale=2):
            chatbot = gr.Chatbot(
                value=[{"role": "assistant", "content": """👋 Welcome to **Quant Devin Finance Code Generator**!  Please put your requirements in this fashion or copy paste this example:

A simple account management system for a trading simulation platform.
The system should allow users to create an account, deposit funds, and withdraw funds.
The system should allow users to record that they have bought or sold shares, providing a quantity.
The system should calculate the total value of the user's portfolio, and the profit or loss from the initial deposit.
The system should be able to report the holdings of the user at any point in time.
The system should be able to report the profit or loss of the user at any point in time.
The system should be able to list the transactions that the user has made over time.
The system should prevent the user from withdrawing funds that would leave them with a negative balance, or
from buying more shares than they can afford, or selling shares that they don't have.
The system has access to a function get_share_price(symbol) which returns the current price of a share, and includes a test implementation that returns fixed prices for AAPL, TSLA, GOOGL.
"""}],
                type="messages",
                height=500,
                elem_classes="chatbot-box"
            )

            msg = gr.Textbox(
                label="Enter your requirements (Shift+Enter = new line, Enter = submit)",
                lines=3
            )

            with gr.Row():
                send = gr.Button("🚀 Generate Code", scale=2, elem_classes="send-btn")
                clear = gr.ClearButton([msg, chatbot], value="🗑️ Clear Chat", scale=1, elem_classes="clear-btn")

        # Right side = Generated Files (1/3 width)
        with gr.Column(scale=1):
            gr.Markdown("### 📂 Generated Files")
            file_output = gr.File(
                label="",
                file_types=[".py", ".txt", ".md"],
                file_count="multiple",
                elem_classes="file-box"
            )
    
    gr.Markdown("""
    <div class='footer'>
        &copy; 2025 Quant Dev Agentic AI — All Rights Reserved
    </div>
    """)

    def respond(user_message, chat_history):
        chat_history.append({"role": "user", "content": user_message})
        response = generate_code(user_message)

        import glob, os
        files = glob.glob("output/*")   # grab all files in output
        print(files)
        files = sorted(files, key=os.path.getctime, reverse=True)

        chat_history.append({"role": "assistant", "content": response})
        return "", chat_history, files   # return list of paths

    msg.submit(respond, [msg, chatbot], [msg, chatbot, file_output])
    send.click(respond, [msg, chatbot], [msg, chatbot, file_output])

if __name__ == "__main__":
    demo.launch(server_name="0.0.0.0", server_port=8861, root_path="/qdavin")