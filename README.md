# Network Sniffer (Scapy)

Packet capture utility built with Python and Scapy on Kali Linux (`eth0`).

## Usage

Run the sniffer with `sudo ~/Codealpha_NetworkSniffer/venv/bin/python sniffer.py` and press `Ctrl+C` to stop capturing and write `capture.pcap`.

## Verify Capture

Inspect saved packets with `~/Codealpha_NetworkSniffer/venv/bin/python -c 'from scapy.all import rdpcap; pkts = rdpcap("capture.pcap"); print(len(pkts)); print(pkts.summary())'`.

## Notes

- Run with `sudo` for raw socket capture on `eth0`.
- `capture.pcap` contains sample NTP v4 and ARP frames from verification.
