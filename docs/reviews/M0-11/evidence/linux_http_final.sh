#!/bin/sh
set -eu
export PATH=/opt/campus-tools:$PATH DOCKER_HOST=unix:///run/campus-docker.sock
mkdir -p /opt/campus/http-probe
cp /mnt/d/suyin/m0-11-tools-20261018/linux_http_probe.py /opt/campus/http-probe/runtime_probe.py
rm -f /opt/campus/probe/http.py
docker run --rm --network=none --read-only --tmpfs /tmp --cap-drop=ALL --security-opt=no-new-privileges --pids-limit=128 --memory=512m --cpus=1 --user=10000:10000 -e PYTHONDONTWRITEBYTECODE=1 -e PYTHONPATH=/site:/project/services/api/src:/project/services/worker/src -v /opt/campus/site:/site:ro -v /opt/campus/project:/project:ro -v /opt/campus/http-probe:/probe:ro python:3.13.16-slim-bookworm python /probe/runtime_probe.py
