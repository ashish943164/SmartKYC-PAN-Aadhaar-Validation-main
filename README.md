<div align="center">
  <img src="smartkyc_banner.jpg" alt="SmartKYC Banner" width="100%">

  # 🛡️ SmartKYC — Identity Verification Web App

  [![Version](https://img.shields.io/badge/Version-v2.0.0%20(MVC)-blue?style=for-the-badge)](https://github.com/klu2300030639/SmartKYC-PAN-Aadhaar-Validation)
  [![Architecture](https://img.shields.io/badge/Architecture-FastAPI%20MVC-4f46e5?style=for-the-badge&logo=fastapi)](https://github.com/klu2300030639/SmartKYC-PAN-Aadhaar-Validation)
  [![GitHub License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)
  [![Python](https://img.shields.io/badge/Python-3.9+-yellow?style=for-the-badge&logo=python)](https://python.org)

  **A premium, enterprise-grade identity document validation engine. Validates PAN & Aadhaar structures offline using mathematical integrity checks (such as the Verhoeff checksum algorithm).**
</div>

---

## ✨ Features

### 🔐 Secure Gateways
- **Credential Sign-In**: Form-based authentication with **BCrypt** password hashing. Supports instant `Enter` key submission.
- **Gmail OTP Login**: Toggle option for logging in via dynamic 6-digit email codes (Gmail SMTP), with a fallback developer debug mode.

### 💳 Document Validators (Offline)
- **PAN Verification**: Format verification matching the standard regex category rules. Validates category holders (Private, Government, Trust, etc.).
- **Aadhaar Verification**: Strict offline integrity checks using the **Verhoeff matrix multiplication algorithm** to prevent typos and invalid cards.

### 📊 Dashboard & Monitoring
- **Real-Time Metrics**: Visual indicators for total validations, success ratios, and verification distributions using **Plotly Express** charts.
- **User Administration**: Strict CRUD tools for creating, suspending, or permanently deleting user accounts.
- **System Audit Trail**: Complete log database tracking modules accessed, timestamps, actions, and security levels. *(Admins only)*

---

## 🧮 Validation Algorithms & Logic

SmartKYC performs completely offline, algorithmic validations to ensure document authenticity.

### 1. Aadhaar Card Verification (Verhoeff Algorithm)

Aadhaar numbers are 12-digit codes. The 12th digit is a checksum computed using the **Verhoeff Algorithm** (a dihedral group D5 symmetry algorithm).

- It uses three matrix tables (Multiplication `d`, Permutation `p`, and Inverse `inv`).
- It checks for single-digit transcription errors and adjacent transposition errors.
- The check is computed iteratively over the string and must result in `0` for valid numbers.

### 2. PAN Card Verification (Regular Expressions & Entities)

Permanent Account Numbers (PAN) are 10-character alphanumeric strings validated against structured rules.

- **Format Regex**: `^[A-Z]{5}[0-9]{4}[A-Z]{1}$`
- First 3 characters: Sequential alphabetical series (AAA to ZZZ).
- 4th character: Category of the cardholder (e.g., `P` for Individual, `C` for Company, `H` for HUF, `F` for Firm, etc.).
- 5th character: First letter of the cardholder's surname.
- Next 4 characters: Sequential numbers (0001 to 9999).
- Last character: Alphabetic check digit.

---

## 💾 Zero-Config Database Architecture

SmartKYC is equipped with a **transparent dual-driver database adapter** in [db.py](db.py).

- **SQLite Fallback (Cloud & Dev)**: If no MySQL credentials are provided, the system automatically initializes a local SQLite file (`kyc_validator.db`) and seeds it with tables and default admin credentials.
- **Production MySQL**: Switch instantly to a persistent external MySQL service by simply filling in your environment variables.

---

## 🛠️ Tech Stack & MVC Architecture

- **MVC Framework**: FastAPI 0.110+ (Python Async) & Streamlit (Dual-Engine)
- **Database & ORM**: SQLAlchemy 2.0+ / MySQL 8.0+ / SQLite 3
- **Design & UI**: Executive Glassmorphic Dark Palette (Fintech Presentation Ready)
- **Security & Hashing**: BCrypt, Session Cookies, Granular RBAC
- **API Documentation**: Automated OpenAPI / Swagger UI at `/docs`
- **Deployment & Hosting**: Streamlit Community Cloud & ASGI

---

## 🚀 Local Quickstart

### 1. Clone & Install Dependencies

Make sure you have Python 3.9+ installed.

```bash
pip install -r requirements.txt