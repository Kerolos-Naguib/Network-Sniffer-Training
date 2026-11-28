from scapy.all import IP, IPv6, TCP, UDP


def analyze_packet(packet):
    packet_info = {
        "src_ip": None,
        "dst_ip": None,
        "protocol": "Other",
        "src_port": None,
        "dst_port": None,
        "packet_length": len(packet),
        "has_payload": False,
        "payload_size": 0,
        "payload_type": None
    }

    # Extract IP addresses
    if IP in packet:
        packet_info["src_ip"] = packet[IP].src
        packet_info["dst_ip"] = packet[IP].dst

    elif IPv6 in packet:
        packet_info["src_ip"] = packet[IPv6].src
        packet_info["dst_ip"] = packet[IPv6].dst

    # Identify transport protocol and extract ports
    if TCP in packet:
        packet_info["protocol"] = "TCP"
        packet_info["src_port"] = packet[TCP].sport
        packet_info["dst_port"] = packet[TCP].dport
        payload = packet[TCP].payload

    elif UDP in packet:
        packet_info["protocol"] = "UDP"
        packet_info["src_port"] = packet[UDP].sport
        packet_info["dst_port"] = packet[UDP].dport
        payload = packet[UDP].payload

    else:
        payload = None

    # Analyze payload information
    if payload is not None:
        packet_info["payload_size"] = len(payload)
        packet_info["has_payload"] = packet_info["payload_size"] > 0

        if packet_info["has_payload"]:
            packet_info["payload_type"] = payload.__class__.__name__

    return packet_info