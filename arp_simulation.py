arp_table = {
    "192.168.1.1": "AA:BB:CC:11:22:33",
    "192.168.1.2": "DD:EE:FF:44:55:66",
    "192.168.1.3": "11:22:33:44:55:66"
}

print("ARP Simulation")
print("-" * 30)

ip = input("Enter IP Address: ")

if ip in arp_table:
    print("\nARP Reply Received")
    print("MAC Address:", arp_table[ip])
else:
    print("\nARP Request Broadcast")
    print("Host Not Found")