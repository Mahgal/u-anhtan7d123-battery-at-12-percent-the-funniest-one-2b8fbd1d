"""Battery at 12 Percent: The Funniest One-Line Excuse.

Gate, from the official kit: /output/entry.txt, UTF-8, 1 to
140 characters. The judge weighs wit first and punchiness
close behind; the battery itself makes the excuse for dying
at 12 percent.

How the line was built:
- It reframes the number. Twelve percent was never a
  promise, only a forecast — the battery's defence is that
  the owner misread an estimate as a contract, which is
  both true of phones and a very lawyerly thing for a
  battery to say.
- Then it itemises the owner's crimes in rising order:
  Maps, the camera, and a group chat, the three hungriest
  things a phone can be asked to run at once.
- The tunnel is the final detail and the punch: no signal,
  radios screaming, screen at full brightness. Anyone who
  has watched a phone die underground recognises the scene
  before the sentence ends.
- No pun, no personification beyond the voice: one hit,
  inside 140 characters, the last word doing the work.

The program writes the line deterministically; --selftest
audits the gate length and the beats.
"""

import os
import sys

TEXT = (
    "12% was never a promise, it was a weather forecast — "
    "and you opened Maps, the camera and a group chat in a "
    "tunnel."
)

LIMIT = 140


def output_path():
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def audit(text):
    problems = []
    if not (1 <= len(text) <= LIMIT):
        problems.append(f"length {len(text)} outside 1..{LIMIT}")
    if "\n" in text or text != text.strip() or "  " in text:
        problems.append("must be one clean line")
    beats = {
        "the reframe": text.startswith("12% was never a promise,"),
        "the forecast": "weather forecast" in text,
        "the three crimes": "Maps, the camera and a group chat" in text,
        "the tunnel punch": text.endswith("in a tunnel."),
    }
    for name, present in beats.items():
        if not present:
            problems.append(f"missing beat: {name}")
    # Second pass: one sentence only, and the tunnel must be
    # the final word so the scene closes underground.
    if text.count(".") != 1:
        problems.append("one line, one sentence")
    return problems


def main(argv):
    if "--selftest" in argv:
        problems = audit(TEXT)
        assert not problems, problems
        print(f"selftest ok ({len(TEXT)}/{LIMIT} chars)")
        return 0
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(TEXT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
