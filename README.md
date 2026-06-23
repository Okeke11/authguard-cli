# 🛡️ AuthGuard CLI

A lightweight, blazing-fast Python command-line utility for parsing system and application logs. AuthGuard instantly reads through dense log files, filtering out the noise to highlight critical security anomalies using straightforward Python logic and terminal color-coding.

## ✨ Why AuthGuard is Amazing
AuthGuard is incredibly versatile. It isn't just a static script; it's a flexible monitoring engine that fits right into whatever infrastructure you are running:

* **🖥️ Pure Linux System Security:** Hook it directly into a native Linux server to tail `/var/log/auth.log` or `/var/log/syslog`. It acts as an automated security guard, instantly catching SSH brute-force attacks, failed `su` privilege escalations, and unauthorized group modifications in real-time.
* **🌐 Custom Backend Monitoring:** Wire it into your custom web applications (like a Node.js/Express server). Point AuthGuard at your application's error streams to monitor web traffic, catch unauthorized API access attempts, and track endpoint health without needing heavy, expensive monitoring software.

## 🚀 Features
* **Zero Dependencies:** Built entirely with Python's standard library. No `pip install` required.
* **Clean & Readable Logic:** Uses plain-English Python string matching (no confusing regex) making it incredibly easy to customize and expand.
* **Visual Alerts:** Uses ANSI escape codes to print color-coded alerts (Red for Critical, Yellow for Info) directly in your terminal.
* **Lightweight:** Parses files line-by-line, meaning it uses almost zero memory even on massive gigabyte-sized log files.

## 📂 Project Structure
```text
authguard-cli/
├── analyzer.py        # The core log analysis engine
├── mock_sys.log       # Sample log data for local testing
├── README.md          # Project documentation
└── .gitignore         # Ignores system/cache files
```

## 🛠️ Quick Start

### Prerequisites
* Python 3.x installed on your system.

### Running the Analyzer
By default, running the script without arguments will test it against the provided `mock_sys.log` file.

```bash
# Run with the default mock log
python analyzer.py

# Run against a specific system or application log
python analyzer.py /var/log/auth.log
```

## 📈 Next Steps & Extensibility
AuthGuard is designed to be easily expanded. Future implementations could include:
* **Cron Automation:** Set up a Linux cron job to run the analyzer every 5 minutes.
* **Webhook Alerts:** Add a simple API call to send critical alerts directly to Discord, Slack, or email.
