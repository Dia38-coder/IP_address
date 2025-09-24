# Simple IP Address Scanner

This Python script generates and lists all valid IPv4 addresses within a user-specified range.

## Features

- Validates user input for correct IP address format
- Lists all IP addresses in the specified range

## Usage

1. **Run the script:**
   ```
   python simple_Ipaddress_scanner
   ```

2. **Enter the starting IP address** when prompted (e.g., `192.168.1.1`).

3. **Enter the ending IP address** when prompted (e.g., `192.168.1.10`).

4. The script will print all valid IP addresses in the range.

## Requirements

- Python 3.x

## How it works

- Uses the `ipaddress` module to handle IP ranges and validation.
- Uses the `socket` module to check IP address format.

## Notes

- This script does **not** check if IPs are reachable or active on the network.
- It only lists valid IP addresses in the given range.

## Example Output

```
Enter the starting IP address: 192.168.1.1
Enter the ending IP address: 192.168.1.5
192.168.1.1
192.168.1.2
192.168.1.3
192.168.1.4
192.168.1.5
```

## License

MIT License