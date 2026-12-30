from  scapy.all import rdpcap, IP, TCP, UDP, IPv6
from data import PROJECT

CAPTURE = PROJECT / "captures" / "first.pcap"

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