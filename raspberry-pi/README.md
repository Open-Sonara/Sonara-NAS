# Sonara on a Raspberry Pi and other ARM boards

Use a 64-bit OS (Raspberry Pi OS 64-bit, Ubuntu Server arm64). A Pi 4 or 5 with 4 GB or more runs Sonara comfortably for personal libraries.

1. Install Docker (`curl -fsSL https://get.docker.com | sh`) and add your user to the `docker` group.
2. Put the database and `/data` on an SSD rather than the SD card.
3. ```bash
   git clone https://github.com/Open-Sonara/Sonara-NAS && cd Sonara-NAS
   cp raspberry-pi/.env.example .env      # set SONARA_DB_PASSWORD and the paths
   docker compose up -d
   ```
4. Open `http://<pi-ip>:8080`.

The `.env.example` here lowers `SONARA_WORKER_CONCURRENCY`, `SONARA_MAX_TRANSCODES` and `SONARA_MAX_DOWNLOAD_CONCURRENCY`, because transcoding and audio analysis are CPU-bound. On a 2 GB board, also turn audio analysis off in Settings → Library.

**Music on a NAS:** a Pi often plays music that lives on a NAS. Install `nfs-common` (NFS) or `cifs-utils` (SMB), then either uncomment the compose file's `nas-music` volume, or mount the share on the Pi in `/etc/fstab` and bind-mount that folder. Mount it read-only unless Sonara should manage it, and add its folder to `SONARA_LIBRARY_BASES`. See [Network shares](../README.md#network-shares-smbcifs-and-nfs).

**Updating:** `git pull && docker compose pull && docker compose up -d`.
