#!/bin/sh
set -eu

ROOT_DIR=$(CDPATH= cd -- "$(dirname -- "$0")/.." && pwd)
LAB_DIR="$ROOT_DIR/lab/DVWA"
STAMP=$(date -u '+%Y%m%dT%H%M%SZ')
OUT="$ROOT_DIR/evidence/dvwa-compose-$STAMP.log"

if [ ! -f "$LAB_DIR/compose.yml" ]; then
  echo "DVWA source is not present; start the lab before capturing logs."
  exit 1
fi
mkdir -p "$ROOT_DIR/evidence"
(cd "$LAB_DIR" && "$ROOT_DIR/scripts/docker-cli.sh" compose logs --no-color) > "$OUT"
echo "Saved $OUT. Review it for credentials or personal details before sharing or committing it."
