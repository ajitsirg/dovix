import paramiko
import sys

HOST = '69.62.82.172'
USER = 'root'
PASSWORD = 'MdhL7#(88(xAj@x.'

COMMANDS = [
    'apt-get update -y',
    'apt-get install -y curl ca-certificates gnupg lsb-release build-essential python3',
    'curl -fsSL https://deb.nodesource.com/setup_22.x | bash -',
    'apt-get install -y nodejs',
    'node -v && npm -v',
    'cd /root/dovix-main && npm install --no-audit --no-fund',
    'cd /root/dovix-main && npm run build',
    'command -v pm2 >/dev/null 2>&1 || npm install -g pm2',
    'cd /root/dovix-main && pm2 start ecosystem.config.cjs --update-env || pm2 restart ecosystem.config.cjs',
    'pm2 save',
]

if __name__ == '__main__':
    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    client.connect(HOST, username=USER, password=PASSWORD, look_for_keys=False, allow_agent=False)

    for cmd in COMMANDS:
        print(f'=== RUNNING: {cmd} ===')
        stdin, stdout, stderr = client.exec_command(cmd, get_pty=True)
        out = stdout.read().decode('utf-8', errors='ignore')
        err = stderr.read().decode('utf-8', errors='ignore')
        if out:
            print(out, end='')
        if err:
            print(err, end='', file=sys.stderr)
        if stdout.channel.recv_exit_status() != 0:
            print(f'Command failed: {cmd}', file=sys.stderr)
            client.close()
            sys.exit(1)

    client.close()
