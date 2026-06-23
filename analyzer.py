import re
import sys

# ANSI Escape codes for terminal colors
RED = '\033[91m'
YELLOW = '\033[93m'
CYAN = '\033[96m'
RESET = '\033[0m'

def analyze_logs(file_path):
    # Regex patterns for common sysadmin anomalies
    failed_login_pattern = re.compile(r"Failed password for .* from (\d+\.\d+\.\d+\.\d+)")
    permission_denied_pattern = re.compile(r"DENIED|FAILED SU")
    group_change_pattern = re.compile(r"group added|chown")

    failed_logins = 0
    permission_errors = 0

    try:
        with open(file_path, 'r') as file:
            print(f"{CYAN}--- Starting Log Analysis on {file_path} ---{RESET}\n")
            
            for line in file:
                line = line.strip()
                
                # Check for failed SSH logins
                if failed_login_pattern.search(line):
                    print(f"{RED}[CRITICAL] Failed Login Detected:{RESET} {line}")
                    failed_logins += 1
                
                # Check for permission or privilege escalation failures
                elif permission_denied_pattern.search(line):
                    print(f"{RED}[ALERT] Permission/Escalation Failure:{RESET} {line}")
                    permission_errors += 1
                
                # Check for group/ownership modifications
                elif group_change_pattern.search(line):
                    print(f"{YELLOW}[INFO] Ownership/Group Modification:{RESET} {line}")

            # Print Summary
            print(f"\n{CYAN}--- Analysis Complete ---{RESET}")
            print(f"Total Failed Logins: {failed_logins}")
            print(f"Total Permission Alerts: {permission_errors}")

    except FileNotFoundError:
        print(f"{RED}Error: Could not find log file at {file_path}{RESET}")

if __name__ == "__main__":
    # If a file is passed via command line, use it; otherwise default to our mock file
    log_file = sys.argv[1] if len(sys.argv) > 1 else "mock_sys.log"
    analyze_logs(log_file)