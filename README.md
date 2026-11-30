# Sonara on NAS systems

Deployment files for running [Sonara](https://github.com/Open-Sonara/Sonara), the self-hosted music platform, on NAS systems and small servers.

Sonara is several cooperating containers (gateway, web, api, worker, scheduler, PostgreSQL and Valkey), so every platform runs the same [`docker-compose.yml`](docker-compose.yml). Each folder holds that platform's `.env.example` (paths, user IDs) and step-by-step instructions.

| Platform | Folder | How it runs |
|----------|--------|-------------|
| Unraid | [unraid](unraid) | Docker Compose Manager plugin |
| Synology DSM 7.2+ | [synology](synology) | Container Manager project |
| TrueNAS SCALE 24.10+ | [truenas](truenas) | Apps → Install via YAML (rendered from your `.env`) |
| Portainer (any Docker host) | [portainer](portainer) | Stack from this repository |
| Raspberry Pi and ARM boards | [raspberry-pi](raspberry-pi) | Docker Compose, tuned for small CPUs |

The images are multi-architecture (`linux/amd64`, `linux/arm64`), so ARM NAS models and boards work the same way.

> **Images.** The compose file pulls `ghcr.io/open-sonara/sonara-server`, `sonara-web` and `sonara-gateway`. They are published from [Sonara's releases](https://github.com/Open-Sonara/Sonara/releases), for amd64 and arm64. `SONARA_VERSION` picks the tag: a version such as `1.0.1` stays put until you change it, and `latest` follows releases. To build the images yourself, see [INSTALLATION.md §7](https://github.com/Open-Sonara/Sonara-Docs/blob/main/INSTALLATION.md#7-building-images-locally-development).

## Common steps

1. Pick a folder for Sonara's data (config, artwork, cache, backups, downloads) and note where your music is.
2. Copy the platform's `.env.example`, set `SONARA_DB_PASSWORD` to a long random password, and adjust the paths and `PUID`/`PGID` (the user that owns Sonara's files).
3. Start the stack as the platform's README says, then open `http://<host>:8080` and follow the setup wizard.

Only the gateway publishes a port. For HTTPS, put Sonara behind your NAS's reverse proxy and set `SONARA_PUBLIC_URL` (see [INSTALLATION.md, reverse proxy](https://github.com/Open-Sonara/Sonara-Docs/blob/main/INSTALLATION.md#4-reverse-proxy)). All settings are described in [CONFIGURATION.md](https://github.com/Open-Sonara/Sonara-Docs/blob/main/CONFIGURATION.md).

**Read-only collections and a folder for downloads:** to keep Sonara from ever writing to your music, mount it read-only (`${SONARA_MUSIC_PATH}:/data/music:ro`). Downloads and imports need a writable **managed** library of their own, and libraries can't be inside one another, so mount that folder *next to* `/data/music`, not inside it: add `- /path/to/sonara-library:/data/managed` to the `x-server` volumes and `SONARA_LIBRARY_BASES=/data/music,/data/managed` to the `.env`, then choose `/data/managed` in the setup wizard. Keep the host folder outside your music folder too, or the main library scans the downloads a second time. The host folder must be writable by `PUID`/`PGID`.

**Modules, themes and templates:** the compose file reads the official [Sonara registry](https://github.com/Open-Sonara/Sonara-Registry) (and the older official and community module directories), so its signed modules, themes and templates show up in Settings → Modules, Settings → Themes and the template galleries, marked Official. Nothing is installed until an administrator chooses to. To turn the registry off, add `SONARA_REGISTRY_URL=` (empty) to the `.env`. For a registry of your own, set its address and `SONARA_REGISTRY_PUBLIC_KEY`. From Sonara 1.3.0, administrators can also change both on the website (Settings → Modules → Directory → Directory addresses), which replaces the `.env` values without a restart. Sonara 1.1.0 lists the nine workflow templates as entries it couldn't read; 1.2.0 and newer can use them.

## Network shares (SMB/CIFS and NFS)

Sonara can read a music library from a share on another NAS, and keep storage locations there (backups, archives, replicas). The compose file has commented examples: a share is a Docker volume with `driver_opts`, mounted into the `x-server` services.

1. **Define the share** under `volumes:` at the end of `docker-compose.yml` (uncomment `nas-music` or `nas-storage` and change the server, path and options):

   ```yaml
   volumes:
     nas-music:            # SMB/CIFS: the host needs cifs-utils
       driver: local
       driver_opts:
         type: cifs
         device: "//nas.local/music"
         o: "addr=nas.local,username=${NAS_SMB_USER},password=${NAS_SMB_PASSWORD},vers=3.0,uid=${PUID:-1000},gid=${PGID:-1000},ro"
     nas-storage:          # NFSv4: the host needs nfs-common (Debian, Ubuntu) or nfs-utils
       driver: local
       driver_opts:
         type: nfs
         device: ":/export/sonara"
         o: "addr=192.168.1.20,nfsvers=4,rw"
   ```

2. **Mount it** under `x-server` → `volumes:`, below the music volume:

   ```yaml
       - nas-music:/data/nas-music:ro
       - nas-storage:/storage/nas
   ```

3. **Tell Sonara where it is**, in the `.env`:
   - a **music library**: add its folder to `SONARA_LIBRARY_BASES` (`SONARA_LIBRARY_BASES=/data/music,/data/nas-music`), then add the library in Settings → Libraries;
   - **storage locations** (Sonara Storage: backups, archives, replicas, tiers): add the folder to `SONARA_STORAGE_LOCAL_BASES` (`SONARA_STORAGE_LOCAL_BASES=/storage/nas`), then in Settings → Storage add a location on a local provider of the SMB or NFS kind (so Sonara uses network-share timeouts) with a folder under `/storage/nas`.

4. `docker compose up -d`. Docker mounts the share on the host when the containers start.

**Which one.** NFS is lighter and keeps Unix owners and permissions, so it suits Linux NAS systems (TrueNAS, Unraid, a Linux server); give the export to Sonara's `PUID`/`PGID`, or squash to them. SMB/CIFS works with every NAS and with Windows; `uid=`/`gid=` make the files Sonara's inside the container. Either way, use NFSv4 or SMB 3 (`vers=3.0` or newer), never SMB1.

**Read-only for libraries Sonara shouldn't change.** Mount a collection you manage yourself read-only twice over: `ro` in the share's options and `:ro` on the mount. Sonara still plays and scans it, and keeps your metadata edits in its own database. Storage locations need `rw`, and the share must let `PUID`/`PGID` write.

**Credentials stay out of the compose file.** The examples read `NAS_SMB_USER` and `NAS_SMB_PASSWORD` from the `.env` (on TrueNAS, from the rendered YAML, so keep it private). Docker passes them to the mount, and anyone who can run `docker volume inspect` on the host can read them, so give Sonara its own NAS account that can reach only this share, read-only for a library. Docker secrets can't be used here: they reach containers, not volume mounts. If you'd rather keep the password in a root-only file, mount the share on the host instead (`/etc/fstab` with `credentials=/root/.smb-sonara`, or your NAS's remote-share feature) and bind-mount the host folder (`- /mnt/nas/music:/data/nas-music:ro`).

**If the share isn't mounted.** Sonara never takes a missing or empty share for a deleted library: a library folder that's unavailable, or empty when it used to hold files, is skipped by scans and nothing is marked missing. Storage locations on it show as unavailable until it's back, and tracks with a copy on another location play from that copy. Fix the mount and scan again.

**Performance.** Filesystem events don't cross the network, so watched folders on shares are checked every minute instead, and Sonara gives filesystem calls on SMB and NFS locations a timeout rather than letting a hung share block it.

## Keeping this repository current

The compose file is a copy of Sonara's own (its network share examples and `SONARA_STORAGE_LOCAL_BASES` included). `python scripts/sync_compose.py` refreshes it (`--check` fails when it is out of date; `--ref v1.0.1` pins a release). `python scripts/render.py <env file>` writes the compose file with your values filled in, for platforms that don't read `.env` files.

## License

MIT.
