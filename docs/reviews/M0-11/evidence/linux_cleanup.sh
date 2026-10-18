#!/bin/sh
set -eu
role="$1"
case "$role" in dev|test);;*)exit 2;;esac
export PATH=/opt/campus-tools:$PATH DOCKER_HOST=unix:///run/campus-docker.sock
docker rm -f "m011-$role-worker" "m011-$role-redis" >/dev/null
docker volume rm m011_canary >/dev/null
docker network rm "m011-$role-internal" >/dev/null
[ -z "$(docker ps -aq)" ]
[ -z "$(docker volume ls -q)" ]
[ "$(cat /proc/sys/net/ipv4/ip_forward)" = 0 ]
rm -f /opt/campus/private/probe.env /opt/campus/private/redis.conf
printf '{"target":"%s","containers_remaining":0,"volumes_remaining":0,"private_probe_credentials_removed":true,"ipv4_forwarding":0}\n' "$role"
pid=$(cat /run/campus-docker.pid)
[ "$(cat /proc/$pid/comm)" = dockerd ]
kill "$pid"
tries=0
while kill -0 "$pid" 2>/dev/null; do tries=$((tries+1));[ "$tries" -lt 30 ];sleep 1;done
printf '{"target":"%s","task_engine_stopped":true}\n' "$role"
