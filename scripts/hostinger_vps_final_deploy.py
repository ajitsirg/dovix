import paramiko

HOST = '69.62.82.172'
USER = 'root'
PASSWORD = 'MdhL7#(88(xAj@x.'
OUTPUT = 'scripts/hostinger_vps_final_deploy_result.txt'
COMMANDS = [
    'cd /root/dovix-main && npm install --no-audit --no-fund',
    'cd /root/dovix-main && npm run build',
    'command -v pm2 >/dev/null 2>&1 || npm install -g pm2',
    'cd /root/dovix-main && pm2 start ecosystem.config.cjs --update-env || pm2 restart ecosystem.config.cjs',
    'pm2 save',
]
client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(HOST, username=USER, password=PASSWORD, look_for_keys=False, allow_agent=False)
with open(OUTPUT, 'w', encoding='utf-8') as out:
    for cmd in COMMANDS:
        out.write(f'=== {cmd} ===\n')
        stdin, stdout, stderr = client.exec_command(cmd, get_pty=True)
        out.write(stdout.read().decode('utf-8', errors='ignore'))
        out.write(stderr.read().decode('utf-8', errors='ignore'))
        out.write('\n')
client.close()
