#!/usr/bin/env bash
# Rebuild the local dev environment after a fresh clone.
# Usage: ./setup.sh [path-to-env-backup]   (default: ~/hie-backup-env)
set -euo pipefail

cd "$(dirname "${BASH_SOURCE[0]}")"
BACKUP_DIR="${1:-$HOME/hie-backup-env}"

echo "==> Restoring env files from $BACKUP_DIR"
for f in .env .env.local; do
  if [ -e "$f" ]; then
    echo "    $f already exists, leaving it alone"
  elif [ -f "$BACKUP_DIR/$f" ]; then
    cp -p "$BACKUP_DIR/$f" "$f"
    chmod 600 "$f"
    echo "    restored $f"
  else
    echo "    WARNING: $f not found in $BACKUP_DIR" >&2
  fi
done

echo "==> Python venv (backend/venv)"
python3 -m venv backend/venv
backend/venv/bin/pip install --upgrade pip
backend/venv/bin/pip install -r backend/requirements.txt

echo "==> Node dependencies"
npm install

echo "==> Done. Activate the venv with: source backend/venv/bin/activate"
