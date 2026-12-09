#!/bin/bash
# Opens the button panel. Add --lan after reactions.py to also use a phone on the same Wi-Fi.
cd "$(dirname "$0")" || exit 1
( sleep 1; open http://127.0.0.1:8778 ) &
exec python3 reactions.py "$@"
