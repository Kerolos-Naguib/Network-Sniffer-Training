
from capture import capture_packets
from analyzer import analyze_packet
from display import display_packet


def main():
    packets = capture_packets(3)

    if not packets:
        print("No packets captured.")
        return

    for packet in packets:
        packet_info = analyze_packet(packet)
        display_packet(packet_info)


if __name__ == "__main__":
    main()
