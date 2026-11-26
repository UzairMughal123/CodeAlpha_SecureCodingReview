# CodeAlpha - Secure Coding Review

**Intern:** Muhammad Uzair  
**Student ID:** CA/DF1/434422  
**Domain:** Cyber Security  

## Overview
This project is a security code audit of a sample Python authentication and network diagnostic application (`vulnerable_app.py`) conducted for the CodeAlpha Cyber Security Internship.

## Vulnerabilities Identified & Fixed
1. **SQL Injection (Critical - CWE-89):** Replaced string-formatted SQL queries with parameterized queries.
2. **OS Command Injection (Critical - CWE-78):** Replaced `os.system()` with `subprocess.run(..., shell=False)` and strict input validation.
3. **Hardcoded Credentials (High - CWE-798):** Removed plaintext API keys and admin passwords in favor of environment variables.
4. **Weak Password Hashing (Medium - CWE-328):** Replaced unsalted MD5 hashing with salted `bcrypt` password hashing.

## Files Included
* `vulnerable_app.py` — Original application containing security flaws.
* `secure_app.py` — Remediated application implementing secure coding best practices.
* `Secure_Coding_Review_Report.pdf` — Detailed security audit report with findings, risk ratings, and remediation steps.
