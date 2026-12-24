#!/usr/bin/env bash
# Pre-train PaV-1 (1B) on 8xA100 cluster (~2 weeks)
set -euo pipefail
torchrun --nproc_per_node=8 -m pavrix train --config configs/models/pav-1.yaml --data ./data/processed
