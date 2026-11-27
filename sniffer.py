from database import create_database, save_packet
from scapy.all import sniff, IP, TCP, UDP, ICMP
from datetime import datetime
import json
import os

# Network Packet Sniffer
# Author: Aritra Pal

PACKET_LIMIT = 20

os.makedirs("reports", exist_ok=True)


def extract_packet_info(packet):
    """Extract basic metadata from a packet."""

    info = {
        "timestamp": str(datetime.now()),
        "source_ip": "N/A",
        "destination_ip": "N/A",
        "protocol": "OTHER",
        "source_port": None,
        "destination_port": None,
        "packet_length": len(packet)
    }

    if IP in packet:
        info["source_ip"] = packet[IP].src
        info["destination_ip"] = packet[IP].dst

    if TCP in packet:
        info["protocol"] = "TCP"
        info["source_port"] = packet[TCP].sport
        info["destination_port"] = packet[TCP].dport

    elif UDP in packet:
        info["protocol"] = "UDP"
        info["source_port"] = packet[UDP].sport
        info["destination_port"] = packet[UDP].dport

    elif ICMP in packet:
        info["protocol"] = "ICMP"

    return info


def packet_callback(packet):

    """Display packet metadata in the terminal."""

    info = extract_packet_info(packet)
    save_packet(info) 

    print("-" * 50)
    print("Time:", info["timestamp"])
    print("Source IP:", info["source_ip"])
    print("Destination IP:", info["destination_ip"])
    print("Protocol:", info["protocol"])
    print("Source Port:", info["source_port"])
    print("Destination Port:", info["destination_port"])
    print("Packet Length:", info["packet_length"], "bytes")

    # Save metadata to JSON
    with open("reports/packet_log.json", "a") as file:
        file.write(json.dumps(info) + "\n")


def start_sniffer():
    """Start packet capture."""

    print("=" * 50)
    print("NETWORK PACKET SNIFFER")
    print("Author: Aritra Pal")
    print("Capturing packet metadata...")
    print("Press CTRL+C to stop.")
    print("=" * 50)

    try:
        sniff(
            prn=packet_callback,
            count=PACKET_LIMIT,
            store=False
        )

    except KeyboardInterrupt:
        print("\nCapture stopped by user.")

    except PermissionError:
        print("Permission denied. Run with sudo.")

    print("\nCapture completed.")
    print("Log saved: reports/packet_log.json")


if __name__ == "__main__":
    start_sniffer()
