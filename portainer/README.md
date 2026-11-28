# Sonara with Portainer

1. *Stacks → Add stack*, name it `sonara`.
2. Build method *Repository*: URL `https://github.com/Open-Sonara/sonara-nas`, compose path `docker-compose.yml`. (Or *Web editor* with the contents of [`../docker-compose.yml`](../docker-compose.yml).)
3. *Environment variables*: *Load variables from .env file* with [`.env.example`](.env.example), then set `SONARA_DB_PASSWORD` and the absolute host paths `SONARA_MUSIC_PATH` and `SONARA_DATA_PATH`. Anything else from [CONFIGURATION.md](https://github.com/Open-Sonara/Sonara-Docs/blob/main/CONFIGURATION.md) can be added here too.
4. *Deploy the stack* and open `http://<host>:8080`.

**Updating:** *Stacks → sonara → Pull and redeploy*.
