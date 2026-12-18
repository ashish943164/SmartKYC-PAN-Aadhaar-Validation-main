<div align="center">
  <img src="smartkyc_banner.jpg" alt="SmartKYC Banner" width="100%">

  # 🛡️ SmartKYC — Identity Verification Web App

  [![Version](https://img.shields.io/badge/Version-v2.0.0%20(MVC)-blue?style=for-the-badge)](https://github.com/klu2300030639/SmartKYC-PAN-Aadhaar-Validation)
  [![Architecture](https://img.shields.io/badge/Architecture-FastAPI%20MVC-4f46e5?style=for-the-badge&logo=fastapi)](https://github.com/klu2300030639/SmartKYC-PAN-Aadhaar-Validation)
  [![GitHub License](https://img.shields.io/badge/License-MIT-green?style=for-the-badge)](LICENSE)
  [![Python](https://img.shields.io/badge/Python-3.9+-yellow?style=for-the-badge&logo=python)](https://python.org)

  **A premium, enterprise-grade identity document validation engine. Validates PAN & Aadhaar structures offline using mathematical integrity checks such as the Verhoeff checksum algorithm.**
</div>

---

## ✨ Features

### 🔐 Secure Gateways
- **Credential Sign-In:** Form-based authentication with BCrypt password hashing. Supports instant Enter key submission.
- **Gmail OTP Login:** Login using dynamic 6-digit email verification codes through Gmail SMTP, with a fallback developer debug mode.

### 💳 Document Validators (Offline)
- **PAN Verification:** Format verification using standard regex category rules. Validates cardholder categories such as Individual, Company, Government, Trust, etc.
- **Aadhaar Verification:** Offline integrity checks using the Verhoeff matrix multiplication algorithm to detect invalid numbers and typing errors.

### 📊 Dashboard & Monitoring
- **Real-Time Metrics:** Visual indicators for total validations, success ratios, and verification distributions using Plotly Express charts.
- **User Administration:** CRUD tools for creating, suspending, and permanently deleting user accounts.
- **System Audit Trail:** Database logs tracking modules accessed, timestamps, actions, and security levels. (Admins only)

---

## 🧮 Validation Algorithms & Logic

SmartKYC performs offline, algorithmic validations to check the structure and mathematical integrity of identity document numbers.

### 1. Aadhaar Card Verification (Verhoeff Algorithm)

Aadhaar numbers contain 12 digits. The Verhoeff algorithm uses a checksum calculation to detect common transcription errors.

- Uses three tables: Multiplication (`d`), Permutation (`p`), and Inverse (`inv`).
- Detects many single-digit transcription errors.
- Detects adjacent transposition errors.
- The final checksum calculation must result in `0` for a structurally valid number.

### 2. PAN Card Verification (Regular Expressions & Entities)

Permanent Account Numbers (PAN) are 10-character alphanumeric identifiers validated against structured format rules.

**Format Regex:**

```regex
^[A-Z]{5}[0-9]{4}[A-Z]{1}$