# firebase_users_setup.py
import firebase_admin
from firebase_admin import credentials, firestore

# Firebase key path (update if path changes)
FIREBASE_KEY_PATH = r"C:\Users\Admin\Downloads\medicalremindersystem-firebase-adminsdk-fbsvc-1f9d596810.json"

# Initialize Firebase
if not firebase_admin._apps:
    cred = credentials.Certificate(FIREBASE_KEY_PATH)
    firebase_admin.initialize_app(cred)

# Firestore client
db = firestore.client()

# Dummy users data
users = [
    {
        "name": "John Doe",
        "email": "patient1@example.com",
        "role": "patient"
    },
    {
        "name": "Alice Smith",
        "email": "caretaker1@example.com",
        "role": "caretaker"
    }
]

# Add users to Firestore
for user in users:
    user_ref = db.collection("users").add(user)
    print(f"✅ Added {user['role']} with ID: {user_ref[1].id}")

# Fetch and print all users
print("\n📌 Current Users in Firebase:")
users_ref = db.collection("users").stream()
for user in users_ref:
    print(f"{user.id} => {user.to_dict()}")
