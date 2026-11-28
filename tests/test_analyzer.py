
import sys
from pathlib import Path

# Add src directory to Python path
SRC_DIR = Path(__file__).resolve().parent.parent / "src"
sys.path.insert(0, str(SRC_DIR))

from scapy.all import IP, IPv6, TCP, UDP, Raw
from analyzer import analyze_packet


# TCP Test
def test_tcp_packet():
    packet = IP(src="192.168.1.5", dst="8.8.8.8") / TCP(
        sport=50000,
        dport=443
    )

    result = analyze_packet(packet)

    assert result["src_ip"] == "192.168.1.5"
    assert result["dst_ip"] == "8.8.8.8"
    assert result["protocol"] == "TCP"
    assert result["src_port"] == 50000
    assert result["dst_port"] == 443
    assert result["has_payload"] is False
    assert result["payload_size"] == 0
    assert result["payload_type"] is None


# UDP Test
def test_udp_packet():
    packet = IP(src="192.168.1.5", dst="8.8.8.8") / UDP(
        sport=53000,
        dport=53
    )

    result = analyze_packet(packet)

    assert result["src_ip"] == "192.168.1.5"
    assert result["dst_ip"] == "8.8.8.8"
    assert result["protocol"] == "UDP"
    assert result["src_port"] == 53000
    assert result["dst_port"] == 53
    assert result["has_payload"] is False
    assert result["payload_size"] == 0
    assert result["payload_type"] is None


# IPv6 Test
def test_ipv6_packet():
    packet = IPv6(src="2001:db8::1", dst="2001:db8::2") / TCP(
        sport=50000,
        dport=443
    )

    result = analyze_packet(packet)

    assert result["src_ip"] == "2001:db8::1"
    assert result["dst_ip"] == "2001:db8::2"
    assert result["protocol"] == "TCP"
    assert result["src_port"] == 50000
    assert result["dst_port"] == 443


# Other Protocol Test
def test_other_packet():
    packet = IP(src="192.168.1.5", dst="8.8.8.8")

    result = analyze_packet(packet)

    assert result["src_ip"] == "192.168.1.5"
    assert result["dst_ip"] == "8.8.8.8"
    assert result["protocol"] == "Other"
    assert result["src_port"] is None
    assert result["dst_port"] is None
    assert result["has_payload"] is False
    assert result["payload_size"] == 0
    assert result["payload_type"] is None


# TCP Payload Test
def test_tcp_payload():
    payload_data = b"Hello Network Sniffer"

    packet = IP(src="192.168.1.5", dst="8.8.8.8") / TCP(
        sport=50000,
        dport=443
    ) / Raw(load=payload_data)

    result = analyze_packet(packet)

    assert result["has_payload"] is True
    assert result["payload_size"] == len(payload_data)
    assert result["payload_type"] == "Raw"


# UDP Payload Test
def test_udp_payload():
    payload_data = b"DNS Test Data"

    packet = IP(src="192.168.1.5", dst="8.8.8.8") / UDP(
        sport=53000,
        dport=53
    ) / Raw(load=payload_data)

    result = analyze_packet(packet)

    assert result["has_payload"] is True
    assert result["payload_size"] == len(payload_data)
    assert result["payload_type"] == "Raw"


# Run Tests
test_tcp_packet()
print("TCP Analyzer Test Passed!")

test_udp_packet()
print("UDP Analyzer Test Passed!")

test_ipv6_packet()
print("IPv6 Test Passed!")

test_other_packet()
print("Other Protocol Test Passed!")

test_tcp_payload()
print("TCP Payload Test Passed!")

test_udp_payload()
print("UDP Payload Test Passed!")

print("\nAll Analyzer Tests Passed!")
