#!/usr/bin/env bash
# Pre-train PaV-70 (70B MoE) on 512xH100 cluster (64 nodes x 8 GPUs)
set -euo pipefail
torchrun --nnodes=64 --nproc_per_node=8 -m pavrix train --config configs/models/pav-70.yaml --data ./data/processed
