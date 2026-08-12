# 🔐 CipherVault | Enterprise SecOps Dashboard

![CipherVault Header](https://img.shields.io/badge/Security-Level_0-red.svg)
![Python](https://img.shields.io/badge/Python-3.8+-blue.svg)
![Streamlit](https://img.shields.io/badge/Streamlit-1.61+-FF4B4B.svg)
![License](https://img.shields.io/badge/License-MIT-green.svg)

**CipherVault** is a premium, enterprise-grade cybersecurity dashboard built to visualize, analyze, and demonstrate classical cryptography (Caesar Cipher) in a modern Security Operations (SecOps) environment.

## 🚀 Features

- **Enterprise Dashboard Architecture**: A sophisticated Left/Right Panel grid system designed for SecOps professionals.
- **Advanced Telemetry & Diagnostics**: Real-time character analytics (uppercase, lowercase, numbers, symbols) and execution timing in milliseconds.
- **Terminal Execution Console**: Simulated command-line interface tracking cryptographic transformations and logging `[INFO]`, `[SUCCESS]`, and `[ERR]` states.
- **Brute Force Penetration Lab**: An interactive automated attack simulator that attempts all 25 keyspace permutations to expose the critical vulnerability of classical ciphers.
- **Interactive Shift Matrix**: Visualizes exact character permutations and alphabet mapping dynamically.
- **Glassmorphism UI**: High-end CSS styling with deep navy gradients, glowing borders, and fluid micro-animations (No external frontend frameworks used).

## 🛠️ Installation & Setup

1. **Clone the repository**
   ```bash
   git clone https://github.com/charankumar06-ind/Caesar-Cipher-Tool.git
   cd Caesar-Cipher-Tool
   ```

2. **Create a virtual environment (optional but recommended)**
   ```bash
   python -m venv venv
   # On Windows:
   .\venv\Scripts\activate
   # On macOS/Linux:
   source venv/bin/activate
   ```

3. **Install dependencies**
   ```bash
   pip install streamlit
   ```

4. **Initialize the Dashboard**
   ```bash
   streamlit run en-de.py
   ```

## 📖 Intelligence Brief

The **Caesar Cipher** is a foundational substitution cipher historically utilized by Julius Caesar for secure military communications. It replaces each letter in a payload with a letter situated a fixed numerical distance away.

### Security Limitations
While revolutionary in classical antiquity, it represents the absolute baseline of cryptographic theory today. Its fundamental vulnerability is a minuscule keyspace (only 25 keys), making it completely vulnerable to automated dictionary and brute-force attacks. Modern enterprise architecture relies on mathematically rigorous algorithms such as **AES-256 (Advanced Encryption Standard)** to secure payloads.

## 🤝 Contributing

Contributions, issues, and feature requests are welcome. Feel free to check the issues page if you want to contribute.

## 📝 License

This project is licensed under the MIT License.
