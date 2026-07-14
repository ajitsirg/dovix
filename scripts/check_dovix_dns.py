import socket
import urllib.request

HOSTNAME = 'dovix.ai'

print('hostname:', HOSTNAME)
try:
    ip = socket.gethostbyname(HOSTNAME)
    print('resolved_ip:', ip)
except Exception as exc:
    print('dns_error:', exc)

for scheme in ('http', 'https'):
    url = f'{scheme}://{HOSTNAME}/'
    try:
        req = urllib.request.Request(url, method='HEAD')
        with urllib.request.urlopen(req, timeout=10) as resp:
            print(f'{scheme}_status:', resp.status)
            print(f'{scheme}_headers:', dict(resp.getheaders()))
    except Exception as exc:
        print(f'{scheme}_error:', exc)

for url in ('http://69.62.82.172/', 'https://69.62.82.172/'):
    try:
        req = urllib.request.Request(url, method='HEAD')
        with urllib.request.urlopen(req, timeout=10) as resp:
            print(f'{url}_status:', resp.status)
            print(f'{url}_headers:', dict(resp.getheaders()))
    except Exception as exc:
        print(f'{url}_error:', exc)
