# lab02 — multi-stage build for a Python app

**Goal:** a Python image that contains the app and its dependencies, and nothing else. Non-root user,
a real healthcheck, and a `.dockerignore` so the build context stays small.

## Steps

```bash
docker build -t lab02-app .
docker images lab02-app
docker run -d --name lab02 -p 8000:8000 -e APP_ENV=lab lab02-app
curl -sS http://127.0.0.1:8000/healthz
curl -sS http://127.0.0.1:8000/info
docker inspect --format '{{.State.Health.Status}}' lab02
docker logs lab02
```

Then compare with a single-stage build to see what the second stage saves:

```bash
docker build -t lab02-app-single --target builder .
docker images | grep lab02
```

## What to look at

- **What the second stage leaves behind:** `docker history lab02-app` against `lab02-app-single`. The
  builder stage carries pip, its cache and the wheel files; the final image carries the installed
  packages only.
- **`--prefix=/install` and `COPY --from=builder /install /usr/local`:** that is the whole trick. The
  packages land in the same place pip would put them, so `python app.py` finds them.
- **Non-root:** `docker exec lab02 id` shows `uid=10001(appuser)`. Anything the app writes needs a
  directory that user owns.
- **Healthcheck:** `docker ps` shows `(healthy)` after a few seconds. Compose uses exactly this in lab03.
- **`.dockerignore`:** without it, the whole folder (including `.git` and `__pycache__`) is sent to the
  daemon on every build.

## Clean up

```bash
docker rm -f lab02 && docker rmi lab02-app lab02-app-single
```
