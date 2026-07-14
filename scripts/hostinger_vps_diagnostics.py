import paramiko

HOST = '69.62.82.172'
USER = 'root'
PASSWORD = 'MdhL7#(88(xAj@x.'

COMMANDS = [
    'pm2 ls || true',
    'pm2 show dovix-ai || true',
    'pm2 logs dovix-ai --lines 30 --nostream || true',
    'curl -I http://127.0.0.1:3000 || true',
    'ls -la /etc/nginx/sites-available /etc/nginx/sites-enabled || true',
    'cat /etc/nginx/sites-available/dovix-ai.conf 2>/dev/null || true',
    'nginx -t 2>/dev/null || true',
    'ls -la /root/.pm2 || true',
    'ls -la /root/.pm2/logs || true',
    'tail -n 40 /root/.pm2/pm2.log || true',
    'ls -la /root/dovix-main/.output || true',
    'ls -la /root/dovix-main/.output/server || true',
    'cat /root/dovix-main/.output/nitro.json 2>/dev/null || true',
    'head -n 40 /root/dovix-main/.output/server/index.mjs || true',
    'cat /root/dovix-main/logs/err-0.log 2>/dev/null | tail -n 40 || true',
    'cat /root/dovix-main/logs/out-0.log 2>/dev/null | tail -n 40 || true',
    'which timeout || true',
    'bash -lc "cd /root/dovix-main && timeout 5 env PORT=3000 HOST=0.0.0.0 node .output/server/index.mjs 2>&1 | head -n 40" || true',
]

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(HOST, username=USER, password=PASSWORD, look_for_keys=False, allow_agent=False)
for cmd in COMMANDS:
    print('===', cmd, '===')
    stdin, stdout, stderr = client.exec_command(cmd)
    out = stdout.read().decode('utf-8', errors='ignore')
    err = stderr.read().decode('utf-8', errors='ignore')
    if out:
        print(out, end='')
    if err:
        print(err, end='')
    print()
client.close()
