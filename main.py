"""Write a validated seven-day desk-break plan to entry.txt.
Its gentle, timed routines make the chosen plan easy to follow safely."""

import hashlib
import os
import tempfile
from pathlib import Path

TEXT = """Seven-Day Desk-Break Plan (5 minutes, no equipment)
Daily eye rest: look across the room 20 sec. Breathing reset: inhale 4 sec, exhale 6 sec x5. Stay gentle.
Day 1 (10 a.m.): Seated chin glides x8, hold 2 sec; shoulder rolls x8 each way; sit tall 30 sec.
Day 2 (after lunch): Seated cat-cow x6 (gently round and straighten back); wrist stretch 15 sec/hand (palm forward, ease fingers back); walk 60 sec.
Day 3 (10 a.m.): Seated ear-to-shoulder stretch 10 sec/side, don't pull; shoulder-blade squeeze x8, hold 3 sec; sit tall 30 sec.
Day 4 (after lunch): Seated knee extensions x8/leg; ankle pumps x12/foot; chest opener 15 sec (elbows bent, draw back gently).
Day 5 (10 a.m.): Seated side bend 10 sec/side; shoulder shrugs x8; sit tall 30 sec.
Day 6 (after lunch): Wrist circles x8 each way; seated cat-cow x6 (round and straighten back); walk 60 sec.
Day 7 (10 a.m.): Seated chin glides x8, hold 2 sec; shoulder-blade squeeze x8, hold 3 sec; shoulder rolls x8 each way."""
CHAR_LIMIT = 1000


def _resolve_output_dir() -> Path:
    env_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if env_dir:
        path = Path(env_dir)
        path.mkdir(parents=True, exist_ok=True)
        return path
    for candidate in (Path("/output"), Path("out")):
        try:
            candidate.mkdir(parents=True, exist_ok=True)
            return candidate
        except OSError:
            continue
    return Path(tempfile.mkdtemp(prefix="makefun-desk-break-ca8b5309-"))


def validate(path: Path) -> None:
    data = path.read_bytes()
    text = data.decode("utf-8")
    if text != TEXT:
        raise ValueError("entry.txt content does not match the plan")
    if not 1 <= len(text) <= CHAR_LIMIT:
        raise ValueError("entry.txt must contain 1-1000 characters")
    if text.endswith("\n"):
        raise ValueError("entry.txt must not end with a newline")
    if text != text.strip():
        raise ValueError("entry.txt must not have leading or trailing whitespace")


def main() -> None:
    out_dir = _resolve_output_dir()
    entry = out_dir / "entry.txt"
    entry.write_bytes(TEXT.encode("utf-8"))
    validate(entry)
    print(hashlib.sha256(TEXT.encode("utf-8")).hexdigest())


if __name__ == "__main__":
    main()
