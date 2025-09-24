import socket
import ipaddress

def scan_ip(ip_address) :
    try: 
        socket.inet_aton(ip_address)
        return True
    except socket.error:
        return False

def main():
    start_ip = input("Enter the starting IP address: ")
    end_ip = input("Enter the ending IP address: ")

    try:
        start = ipaddress.IPv4Address(start_ip)
        end = ipaddress.IPv4Address(end_ip)
    except ipaddress.AddressValueError:
        print("Invalid IP address entered.")
        return

    for ip_int in range(int(start), int(end) + 1):
        ip_address = str(ipaddress.IPv4Address(ip_int))
        if scan_ip(ip_address):
            print(ip_address)

if __name__ == "__main__":
    main()            