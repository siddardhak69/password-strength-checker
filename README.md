# Password Strength Checker

## Overview

A Python-based cybersecurity project that evaluates sample
passwords using a rule-based scoring system and provides
feedback to help users understand password strength.

## Features

- Password length analysis
- Uppercase and lowercase detection
- Numerical character detection
- Special character detection
- Common password detection
- Predictable pattern identification
- Repeated character detection
- Visual strength indicator
- Improvement suggestions
- Hidden password input

## Technologies Used

- Python 3.6+
- String Module
- Getpass Module

## How It Works

The application evaluates passwords using predefined rules
and assigns a score between 0 and 7.

| Score | Strength |
|-------|----------|
| 0–1 | Very Weak |
| 2–3 | Weak |
| 4–5 | Moderate |
| 6 | Strong |
| 7 | Very Strong |

## Installation and Usage

Clone the repository:

```bash
git clone https://github.com/siddardhak69/password-strength-checker.git
```

Navigate to the project directory:

```bash
cd password-strength-checker
```

Run the application:

```bash
python3 password_strength_checker.py
```

## Sample Test Cases

| Sample Password | Expected Result |
|-----------------|-----------------|
| 123456 | Very Weak |
| Apple@25 | Weak |
| CloudLearning | Moderate |
| Cloud@Tech2026 | Strong |
| Purple!River82Moon | Very Strong |

## Sample Output

```text
---------- SECURITY REPORT ----------
Password Length: 18
Strength: Very Strong
Score: 7/7
Rating: ███████
-------------------------------------
```

## Security and Privacy

- Passwords are processed locally.
- Passwords are not saved to files or databases.
- No external API requests are made.

This project is intended for educational purposes.
Use sample passwords only. The scoring system does not
guarantee real-world password security.

## Future Improvements

- Graphical user interface
- Password generator
- Automated unit testing
- Improved password strength estimation
- Web-based application

## Author

Siddardha Kattepogu

GitHub: https://github.com/siddardhak69
