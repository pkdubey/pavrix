#!/usr/bin/env bash
set -euo pipefail
cargo test --workspace
python -m unittest discover -s tests
