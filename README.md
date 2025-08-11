# Spam Detection Web Application

This project is a **Spam Detection Web App** built with Python. It classifies messages as **Ham (Not Spam)** or **Spam** using a machine learning model.

---

## 📦 Requirements

- Python **3.12.2**
- Virtual environment for dependency management

---

## ⚙️ Setup Instructions

### 1️⃣ Clone or Download the Project  
Download the project folder to your local machine.

---

### 2️⃣ Create a Virtual Environment  
In the project folder, run:

```bash
python3 -m venv aidiproject
```
---

### 3️⃣ Activate the Virtual Environment  

```bash
source aidiproject/bin/activate
```

---

### 4️⃣ Install Dependencies  

Make sure you are in the virtual environment, then run:

```bash
pip3 install -r requirement.txt
```

---

### 5️⃣ Run the Web Application  

```bash
python3 app.py
```

---

## 🌐 Access the Web App

Once the app is running, open your browser and go to:  

[http://127.0.0.1:8080/](http://127.0.0.1:8080/)

---

## 📝 Sample Messages for Testing

### ✅ Ham (Not Spam)
- Are we still meeting for dinner tonight at 7?  
- Don’t forget to bring your laptop for the group project.  
- Happy birthday! Hope you have a wonderful day!  
- Can you please call me back when you’re free?  
- I’ll be there in 10 minutes.  

---

### 🚫 Spam
- Congratulations! You’ve won a $1000 Walmart gift card. Click here to claim now.  
- URGENT! Your mobile number has won £2,000 in a lottery. Text WIN to 90021 to claim.  
- Get cheap meds without prescription! Visit www.medsnow.biz  
- You have been selected for a FREE vacation to Bahamas. Call 1-800-555-1234 now!  
- Earn money from home, no experience needed. Click to apply.  

---

## 📌 Notes
- Ensure **Python 3.12.2** is installed before running the project.
- Use the provided sample messages to test spam/ham detection.
- The server will run locally; it is not deployed online.
