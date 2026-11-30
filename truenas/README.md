# Sonara on TrueNAS SCALE 24.10+ (Electric Eel)

TrueNAS installs Compose apps from YAML but doesn't read `.env` files, so render the compose file with your values first.

1. Create a dataset, for example `tank/apps/sonara/data`. Give the `apps` user (568) write access to it, and read access to your music dataset.
2. Copy [`.env.example`](.env.example) to `.env` in this folder and set `SONARA_DB_PASSWORD` and the paths.
3. Render the YAML (Python 3, no extra packages):
   ```bash
   python scripts/render.py truenas/.env > truenas/sonara.yaml
   ```
4. *Apps → Discover Apps → ⋮ → Install via YAML*, name it `sonara`, and paste `sonara.yaml`.
5. The app shows under *Installed*; open `http://<truenas-ip>:8080`.

`sonara.yaml` contains your database password: don't commit or share it (it's in `.gitignore`).

For a read-only music dataset, change the music volume in `sonara.yaml` to `/mnt/tank/media/music:/data/music:ro` before installing.

**Music or storage on another server:** uncomment the compose file's `nas-music` or `nas-storage` volume (SMB/CIFS or NFS) and its mount before rendering, and set `NAS_SMB_USER`/`NAS_SMB_PASSWORD` and `SONARA_LIBRARY_BASES` or `SONARA_STORAGE_LOCAL_BASES` in `.env`. The rendered `sonara.yaml` then also holds the share's password. See [Network shares](../README.md#network-shares-smbcifs-and-nfs).

On older TrueNAS SCALE releases (Dragonfish and earlier), use the Dockge or Portainer catalog app and follow the [Portainer](../portainer) steps.

**Updating:** *Installed → sonara → Update* when TrueNAS offers newer images, or edit the YAML and set `SONARA_VERSION`.
