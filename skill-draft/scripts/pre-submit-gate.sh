#!/usr/bin/env bash
set -euo pipefail

REPO="${1:-.}"
if [[ ! -d "$REPO" ]]; then
  printf 'Missing repository: %s\n' "$REPO" >&2
  exit 2
fi
cd "$REPO"

printf '%s\n' 'Static submission gate (no project scripts are run by default).'
for file in README.md SECURITY.md ARCHITECTURE.md ASSUMPTIONS.md; do
  if [[ -f "$file" ]]; then printf 'PASS file %s\n' "$file"; else printf 'MISSING file %s\n' "$file"; fi
done
for item in .env.example .github/workflows/ci.yml; do
  if [[ -e "$item" ]]; then printf 'PASS %s\n' "$item"; else printf 'MISSING %s\n' "$item"; fi
done

if [[ "${RUN_PROJECT_COMMANDS:-0}" != "1" ]]; then
  printf '%s\n' 'NOT_RUN lint/typecheck/test:coverage/test:a11y/build/audit (opt in only from the prepared sandbox).'
  exit 0
fi
if [[ "${PROMPTWARS_SANDBOX:-}" != "disposable-network-off" ]]; then
  printf '%s\n' 'Refusing project commands: set PROMPTWARS_SANDBOX=disposable-network-off only inside a disposable, secret-free, network-disabled sandbox.' >&2
  exit 3
fi
if [[ ! -d node_modules ]]; then
  printf '%s\n' 'Refusing project commands: dependencies are not already installed in this sandbox.' >&2
  exit 3
fi

for script in lint typecheck test:coverage test:a11y build audit; do
  if node -e 'const p=require("./package.json"); process.exit(p.scripts?.[process.argv[1]] ? 0 : 1)' "$script"; then
    printf '\n== npm run %s ==\n' "$script"
    npm run "$script"
  else
    printf 'NOT_CONFIGURED npm run %s\n' "$script"
  fi
done