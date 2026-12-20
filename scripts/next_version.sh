#!/usr/bin/env bash
# calcule la prochaine version a partir des messages de commit depuis le dernier tag
# feat donne une version mineure, fix un patch, le reste ne cree pas de version
set -euo pipefail

last=$(git describe --tags --abbrev=0 --match 'v*' 2>/dev/null || echo v0.0.0)

if [ "$last" = v0.0.0 ]; then
  messages=$(git log --format=%s)
else
  messages=$(git log "$last..HEAD" --format=%s)
fi

IFS=. read -r major minor patch <<< "${last#v}"

if grep -qE '^feat(\(.+\))?:' <<< "$messages"; then
  next="v$major.$((minor + 1)).0"
elif grep -qE '^fix(\(.+\))?:' <<< "$messages"; then
  next="v$major.$minor.$((patch + 1))"
else
  echo "pas de feat ni de fix depuis $last, pas de nouvelle version"
  exit 0
fi

echo "$last -> $next"
if [ -n "${GITHUB_OUTPUT:-}" ]; then
  echo "next=$next" >> "$GITHUB_OUTPUT"
fi
