module.exports = {
  apps: [
    {
      name: "dovix-ai",
      script: "node",
      args: ".output/server/index.mjs",
      cwd: process.cwd(),
      env: {
        NODE_ENV: "production",
        PORT: "3000",
        HOST: "0.0.0.0",
      },
      instances: 1,
      exec_mode: "fork",
      autorestart: true,
      watch: false,
      max_memory_restart: "1G",
      log_file: "./logs/combined.log",
      out_file: "./logs/out.log",
      error_file: "./logs/err.log",
    },
  ],
};
