# lab03 — Compose stack with a reverse proxy

**Goal:** two services that start in the right order: a Python app behind nginx, with the proxy waiting
until the app reports healthy.

## Steps

```bash
docker compose up -d --build
docker compose ps
curl -sS http://127.0.0.1:8080/healthz
curl -sS http://127.0.0.1:8080/
docker compose logs -f proxy
docker compose exec app id
docker compose down
```

Open http://127.0.0.1:8080/ for the app through the proxy.

## What to look at

- **Order:** `depends_on` with `condition: service_healthy` holds nginx back until the app's
  `HEALTHCHECK` passes. Without it, nginx starts immediately and serves 502s for the first seconds.
- **Service names are DNS:** `proxy_pass http://app:8000` works because Compose puts both services on one
  network and `app` resolves to the container. `docker compose exec proxy sh -c 'getent hosts app'` shows it.
- **Config as a mount:** `./nginx/default.conf` is mounted read-only. Change it, run `docker compose
  restart proxy`, and the change is live without a rebuild.
- **Only the proxy publishes a port.** The app is on `expose`, reachable inside the network only.
- **`docker compose config`** prints what Compose actually resolved, which is the fastest way to find a
  typo in a variable or a path.

## Clean up

```bash
docker compose down
docker image prune -f
```
