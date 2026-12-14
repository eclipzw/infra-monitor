# Infra Monitor

Infrastructure monitoring application developed in Python.

## Features
- HTTP and TCP health checks
- Continuous service monitoring
- Response time measurement
- Incident detection and recovery tracking
- Web dashboard
- Docker Compose deployment
- Automated unit tests

## Architecture
Three containers: demo service, monitor and dashboard.
The monitoring data is stored in a shared Docker volume.

## Deployment

    docker compose up -d --build

Dashboard: http://127.0.0.1:8081

## Tests

    python -m unittest discover -s tests -v

Five tests passed locally and inside Docker.

## Incident simulation

    docker compose stop demo
    docker compose start demo

Test results are available in the docs directory.

## Technologies
Python, JavaScript, Docker Compose, GitHub Actions.

## Limitations
Local learning project without production authentication
or long-term monitoring storage.
