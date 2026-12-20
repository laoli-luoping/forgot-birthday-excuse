"""Entry program: an excuse for forgetting a birthday, reframed as security.

The birthday was saved so securely that even its owner cannot retrieve it —
which, the excuse insists, is really a compliment to the friend's privacy.
The program writes that excuse to entry.txt in the output directory.
"""

import os

EXCUSE = (
    "Your birthday is saved in my phone under a name so secure even I cannot "
    "access it. That is how much I value your privacy."
)


def send() -> None:
    assert 1 <= len(EXCUSE) <= 200, "the excuse must fit the one-line limit"
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as note:
        note.write(EXCUSE + "\n")


if __name__ == "__main__":
    send()
