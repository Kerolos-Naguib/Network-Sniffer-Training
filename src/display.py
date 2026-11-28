def display_packet(packet_info):
    print("\n" + "=" * 45)
    print("          NETWORK PACKET DETAILS")
    print("=" * 45)

    print(f"Source IP       : {packet_info['src_ip']}")
    print(f"Destination IP  : {packet_info['dst_ip']}")
    print(f"Protocol        : {packet_info['protocol']}")
    print(f"Source Port     : {packet_info['src_port']}")
    print(f"Destination Port: {packet_info['dst_port']}")
    print(f"Packet Length   : {packet_info['packet_length']} bytes")
    print(f"Has Payload     : {packet_info['has_payload']}")
    print(f"Payload Size    : {packet_info['payload_size']} bytes")
    print(f"Payload Type    : {packet_info['payload_type']}")

    print("=" * 45)