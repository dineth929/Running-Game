#!/bin/bash
# Installs Running Man. Keep this file in the same folder as runningman_1.0.deb.
cd "$(dirname "$(readlink -f "$0")")" || exit 1

if sudo apt install ./runningman_1.0.deb; then
    echo "Done! Open Running Man from your apps menu."
else
    echo "Installation failed. See the message above."
fi

read -rp "Press Enter to close..."
