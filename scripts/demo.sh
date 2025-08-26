#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd -- "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

echo "[UniBot] Running demo conversation..."

# Pick available python
if command -v python3 >/dev/null 2>&1; then
	PY=python3
elif command -v python >/dev/null 2>&1; then
	PY=python
else
	echo "[UniBot] Python not found in container. Skipping demo."
	exit 0
fi

$PY -m unibot.cli << 'EOF'
hi
What are the admission requirements for B.Sc. Computer Science?
How much are the hostel fees?
When will the placement drive start?
exit
EOF

echo "[UniBot] Demo finished. To chat interactively, run: $PY -m unibot.cli"