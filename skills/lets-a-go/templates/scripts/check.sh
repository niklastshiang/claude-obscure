#!/usr/bin/env bash
# Mirrors the "Checked by" column in CONSTRAINTS.md. On any deviation, CONSTRAINTS.md wins.
#   fast: after every change (< {{FAST_BUDGET}})
#   task: before every commit, also the pre-commit hook (< {{TASK_BUDGET}})
#   full: CI; everything in task, the floor guard over the whole push (BASE), and slow checks
# A second word runs one part of full only (check.sh full <part>): CI runs the parts side by side.
# "check.sh floor" runs the floor guard over the push and nothing else (CI, job "scope").
set -euo pipefail
cd "$(git rev-parse --show-toplevel)"

stage="${1:-task}"
case "$stage" in
  fast | task | full | floor) ;;
  *) echo "check.sh: unknown tier '$stage' (use fast, task, full or floor)" >&2; exit 2 ;;
esac
part="${2:-}"
if [[ -n "$part" && "$stage" != full ]]; then
  echo "check.sh: only full has parts (check.sh full <part>)" >&2
  exit 2
fi

# A scaffold with unfilled placeholders is not a project yet.
if unfilled=$(git ls-files -co --exclude-standard -z | xargs -0 grep -IlE '\{\{[A-Z0-9_]+\}\}' --); then
  echo "check.sh: unfilled placeholders in:" >&2
  printf '  %s\n' "${unfilled//$'\n'/$'\n'  }" >&2
  exit 2
fi

# The hook must be on in every clone (principle *Hook in every clone*); CI sets CI and needs none.
if [[ "$stage" != fast && -z "${CI:-}" && "$(git config --get core.hooksPath || true)" != .githooks ]]; then
  echo "check.sh: the pre-commit hook is not enabled in this clone. Run:" >&2
  echo "  git config core.hooksPath .githooks" >&2
  exit 2
fi

floor_guard=("{{FLOOR_GUARD}}") # the floor guard command, one array element per word

fast() {
  : "{{FAST_COMMANDS}}" # replace this whole line with the tier's commands, one per line
}

task() {
  : "{{TASK_COMMANDS}}" # replace this whole line with the tier's commands, one per line
}

# The floor guard over everything since BASE, the state before the push or the pull request's base.
floor_over_base() {
  local base="${BASE:-}" default="${DEFAULT_BRANCH:-main}"
  if [[ -z "$base" || "$base" == 0000000000000000000000000000000000000000 ]]; then return 0; fi
  # After a forced push the state before it is on no branch, so the checkout lacks it.
  if [[ -n "${CI:-}" ]] && ! git merge-base "$base" HEAD > /dev/null 2>&1; then
    git cat-file -e "$base^{commit}" 2> /dev/null || git fetch --quiet origin "$base" || true
    if ! git merge-base "$base" HEAD > /dev/null 2>&1; then
      echo "check.sh: cannot compare with $base (not fetched, or no common history);" \
        "comparing with the merge base with origin/$default instead" >&2
      if ! base=$(git merge-base "origin/$default" HEAD); then
        echo "check.sh: no merge base with origin/$default either; the floor guard could not run" >&2
        exit 2
      fi
      if [[ "$base" == "$(git rev-parse HEAD)" ]]; then
        echo "check.sh: HEAD is part of origin/$default, so this compares nothing:" \
          "read the forced push by hand" >&2
      fi
    fi
  fi
  "${floor_guard[@]}" --base "$base"
}

# The slow checks of full, in parts: one name per array element, e.g. (tests build), and for each
# name one function part_<name> with its commands. The part "task" is given: fast, task and the floor
# guard over BASE. "full" walks the same list that "full <part>" picks from, so the parts together
# are the whole tier by construction.
read -r -a full_parts <<< "{{FULL_PARTS}}" # the names, separated by spaces

part_task() {
  fast
  task
  floor_over_base
}

: "{{FULL_PART_FUNCTIONS}}" # replace this whole line with one function part_<name> per part

parts=(task "${full_parts[@]}")
for name in "${parts[@]}"; do
  if ! declare -F "part_$name" > /dev/null; then
    echo "check.sh: the part '$name' is listed but there is no function part_$name" >&2
    exit 2
  fi
done
while read -r _ _ name; do
  if [[ " ${parts[*]} " != *" ${name#part_} "* ]]; then
    echo "check.sh: the function $name is not in full_parts, so it would never run" >&2
    exit 2
  fi
done < <(declare -F | grep ' part_')
if [[ -n "$part" && " ${parts[*]} " != *" $part "* ]]; then
  echo "check.sh: unknown part '$part' (the parts of full: ${parts[*]})" >&2
  exit 2
fi

case "$stage" in
  floor) floor_over_base ;;
  fast) fast ;;
  task) fast; task ;;
  full)
    if [[ -n "$part" ]]; then
      "part_$part"
    else
      for name in "${parts[@]}"; do "part_$name"; done
    fi
    ;;
esac
