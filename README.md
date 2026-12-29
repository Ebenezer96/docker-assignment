# Docker Assignment — Task Tracker

## Application description

A simple task tracker built with Python Flask and Redis. Users can add, view, and delete tasks through a web browser. Gunicorn serves the Flask application.

- Docker Hub repository: [eben96/task-tracker](https://hub.docker.com/r/eben96/task-tracker)
- Published image: `eben96/task-tracker:1.0`

## Requirements

- Docker Engine running
- Docker Compose (commands use `docker compose`)
- Internet access to download images and dependencies

## Build and run locally

From the project directory, run:

```bash
docker compose up -d --build
docker compose ps
```

Open [http://localhost:5000](http://localhost:5000) in your browser.

## Run using the published image

The `web` service in `compose.yaml` must specify `image: eben96/task-tracker:1.0` to use the published application image with these commands.

From the project directory, run:

```bash
docker compose pull
docker compose up -d --no-build
docker compose ps
```

Open [http://localhost:5000](http://localhost:5000) in your browser.

## Services

- `web`: Flask application served by Gunicorn on container port 5000. Host port 5000 is bound to `127.0.0.1`.
- `redis`: Redis database on container port 6379. Its port is accessible to the web service through the Compose network and is not published to the host.

The web service waits for the Redis health check to pass before starting.

## Persistent storage

The named volume `redis-data` is mounted at `/data` inside Redis. Redis runs with append-only persistence enabled, so task changes are recorded on disk in the volume.

The volume remains when containers are removed using `docker compose down`.

Persistence was tested by adding a task, running the following commands, and confirming that the task remained after refreshing the application:

```bash
docker compose down
docker compose up -d
```

**Warning:** `docker compose down -v` removes the named volume and its saved task data.

## Container networking

Docker Compose automatically creates a default bridge network shared by both services.

The web service uses `REDIS_HOST=redis` to connect to Redis. Docker's internal DNS resolves the service name `redis` to its container address. Communication uses Redis port 6379.

## Useful commands

Show container status:

```bash
docker compose ps
```

List service images:

```bash
docker compose images
```

View service logs:

```bash
docker compose logs
```

List Docker volumes and networks:

```bash
docker volume ls
docker network ls
```

Stop and remove the containers while keeping saved tasks:

```bash
docker compose down
```

## Screenshots

- [Application](screenshots/application.png)
- [Application build](screenshots/application-build.png)
- [Docker images](screenshots/docker-images.png)
- [Docker Compose images](screenshots/docker-compose-images.png)
- [Running containers](screenshots/docker-compose.png)
- [Docker volumes](screenshots/docker-volumes.png)
- [Docker network](screenshots/docker-network.png)
- [Public Docker Hub repository](screenshots/dockerhub-repository.png)

## Learning reflection

This project demonstrated how to build a Docker image, run multiple services with Docker Compose, connect containers using service names, preserve application data using a named volume, and publish an image to Docker Hub.
