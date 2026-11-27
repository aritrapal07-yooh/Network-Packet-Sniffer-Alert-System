
import sqlite3
from collections import Counter
from datetime import datetime
import os

DATABASE_NAME = "reports/network_traffic.db"
ALERT_FILE = "reports/alerts.log"

# Educational threshold
PACKET_THRESHOLD = 50


def get_packet_data():
    """Read packet metadata from SQLite."""

    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT timestamp, source_ip, protocol, packet_length
        FROM packets
    """)

    data = cursor.fetchall()
    connection.close()

    return data


def analyze_traffic():
    """Analyze stored packet metadata."""

    packets = get_packet_data()

    if not packets:
        print("No packet data found.")
        print("Run the sniffer first.")
        return

    total_packets = len(packets)

    protocols = Counter()
    source_counts = Counter()
    total_bytes = 0

    for timestamp, source_ip, protocol, packet_length in packets:
        protocols[protocol] += 1
        source_counts[source_ip] += 1
        total_bytes += packet_length

    print("\n" + "=" * 40)
    print("NETWORK TRAFFIC ANALYSIS")
    print("=" * 40)

    print("Total packets:", total_packets)
    print("Total traffic:", total_bytes, "bytes")

    print("\nProtocol Summary:")

    for protocol, count in protocols.items():
        print(f"{protocol}: {count} packets")

    print("\nSource IP Summary:")

    for source_ip, count in source_counts.most_common(10):
        print(f"{source_ip}: {count} packets")

    # Generate threshold-based alerts
    os.makedirs("reports", exist_ok=True)

    with open(ALERT_FILE, "a") as file:

        for source_ip, count in source_counts.items():

            if count >= PACKET_THRESHOLD:

                alert = (
                    f"{datetime.now()} | "
                    f"ALERT | Source {source_ip} "
                    f"has {count} recorded packets"
                )

                print("\n" + alert)
                file.write(alert + "\n")

    print("\nAnalysis completed.")
    print("Alert log:", ALERT_FILE)


if __name__ == "__main__":
    analyze_traffic()
