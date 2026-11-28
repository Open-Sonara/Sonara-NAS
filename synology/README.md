# Sonara on Synology DSM 7.2+ (Container Manager)

1. In File Station, create `/volume1/docker/sonara/data`, and note your music share (for example `/volume1/music`).
2. Find your user's IDs over SSH with `id <user>`, or keep the defaults (`1026`/`100`) and give that user read access to the music share.
3. *Container Manager → Project → Create*: path `/volume1/docker/sonara`, *Create docker-compose.yml*, and paste [`../docker-compose.yml`](../docker-compose.yml).
4. Put a `.env` next to it (File Station or SSH) with the contents of [`.env.example`](.env.example), changing `SONARA_DB_PASSWORD` and the paths.
5. Build and start the project, then open `http://<nas-ip>:8080`.

**HTTPS:** *Control Panel → Login Portal → Advanced → Reverse Proxy*. Enable the WebSocket headers (*Custom Header → Create → WebSocket*), and set `SONARA_PUBLIC_URL` to the public address.

**ARM models** (for example the *j* and *play* series) use the arm64 images automatically. Low-memory models (1–2 GB) are slow at audio analysis; turn analysis off in Settings → Library if needed.

**Updating:** select the project → *Action → Build* (pulls newer images) → *Start*.
