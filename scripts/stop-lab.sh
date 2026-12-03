#!/bin/sh
set -eu

ROOT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
LAB_DIR="$ROOT_DIR/lab/DVWA"

if [ ! -f "$LAB_DIR/compose.yml" ]; then
  echo "DVWA source is not present; there is no lab to stop."
  exit 0
fi
cd "$LAB_DIR"
"$ROOT_DIR/scripts/docker-cli.sh" compose down
echo "DVWA containers stopped."
