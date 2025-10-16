# Firebase API Integration
import firebase_admin
from firebase_admin import credentials, firestore

def init_firebase():
    cred = credentials.Certificate("path/to/serviceAccountKey.json")
    firebase_admin.initialize_app(cred)
    return firestore.client()

def store_emotion_score(db, user_id, score):
    doc_ref = db.collection("users").document(user_id)
    doc_ref.set({"emotion_score": score}, merge=True)
