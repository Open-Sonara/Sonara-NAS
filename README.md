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

**Modules, themes and templates:** the compose file reads the official [Sonara registry](https://github.com/Open-Sonara/Sonara-Registry), so its signed modules, themes and templates show up in Settings → Modules, Settings → Themes and the template galleries, marked Official. Nothing is installed until an administrator chooses to. To turn the registry off, add `SONARA_REGISTRY_URL=` (empty) to the `.env`. For a registry of your own, set its address and `SONARA_REGISTRY_PUBLIC_KEY`. Sonara 1.1.0 lists the nine workflow templates as entries it couldn't read; 1.2.0 and newer can use them.

## Keeping this repository current

The compose file is a copy of Sonara's own. `python scripts/sync_compose.py` refreshes it (`--check` fails when it is out of date; `--ref v1.0.1` pins a release). `python scripts/render.py <env file>` writes the compose file with your values filled in, for platforms that don't read `.env` files.

## License

MIT.
