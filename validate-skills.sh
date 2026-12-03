#!/usr/bin/env bash
set -euo pipefail

project_root="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
validator="/Users/local-dlcmacosx/.codex/skills/.system/skill-creator/scripts/quick_validate.py"

if (( $# > 0 )); then
  skills=("$@")
else
  skills=(
    "isdi-circle-community"
    "special-olympics-elearn"
  )
fi

for skill in "${skills[@]}"; do
  skill_path="${project_root}/${skill}"

  if [[ ! -d "${skill_path}" ]]; then
    echo "Skill directory not found: ${skill_path}" >&2
    exit 1
  fi

  echo "Validating ${skill}"
  uv run --isolated --with PyYAML==6.0.3 python "${validator}" "${skill_path}"
done
