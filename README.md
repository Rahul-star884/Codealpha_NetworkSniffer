# Network Sniffer (Scapy)

Packet capture utility built with Python and Scapy on Kali Linux (`eth0`).

## Usage

Run the sniffer with `sudo ~/Codealpha_NetworkSniffer/venv/bin/python sniffer.py` and press `Ctrl+C` to stop capturing and write `capture.pcap`.

## Verify Capture

Inspect saved packets with `~/Codealpha_NetworkSniffer/venv/bin/python -c 'from scapy.all import rdpcap; pkts = rdpcap("capture.pcap"); print(len(pkts)); print(pkts.summary())'`.

## Notes

- Run with `sudo` for raw socket capture on `eth0`.
- `capture.pcap` contains sample NTP v4 and ARP frames from verification.

## How to Run
~~~bash
python3 -m venv venv
source venv/bin/activate
pip install scapy
sudo ./venv/bin/python sniffer.py
~~~

## Sample Output
Sample packet capture is saved in `capture.pcap`. Inspect it with Wireshark, `tshark`, or Scapy (`rdpcap("capture.pcap")`) to review protocols, source/destination IPs, and timestamps.

## Limitations & Disclaimer
- Intended strictly for authorized network monitoring, lab analysis, and educational use.
- Packet capture requires elevated privileges (`sudo` / root) and may miss traffic on switched or encrypted links without proper tap/SPAN access.
- Keep `capture.pcap` files sanitized before committing.
