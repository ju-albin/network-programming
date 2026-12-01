import queue
import tkinter as tk
from tkinter import scrolledtext
import firebase_admin
from firebase_admin import credentials, db

cred = credentials.Certificate("labb-12-b808c-firebase-adminsdk-fbsvc-17cb2c4034.json")
firebase_admin.initialize_app(cred, {
    "databaseURL": "https://labb-12-b808c-default-rtdb.europe-west1.firebasedatabase.app/"
})

# 3. Hämta en referens till roten i databasen
messages_ref = db.reference("/messages")

incoming_queue: queue.Queue = queue.Queue()

messages_stream = None

def send_message(name: str, text: str) -> None:
    if not name.strip() or not text.strip():
        return
    messages_ref.push({"name": name.strip(), "text": text.strip()})


def handle_message(message: dict) -> None:
    if not isinstance(message, dict):
        return

    name = message.get("name", "Anonymous")
    text = message.get("text", "")

    incoming_queue.put(f"{name}: {text}\n")


def stream_handler(incoming_data) -> None:
    if incoming_data.event_type == "put":
        if incoming_data.path == "/":
            if incoming_data.data:
                for _,message in incoming_data.data.items():
                    handle_message(message)
    else:
        handle_message(incoming_data.data)


def poll_queue(root: tk.Tk, chat_area: scrolledtext.ScrolledText) -> None:
    while not incoming_queue.empty():
        line = incoming_queue.get_nowait()

        chat_area.configure(state="normal")
        chat_area.insert(tk.END, line)
        chat_area.see(tk.END)
        chat_area.configure(state="disabled")

    root.after(100, lambda: poll_queue(root, chat_area))

def main() -> None: