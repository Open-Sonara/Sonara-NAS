# Sonara on Unraid

There's no single-container Community Applications template, because Sonara needs several cooperating containers. Use the **Docker Compose Manager** plugin (Community Applications → *Docker Compose Manager*).

1. *Docker* tab → *Compose* → *Add new stack*, name it `sonara`.
2. *Edit stack* → *Compose file*: paste [`../docker-compose.yml`](../docker-compose.yml).
3. *Edit stack* → *Env file*: paste [`.env.example`](.env.example) and change `SONARA_DB_PASSWORD` and the paths.
4. *Compose up*. The WebUI is `http://<unraid-ip>:8080`.

**Defaults here:** `PUID=99` and `PGID=100` (Unraid's `nobody:users`), data in `/mnt/user/appdata/sonara/data`, music in `/mnt/user/media/music`.

**Tips:**
- Keep `appdata` on the cache pool.
- **A folder for downloads.** Sonara puts downloads and imports in a writable *managed* library, which can't be inside your music library. Create a folder outside your music share and give it to `nobody:users`:
  ```
  mkdir -p /mnt/user/media/sonara-obtained && chown 99:100 /mnt/user/media/sonara-obtained
  ```
  Add `- /mnt/user/media/sonara-obtained:/data/obtained` under `x-server:` → `volumes:` in the compose file and `SONARA_LIBRARY_BASES=/data/music,/data/obtained` to the env file, then *Compose up* and choose `/data/obtained` in Sonara. (A folder mounted inside `/data/music` is refused: it overlaps the music library.)
- For read-only access to your collection, change the music volume to `${SONARA_MUSIC_PATH}:/data/music:ro`. If Sonara shows your music as read-only anyway, the folders belong to `root`: Sonara can still play everything. To let it write, run `chown -R nobody:users /mnt/user/media/music && chmod -R u-x,go-rwx,go+u,ugo+X /mnt/user/media/music` (what *Tools → New Permissions* does, for that folder only).
- **Keep the database in appdata** (optional): replace `postgres-data:/var/lib/postgresql/data` with `/mnt/user/appdata/sonara/postgres:/var/lib/postgresql/data` (and `redis-data:/data` with `/mnt/user/appdata/sonara/redis:/data`), and delete the `volumes:` section at the end of the file. Put host paths on the services only: a path under the top-level `volumes:` gives "volumes.postgres-data must be a mapping or null". Do this before the first start, or the database starts empty.
- **Port 8080 taken?** ("Bind for 0.0.0.0:8080 failed: port is already allocated") Set `SONARA_PORT` to a free port in the env file, for example `SONARA_PORT=8095`.
- **Forgot your password?** `docker exec -it sonara-api-1 sonara reset-password YOUR_USERNAME`.
- The database lives in the `postgres-data` Docker volume (inside `docker.img` or the Docker directory). Include it in your backups, or use Sonara's own backups ([BACKUPS.md](https://github.com/Open-Sonara/Sonara-Docs/blob/main/BACKUPS.md)), which land in `/mnt/user/appdata/sonara/data/backups`.
- **Music on another NAS.** Mount the share with the *Unassigned Devices* plugin (*Main → Remote shares*: SMB or NFS, mounted at `/mnt/remotes/<name>`), then add `- /mnt/remotes/<name>:/data/nas-music:ro` under `x-server:` → `volumes:` and `/data/nas-music` to `SONARA_LIBRARY_BASES`. The same works for storage locations, with `SONARA_STORAGE_LOCAL_BASES` (see [Network shares](../README.md#network-shares-smbcifs-and-nfs)). Or let Docker mount the share itself with the compose file's `nas-music` and `nas-storage` examples.
- Hardware video transcoding on Intel iGPUs: add `devices: [/dev/dri:/dev/dri]` to the `worker` service ([INSTALLATION.md](https://github.com/Open-Sonara/Sonara-Docs/blob/main/INSTALLATION.md#hardware-video-transcoding-optional)).

**Updating:** *Compose pull*, then *Compose up*.
