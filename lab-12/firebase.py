import queue
import tkinter as tk
import tkinter.scrolledtext as tksctxt
import firebase_admin
from firebase_admin import credentials, db

cred = credentials.Certificate("firebase.json")
firebase_admin.initialize_app(cred, {
    "databaseURL": "https://labb-12-b808c-default-rtdb.europe-west1.firebasedatabase.app/"
})

message_ref = db.reference("/messages")
incoming_queue: queue.Queue[str] = queue.Queue()
message_stream = None


class Application(tk.Frame):
    def __init__(self, master=None):
        super().__init__(master)
        self.pack()
        self.create_widgets()

    def create_widgets(self):
        # Rad 1: namn och rensa-knapp (ersätter IP:port och connect i Labb 8)
        self.groupTop = tk.LabelFrame(self, bd=0)
        self.groupTop.pack(side="top", pady=(8, 4))

        tk.Label(self.groupTop, text="name", padx=8).pack(side="left")
        self.nameIn = tk.Entry(self.groupTop, width=20)
        self.nameIn.insert(0, "Student")
        self.nameIn.pack(side="left")

        tk.Label(self.groupTop, padx=4).pack(side="left")
        self.clearButton = tk.Button(self.groupTop, text="clr msg", command=clearButtonClick)
        self.clearButton.pack(side="left")

        # Rad 2: chattfönster
        self.msgText = tksctxt.ScrolledText(self, height=15, width=42, state=tk.DISABLED)
        self.msgText.pack(side="top", padx=10, pady=4)

        # Rad 3: skicka meddelande
        self.groupSend = tk.LabelFrame(self, bd=0)
        self.groupSend.pack(side="top", pady=(4, 8))

        tk.Label(self.groupSend, text="message", padx=8).pack(side="left")
        self.textIn = tk.Entry(self.groupSend, width=32)
        self.textIn.bind("<Return>", sendMessage)
        self.textIn.pack(side="left")

        tk.Label(self.groupSend, padx=4).pack(side="left")
        self.sendButton = tk.Button(self.groupSend, text="send", command=sendMessage)
        self.sendButton.pack(side="left")

        self.textIn.focus_set()


def clearButtonClick():
    g_app.msgText.configure(state=tk.NORMAL)
    g_app.msgText.delete(1.0, tk.END)
    g_app.msgText.see(tk.END)
    g_app.msgText.configure(state=tk.DISABLED)


def printToMessage(message: str):
    g_app.msgText.configure(state=tk.NORMAL)
    g_app.msgText.insert(tk.END, message + "\n")
    g_app.msgText.see(tk.END)
    g_app.msgText.configure(state=tk.DISABLED)


def sendMessage(event=None):
    name = g_app.nameIn.get().strip()
    text = g_app.textIn.get().strip()
    if name and text:
        message_ref.push({"name": name, "text": text})
        g_app.textIn.delete(0, tk.END)


def handleMessage(message):
    if isinstance(message, dict):
        name = message.get("name", "Anonymous")
        text = message.get("text", "")
        incoming_queue.put(f"{name}: {text}")


def streamHandler(incoming_data):
    if incoming_data.event_type == "put" and incoming_data.data:
        if incoming_data.path == "/" and isinstance(incoming_data.data, dict):
            for msg in incoming_data.data.values():
                handleMessage(msg)
        else:
            handleMessage(incoming_data.data)


def pollQueue():
    while not incoming_queue.empty():
        printToMessage(incoming_queue.get_nowait())
    g_root.after(100, pollQueue)


def on_closing():
    g_root.destroy()
    if message_stream is not None:
        message_stream.close()


g_root = tk.Tk()
g_root.title("Firebase chat")
g_app = Application(master=g_root)

message_stream = message_ref.listen(streamHandler)
g_root.after(100, pollQueue)
g_root.protocol("WM_DELETE_WINDOW", on_closing)

g_app.mainloop()