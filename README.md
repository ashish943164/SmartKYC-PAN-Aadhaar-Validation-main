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

`^[A-Z]{5}[0-9]{4}[A-Z]{1}$`

- First 3 characters: Alphabetical series.
- 4th character: Category of the cardholder (e.g., `P` for Individual, `C` for Company, `H` for HUF, `F` for Firm).
- 5th character: First letter of the cardholder's surname.
- Next 4 characters: Numeric sequence.
- Last character: Alphabetic character.

---

## 💾 Zero-Config Database Architecture

SmartKYC uses a transparent dual-driver database adapter in [db.py](db.py).

### SQLite Fallback (Development)

- Automatically initializes a local SQLite database (`kyc_validator.db`) when MySQL credentials are not configured.
- Creates the required database tables.
- Supports local development without external database configuration.

### Production MySQL

- Supports persistent MySQL database connections.
- Configure database credentials using environment variables.
- Switch between SQLite and MySQL through database configuration.

---

## 🛠️ Tech Stack & MVC Architecture

| Category | Technology |
|---|---|
| Backend Framework | FastAPI 0.110+ |
| Frontend Dashboard | Streamlit |
| Programming Language | Python 3.9+ |
| Database | MySQL 8.0+ / SQLite 3 |
| ORM | SQLAlchemy 2.0+ |
| Authentication | BCrypt |
| Security | Session Cookies, RBAC |
| Data Visualization | Plotly Express |
| API Documentation | OpenAPI / Swagger UI |
| Architecture | MVC |
| Deployment Support | ASGI / Streamlit Community Cloud |

---

## 🚀 Local Quickstart

### 1. Prerequisites

Make sure you have installed:

- Python 3.9 or higher
- pip package manager
- Git

### 2. Clone the Repository

```bash
git clone https://github.com/klu2300030639/SmartKYC-PAN-Aadhaar-Validation.git
cd SmartKYC-PAN-Aadhaar-Validation
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the Application

**FastAPI MVC Application:**

```bash
python run_mvc.py
```

**Open in your browser:**

- Application: http://localhost:8501
- API Documentation: http://localhost:8501/docs

**Alternative: Run Streamlit Dashboard**

```bash
streamlit run streamlit_app.py --server.port 8501
```

---

## ⚙️ Database Configuration

By default, SmartKYC uses SQLite, so no database configuration is required.

To use MySQL, configure the following environment variables:

```env
DB_HOST=localhost
DB_PORT=3306
DB_USER=root
DB_PASSWORD=your_password
DB_NAME=kyc_validator
```

Make sure your MySQL server is running and the database is available before starting the application.

---

## 🔒 Security Notes

- Passwords are stored using BCrypt hashing.
- Role-Based Access Control (RBAC) restricts administrative features.
- Session-based authentication protects user access.
- Gmail OTP provides an additional login verification method.
- Never commit passwords, SMTP credentials, API keys, or other secrets to GitHub.
- PAN and Aadhaar validation checks number format and checksum integrity; it does not verify identity against official government databases.

---

## 📁 Project Structure

```text
SmartKYC-PAN-Aadhaar-Validation/
│
├── smartkyc_banner.jpg
├── run_mvc.py
├── streamlit_app.py
├── db.py
├── requirements.txt
├── LICENSE
├── README.md
│
├── controllers/
├── models/
├── views/
├── services/
├── static/
└── templates/
```

---

## 🚀 Future Enhancements

- Advanced document verification integrations.
- Improved fraud detection mechanisms.
- Enhanced analytics and reporting dashboard.
- Multi-factor authentication.
- Improved role-based access control.
- Automated security monitoring.
- Better user experience and accessibility.

---

## 👨‍💻 Author

**SmartKYC Development Team**

---

## 📄 License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.

---

<div align="center">

  **⭐ If you find SmartKYC useful, consider giving this repository a star!**

  Made with ❤️ using Python

</div>