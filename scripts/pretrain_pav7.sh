#!/usr/bin/env bash
# Pre-train PaV-7 (7B MoE) on 64xH100 cluster (8 nodes x 8 GPUs)
set -euo pipefail
torchrun --nnodes=8 --nproc_per_node=8 -m pavrix train --config configs/models/pav-7.yaml --data ./data/processed
