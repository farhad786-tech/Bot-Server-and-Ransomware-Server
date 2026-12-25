from scapy.all import IP, TCP, sr1
import sys

def syn_scan(target_ip, port):
    print(f"[*] Scanning {target_ip} on port {port}...")
    packet = IP(dst=target_ip) / TCP(dport=port, flags="S")
    response = sr1(packet, timeout=2, verbose=0)

    if response and response.haslayer(TCP):
        if response[TCP].flags == 0x12: # Check for SYN-ACK flags
            print(f"[+] Port {port} is OPEN")
            # Send a Reset (RST) packet to cleanly drop the half-open connection
            sr1(IP(dst=target_ip)/TCP(dport=port, flags="R"), timeout=1, verbose=0)
        elif response[TCP].flags == 0x14: # Check for RST flag
            print(f"[-] Port {port} is CLOSED")
    else:
        print(f"[-] Port {port} is FILTERED or not responding")

if __name__ == "__main__":
    # Scan the custom bot server port running on your Ubuntu Server
    syn_scan("192.168.56.104", 8080)
