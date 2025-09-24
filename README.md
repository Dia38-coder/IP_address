IP Address Tools

This project contains two simple Python scripts for working with IPv4 addresses. It demonstrates how to validate IP addresses and scan ranges using Python’s built-in ipaddress and socket modules.

Files
	•	simple_Ipaddress_scanner.py
Validates individual IP addresses and ensures they are in the correct IPv4 format.
	•	simple_Ipaddress_scanner2.py
Takes a starting and ending IP address, validates the inputs, and prints out all valid IPs in the given range. Can be extended to check reachability (e.g., via ping).
	•	README.md
This file, explaining the project.

Requirements
	•	Python 3.6 or higher
	•	Standard library modules (socket, ipaddress) – no extra installs required.

Notes
	•	This is a beginner-friendly project to practice working with IP addresses in Python.
	•	Currently, the scanner only validates and lists IP addresses. To extend functionality, you can integrate ping checks or port scanning.
