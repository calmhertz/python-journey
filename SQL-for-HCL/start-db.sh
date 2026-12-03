#!/bin/bash

podman stop postgres-practice-container
podman rm postgres-practice-container

if podman run --rm --name postgres-practice-container -e POSTGRES_USER=ch -e POSTGRES_PASSWORD=ch -e POSTGRES_DB=ecommerce_db -v ./db-init/:/docker-entrypoint-initdb.d:Z -v ./db-data:/var/lib/postgresql:Z -p 5432:5432 -d docker.io/library/postgres:latest; then

    while ! podman exec postgres-practice-container pg_isready -U ch -d ecommerce_db; do
        sleep 0.5
    done

    podman exec -it postgres-practice-container psql -U ch -d ecommerce_db

fi

podman stop postgres-practice-container
podman rm postgres-practice-container
