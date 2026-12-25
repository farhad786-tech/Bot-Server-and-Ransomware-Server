from scapy.all import sniff, TCP, IP

def packet_callback(packet):
    if packet.haslayer(TCP) and packet.haslayer(IP):
        flags = packet[TCP].flags
        # FIN (0x01) + PSH (0x08) + URG (0x20) = 0x29 (Decimal 41)
        if flags == 0x29:
            print(f"[🚨 ALERT] XMas Scan packet detected from {packet[IP].src} targeting port {packet[TCP].dport}!")

print("[*] Monitoring eth1 interface for incoming XMas Scans...")
# Sniffing on eth1 because it binds to your 192.168.56.x Host-Only network layout
sniff(iface="eth1", filter="tcp", prn=packet_callback, store=0)
