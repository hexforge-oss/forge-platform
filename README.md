# forge-platform

toolchain platform: python cli, node sdk, react playground, infra

## architecture

- **`cli/`** — python developer cli
- **`sdk/`** — typescript/node sdk
- **`playground/`** — react playground + docs
- **`infra/`** — terraform + k8s

Each service is independently buildable; `docker-compose.yml` wires them
together for local dev.

## running locally

```
docker compose up --build
```

## layout

```
forge-platform/
  cli/
  sdk/
  playground/
  infra/
  docker-compose.yml
  Makefile
```

