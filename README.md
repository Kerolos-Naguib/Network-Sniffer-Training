# NetScope – Network Packet Analyzer

A lightweight network packet analyzer built with **Python** and **Scapy**. NetScope captures network packets and extracts essential network information, displaying it in a clear and structured format through the terminal.

**Internship Project:** CodeAlpha Cyber Security Internship

This project was developed as part of the CodeAlpha Cyber Security Internship, with the objective of gaining practical experience in network packet capture and analysis using Python and Scapy.

## Project Overview

NetScope is a hands-on cybersecurity project designed to demonstrate the fundamentals of network packet capture and analysis.

It uses Scapy to capture packets and inspect selected network and transport-layer information, helping users understand how network traffic is structured and how data flows between network devices.

## Features

- **Packet Capture:** Capture network packets using Scapy.
- **IP Address Extraction:** Identify source and destination IPv4 and IPv6 addresses.
- **Protocol Identification:** Identify TCP and UDP packets.
- **Port Extraction:** Display source and destination ports for TCP and UDP traffic.
- **Packet Length:** Show the total size of each captured packet in bytes.
- **Payload Analysis:** Detect payload presence, calculate its size, and identify its Scapy layer type.
- **Structured Output:** Display packet information in a readable terminal format.
- **Basic Error Handling:** Handle capture errors and cases where no packets are captured.

## Technologies Used

- Python
- Scapy 2.8.0
- Npcap (for packet capture on Windows)

## Project Structure

```text
NetworkSniffer/
│
├── src/
│   ├── main.py
│   ├── capture.py
│   ├── analyzer.py
│   └── display.py
│
├── tests/
│   └── test_analyzer.py
│
├── requirements.txt
├── .gitignore
└── README.md
```

## Installation & Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Kerolos-Naguib/Network-Sniffer-Training.git
cd Network-Sniffer-Training
```

### 2. Create a Virtual Environment

```bash
python -m venv venv
```

### 3. Activate the Virtual Environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

### 4. Install Dependencies

```bash
pip install -r requirements.txt
```

### 5. Install Npcap

On Windows, install Npcap to enable packet capture through Scapy.

## Usage

Run the application from the project root directory:

```bash
python src/main.py
```

On Windows, run the terminal or VS Code as **Administrator** when required for packet capture.

The current configuration captures 3 packets per execution and displays their analyzed information.

## Example Output

```text
=============================================
          NETWORK PACKET DETAILS
=============================================
Source IP       : fe80::e5b9:edc3:7f90:1003
Destination IP  : fe80::1
Protocol        : UDP
Source Port     : 52835
Destination Port: 53
Packet Length   : 112 bytes
Has Payload     : True
Payload Size    : 50 bytes
Payload Type    : DNS
=============================================
```

*Example output from a packet captured during development.*

## Testing

The analyzer includes six test cases covering:

- IPv4 TCP packet analysis.
- IPv4 UDP packet analysis.
- IPv6 TCP packet analysis.
- Packets without TCP or UDP layers.
- TCP payload detection and size calculation.
- UDP payload detection and size calculation.

**Test Results:** All six analyzer tests passed successfully.

To run the tests:

```bash
cd tests
python test_analyzer.py
```

## Internship

Developed as part of the **CodeAlpha Cyber Security Internship**.

## Disclaimer

This project is developed for educational and cybersecurity learning purposes.

Use it only on networks and devices you own or have explicit authorization to monitor. Always respect privacy and applicable laws.

---

**Developed as a hands-on project in Python and Network Security.**