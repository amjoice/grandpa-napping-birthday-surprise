"""Grandpa napping through his own birthday surprise.

Ships a pre-rendered 1024x1024 entry.png (grandpa snoring calmly in his
armchair while his family freezes mid-surprise around him) and copies it to
/output/entry.png for the judge. Standard library only, so it runs in the
plain python:3.13-slim grading sandbox.
"""

from pathlib import Path

PNG_SIGNATURE = b"\x89PNG\r\n\x1a\n"
MAX_BYTES = 1_048_576  # 1 MiB gate


def main() -> None:
    here = Path(__file__).resolve().parent
    data = (here / "entry.png").read_bytes()
    if not data.startswith(PNG_SIGNATURE):
        raise SystemExit("entry.png is not a PNG")
    if len(data) > MAX_BYTES:
        raise SystemExit(f"entry.png is {len(data)} bytes, over the 1 MiB gate")
    out = Path("/output/entry.png")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(data)
    print(f"wrote {out} ({len(data)} bytes)")


if __name__ == "__main__":
    main()
