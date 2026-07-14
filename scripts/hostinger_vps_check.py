import paramiko

HOST = '69.62.82.172'
USER = 'root'
PASSWORD = 'MdhL7#(88(xAj@x.'

COMMANDS = [
    'node -v || true',
    'npm -v || true',
    'cd /root/dovix-main && ls -la',
    'cd /root/dovix-main && cat package.json | head -n 20',
    'cd /root/dovix-main && ls scripts && ls .',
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
client.close()
