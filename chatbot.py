"""
Project: chatbot disease diagnosis
Description: This project is a chat in the field of medical diagnosis and advice.
Author: AmirMohammad Makvandi
team: DevLosso
Version: 1.0
How to run: Place the chat_dataset.csv file next to the Python file and run it, then start chatting with the bot.
"""
import os
import pandas as pd
from rich.console import Console
from rich.text import Text
from rich.panel import Panel

console = Console()

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CSV_PATH = os.path.join(BASE_DIR, "chat_dataset.csv")
chat_df = pd.read_csv(CSV_PATH) 

def bot(msg):
    console.print(Text(f"Losso AI: {msg}", style="bold magenta"))

def you(msg):
    console.print(Text(f"You: {msg}", style="bold cyan"))

def get_response(user_msg):
    user_msg = user_msg.lower()

    for _, row in chat_df.iterrows():
        if str(row["input"]).lower() in user_msg:
            return row["response"]

    return "I didn't understand that. Try something else"

console.print(Panel.fit("Losso AI Chatbot Started", style="bold green"))

while True:
    msg = input(">>> ")

    if msg.lower() in ["exit", "quit", "bye"]:
        bot("Goodbye! Stay healthy")
        break

    you(msg)

    response = get_response(msg)
    bot(response)