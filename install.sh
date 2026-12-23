#!/usr/bin/env bash
set -euo pipefail

SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
TARGET_DIR="${HOME}/.agents/skills"

mkdir -p "${TARGET_DIR}"

for skill in noxh-data-scout noxh-project-video; do
  rm -rf "${TARGET_DIR:?}/${skill}"
  cp -r "${SCRIPT_DIR}/${skill}" "${TARGET_DIR}/${skill}"
  echo "Installed skill: ${skill} -> ${TARGET_DIR}/${skill}"
done

echo "Done! 2 NOXH skills are ready."
