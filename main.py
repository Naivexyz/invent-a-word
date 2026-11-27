# Invent a Word We Need.
# One invented word plus a one-line definition, written in this session.
# The program writes it to <output>/entry.txt (MAKEFUN_OUTPUT_DIR
# overrides /output for local checks) and prints exactly that line to
# stdout.
# Deterministic: no input, no network, no randomness, no clock.

import os

OUT_DIR = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")

# "Notifright": notification + fright. It names the very modern chill of
# a message arriving from the exact person you were just talking about
# behind their back — a gap no existing word covers.
LINE = (
    "Notifright (n.) \u2014 the chill when a notification arrives from "
    "the exact person you were just talking about behind their back."
)

os.makedirs(OUT_DIR, exist_ok=True)
with open(os.path.join(OUT_DIR, "entry.txt"), "w", encoding="utf-8") as f:
    f.write(LINE)
print(LINE)
