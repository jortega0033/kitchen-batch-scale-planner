# Command line: argument parsing and entry points; commands not built yet exit non-zero.
import argparse
import sys

from . import __version__


def main(argv=None):
    p = argparse.ArgumentParser(prog="kitchen_batch", description="Offline kitchen batch scale planner.")
    p.add_argument("--version", action="version", version=f"kitchen_batch {__version__}")
    sub = p.add_subparsers(dest="command")
    s = sub.add_parser("serve", help="run the local app (not implemented yet)")
    s.add_argument("--port", type=int, default=8771)
    s.add_argument("--data-dir", default="./data")
    args = p.parse_args(argv)
    if args.command == "serve":
        print("not implemented yet: see #2", file=sys.stderr)
        return 1
    p.print_help()
    return 0
