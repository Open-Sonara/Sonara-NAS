# Sonara on a Raspberry Pi and other ARM boards

Use a 64-bit OS (Raspberry Pi OS 64-bit, Ubuntu Server arm64). A Pi 4 or 5 with 4 GB or more runs Sonara comfortably for personal libraries.

1. Install Docker (`curl -fsSL https://get.docker.com | sh`) and add your user to the `docker` group.
2. Put the database and `/data` on an SSD rather than the SD card.
3. ```bash
   git clone https://github.com/Open-Sonara/Sonara-NAS && cd sonara-nas
   cp raspberry-pi/.env.example .env      # set SONARA_DB_PASSWORD and the paths
   docker compose up -d
   ```
4. Open `http://<pi-ip>:8080`.

The `.env.example` here lowers `SONARA_WORKER_CONCURRENCY`, `SONARA_MAX_TRANSCODES` and `SONARA_MAX_DOWNLOAD_CONCURRENCY`, because transcoding and audio analysis are CPU-bound. On a 2 GB board, also turn audio analysis off in Settings → Library.

**Updating:** `git pull && docker compose pull && docker compose up -d`.
