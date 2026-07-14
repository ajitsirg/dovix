import paramiko

HOST = '69.62.82.172'
USER = 'root'
PASSWORD = 'MdhL7#(88(xAj@x.'
OUTPUT = 'scripts/hostinger_vps_app_check_result.txt'
COMMANDS = [
    'node -v || true',
    'npm -v || true',
    'pm2 ls || true',
    'cd /root/dovix-main && pwd && ls -la && test -f package.json && echo package.json exists || true',
    'cd /root/dovix-main && echo BUILD DIR CONTENTS && ls -la .vite && ls -la node_modules || true',
    'cd /root/dovix-main && curl -I http://127.0.0.1:3000 || true',
    'ss -ltnp | grep 3000 || true',
    'netstat -ltnp 2>/dev/null | grep 3000 || true',
    'pm2 show dovix-ai || true',
    'pm2 logs dovix-ai --lines 20 || true',
    'ls -la /etc/nginx/sites-available /etc/nginx/sites-enabled || true',
    'cat /etc/nginx/sites-available/dovix-ai.conf 2>/dev/null || true',
    'nginx -t 2>/dev/null || true',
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
