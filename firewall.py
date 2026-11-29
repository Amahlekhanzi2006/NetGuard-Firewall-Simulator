
# NetGuard - Mini Firewall Simulator

import random
from datetime import datetime

# Firewall rules

allowed_ports = [80, 443, 8080]

blocked_ports = [21, 23]

trusted_ips = [
    "192.168.1.5",
    "192.168.1.10",
    "10.0.0.5"
]

blocked_ips = [
    "192.168.1.99",
    "10.0.0.15"
]


# Check network connections

def check_connection(ip, port):

    if ip in blocked_ips:
        return "BLOCKED"

    elif port in blocked_ports:
        return "BLOCKED"

    elif ip in trusted_ips and port in allowed_ports:
        return "ALLOWED"

    else:
        return "BLOCKED"

# Simulated network traffic

sample_ips = [
    "192.168.1.5",
    "192.168.1.10",
    "192.168.1.99",
    "10.0.0.5",
    "10.0.0.15",
    "172.16.0.8"
]

sample_ports = [21, 23, 80, 443, 8080, 5000]


# Firewall activity logs

firewall_logs = []


def record_log(ip, port, result):

    log = {
        "IP Address": ip,
        "Port": port,
        "Decision": result,
        "Timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    }

    firewall_logs.append(log)


# Traffic simulator

def simulate_traffic():

    ip = random.choice(sample_ips)
    port = random.choice(sample_ports)

    result = check_connection(ip, port)

    record_log(ip, port, result)

    print("IP Address:", ip)
    print("Port:", port)
    print("Firewall Decision:", result)
    print("--------------------------")


# Run simulation

# Run simulation only when firewall.py is executed directly

if __name__ == "__main__":

    print("===== NETGUARD FIREWALL =====")

    for i in range(10):
        simulate_traffic()

    # Display activity logs

    print("\n===== FIREWALL ACTIVITY LOGS =====")

    for log in firewall_logs:
        print(log)

    # Firewall Tests

    print("\n===== FIREWALL TESTS =====")

    print("Test 1:", check_connection("192.168.1.5", 443))
    print("Test 2:", check_connection("192.168.1.10", 80))
    print("Test 3:", check_connection("10.0.0.5", 8080))
    print("Test 4:", check_connection("192.168.1.99", 443))

    # Firewall Statistics

    allowed_count = 0
    blocked_count = 0

    for log in firewall_logs:

        if log["Decision"] == "ALLOWED":
            allowed_count += 1
        else:
            blocked_count += 1

    print("\n===== FIREWALL STATISTICS =====")
    print("Total Connections:", len(firewall_logs))
    print("Allowed Connections:", allowed_count)
    print("Blocked Connections:", blocked_count)

    # Save firewall logs

    with open("firewall_logs.txt", "w") as file:

        for log in firewall_logs:
            file.write(str(log) + "\n")

    print("\nFirewall logs successfully saved!")