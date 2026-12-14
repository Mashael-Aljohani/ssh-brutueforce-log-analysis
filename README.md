# SSH Brute Force Log Analysis (SOC Tier 1 Lab)

## Project Overview
This project simulates a SOC Tier 1 incident investigation focused on detecting potential SSH brute-force attacks by analyzing Linux authentication logs (auth.log). It combines manual command-line triage using Linux utilities with a lightweight Python automation script.

## Tools Used
- Ubuntu Linux (VirtualBox)
- Linux CLI Tools: grep, awk, sort, uniq, cat
- Python 3

## Investigation Workflow
1. Manual Log Triage (Linux CLI):
   - grep "Failed password" auth.log
   - grep "Failed password" auth.log | awk '{print $(NF-3)}' | sort | uniq -c
   - grep "Accepted" auth.log
2. Automated Analysis (Python):
   - python3 analyze_ssh.py

## Key Findings
- Suspicious External IP (45.33.22.11): 5 failed SSH login attempts targeting root, admin, and guest (Flagged as Brute Force Suspect).
- Low-Risk IP (10.0.0.8): 1 failed login attempt for user1.
- Compromise Assessment: Legitimate logins originated only from internal IPs (192.168.1.15 and 192.168.1.20). The brute-force attempt was unsuccessful.

## SOC Recommendations
- Block Malicious IP (45.33.22.11) on the firewall.
- Disable direct root SSH login (PermitRootLogin no).
- Configure a SIEM alert rule for 3+ failed SSH attempts within 1 minute.
