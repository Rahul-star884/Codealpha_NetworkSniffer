from scapy.all import IP, TCP, UDP, ICMP, Raw, sniff, wrpcap

packets = []

def show_packet(pkt):
    if IP not in pkt:
        return

    packets.append(pkt)
    src = pkt[IP].src
    dst = pkt[IP].dst

    if TCP in pkt:
        info = f"TCP :{pkt[TCP].sport} -> :{pkt[TCP].dport}"
    elif UDP in pkt:
        info = f"UDP :{pkt[UDP].sport} -> :{pkt[UDP].dport}"
    elif ICMP in pkt:
        info = "ICMP (ping)"
    else:
        info = "OTHER"

    payload = ""
    if Raw in pkt:
        raw_bytes = bytes(pkt[Raw].load)[:40]
        payload = " | DATA: " + "".join(chr(b) if 32 <= b < 127 else "." for b in raw_bytes)

    print(f"{src} => {dst} | {info}{payload}")

print("Capturing on eth0... Press Ctrl+C to stop.")
try:
    sniff(iface="eth0", prn=show_packet, store=False)
except KeyboardInterrupt:
    wrpcap("capture.pcap", packets)
    print(f"\nSaved {len(packets)} packets to capture.pcap")
