#!/usr/bin/env bash
set -euo pipefail
cargo build --release
pip install -e .
