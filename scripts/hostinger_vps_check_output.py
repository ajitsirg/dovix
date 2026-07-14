import paramiko

HOST = '69.62.82.172'
USER = 'root'
PASSWORD = 'MdhL7#(88(xAj@x.'
OUTPUT = 'scripts/hostinger_vps_check_result.txt'
COMMANDS = [
    'node -v || true',
    'npm -v || true',
    'cd /root/dovix-main && ls -la',
    'cd /root/dovix-main && pwd',
    'cd /root/dovix-main && test -f package.json && echo package.json exists',
    'cd /root/dovix-main && test -f scripts/deploy-hostinger.sh && echo deploy script exists',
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
