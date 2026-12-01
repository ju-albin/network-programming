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
    global messages_stream

    root = tk.Tk()
    root.title("Firebase Chatt - Labb 12")

    chat_area = scrolledtext.ScrolledText(root, state="disabled", width=50, height=20)
    chat_area.pack(padx=10, pady=10)

    top_frame = tk.Frame(root)
    top_frame.pack(fill="x", padx=10)
    tk.Label(top_frame, text="Namn:").pack(side="left")
    name_entry = tk.Entry(top_frame, width=20)
    name_entry.insert(0, "Student")
    name_entry.pack(side="left", padx=5)

    bottom_frame = tk.Frame(root)
    bottom_frame.pack(fill="x", padx=10, pady=10)
    msg_entry = tk.Entry(bottom_frame, width=36)
    msg_entry.pack(side="left", padx=(0, 5))

    def on_send(event=None) -> None:
        send_message(name_entry.get(), msg_entry.get())
        if msg_entry.get().strip():
            msg_entry.delete(0, tk.END)

    send_btn = tk.Button(bottom_frame, text="Skicka", command=on_send)
    send_btn.pack(side="left")
    msg_entry.bind("<Return>", on_send)

    # Starta lyssnaren mot /messages och börja polla kön
    messages_stream = messages_ref.listen(stream_handler)
    poll_queue(root, chat_area)

    def on_closing() -> None:
        root.destroy()
        if messages_stream is not None:
            messages_stream.close()

    root.protocol("WM_DELETE_WINDOW", on_closing)
    root.mainloop()


if __name__ == "__main__":
    main()