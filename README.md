# PassEvaluator Pro 🔐

**Advanced Password Strength Evaluator — Cybersecurity Edition (CLI)**

---

## Overview
`PassEvaluator Pro` is a professional-grade **password strength evaluator** tool developed in Python. It checks password strength using:

- Entropy calculation
- Character variety (uppercase, lowercase, numbers, special chars)
- Weak pattern detection (sequences, repeats, keyboard patterns)
- Common password & breach check (offline simulation)
- Numeric strength score (0–100) with color-coded output
- Passphrase generator for secure passwords

This tool is **CLI-based**, lightweight, and ideal for cybersecurity learning, pentesting labs, and portfolio demonstration.

---

## Features
- ✅ Strict length and complexity rules
- ✅ Entropy & numeric score
- ✅ Very Strong / Strong / Medium / Weak labels
- ✅ Color-coded CLI feedback
- ✅ Offline breach pattern check
- ✅ Suggestions for improvement
- ✅ Passphrase generator

---

## Installation

git clone https://github.com/tamzzay/PassEvaluator_Pro.git
cd PassEvaluator_Pro/password_checker
pip install -r ../requirements.txt
cd PassEvaluator_Pro/password_checker
pip install -r ../requirements.txt


---

## Usage
python pass_checker.py


---

## Output Example
Strength: Very Strong
Score: 95/100 [##########]
Entropy: 78.84 bits

Criteria Check:
 ✔ Length ≥ 12
 ✔ Uppercase Letter
 ✔ Lowercase Letter
 ✔ Number
 ✔ Special Character

Suggestions:
- Your password is excellent!

