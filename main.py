import argparse
import os
import sys


LINE = "I was halfway through a lukewarm burrito when your dots vanished\u2014now I'm rereading my last text like a crime scene."


def write_entry(output_dir):
    os.makedirs(output_dir, exist_ok=True)
    output_path = os.path.join(output_dir, "entry.txt")
    with open(output_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return output_path


def main(argv=None):
    parser = argparse.ArgumentParser(description="Write the make.fun bounty line to entry.txt.")
    parser.add_argument("--output-dir", help="Directory to write entry.txt into (overrides MAKEFUN_OUTPUT_DIR).")
    args = parser.parse_args(argv)

    output_dir = args.output_dir or os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        write_entry(output_dir)
    except OSError as exc:
        print(f"error: failed to write entry.txt in {output_dir!r}: {exc}", file=sys.stderr)
        sys.exit(1)
    return 0


if __name__ == "__main__":
    main()
