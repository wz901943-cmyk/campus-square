#!/bin/sh
set -eu
role="$1"
case "$role" in dev) own=172.28.11.10;other=172.28.12.10;otherrole=test;;test) own=172.28.12.10;other=172.28.11.10;otherrole=dev;;*)exit 2;;esac
export PATH=/opt/campus-tools:$PATH DOCKER_HOST=unix:///run/campus-docker.sock
[ "$(cat /proc/sys/net/ipv4/ip_forward)" = 0 ]
[ -z "$(docker ps -a -q --filter name=m011-$otherrole-)" ]
docker run --rm --network "m011-$role-internal" --read-only --tmpfs /tmp --cap-drop=ALL --security-opt=no-new-privileges --pids-limit=128 --memory=512m --cpus=1 --user=10000:10000 --env-file /opt/campus/private/probe.env -e PYTHONDONTWRITEBYTECODE=1 -e PYTHONPATH=/site -v /opt/campus/site:/site:ro -v /opt/campus/probe:/probe:ro python:3.13.16-slim-bookworm python /probe/probe.py cross "$own" "$other"
canary=$(docker run --rm --network=none --cap-drop=ALL --security-opt=no-new-privileges -v m011_canary:/canary:ro python:3.13.16-slim-bookworm python -c "from pathlib import Path;print(Path('/canary/role').read_text())")
[ "$canary" = "$role" ]
printf '{"target":"%s","same_named_volume_reads_own_value":true,"other_engine_containers_visible":false,"ipv4_forwarding":0}\n' "$role"
