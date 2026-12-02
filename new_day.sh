#!/usr/bin/env bash
# Usage: ./new_day.sh <day>   e.g. ./new_day.sh 4  -> creates day04/
set -euo pipefail

if [[ $# -ne 1 || ! "$1" =~ ^[0-9]+$ ]]; then
    echo "Usage: $0 <day-number>" >&2
    exit 1
fi

day=$(printf "%02d" "$((10#$1))")
dir="$(cd "$(dirname "$0")" && pwd)/day${day}"

mkdir -p "$dir"

py="$dir/day${day}.py"
if [[ -e "$py" ]]; then
    echo "$py already exists, leaving it untouched."
else
    cat > "$py" <<PY
import sys

filename = sys.argv[1] if len(sys.argv) > 1 else "input.txt"

with open(filename) as file:
    lines = file.read().strip().splitlines()

############################ Part 1
solution_part1 = 0

print(solution_part1)

############################ Part 2
solution_part2 = 0

print(solution_part2)
PY
fi

touch "$dir/input.txt" "$dir/example.txt"

echo "Created $dir"
ls "$dir"
