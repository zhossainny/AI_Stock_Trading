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


# --- Gradio Chat UI ---
with gr.Blocks() as demo:
    gr.Markdown("# 🚀 Quant Devin Code Generator (Designer, Backend, FrontEnd, Tester)")
    chatbot = gr.Chatbot(
        value=[{"role": "assistant", "content": """ 👋 Welcome to **Quant Devin Finance Code Generator**! Please put your requirements in this fashion so I can understand better or copy paste this reqs to try:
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
        type="messages")

    msg = gr.Textbox(label="Enter your requirements (Shift+Enter - next line, Enter - submit)")

    with gr.Row():
        send = gr.Button("🚀 Send", scale=2)
        clear = gr.ClearButton([msg, chatbot], scale=1)

    # 🔹 Add a file output component
    file_output = gr.File(
    label="Generated Files",
    type="filepath",
    file_types=[".py", ".txt", ".md"],
    file_count="multiple"   # ✅ allow multiple files
)

    def respond(user_message, chat_history):
        chat_history.append({"role": "user", "content": user_message})
        response = generate_code(user_message)

        import glob, os
        files = glob.glob("output/*")   # grab all files in output
        print(files)
        files = sorted(files, key=os.path.getctime, reverse=True)

        chat_history.append({"role": "assistant", "content": response})
        return "", chat_history, files   # ✅ return list of paths


    msg.submit(respond, [msg, chatbot], [msg, chatbot, file_output])
    send.click(respond, [msg, chatbot], [msg, chatbot, file_output])



if __name__ == "__main__":
    # demo.launch()
    demo.launch(server_name="0.0.0.0", server_port=8861, root_path="/qdavin")