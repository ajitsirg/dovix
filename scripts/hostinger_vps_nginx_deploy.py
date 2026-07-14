import paramiko

HOST = '69.62.82.172'
USER = 'root'
PASSWORD = 'MdhL7#(88(xAj@x.'
OUTPUT = 'scripts/hostinger_vps_nginx_deploy_result.txt'
CONFIG = '''server {
    listen 80;
    server_name 69.62.82.172;

    location / {
        proxy_pass http://127.0.0.1:3000;
        proxy_http_version 1.1;
        proxy_set_header Host $host;
        proxy_set_header X-Forwarded-Proto $scheme;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
    }
}
'''

client = paramiko.SSHClient()
client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
client.connect(HOST, username=USER, password=PASSWORD, look_for_keys=False, allow_agent=False)
with open(OUTPUT, 'w', encoding='utf-8') as out:
    commands = [
        'mkdir -p /etc/nginx/sites-available',
        'mkdir -p /etc/nginx/sites-enabled',
        "cat > /etc/nginx/sites-available/dovix-ai.conf <<'EOF'\n" + CONFIG + "\nEOF",
        'ln -sf /etc/nginx/sites-available/dovix-ai.conf /etc/nginx/sites-enabled/dovix-ai.conf',
        'nginx -t',
        'systemctl reload nginx || service nginx reload || nginx -s reload',
        'ls -la /etc/nginx/sites-available /etc/nginx/sites-enabled',
        'cat /etc/nginx/sites-available/dovix-ai.conf',
    ]
    for cmd in commands:
        out.write(f'=== {cmd} ===\n')
        stdin, stdout, stderr = client.exec_command(cmd, get_pty=True)
        out.write(stdout.read().decode('utf-8', errors='ignore'))
        out.write(stderr.read().decode('utf-8', errors='ignore'))
        out.write('\n')
client.close()
