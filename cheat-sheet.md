# Docker cheat sheet

## Images

```bash
docker build -t myapp:1.0 .
docker build -t myapp:1.0 --no-cache .
docker images
docker history myapp:1.0          # layer by layer, sizes included
docker rmi myapp:1.0
docker image prune                # dangling images
docker system df                  # what is using disk
```

## Containers

```bash
docker run -d --name web -p 8080:80 nginx:1.27-alpine
docker run --rm -it ubuntu:24.04 bash
docker ps                          # running
docker ps -a                       # including stopped
docker logs -f --tail 100 web
docker exec -it web sh
docker inspect web --format '{{.State.Status}} {{.NetworkSettings.IPAddress}}'
docker stats --no-stream
docker stop web && docker rm web
```

## Dockerfile instructions I use

| Instruction | Notes |
| --- | --- |
| `FROM image:tag` | Always pin a tag. `latest` is not a version. |
| `WORKDIR /app` | Creates the directory, and every later path is relative to it |
| `COPY src dst` | Copy what you need. `ADD` also unpacks archives and fetches URLs; rarely what you want |
| `RUN` | One logical step per layer, chain with `&&` and clean up in the same layer |
| `ENV` / `ARG` | `ENV` is in the image at runtime, `ARG` only during build |
| `USER` | Drop root. Create the user before `USER` |
| `EXPOSE` | Documentation only. `-p` is what publishes a port |
| `HEALTHCHECK` | Lets Docker and Compose tell "started" from "ready" |
| `CMD` / `ENTRYPOINT` | `CMD` is the default command, `ENTRYPOINT` is the executable |

## Smaller images

- Start from `-slim` or `-alpine` when it fits
- Multi-stage: build in one stage, copy only the artefacts
- `.dockerignore` the things that do not belong in the context (`.git`, `node_modules`, `__pycache__`)
- Clean caches in the same `RUN` that created them (`rm -rf /var/lib/apt/lists/*`)
- One concern per image; do not ship a compiler to run a script

## Compose

```bash
docker compose up -d --build
docker compose ps
docker compose logs -f app
docker compose exec app sh
docker compose down            # keeps volumes
docker compose down -v         # removes volumes too
docker compose config          # what Compose actually resolved
```

```yaml
services:
  app:
    build: ./app
    expose: ["8000"]
    healthcheck:
      test: ["CMD", "python", "-c", "import urllib.request;urllib.request.urlopen('http://127.0.0.1:8000/healthz')"]
      interval: 10s
      timeout: 2s
      retries: 3
  proxy:
    image: nginx:1.27-alpine
    ports: ["8080:80"]
    volumes: ["./nginx/default.conf:/etc/nginx/conf.d/default.conf:ro"]
    depends_on:
      app:
        condition: service_healthy
```

## Housekeeping

```bash
docker system prune -af --volumes   # careful: removes stopped containers, unused images, volumes
docker container prune
docker volume ls
docker network ls
```
