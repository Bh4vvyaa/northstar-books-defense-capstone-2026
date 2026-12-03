#!/bin/sh
set -eu

ROOT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
LAB_DIR="$ROOT_DIR/lab/DVWA"

if ! command -v docker >/dev/null 2>&1; then
  echo "Docker is not available. Install and start Docker Desktop for Mac, then try again."
  exit 1
fi
if ! command -v git >/dev/null 2>&1; then
  echo "Git is not available. Install Git, then try again."
  exit 1
fi

if [ ! -d "$LAB_DIR/.git" ]; then
  echo "Getting the official DVWA source into lab/DVWA..."
  git clone --depth 1 https://github.com/digininja/DVWA.git "$LAB_DIR"
fi

if [ ! -f "$LAB_DIR/compose.yml" ]; then
  echo "Stopped: DVWA's Compose file was not found. Review the official setup before continuing."
  exit 1
fi
if ! grep -Eq '127\.0\.0\.1:4280:80' "$LAB_DIR/compose.yml"; then
  echo "Stopped: the expected local-only port mapping was not found. Do not expose DVWA to your network."
  echo "Review lab/DVWA/compose.yml and the official DVWA safety guidance before continuing."
  exit 1
fi

cd "$LAB_DIR"
docker compose up -d
echo "DVWA is running locally at http://localhost:4280. Use only this lab; run scripts/stop-lab.sh when finished."
