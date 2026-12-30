from  scapy.all import rdpcap, IP, TCP, UDP, IPv6
from data import PROJECT

CAPTURE = PROJECT / "captures" / "first.pcap"

def flow_key(packet):
    """Return a name tag that is the same for both directions of a flow."""
    ip = packet[IP] if IP in packet else packet[IPv6]
    proto = "TCP" if TCP in packet else "UDP"
    layer = packet[TCP] if TCP in packet else packet[UDP]
    a = (ip.src, layer.sport)
    b = (ip.dst, layer.dport)
    return (proto, min(a, b), max(a, b))

packets = rdpcap(str(CAPTURE))

ip_count = 0
tcp_count = 0
udp_count = 0
ipv6_count = 0

for packet in packets:
    if IP in packet:
        ip_count += 1
    if TCP in packet:
        tcp_count += 1
    if UDP in packet:
        udp_count += 1
    if IPv6 in packet:
        ipv6_count += 1


print("All:", len(packets))
print("IP:", ip_count)
print("TCP:", tcp_count)
print("UDP:", udp_count)
print("IPv6", ipv6_count)

flows = set()
for packet in packets:
    if TCP in packet or UDP in packet:
        flows.add(flow_key(packet))

print("Flows:", len(flows))