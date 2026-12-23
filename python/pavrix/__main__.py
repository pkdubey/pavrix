"""Module entrypoint for `python -m pavrix`."""
import sys
from pavrix.cli import main

if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
