import os
import tarfile
import tempfile
import paramiko
import sys

SRC = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
REMOTE_DIR = '/root/dovix-main'
REMOTE_TAR = '/root/deploy.tar.gz'
PASSWORD = 'MdhL7#(88(xAj@x.'
EXCLUDE = {'node_modules', '.git', '.output', '.vscode', 'npm-debug.log', 'yarn.lock', 'pnpm-lock.yaml'}

if __name__ == '__main__':
    with tempfile.NamedTemporaryFile(delete=False, suffix='.tar.gz') as tmp:
        tmp_name = tmp.name
        with tarfile.open(fileobj=tmp, mode='w:gz') as tar:
            for root, dirs, files in os.walk(SRC):
                rel = os.path.relpath(root, SRC)
                if rel == '.':
                    rel = ''
                parts = rel.split(os.sep) if rel else []
                if any(part in EXCLUDE for part in parts):
                    dirs[:] = []
                    continue
                for name in sorted(files):
                    if name in EXCLUDE:
                        continue
                    path = os.path.join(root, name)
                    arcname = os.path.join(rel, name) if rel else name
                    tar.add(path, arcname=arcname)
        tmp.flush()

    client = paramiko.SSHClient()
    client.set_missing_host_key_policy(paramiko.AutoAddPolicy())
    client.connect('69.62.82.172', username='root', password=PASSWORD, look_for_keys=False, allow_agent=False)
    sftp = client.open_sftp()
    sftp.put(tmp_name, REMOTE_TAR)
    sftp.close()

    commands = [
        f'rm -rf {REMOTE_DIR} && mkdir -p {REMOTE_DIR}',
        f'tar -C {REMOTE_DIR} -xzf {REMOTE_TAR}',
        f'rm -f {REMOTE_TAR}',
        f'cd {REMOTE_DIR} && bash ./scripts/deploy-hostinger.sh',
    ]

    for cmd in commands:
        stdin, stdout, stderr = client.exec_command(cmd)
        out = stdout.read().decode('utf-8', errors='ignore')
        err = stderr.read().decode('utf-8', errors='ignore')
        sys.stdout.write(f'COMMAND: {cmd}\n')
        sys.stdout.write(out)
        if err:
            sys.stderr.write(err)

    client.close()
    os.unlink(tmp_name)
