"""Write the coffee machine's Monday excuse to /output/entry.txt (stdlib only)."""

from pathlib import Path

EXCUSE = (
    "You ignored my DESCALE light for 19 days, so this Monday morning "
    "I'm dripping at exactly the speed you read my warnings."
)

CUP_CAPACITY = 160  # characters the bounty lets us pour


def check_pour(line: str) -> str:
    """Refuse to brew anything that overflows the cup or splits into two lines."""
    if "\n" in line or "\r" in line:
        raise SystemExit("Spill detected: the excuse must stay on a single line.")
    if len(line) > CUP_CAPACITY:
        raise SystemExit(
            f"Overflow: excuse is {len(line)} chars, cup holds {CUP_CAPACITY}."
        )
    return line


def main() -> None:
    out_dir = Path("/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    payload = (check_pour(EXCUSE) + "\n").encode("utf-8")
    (out_dir / "entry.txt").write_bytes(payload)


if __name__ == "__main__":
    main()
