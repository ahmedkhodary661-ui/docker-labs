# lab01 — static site in a container

**Goal:** build a first image, see the layer cache do its job, and get comfortable with `run`, `logs`,
`exec` and image size.

## Steps

```bash
docker build -t lab01-site .
docker images lab01-site
docker run -d --name lab01 -p 8080:80 lab01-site
curl -sS -o /dev/null -w '%{http_code}\n' http://127.0.0.1:8080/
docker logs lab01
docker exec -it lab01 sh -c 'ls /usr/share/nginx/html'
docker stop lab01 && docker rm lab01
```

Open http://127.0.0.1:8080/ for the page.

## What to look at

- **The cache:** edit `site/index.html`, build again and read the output. Only the `COPY` layer is rebuilt.
  Now move the `COPY` above `FROM`-adjacent steps in your head: that is the cost of a bad instruction
  order.
- **Image size:** `docker images lab01-site` — around 50 MB, almost all of it the nginx base. `docker
  history lab01-site` shows which layer costs what.
- **Ports:** `-p 8080:80` publishes container port 80 on the host. `EXPOSE 80` in the Dockerfile is
  documentation, nothing more.
- **Shell inside:** `docker exec -it lab01 sh` — an alpine shell, no bash. `sh` first, `bash` only if the
  image has it.

## Clean up

```bash
docker rm -f lab01 && docker rmi lab01-site
```
