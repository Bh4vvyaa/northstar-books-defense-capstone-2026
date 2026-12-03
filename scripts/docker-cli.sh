#!/bin/sh
set -eu

if command -v docker >/dev/null 2>&1; then
  exec docker "$@"
fi

DOCKER_BIN=/Applications/Docker.app/Contents/Resources/bin/docker
if [ -x "$DOCKER_BIN" ]; then
  DOCKER_CLI_PLUGIN_EXTRA_DIRS=/Applications/Docker.app/Contents/Resources/cli-plugins
  export DOCKER_CLI_PLUGIN_EXTRA_DIRS
  exec "$DOCKER_BIN" "$@"
fi

echo "Docker CLI was not found. Install and start Docker Desktop for Mac, then try again."
exit 1
