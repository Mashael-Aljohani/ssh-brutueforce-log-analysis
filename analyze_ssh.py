failed_attempts = {}

with open("auth.log", "r", encoding="utf-8") as file:
    for line in file:
        if "Failed password" in line:
            parts = line.split()
            ip = parts[-4]
            failed_attempts[ip] = failed_attempts.get(ip, 0) + 1

print("=== SSH Failed Login Report ===")
for ip, count in failed_attempts.items():
    status = "ALERT (Brute Force Suspect)" if count >= 3 else "Normal/Low"
    print(f"IP: {ip} | Failed Attempts: {count} | Status: {status}")
