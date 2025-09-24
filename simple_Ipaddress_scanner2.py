

import ipaddress
import subprocess
import platform
import sys

def is_valid_ipv4(ip_str):
    try:
        ipaddress.IPv4Address(ip_str)
        return True
    except ipaddress.AddressValueError:
        return False

def ping_host(ip, timeout_ms=1000):
    """
    Ping host once. Return True if host responds, False otherwise.
    Uses platform-specific ping options.
    """
    system = platform.system().lower()
    if system == "windows":
        # -n 1 = 1 echo, -w timeout in ms
        cmd = ["ping", "-n", "1", "-w", str(timeout_ms), ip]
    else:
       
        cmd = ["ping", "-c", "1", ip]

    try:
       
        completed = subprocess.run(cmd, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=(timeout_ms/1000)+1)
        return completed.returncode == 0
    except (subprocess.CalledProcessError, subprocess.TimeoutExpired):
        return False
    except FileNotFoundError:
        
        print("Error: 'ping' command not found on this system.", file=sys.stderr)
        return False

def main():
    start_ip = input("Enter the starting IP address: ").strip()
    end_ip = input("Enter the ending IP address: ").strip()

    if not (is_valid_ipv4(start_ip) and is_valid_ipv4(end_ip)):
        print("Invalid IP address entered. Use IPv4 like 192.168.1.1")
        return

    start = ipaddress.IPv4Address(start_ip)
    end = ipaddress.IPv4Address(end_ip)
    if int(end) < int(start):
        print("End IP must be >= start IP")
        return

    ping_choice = input("Do you want to actually ping hosts? [y/N]: ").strip().lower()
    do_ping = ping_choice == "y"

    print(f"\nScanning {start} -> {end} ({'pinging' if do_ping else 'just validating format'})...\n")

    for ip_int in range(int(start), int(end) + 1):
        ip = str(ipaddress.IPv4Address(ip_int))
        if not is_valid_ipv4(ip):
            # should never happen since we're iterating IPv4Address objects
            continue

        if do_ping:
            alive = ping_host(ip)
            status = "alive" if alive else "no response"
            print(f"{ip:15} -> {status}")
        else:
            
            print(ip)

if __name__ == "__main__":
    main()