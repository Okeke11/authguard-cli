log_file = "mock_sys.log"

print("Starting to read the logs...\n")

with open(log_file, 'r', encoding='utf-8') as file:
    
    for line in file:

        if "Failed password" in line:
            print("🚨 CRITICAL: Someone typed the wrong password!")
            print(line.strip()) # .strip() just removes extra blank spaces

        elif "DENIED" in line or "FAILED SU" in line:
            print("🛑 ALERT: Someone tried to do something they aren't allowed to!")
            print(line.strip())

        elif "group" in line:
            print("⚠️ INFO: Someone changed a user group!")
            print(line.strip())

print("\nFinished reading the logs.")