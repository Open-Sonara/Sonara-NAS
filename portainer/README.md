# Sonara with Portainer

1. *Stacks → Add stack*, name it `sonara`.
2. Build method *Repository*: URL `https://github.com/Open-Sonara/Sonara-NAS`, reference `refs/heads/main`, compose path `docker-compose.yml`. (Or *Web editor* with the contents of [`../docker-compose.yml`](../docker-compose.yml). Use the web editor if you want to change the file, for example to add `:ro` to the music volume.)
3. *Environment variables*: *Load variables from .env file* with [`.env.example`](.env.example). Then set `SONARA_DB_PASSWORD`, the absolute host paths `SONARA_MUSIC_PATH` and `SONARA_DATA_PATH`, and `PUID`/`PGID` (the owner of your music files: `stat -c '%u:%g' /your/music`). Use absolute paths: Portainer runs Compose inside its own container, so relative paths don't end up where you'd expect. Anything else from [CONFIGURATION.md](https://github.com/Open-Sonara/Sonara-Docs/blob/main/CONFIGURATION.md) can be added here too.
4. *Deploy the stack*. Wait until every container is *healthy*: the first start runs the database migrations. Then open `http://<host>:8080`.

**Network shares:** use the web editor to uncomment the compose file's `nas-music` or `nas-storage` volume and its mount, and add `NAS_SMB_USER`, `NAS_SMB_PASSWORD`, and `SONARA_LIBRARY_BASES` or `SONARA_STORAGE_LOCAL_BASES` to the stack's environment variables. The Docker host (not Portainer's container) needs `cifs-utils` or `nfs-common`. See [Network shares](../README.md#network-shares-smbcifs-and-nfs).

**Updating:** set `SONARA_VERSION` to the new version, then *Stacks → sonara → Update the stack* with *Re-pull image* on. If you use `latest`, *Pull and redeploy* is enough.
