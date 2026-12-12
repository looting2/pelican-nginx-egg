#!/bin/bash
# Pelican starts every server with its egg's startup command in STARTUP, written with {{VARIABLE}}
# placeholders. Like Pelican's own yolks: turn those into ${VARIABLE}, show the command, then run it.
cd /home/container 2>/dev/null || cd "$HOME" || exit 1

INTERNAL_IP=$(ip route get 1 2>/dev/null | awk '{print $(NF-2); exit}')
export INTERNAL_IP

command -v python >/dev/null 2>&1 && python --version
command -v node >/dev/null 2>&1 && echo "Node.js $(node --version)"

MODIFIED_STARTUP=$(echo -e "${STARTUP}" | sed -e 's/{{/${/g' -e 's/}}/}/g')
echo -e ":/home/container\$ ${MODIFIED_STARTUP}"
eval "${MODIFIED_STARTUP}"
