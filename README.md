# CyberLab - SoftwareLicense-Lab

A Python-based software license security laboratory.

## Features

- RSA digital signature verification using OpenSSL SHA-256.
- License expiry validation.
- License tampering detection.
- SHA-256 file integrity verification.
- Signed hash baseline validation.
- Security audit and activity monitoring.
- Security event analysis and alert system.
- Unified security reports and test history.
- Command-line security dashboard.

## Project Structure

- `keys/` - Public and private cryptographic keys.
- `src/` - Security modules and dashboard.
- `tests/` - License test data and digital signatures.
- `reports/` - Security reports, logs, and test history.

## Requirements

- Linux (Kali Linux recommended).
- Python 3.
- OpenSSL.
- Git.

## Installation

Clone or navigate to the project directory:

    cd ~/CyberLab/SoftwareLicense-Lab

Check OpenSSL:

    openssl version

## Usage

Start the dashboard:

    python src/dashboard.py

Verify digital signatures:

    python src/verify_signature.py

Verify license validity:

    python src/license_lab.py

Run the tampering test:

    python src/tampering_test.py

Run the security audit:

    python src/security_audit.py

Generate the unified security report:

    python src/unified_security_report.py

Some modules update report or event files when executed.

## Security

The private key must remain confidential.

The file `keys/private.pem` is excluded through `.gitignore`.

Recommended private key permissions:

    chmod 600 keys/private.pem

Never commit private keys or secrets to a public repository.

## Latest Recorded Results

The December 26, 2026 unified security report recorded:

- Security test suite: 3/3 passed.
- Hash integrity: 5/5 verified.
- Security events: 97.
- Successful events: 93.
- Failed events: 0.
- Informational events: 4.
- Overall status: PASSED.

Standalone verification also confirmed that the original license was accepted and the tampered license was rejected.

Historical reports are preserved in `reports/history/`.

## Disclaimer

This project is intended for educational purposes and authorized security testing only.
