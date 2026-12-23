# CLI Reference (`pavrix`)

Run via `python -m pavrix <command>` (or `pavrix <command>` after `pip install -e .`).

## Commands

| Command | Description | Example |
|---|---|---|
| `init` | Initialize a Pavrix workspace | `python -m pavrix init --workspace ./pavrix-workspace` |
| `tokenizer train` | Train `PavTok` byte-level BPE | `python -m pavrix tokenizer train --vocab 128000` |
| `train` | Run `PaVTrain` training config | `python -m pavrix train --config configs/models/pav-1.yaml` |
| `serve` | Start `PaV-Engine` local server | `python -m pavrix serve --model ./models/pav-1 --port 8080` |
| `voice` | Launch `VoiceAgent` listener | `python -m pavrix voice --wake-word "hey pavrix"` |
| `eval` | Run benchmark evaluation | `python -m pavrix eval --benchmark hindi_mmlu` |
| `bench` | Run `PaV-Engine` benchmark | `python -m pavrix bench` |
