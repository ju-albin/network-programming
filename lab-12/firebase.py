import firebase_admin
from firebase_admin import credentials, db

cred = credentials.Certificate("labb-12-b808c-firebase-adminsdk-fbsvc-17cb2c4034.json")
firebase_admin.initialize_app(cred, {
    "databaseURL": "https://labb-12-b808c-default-rtdb.europe-west1.firebasedatabase.app/"
})

# 3. Hämta en referens till roten i databasen
ref = db.reference("/")

def send_message(name: str, text: str) -> None:
    if not name.strip() or not text.strip():
        return
    ref.push({"name": name.strip(), "text": text.strip()})

