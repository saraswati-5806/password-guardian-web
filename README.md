# 🛡️ Password Guardian - Web Security & Credential Resilience Suite

Password Guardian is a responsive client-side cybersecurity web application built to evaluate credential resilience, estimate entropy, and generate strong passwords without transmitting secrets to external servers. Engineered around browser-native execution loops, the application computes strength scores, pattern penalties, and random generation locally—meaning no backend credential vault or external database runtime is required to operate the core interface[cite: 18, 21, 22, 23, 24].

## 💡 Engineering Architecture Directive

The application is structured around zero-trust client boundaries, deterministic heuristics, and privacy-preserving telemetry.

- **Zero-Transmission Execution:** Evaluates candidate passwords and synthesizes random strings inside the active browser context so raw secrets never leave the user device[cite: 21, 22, 24].
- **Heuristic + Entropy Scoring:** Combines character-pool entropy estimates with checks for leaked defaults, repetition, and sequential keyboard patterns, plus offline crack-time estimates[cite: 22, 23].
- **Anonymized Telemetry Counters:** Tracks aggregate operational metrics (analyses count, generated count, average score, length, and event labels) without retaining plaintext credentials.

## 🛠️ Tech Stack Matrix

| Layer | Technology | Purpose |
| :--- | :--- | :--- |
| Markup & Layout | HTML5 / CSS3 | Dark-slate responsive viewport, progress meters, cards, and FAQ accordions[cite: 21, 22, 23, 24]. |
| Client Logic | Vanilla JavaScript | Real-time strength scoring, pattern detection, and UI state updates[cite: 21, 22, 23, 24]. |
| Cryptography API | Web Crypto API (`crypto.getRandomValues`) | Browser-native CSPRNG generation across configurable lengths and character sets[cite: 21, 22, 24]. |
| Audit Telemetry | Browser Memory / Local State | Session-level counters and anonymized event summaries[cite: 21, 22]. |
| Reference Roadmap | Python / Flask / SQLite (Planned) | Optional backend architecture notes for future multi-user logging[cite: 20, 21, 22]. |

## ✨ Features Log

1. **Live Password Strength Analyzer**
   - **Real-Time Evaluation:** Scores inputs on a `0–100` scale with visual strength bars, entropy in bits, and estimated offline crack time[cite: 22, 23].
   - **Actionable Remediation:** Flags common passwords, predictable digit suffixes, short lengths, and missing character classes[cite: 22, 23].
2. **Cryptographic Password Generator**
   - **Configurable Pools:** Toggle Lowercase (`a-z`), Uppercase (`A-Z`), Numbers (`0-9`), and Symbols (`!@#$`) across a slider range.
   - **Instant Actions:** Supports one-click `Regenerate` and `Copy` workflows with live entropy feedback[cite: 24].
3. **Privacy & Audit Log Panel**
   - **Zero-Secret Logging:** Displays aggregate counts and recent anonymized events (type, length, score) without exposing passwords[cite: 21, 22].
4. **Security Awareness FAQ**
   - **Guided Reference:** Covers brute-force attacks, password length, phishing mechanics, MFA selection, and credential hygiene[cite: 22].

## 📂 File System Layout


password-guardian-web/
├── README.md                 # Project architecture, usage guide, and capstone notes[cite: 17, 20]
├── docs/
│   └── submission.md         # Supporting notes for CS_PasswordGuardian_Saraswati.pdf[cite: 16, 17, 20]
└── src/                      # Optional future local/reference implementation files

## 🚀 Deployment & Verification Instructions

This repository documents the Password Guardian capstone submission (CS_PasswordGuardian_Saraswati.pdf) and its interactive preview verification.   

## Prerequisites 
1. A modern desktop browser (Chrome, Edge, or Firefox) with JavaScript and Web Crypto enabled[cite: 22, 24].
2. Git (optional, only if cloning or pushing updates locally).   

## Local Inspection Sequence
1. Clone the repository:

```Bash
git clone [https://github.com/saraswati-5806/password-guardian-web.git](https://github.com/saraswati-5806/password-guardian-web.git)
cd password-guardian-web
```
2. Open README.md or review the verified UI captures inside the capstone PDF submission (CS_PasswordGuardian_Saraswati.pdf).   

3. Confirm repository visibility is set to Public before submitting the link on the internship portal.   


## 🛡️ Privacy & Session Reset Routine
Because all checks run locally in the browser, closing or refreshing the preview tab clears transient UI state—no server-side database wipe is required[cite: 21, 22]. If a browser-stored audit counter persists across reloads, clear site storage for that origin in DevTools (Application / Storage → Clear site data) and reload.
