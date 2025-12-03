import re
import math
import sys
import hashlib
from colorama import Fore, Style, init

init(autoreset=True)

# Small offline breach hash dataset (simulate HaveIBeenPwned)
BREACHED_SHA1_PREFIXES = {
    "5BAA6",  # password
    "7C4A8",  # 123456
    "B1B37",  # qwerty
    "B1D4C",  # letmein
}

COMMON_PASSWORDS = {
    "123456", "password", "12345678", "qwerty", "abc123",
    "111111", "123456789", "12345", "123123",
    "admin", "letmein", "welcome"
}

def calculate_entropy(password):
    charset = 0
    if re.search(r'[a-z]', password): charset += 26
    if re.search(r'[A-Z]', password): charset += 26
    if re.search(r'\d', password): charset += 10
    if re.search(r'[\W_]', password): charset += 33

    if charset == 0:
        return 0

    entropy = len(password) * math.log2(charset)
    return round(entropy, 2)

def detect_patterns(password):
    issues = []

    # repeated chars
    if re.search(r'(.)\1\1+', password):
        issues.append("Repeated characters (aaa, 111).")

    # alphabetical sequence
    seq = "abcdefghijklmnopqrstuvwxyz"
    for i in range(len(seq) - 2):
        if seq[i:i+3] in password.lower():
            issues.append("Alphabetical sequence detected.")
            break

    # numeric sequence
    num_seq = "0123456789"
    for i in range(len(num_seq) - 2):
        if num_seq[i:i+3] in password:
            issues.append("Numeric sequence detected.")
            break

    # keyboard sequences
    for p in ["qwerty", "asdf", "zxcv"]:
        if p in password.lower():
            issues.append("Keyboard pattern detected (qwerty, asdf).")
            break

    return issues

def criteria_strength(password):
    return {
        "Length ≥ 12": len(password) >= 12,
        "Uppercase Letter": bool(re.search(r'[A-Z]', password)),
        "Lowercase Letter": bool(re.search(r'[a-z]', password)),
        "Number": bool(re.search(r'\d', password)),
        "Special Character": bool(re.search(r'[\W_]', password)),
    }

def check_breach(password):
    """Check SHA1 prefix against offline breach database."""
    sha1 = hashlib.sha1(password.encode()).hexdigest().upper()
    prefix = sha1[:5]

    return prefix in BREACHED_SHA1_PREFIXES

def score_strength(entropy, criteria_count, pattern_count, breached, length):
    score = entropy

    score += criteria_count * 10
    score -= pattern_count * 10
    if breached:
        score -= 50

    # strict rule: short passwords = max Medium
    if length < 12:
        score = min(score, 55)

    return max(0, min(score, 100))

def get_label(score, length):
    if length < 12:
        if score >= 50:
            return "Medium"
        else:
            return "Weak"

    if score >= 80:
        return "Very Strong"
    elif score >= 60:
        return "Strong"
    elif score >= 40:
        return "Medium"
    return "Weak"

def colorize_label(label):
    return {
        "Weak": Fore.RED + "Weak" + Style.RESET_ALL,
        "Medium": Fore.YELLOW + "Medium" + Style.RESET_ALL,
        "Strong": Fore.GREEN + "Strong" + Style.RESET_ALL,
        "Very Strong": Fore.GREEN + Style.BRIGHT + "Very Strong" + Style.RESET_ALL
    }[label]

def generate_bar(score):
    filled = int(score / 10)
    empty = 10 - filled
    return "[" + "#" * filled + "-" * empty + "]"

def generate_passphrase():
    words = ["shadow", "tiger", "matrix", "ocean", "galaxy", "cyber", "delta", "quantum"]
    import random
    return "-".join(random.sample(words, 3))

def analyze(password):
    entropy = calculate_entropy(password)
    criteria = criteria_strength(password)
    pattern_issues = detect_patterns(password)
    breached = check_breach(password)
    criteria_count = sum(criteria.values())
    score = score_strength(entropy, criteria_count, len(pattern_issues), breached, len(password))
    label = get_label(score, len(password))

    return {
        "entropy": entropy,
        "criteria": criteria,
        "patterns": pattern_issues,
        "breached": breached,
        "score": round(score, 2),
        "label": label,
        "bar": generate_bar(score)
    }

# ---------------- MAIN PROGRAM ---------------------

print(Fore.CYAN + "\n🔐 ADVANCED PASSWORD STRENGTH EVALUATOR — V2\n" + Style.RESET_ALL)

while True:
    user_input = input("Enter password (or type 'generate' for a strong password): ")

    if user_input.lower() == "generate":
        strong_pass = generate_passphrase()
        print("\n✨ Strong Passphrase Suggestion:", Fore.GREEN + strong_pass)
        continue

    pwd = user_input
    print("\nAnalyzing... 🔎\n")

    data = analyze(pwd)

    # HEADER
    print(f"Strength: {colorize_label(data['label'])}")
    print(f"Score: {data['score']}/100 {data['bar']}")
    print(f"Entropy: {data['entropy']} bits\n")

    # Breach check
    if data["breached"]:
        print(Fore.RED + "⚠️ This password appears in known breach patterns!" + Style.RESET_ALL)

    # Criteria
    print("\nCriteria Check:")
    for c, ok in data["criteria"].items():
        mark = Fore.GREEN + "✔" if ok else Fore.RED + "✘"
        print(f" {mark} {c}" + Style.RESET_ALL)

    # Pattern Issues
    if data["patterns"]:
        print("\nWeak Patterns Found:")
        for p in data["patterns"]:
            print(Fore.RED + f" - {p}")
        print(Style.RESET_ALL)

    # Suggestions
    print("\nSuggestions:")
    if data["label"] != "Very Strong":
        print("- Aim for 14–16+ characters.")
        print("- Add more character types.")
        print("- Avoid sequences & repeated characters.")
        print("- Use a passphrase (3–4 random words).")
    else:
        print(Fore.GREEN + "Your password is excellent and highly secure!")

    again = input("\nCheck another? (yes/no): ").strip().lower()
    if again != "yes":
        print("\nExiting tool. Stay secure! 🔐")
        sys.exit()
