# 🔐 4FA Secure Dashboard

<img width="446" height="281" alt="image" src="https://github.com/user-attachments/assets/f217d186-c992-4fe1-adec-7ea74cfe4bed" />

A secure web application implementing **4-Factor Authentication (4FA)** using multiple verification layers to enhance user security.

---

## 🚀 Features

* 🔑 Username & Password Authentication
* 📧 OTP Verification (Email-based)
* 🧠 Face Recognition (Biometric Authentication)
* 🌍 IP/Location-based Access Validation
* 📊 User Dashboard after successful login

---

## 🛠️ Tech Stack

* **Backend:** Python (Flask)
* **Frontend:** HTML, CSS, JavaScript
* **Database:** SQLite
* **Libraries:** OpenCV, face_recognition, Flask extensions

---

## 📂 Project Structure

```
4FA-Secure-Dashboard/
│
├── static/
├── templates/
│   ├── base.html
│   ├── login.html
│   ├── register.html
│   ├── verify_otp.html
│   ├── verify_face.html
│   └── dashboard.html
│
├── app.py
├── routes.py
├── models.py
├── utils.py
├── config.py
├── extensions.py
├── requirements.txt
└── .gitignore
```

---

## ⚙️ Installation & Setup

### 1. Clone the repository

```
git clone https://github.com/LorensMishra/4FA-Secure-Dashboard.git
cd 4FA-Secure-Dashboard
```

### 2. Create virtual environment

```
python -m venv venv
venv\Scripts\activate   # Windows
```

### 3. Install dependencies

```
pip install -r requirements.txt
```

### 4. Run the application

```
python app.py
```

---

## 🔐 Authentication Flow

1. User logs in with username & password
2. OTP is sent and verified
3. Face recognition is performed
4. Location/IP is validated
5. Access granted to dashboard

---

## ⚠️ Security Notes

* `.env` file is not included (contains secrets)
* Database file is ignored
* Sensitive data should not be committed

---

## 📌 Future Improvements

* JWT-based authentication
* Deployment on cloud (Render/AWS)
* Improved UI/UX
* Multi-device support

---

## 👨‍💻 Author

**Lorens Mishra**
* MCA Student | Junior Software Engineer | AI Enthusiast

---

## ⭐ Contribution

Feel free to fork, improve, and submit pull requests.

---
