#!/usr/bin/env bash
# Fetch the latest official ESH installer before executing it.
set -euo pipefail

main() {
    local temp
    temp=$(mktemp -d "${TMPDIR:-/tmp}/esh-install.XXXXXXXX")
    trap "$(printf 'rm -rf -- %q' "$temp")" EXIT
    curl -fsSL https://github.com/Tsune-Reient/mpv-extended-subtitle-helper/releases/latest/download/install-linux-macos.sh -o "$temp/install-linux-macos.sh"
    # When invoked through a pipe, give the interactive installer the terminal,
    # if one is available. Preserve normal stdin otherwise.
    if { true </dev/tty; } 2>/dev/null; then
        bash "$temp/install-linux-macos.sh" "$@" </dev/tty
    else
        bash "$temp/install-linux-macos.sh" "$@"
    fi
}
main "$@"
