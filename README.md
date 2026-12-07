# docker-labs

Docker, one lab at a time: a static site, a multi-stage build for a Python app, and a Compose stack with
a reverse proxy. Each lab folder is self-contained: a `Dockerfile`, the files it needs, and a README with
the commands and what to look at.

Part of my DevOps learning path. Written and run by me on Ubuntu with Docker 24+.

> Practice labs, not production images.

## Labs

| Lab | What it covers | Run |
| --- | --- | --- |
| [lab01 — static site](lab01-static-site/) | First image, layers and build cache, `docker run`, `exec`, `logs`, image size | `cd lab01-static-site && docker build -t lab01-site .` |
| [lab02 — multi-stage build](lab02-python-app/) | Multi-stage builds, dependencies in a builder stage, non-root user, `HEALTHCHECK`, `.dockerignore` | `cd lab02-python-app && docker build -t lab02-app .` |
| [lab03 — Compose stack](lab03-compose/) | Compose services, a reverse proxy in front of the app, healthchecks, `depends_on` with `condition`, volumes for config | `cd lab03-compose && docker compose up -d --build` |

[cheat-sheet.md](cheat-sheet.md) — the commands and Dockerfile instructions I actually use, in one page.

## What I take from each lab

| Goal | Steps | Problems I hit | What I learned |
| --- | --- | --- | --- |
| Understand what an image really is | Build the smallest possible image first (nginx + one HTML file) before touching anything clever | Rebuilt the whole image after every HTML edit until I put `COPY site/` last: order of instructions is the cache. | Layers are the cache. Cheap-to-change instructions go at the bottom of the Dockerfile. |
| A Python image without the build tools in it | Stage 1 installs the dependencies into a prefix, stage 2 copies only that prefix | The first version shipped pip, gcc and the whole build chain in the final image. Copying the install prefix instead cut it down. | Multi-stage is about what the final image does not contain. |
| A stack that starts in the right order | `depends_on` with `condition: service_healthy` and a real `HEALTHCHECK` on the app | Without the healthcheck, nginx came up before the app and served 502s for the first seconds. | "Started" is not "ready". Healthchecks turn that into something Compose can wait for. |

## Requirements

Docker Engine 24+ and the Compose plugin (`docker compose version`). No other dependencies.
