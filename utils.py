import cv2
import numpy as np
import base64
import requests
import random
from flask_mail import Message
from extensions import mail

def generate_otp():
    return str(random.randint(100000, 999999))

def send_otp_email(to_email, otp):
    print(f"--- LOCAL TESTING: OTP for {to_email} is {otp} ---")
    msg = Message("Your Login OTP", recipients=[to_email])
    msg.body = f"Your OTP for login is: {otp}\nIt will expire in 5 minutes."
    try:
        mail.send(msg)
        return True
    except Exception as e:
        print(f"Failed to send email: {e}")
        return False

def get_ip_location(ip_address):
    """
    Fetch location for an IP address using ip-api.com
    Note: In local dev, IP will be 127.0.0.1 which won't return a real location.
    We return a placeholder for localhost.
    """
    if ip_address in ['127.0.0.1', '::1', None]:
        return "Localhost"
    
    try:
        response = requests.get(f"http://ip-api.com/json/{ip_address}").json()
        if response['status'] == 'success':
            return f"{response['city']}, {response['country']}"
    except Exception as e:
        print(f"Error fetching IP location: {e}")
    
    return "Unknown"

# Load OpenCV's face detector (Haar Cascade)
face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + 'haarcascade_frontalface_default.xml')

def extract_face(base64_image):
    """
    Extracts the face region from a base64 encoded image using OpenCV.
    Returns the cropped face image as a numpy array, or None if no face is found.
    """
    try:
        # Decode base64
        encoded_data = base64_image.split(',')[1]
        nparr = np.frombuffer(base64.b64decode(encoded_data), np.uint8)
        img = cv2.imdecode(nparr, cv2.IMREAD_COLOR)
        
        # Convert to grayscale
        gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
        
        # Detect faces
        faces = face_cascade.detectMultiScale(gray, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30))
        
        if len(faces) == 0:
            return None
            
        # Get the largest face
        x, y, w, h = max(faces, key=lambda rect: rect[2] * rect[3])
        face_img = gray[y:y+h, x:x+w]
        
        # Resize to standard size for LBPH
        face_img = cv2.resize(face_img, (100, 100))
        return face_img
        
    except Exception as e:
        print(f"Error processing face: {e}")
        return None

def verify_face(stored_face_encoding, new_face_img):
    """
    Compare a stored face with a newly captured face.
    Since we are using LBPH, we need to train a recognizer with the stored face
    and predict the new face.
    """
    if stored_face_encoding is None or new_face_img is None:
        return False
        
    try:
        # stored_face_encoding is a json array string, convert back to numpy
        import json
        stored_face_list = json.loads(stored_face_encoding)
        stored_face = np.array(stored_face_list, dtype=np.uint8)
        
        # Train a one-off LBPH recognizer
        recognizer = cv2.face.LBPHFaceRecognizer_create()
        recognizer.train([stored_face], np.array([1]))
        
        # Predict
        label, confidence = recognizer.predict(new_face_img)
        
        # Confidence: 0 is perfect match. For LBPH, < 50 is good, < 100 is okay.
        # This threshold might need tuning.
        if confidence < 80:
            return True
        return False
        
    except Exception as e:
        print(f"Error verifying face: {e}")
        return False
