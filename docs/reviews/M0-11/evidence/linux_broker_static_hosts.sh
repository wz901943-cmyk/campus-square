#!/bin/sh
set -eu
role="$1"
case "$role" in dev) subnet=172.28.11.0/24;bridge=csdev0;redisip=172.28.11.10;;test) subnet=172.28.12.0/24;bridge=cstest0;redisip=172.28.12.10;;*)exit 2;;esac
T=/mnt/d/suyin/m0-11-tools-20261018
export PATH=/opt/campus-tools:$PATH DOCKER_HOST=unix:///run/campus-docker.sock
[ "$(cat /proc/sys/net/ipv4/ip_forward)" = 0 ]
mkdir -p /opt/campus/private /opt/campus/probe
cp "$T/runtime-private/$role.env" /opt/campus/private/probe.env
cp "$T/runtime-private/$role.redis.conf" /opt/campus/private/redis.conf
cp "$T/engineering_broker_probe.py" /opt/campus/probe/probe.py
chmod 600 /opt/campus/private/probe.env
chown 999:999 /opt/campus/private/redis.conf
chmod 400 /opt/campus/private/redis.conf
docker rm -f "m011-$role-worker" "m011-$role-redis" >/dev/null 2>&1 || true
docker network rm "m011-$role-internal" >/dev/null 2>&1 || true
docker network create --internal --subnet "$subnet" --opt com.docker.network.bridge.name="$bridge" --opt com.docker.network.bridge.enable_ip_masquerade=false "m011-$role-internal"
docker run -d --name "m011-$role-redis" --network "m011-$role-internal" --ip "$redisip" --read-only --tmpfs /tmp --tmpfs /data:rw,nosuid,nodev,noexec,uid=999,gid=999 --cap-drop=ALL --security-opt=no-new-privileges --pids-limit=128 --memory=256m --cpus=1 --user=999:999 --mount type=bind,source=/opt/campus/private/redis.conf,target=/run/redis.conf,readonly --entrypoint redis-server redis:8.2.10-bookworm /run/redis.conf
docker run -d --name "m011-$role-worker" --network "m011-$role-internal" --read-only --tmpfs /tmp --cap-drop=ALL --security-opt=no-new-privileges --pids-limit=128 --memory=512m --cpus=1 --user=10000:10000 --add-host "m011-$role-redis:$redisip" --env-file /opt/campus/private/probe.env -e PYTHONDONTWRITEBYTECODE=1 -e PYTHONPATH=/site -v /opt/campus/site:/site:ro -v /opt/campus/probe:/probe:ro python:3.13.16-slim-bookworm python /probe/probe.py worker
sleep 2
docker run --rm --network "m011-$role-internal" --read-only --tmpfs /tmp --cap-drop=ALL --security-opt=no-new-privileges --pids-limit=128 --memory=512m --cpus=1 --user=10000:10000 --add-host "m011-$role-redis:$redisip" --env-file /opt/campus/private/probe.env -e PYTHONDONTWRITEBYTECODE=1 -e PYTHONPATH=/site -v /opt/campus/site:/site:ro -v /opt/campus/probe:/probe:ro python:3.13.16-slim-bookworm python /probe/probe.py client
docker volume create m011_canary >/dev/null
docker run --rm --network=none --cap-drop=ALL --security-opt=no-new-privileges -v m011_canary:/canary python:3.13.16-slim-bookworm python -c "from pathlib import Path; p=Path('/canary/role'); p.write_text('$role'); print('canary='+p.read_text())"
docker inspect --format '{"name":"{{.Name}}","ip":"{{range .NetworkSettings.Networks}}{{.IPAddress}}{{end}}","host_ports":{{json .HostConfig.PortBindings}},"read_only":{{.HostConfig.ReadonlyRootfs}},"privileged":{{.HostConfig.Privileged}}}' "m011-$role-redis" "m011-$role-worker"
stat -c 'data_root_device=%d' /var/lib/campus-docker
