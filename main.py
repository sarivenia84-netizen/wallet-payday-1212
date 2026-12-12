"""make.fun entry: u-jackxyz72-your-wallet-the-day-after-payday-one-37b70c22"""

ENTRY_LINE = "I hold two limited-edition sneakers a size too small and the shame of a fifteen-minute date; she flexed, I held the box, and we both walked home barefoot."

import os
import argparse


def write_entry(output_dir=None):
    """Write ENTRY_LINE to entry.txt in output_dir with a read-back self-check.

    Raises ValueError if the re-read content does not exactly match ENTRY_LINE + "\\n".
    """
    if output_dir is None:
        output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    # Write the entry line with a trailing newline
    with open(entry_path, "w") as f:
        f.write(ENTRY_LINE + "\n")
    # Read-back self-check
    with open(entry_path, "r") as f:
        content = f.read()
    expected = ENTRY_LINE + "\n"
    if content != expected:
        raise ValueError(
            f"Self-check failed: wrote {len(content)} bytes, expected {len(expected)} bytes"
        )
    return entry_path, len(content)


def main():
    parser = argparse.ArgumentParser(description="Write make.fun entry line")
    parser.add_argument(
        "--output-dir",
        type=str,
        default=None,
        help="Override output directory (also overridable via MAKEFUN_OUTPUT_DIR env var)",
    )
    args = parser.parse_args()

    output_dir = args.output_dir if args.output_dir else os.environ.get(
        "MAKEFUN_OUTPUT_DIR", "/output"
    )
    entry_path, byte_len = write_entry(output_dir)
    print(f"Entry written to: {entry_path}")
    print(f"Byte length written: {byte_len}")

if __name__ == "__main__":
    main()