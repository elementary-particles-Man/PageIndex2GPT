#!/usr/bin/env bash
set -euo pipefail
root="${GPTMEM_ROOT:-${HOME}/GPTMem}"
umask 077
mkdir -p "$root"/{sources,normalized,pageindex,packs,catalog,reports}
chmod 700 "$root" "$root"/{sources,normalized,pageindex,packs,catalog,reports}
printf 'initialized %s\n' "$root"
