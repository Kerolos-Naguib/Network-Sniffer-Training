
from scapy.all import sniff


def capture_packets(packet_count):
    try:
        packets = sniff(count=packet_count)
        return packets

    except PermissionError:
        print("Error: Administrator privileges are required.")

    except Exception as error:
        print(f"An unexpected error occurred: {error}")

    return []
