
import sqlite3

# Network Packet Sniffer
# Author: Aritra Pal

DATABASE_NAME = "reports/network_traffic.db"


def create_database():
    """Create database and packet table."""

    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS packets (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            timestamp TEXT,
            source_ip TEXT,
            destination_ip TEXT,
            protocol TEXT,
            source_port INTEGER,
            destination_port INTEGER,
            packet_length INTEGER
        )
    """)

    connection.commit()
    connection.close()


def save_packet(info):
    """Save packet metadata into SQLite."""

    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute("""
        INSERT INTO packets (
            timestamp,
            source_ip,
            destination_ip,
            protocol,
            source_port,
            destination_port,
            packet_length
        )
        VALUES (?, ?, ?, ?, ?, ?, ?)
    """, (
        info["timestamp"],
        info["source_ip"],
        info["destination_ip"],
        info["protocol"],
        info["source_port"],
        info["destination_port"],
        info["packet_length"]
    ))

    connection.commit()
    connection.close()


def show_packet_count():
    """Display total number of stored packets."""

    connection = sqlite3.connect(DATABASE_NAME)
    cursor = connection.cursor()

    cursor.execute("SELECT COUNT(*) FROM packets")
    count = cursor.fetchone()[0]

    connection.close()

    print("Total packets stored:", count)


if __name__ == "__main__":
    create_database()
    print("Database created successfully!")
