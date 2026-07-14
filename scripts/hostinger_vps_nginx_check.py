import paramiko

HOST = '69.62.82.172'
USER = 'root'
PASSWORD = 'MdhL7#(88(xAj@x.'
OUTPUT = 'scripts/hostinger_vps_nginx_check_result.txt'
COMMANDS = [
    'nginx -v 2>&1 || true',
    'test -d /etc/nginx && echo nginx-dir-exists',
    'test -d /etc/nginx/sites-available && echo sites-available-exists',
    'test -d /etc/nginx/sites-enabled && echo sites-enabled-exists',
    'ls -la /etc/nginx/sites-available 2>/dev/null || true',
    'ls -la /etc/nginx/sites-enabled 2>/dev/null || true',
    'cat /etc/nginx/sites-available/default 2>/dev/null || true',
]
client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(HOST, username=USER, password=PASSWORD, look_for_keys=False, allow_agent=False)
with open(OUTPUT, 'w', encoding='utf-8') as out:
    for cmd in COMMANDS:
        out.write(f'=== {cmd} ===\n')
        stdin, stdout, stderr = client.exec_command(cmd)
        out.write(stdout.read().decode('utf-8', errors='ignore'))
        out.write(stderr.read().decode('utf-8', errors='ignore'))
        out.write('\n')
client.close()
