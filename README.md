# 🛡️ TrustChain  
### 🔐 Blockchain-Based Certificate Verification System

---

## 📌 Overview  
**TrustChain** is a digital credential verification platform designed to eliminate fake certificates and simplify the verification process. It uses **blockchain-inspired hashing (SHA-256)** and **QR codes** to create tamper-proof certificates that can be instantly verified.

---

## 🎯 Problem Statement  
- Fake certificates are increasing rapidly  
- Manual verification is slow and inefficient  
- Employers cannot easily trust credentials  

---

## 💡 Solution  
TrustChain allows institutions to issue **secure digital certificates** with:  
- Unique **SHA-256 hash**  
- **QR code** for instant verification  
- Blockchain-style **hash linking** for tamper resistance  

---

## ⚙️ Features  
- 🔑 Secure certificate generation  
- 📄 Unique hash for each certificate  
- 📱 QR code-based verification  
- ⚡ Instant verification system  
- 🔗 Blockchain-inspired ledger  
- 🧾 Dashboard for certificate management  

---

## 🛠️ Tech Stack  

### Backend  
- Python  
- Flask  

### Frontend  
- HTML  
- CSS  
- JavaScript  

### Database  
- SQLite  

### Security  
- SHA-256 Hashing  

### Tools  
- Git & GitHub  
- Render (Deployment)  

---

## 🏗️ Project Structure  

TrustChain/
│
├── app.py
├── database.py
├── requirements.txt
├── certificates.db
│
├── templates/
│ ├── index.html
│ ├── dashboard.html
│ ├── issue.html
│ └── verify.html
│
├── static/
│ ├── css/
│ ├── js/
│ └── qr/

---

## 🚀 How It Works  

1. Faculty issues a certificate  
2. System generates a **unique SHA-256 hash**  
3. Hash is stored in the database  
4. QR code is generated  
5. Employer verifies via QR or hash  
6. System checks validity instantly  

---
