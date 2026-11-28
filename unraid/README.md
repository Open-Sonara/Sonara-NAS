# Sonara on Unraid

There's no single-container Community Applications template, because Sonara needs several cooperating containers. Use the **Docker Compose Manager** plugin (Community Applications → *Docker Compose Manager*).

1. *Docker* tab → *Compose* → *Add new stack*, name it `sonara`.
2. *Edit stack* → *Compose file*: paste [`../docker-compose.yml`](../docker-compose.yml).
3. *Edit stack* → *Env file*: paste [`.env.example`](.env.example) and change `SONARA_DB_PASSWORD` and the paths.
4. *Compose up*. The WebUI is `http://<unraid-ip>:8080`.

**Defaults here:** `PUID=99` and `PGID=100` (Unraid's `nobody:users`), data in `/mnt/user/appdata/sonara/data`, music in `/mnt/user/media/music`.

**Tips:**
- Keep `appdata` on the cache pool.
- For read-only access to your collection, change the music volume in the compose file to `${SONARA_MUSIC_PATH}:/data/music:ro`, and add a writable share for a managed library, for example `/mnt/user/media/sonara:/data/music/managed`.
- The database lives in the `postgres-data` Docker volume (inside `docker.img` or the Docker directory). Include it in your backups, or use Sonara's own backups ([BACKUPS.md](https://github.com/Open-Sonara/Sonara-Docs/blob/main/BACKUPS.md)), which land in `/mnt/user/appdata/sonara/data/backups`.
- Hardware video transcoding on Intel iGPUs: add `devices: [/dev/dri:/dev/dri]` to the `worker` service ([INSTALLATION.md](https://github.com/Open-Sonara/Sonara-Docs/blob/main/INSTALLATION.md#hardware-video-transcoding-optional)).

**Updating:** *Compose pull*, then *Compose up*.
