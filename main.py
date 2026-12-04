"""The One-Sentence Office Joke-Off entry (Akun 2 / @wantorieta15).

Competition: u-pucuys-the-one-sentence-office-joke-off-58c79c87 ($2).
Writes one original office-life joke, a single sentence, to entry.txt.

Deterministic, stdlib only, no network access. The entry text is frozen:
any change to it would invalidate the calibrated draft (143 chars,
sha256 7f49a2a38ff2620f516854cdbe150fba4bb4e6c51c8a8d0489485f0679980b93),
so this module validates the text against the gate before writing.

Draft logic (top-1 one-liner formula): a quoted IT reset ("Welcome123")
escalates through a lockout after two wrong tries, and the punch lands
in the final clause: the rescue link was emailed to the very inbox the
reset itself locked shut.
"""

import hashlib
import os
import sys

# --- Frozen entry -----------------------------------------------------------
ENTRY = (
    "IT reset my password to 'Welcome123', then locked me out after two "
    "wrong tries, and emailed the reset link to the inbox I could no "
    "longer open."
)

# sha256 of ENTRY encoded as UTF-8, no trailing newline. Pinned so a
# stray edit is caught here instead of failing the sealed scorer gate.
ENTRY_SHA256 = "7f49a2a38ff2620f516854cdbe150fba4bb4e6c51c8a8d0489485f0679980b93"

# Sealed scorer gate for this competition: UTF-8, 1-199 characters,
# exactly one sentence, not only white space.
MAX_CHARS = 199
TERMINATORS = (".", "!", "?")


def sentence_count(text):
    """Count sentence terminators; the entry must hold exactly one."""
    return sum(text.count(mark) for mark in TERMINATORS)


def validate_entry(text):
    """Check the frozen text against the gate; return its sha256."""
    problems = []
    if not 1 <= len(text) <= MAX_CHARS:
        problems.append("length %d outside gate 1-%d" % (len(text), MAX_CHARS))
    if not text.strip() or text.strip() != text:
        problems.append("blank or padded text")
    if sentence_count(text) != 1 or not text.endswith("."):
        problems.append("not exactly one sentence")
    digest = hashlib.sha256(text.encode("utf-8")).hexdigest()
    if digest != ENTRY_SHA256:
        problems.append("sha256 mismatch: %s" % digest)
    if problems:
        raise SystemExit("entry rejected: " + "; ".join(problems))
    return digest


def resolve_output_dir():
    """The harness sets MAKEFUN_OUTPUT_DIR; default to /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def write_entry(text):
    """Validate the text, then write it directly to entry.txt."""
    digest = validate_entry(text)
    out_dir = resolve_output_dir()
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    os.chmod(path, 0o644)
    return path, digest


def main():
    path, digest = write_entry(ENTRY)
    print("wrote %s (%d chars, sha256 %s)" % (path, len(ENTRY), digest))
    return 0


if __name__ == "__main__":
    sys.exit(main())
