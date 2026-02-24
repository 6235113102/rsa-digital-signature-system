# RSA Digital Signature Verification System

A robust Python-based Command Line Interface (CLI) tool that demonstrates core cybersecurity principles: **Authentication**, **Integrity**, and **Non-Repudiation** using RSA asymmetric cryptography.

## 🛡️ Features

*   **RSA Key Generation:** Generates 2048-bit Private/Public key pairs (PEM format).
*   **Secure Signing:** Uses SHA-256 hashing and RSA-PSS padding for secure digital signatures.
*   **Verification Engine:** Mathematically proves file integrity and authenticity.
*   **Tamper Detection:** Instantly alerts if a document has been modified by even a single bit.

## 🛠️ Technology Stack

*   **Language:** Python 3.x
*   **Cryptography:** `cryptography` library (Standard Python Cryptographic Authority)
*   **Hashing:** SHA-256
*   **Padding Scheme:** PSS (Probabilistic Signature Scheme) - *More secure than PKCS#1 v1.5*

## 🚀 Installation

1.  **Clone the repository:**
    ```bash
    git clone https://github.com/YOUR_USERNAME/rsa-digital-signature-system.git
    cd rsa-digital-signature-system
    ```

2.  **Install Dependencies:**
    ```bash
    pip install -r requirements.txt
    ```

## 📖 Usage

Run the main application:
```bash
python main.py
