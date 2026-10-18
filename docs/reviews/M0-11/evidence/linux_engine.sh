#!/bin/sh
set -eu
role="$1"
case "$role" in dev|test) ;; *) exit 2;; esac
T=/mnt/d/suyin/m0-11-tools-20261018
mkdir -p /opt/campus-tools /opt/campus/project /opt/campus/site /opt/campus/logs
[ "$(cat /proc/sys/net/ipv4/ip_forward)" = 0 ]
tar -xzf "$T/linux-artifacts/docker-29.9.1.tgz" -C /opt/campus-tools --strip-components=1
cp -a "$T/linux-site-packages/." /opt/campus/site/
cp -a "$T/clean-repro/services" "$T/clean-repro/tests" "$T/clean-repro/pyproject.toml" /opt/campus/project/
export PATH=/opt/campus-tools:$PATH
export DOCKER_HOST=unix:///run/campus-docker.sock
mkdir -p /etc/campus-docker
printf '{"features":{"containerd-snapshotter":false}}\n' > /etc/campus-docker/daemon.json
if [ ! -S /run/campus-docker.sock ]; then
 nohup /opt/campus-tools/dockerd --config-file=/etc/campus-docker/daemon.json --host=unix:///run/campus-docker.sock --data-root=/var/lib/campus-docker --exec-root=/run/campus-docker --pidfile=/run/campus-docker.pid --bridge=none --iptables=false --ip6tables=false --ip-forward=false --ip-masq=false --containerd-namespace="campus-$role" --containerd-plugins-namespace="campus-$role-plugins" --storage-driver=overlay2 > /opt/campus/logs/dockerd.log 2>&1 < /dev/null &
fi
counter=0
until docker info >/dev/null 2>&1; do
 counter=$((counter+1));if [ "$counter" -gt 45 ]; then tail -60 /opt/campus/logs/dockerd.log;exit 1;fi;sleep 1
done
docker load -i "$T/linux-artifacts/python-3.13.16-slim-bookworm.docker.tar"
docker load -i "$T/linux-artifacts/redis-8.2.10-bookworm.docker.tar"
docker info --format '{"engine_id":"{{.ID}}","docker_version":"{{.ServerVersion}}","data_root":"{{.DockerRootDir}}","storage_driver":"{{.Driver}}"}'
[ "$(cat /proc/sys/net/ipv4/ip_forward)" = 0 ]
docker run --rm --network=none --read-only --tmpfs /tmp --cap-drop=ALL --security-opt=no-new-privileges --pids-limit=128 --memory=512m --cpus=1 --user=10000:10000 -e PYTHONDONTWRITEBYTECODE=1 -e PYTHONPATH=/site:/project/services/api/src:/project/services/worker/src -v /opt/campus/site:/site:ro -v /opt/campus/project:/project:ro -w /project python:3.13.16-slim-bookworm python -m pytest -p no:cacheprovider
