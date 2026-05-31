dns_table = {
    "google.com": "142.250.193.78",
    "github.com": "140.82.121.4",
    "openai.com": "104.18.33.45"
}

print("DNS Simulation")
print("-" * 30)

domain = input("Enter Domain Name: ")

if domain in dns_table:
    print("\nIP Address:", dns_table[domain])
else:
    print("\nDNS Record Not Found")