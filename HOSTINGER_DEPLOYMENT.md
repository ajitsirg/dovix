# Hostinger VPS deployment

## Requirements
- Node.js 20+
- npm
- PM2
- Nginx

## Server steps
1. Upload the project files to your VPS.
2. Install dependencies:
   ```bash
   npm ci
   npm run build
   ```
3. Start the app with PM2:
   ```bash
   pm2 start ecosystem.config.cjs
   ```
4. Configure Nginx using the example file in `nginx.hostinger.conf.example`.
5. Restart Nginx and verify the site.

## Useful commands
```bash
pm2 logs dovix-ai
pm2 restart dovix-ai
pm2 stop dovix-ai
```
