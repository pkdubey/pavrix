"""Pavrix Python CLI (`python -m pavrix <command>`)."""
from __future__ import annotations

import argparse
from pathlib import Path

from pavrix.tokenizer import PavTok


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(prog="pavrix", description="Pavrix AI CLI (v0.0.1-pre-alpha)")
    sub = parser.add_subparsers(dest="command")

    p_init = sub.add_parser("init", help="Initialize a Pavrix workspace")
    p_init.add_argument("--workspace", default="./pavrix-workspace")

    p_tok = sub.add_parser("tokenizer", help="PavTok tokenizer operations")
    p_tok.add_argument("action", choices=["train"], help="Tokenizer action")
    p_tok.add_argument("--corpus", default="./data")
    p_tok.add_argument("--vocab", type=int, default=128000)
    p_tok.add_argument("--out", default="./models/pavtok")

    p_train = sub.add_parser("train", help="PaVTrain model training")
    p_train.add_argument("--config", default="configs/models/pav-1.yaml")
    p_train.add_argument("--data", default="./data/processed")

    p_serve = sub.add_parser("serve", help="Serve PaV-Engine locally")
    p_serve.add_argument("--model", default="./models/pav-1")
    p_serve.add_argument("--port", type=int, default=8080)

    p_web = sub.add_parser("web", help="Launch Pavrix Web UI (requires login)")
    p_web.add_argument("--host", default="127.0.0.1")
    p_web.add_argument("--port", type=int, default=8080)

    p_voice = sub.add_parser("voice", help="Launch VoiceAgent wake-word listener")
    p_voice.add_argument("--model", default="./models/pav-1")
    p_voice.add_argument("--wake-word", default="hey pavrix")

    p_eval = sub.add_parser("eval", help="Run benchmark evaluation suite")
    p_eval.add_argument("--benchmark", default="mmlu")

    p_img = sub.add_parser("image", help="Generate an image from prompt (PavDiffusion)")
    p_img.add_argument("--prompt", required=True)
    p_img.add_argument("--out", default="./pavrix_output.png")

    p_search = sub.add_parser("search", help="Search sovereign index (PavSearch)")
    p_search.add_argument("--query", required=True)
    p_search.add_argument("--top-k", type=int, default=5)

    sub.add_parser("bench", help="Run PaV-Engine kernel & throughput benchmark")

    args = parser.parse_args(argv)
    if args.command == "init":
        Path(args.workspace).mkdir(parents=True, exist_ok=True)
        print(f"Initialized Pavrix workspace at {args.workspace}")
    elif args.command == "tokenizer":
        tok = PavTok(vocab_size=args.vocab)
        tok.train(["Namaste भारत", "Pavrix from scratch"])
        print(f"Trained PavTok (vocab_size={tok.vocab_size}, merges={len(tok.merges)})")
    elif args.command == "train":
        print(f"PaVTrain ready: config={args.config}, data={args.data} (Phase 0)")
    elif args.command == "serve":
        print(f"PaV-Engine server ready on port {args.port} for {args.model} (Phase 0)")
    elif args.command == "web":
        from pavrix.server import create_server

        print(f"Pavrix Web UI running at http://{args.host}:{args.port} (Login required)")
        srv = create_server(args.host, args.port)
        try:
            srv.serve_forever()
        except KeyboardInterrupt:
            print("\nPavrix Web UI stopped.")
        finally:
            srv.server_close()
    elif args.command == "voice":
        print(f"VoiceAgent listening for '{args.wake_word}' using {args.model} (Phase 0)")
    elif args.command == "eval":
        from pavrix.eval import run_eval

        print(run_eval(args.benchmark))
    elif args.command == "image":
        import pavrix

        print(pavrix.generate_image(args.prompt, out_path=args.out))
    elif args.command == "search":
        import pavrix

        print(pavrix.search(args.query, top_k=args.top_k))
    elif args.command == "bench":
        print("PaV-Engine bench: CPU fallback ready (Phase 0)")
    else:
        parser.print_help()
    return 0
