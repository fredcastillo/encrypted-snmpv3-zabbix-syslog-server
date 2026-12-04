#!/usr/bin/env python3
import socket
import os
import datetime

os.makedirs('/var/log/network', exist_ok=True)
s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
s.bind(('0.0.0.0', 514))

while True:
    data, (ip, _) = s.recvfrom(65535)
    msg = data.decode('utf-8', 'replace').strip()
    if msg.startswith('<'):
        i = msg.find('>')
        if 0 < i < 5:
            msg = msg[i + 1:]
    ts = datetime.datetime.now().astimezone().isoformat(timespec='seconds')
    with open('/var/log/network/%s.log' % ip, 'a') as f:
        f.write('%s %s %s\n' % (ts, ip, msg))
