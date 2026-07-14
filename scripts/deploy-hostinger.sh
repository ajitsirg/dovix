#!/usr/bin/env bash
set -euo pipefail

cd "$(dirname "$0")/.."

if ! command -v node >/dev/null 2>&1; then
  echo "Node.js is required on the server."
  exit 1
fi

if ! command -v npm >/dev/null 2>&1; then
  echo "npm is required on the server."
  exit 1
fi

if ! command -v pm2 >/dev/null 2>&1; then
  npm install -g pm2
fi

mkdir -p logs
# Use npm install on the VPS to avoid lockfile mismatches during remote deploys.
npm install --no-audit --no-fund
npm run build
pm2 start ecosystem.config.cjs --update-env || pm2 restart ecosystem.config.cjs
pm2 save

echo "Deployment script completed."
echo "Use: pm2 logs dovix-ai"
