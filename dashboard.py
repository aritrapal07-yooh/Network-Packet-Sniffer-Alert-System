
import sqlite3
import os
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt

DATABASE_NAME = "reports/network_traffic.db"
OUTPUT_FILE = "reports/traffic_dashboard.png"


def create_dashboard():
    if not os.path.exists(DATABASE_NAME):
        print("Database not found. Run the sniffer first.")
        return

    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        SELECT protocol, COUNT(*)
        FROM packets
        GROUP BY protocol
    """)
    protocol_data = cursor.fetchall()

    cursor.execute("""
        SELECT source_ip, COUNT(*)
        FROM packets
        GROUP BY source_ip
        ORDER BY COUNT(*) DESC
        LIMIT 10
    """)
    source_data = cursor.fetchall()

    connection.close()

    if not protocol_data:
        print("No packet data available.")
        return

    os.makedirs("reports", exist_ok=True)

    # Protocol chart
    protocols = [row[0] for row in protocol_data]
    counts = [row[1] for row in protocol_data]

    plt.figure(figsize=(8, 5))
    plt.bar(protocols, counts)
    plt.title("Network Traffic by Protocol")
    plt.xlabel("Protocol")
    plt.ylabel("Packet Count")
    plt.tight_layout()
    plt.savefig(OUTPUT_FILE)
    plt.close()

    print("Dashboard saved:", OUTPUT_FILE)
    print("\nTop source IP addresses:")
    for ip, count in source_data:
        print(f"{ip}: {count} packets")


if __name__ == "__main__":
    create_dashboard()
