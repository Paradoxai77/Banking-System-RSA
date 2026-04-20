<div align="center">

# 🏦 SecureBank Pro
### Advanced RSA-256 Transaction Infrastructure

![Banner](docs/assets/banner.png)

[![RSA-256](https://img.shields.io/badge/Encryption-RSA--256-8b5cf6?style=for-the-badge&logoColor=white)](https://github.com/Paradoxai77/Banking-System-RSA)
[![Premium UI](https://img.shields.io/badge/UI-Premium%20Fintech-22d3ee?style=for-the-badge&logoColor=white)](https://github.com/Paradoxai77/Banking-System-RSA)
[![Licence](https://img.shields.io/badge/License-MIT-success?style=for-the-badge&logoColor=white)](https://github.com/Paradoxai77/Banking-System-RSA)

**A high-fidelity demonstration of Asymmetric Cryptography and Digital Signatures in modern banking.**

[Explore Concepts](CONCEPT.md) • [Run Dashboard](index.html) • [Report Bug](https://github.com/Paradoxai77/Banking-System-RSA/issues)

</div>

---

## 💎 The Vision
**SecureBank Pro** is a cutting-edge exploration of how RSA algorithms protect the global financial system. By combining a high-performance Python math engine with a premium, glassmorphic web dashboard, it provides a tactile and visual way to understand **Digital Signatures** and **Data Integrity**.

<p align="center">
  <img src="docs/assets/rsa_keys.png" width="450" alt="RSA Keys">
</p>

## 🚀 Core Infrastructure

### 🛡️ Web Dashboard (SecureBank Pro)
A futuristic, interactive interface for managing your cryptographic vault.
- **Dynamic Key Generation**: Generate 1024-bit primes and RSA keypairs in real-time.
- **Signed Transactions**: Every "Send Money" action is signed with your hardware-secured private key.
- **Integrity Seal**: Real-time tamper detection for the transaction audit history.
- **Rich Aesthetics**: Built with vanilla CSS, Particles.js, and Glassmorphism.

### 🧮 RSA Math Engine (Python)
The pure-math backbone located in the root directory.
- **`rsa_math.py`**: Implementation of Miller-Rabin Primality Testing, Extended Euclidean Algorithm, and Modular Exponentiation.
- **`key_generator.py`**: Orchestrates the generation of Public (n, e) and Private (d) keypairs.
- **`transaction.py`**: Handles hashing and BigInt signing logic for secure data transfer.

---

## 🛠️ Quickstart Guide

### 1. The Dashboard (Recommended)
Simply open `index.html` in any modern browser (Chrome/Edge preferred).
> [!TIP]
> Navigate to **Key Management** first to initialize your cryptographic identity before sending your first transaction.

### 2. The CLI Tamper Demo
To see the RSA math handle a "Man-in-the-Middle" attack:
```bash
python tamper_test.py
```
*This script generates keys, signs a transaction, and then demonstrates how changing even 0.1 units of currency invalidates the Digital Signature.*

---

## 🌐 Deployment

### GitHub Pages
1. Push this repository to GitHub.
2. Go to **Settings > Pages**.
3. Select the `main` branch and `/root` (or `docs` if you move index.html).
4. Your dashboard will be live at `https://[your-username].github.io/Banking-System-RSA/`.

---

## ⚠️ Security Disclaimer
> [!WARNING]
> This project is for **Educational Purposes** only.
> - The RSA bit-lengths (256-bit in CLI, 1024-bit in Web) are chosen for demonstration speed, not production security.
> - For real-world applications, always use industry-standard libraries like `OpenSSL` or `WebCrypto API`.

---

<div align="center">
  Crafted with ❤️ by the SecureBank Engineering Team
</div>