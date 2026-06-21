import socket
import threading

BCAST_IP = '255.255.255.255'
PORT = 12345

sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
sock.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)
sock.bind(('', PORT))

nick = input('Введи ник:')

def rec_msg():
    while True:
        msg, addr = sock.recvfrom(1024)
        print(f"{addr[0]}|{msg.decode('utf-8')}")

threading.Thread(target=rec_msg, daemon=True).start()

while True:
    msg = nick + ': '+ input()
    sock.sendto(msg.encode('utf-8'), (BCAST_IP, PORT))