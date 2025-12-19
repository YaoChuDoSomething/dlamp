#!/bin/bash
# Wrapper to run the Python context generator
# Ensures we are using the correct 'uv' environment

# Get the directory of the script
DIR="$( cd "$( dirname "${BASH_SOURCE[0]}" )" && pwd )"
PROJECT_ROOT="$DIR/.."

# Execute via uv run
# Assumes 'uv' is in PATH. If not, user might need to adjust.
cd "$PROJECT_ROOT"
uv run scripts/gen_context.py "$@"
