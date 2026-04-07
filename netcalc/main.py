import ipaddress
import sys

def calc(cidr):
    net = ipaddress.ip_network(cidr, strict=False)

    print("Network :", net.network_address)
    print("Broadcast:", net.broadcast_address)
    print("Netmask :", net.netmask)
    print("Hosts   :", net.num_addresses)

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python main.py 192.168.1.0/24")
        sys.exit(1)

    calc(sys.argv[1])
