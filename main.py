# Vibe Check entry: one sentence naming the vibe of this codebase.
#
# Brief, in short: a single funny, specific sentence (1-199 characters)
# about the vibe the entrant's own codebase gives off. The published
# judge brief ranks its criteria as vibe first, then specificity (a
# habit, file or naming scheme only this repo could claim), humour,
# truth, and freshness (steer clear of the stock spaghetti, legacy
# and TODO lines, or bend one somewhere new).
#
# The joke is self-reference. This repo is one small script whose only
# job is writing a single sentence, plus the paperwork that makes it
# look like a project: a README, a licence, three badges, an owner
# file. Twelve sentences were drafted by hand, each graded 0-10 on
# the five criteria in the brief's order, and the highest total won,
# with the shorter line breaking any tie. The winner then got a real
# second pass: its first draft opened with a flat "The vibe:", named
# no files, and ended on a vague confession. The revision opens on
# the vibe, names main.py, the README and entry.txt, and lands the
# product-launch turn instead. Same observation, sharper line.
# The claim in the winning line is literally true in this repo: the
# README outweighs main.py, byte for byte, on purpose.
import hashlib
from pathlib import Path

OUT = Path("/output/entry.txt")

# Each entry: (vibe, specificity, humour, truth, freshness, line).
DRAFTS = [
    (9, 8, 8, 10, 8, "My codebase is one Python file whose entire job is writing this sentence, and it still needed a README, a license, and three badges to feel legitimate."),
    (9, 8, 8, 9, 8, "This repo's vibe is a single main.py that prints one sentence and then immediately files for a README, a LICENSE, and three badges like it's applying for a mortgage."),
    (9, 9, 8, 10, 8, "My codebase smells like a one-line Python script that hired a README, a LICENSE, and a .makefun folder just to say one funny sentence out loud."),
    (9, 9, 8, 10, 8, "The vibe is a 12-line script that writes one sentence, wrapped in a repo dressed like a startup: badges, license, owner file, and absolutely no second feature."),
    (9, 8, 9, 8, 9, "My codebase gives off 'hello-world script that discovered GitHub Pages cosplay': one file, one sentence, and a README wearing three badges it did not earn."),
    (9, 9, 8, 10, 8, "It's a one-file Python repo whose only function writes this sentence, yet it ships with a README, a LICENSE, and an owner.json like it's expecting an audit."),
    (9, 10, 9, 10, 9, "My codebase's vibe: a main.py so small its README is longer than the code, and the code's only job is writing this sentence into entry.txt like it's a product launch."),
    (9, 9, 8, 10, 8, "My codebase is a single main.py that writes one sentence into entry.txt, then stands around in a repo full of paperwork pretending to be a project."),
    (9, 8, 8, 9, 8, "It smells like a Python script that wrote one funny line and immediately demanded a badge ceremony, a license, and a wallet address to prove it exists."),
    (9, 8, 9, 10, 8, "The vibe is a repo where the code is twelve lines, the README is a billboard, and the only feature is this sentence apologizing for both."),
    (9, 8, 7, 10, 7, "My codebase's vibe: a one-trick Python script that writes a single sentence, then builds itself a whole GitHub repo so the sentence has somewhere to live."),
    (9, 7, 9, 9, 9, "This repo is a main.py that outputs one sentence and a README that outputs confidence, and the confidence is doing all the heavy lifting."),
]


def validate_line(text):
    """Gate the brief's own rules: one row, one sentence, 1-199 chars.
    Dots glued to a letter (main.py, entry.txt) are filenames, not
    sentence breaks; only a period followed by a space would be one."""
    if not text.strip():
        raise ValueError("entry is blank")
    size = len(text)
    if size > 199 or size < 1:
        raise ValueError("entry is %d characters; the gate is 1-199" % size)
    if "\n" in text or "\r" in text:
        raise ValueError("entry must fit on a single row")
    if text[-1] != ".":
        raise ValueError("entry must close its one sentence with a period")
    if ". " in text:
        raise ValueError("entry must be one sentence, not several")


def choose_winner(drafts):
    # Rank by total grade; on a tie the shorter line wins, so the
    # result never depends on the order the drafts are listed in.
    winner = None
    winner_key = None
    for draft in drafts:
        grades = draft[:5]
        line = draft[5]
        validate_line(line)
        if len(grades) != 5:
            raise ValueError("every draft needs five grades")
        for grade in grades:
            if grade < 0 or grade > 10:
                raise ValueError("grades run 0-10, got %r" % (grade,))
        key = (sum(grades), -len(line))
        if winner_key is None or key > winner_key:
            winner_key = key
            winner = line
    return winner


def emit_entry(line):
    validate_line(line)
    OUT.parent.mkdir(parents=True, exist_ok=True)
    OUT.write_text(line, encoding="utf-8")
    back = OUT.read_text(encoding="utf-8")
    if back != line:
        raise ValueError("entry.txt came back different from the winner")
    fingerprint = hashlib.sha256(back.encode("utf-8")).hexdigest()
    print(line)
    print("sha256: %s (%d chars)" % (fingerprint, len(back)))


if __name__ == "__main__":
    emit_entry(choose_winner(DRAFTS))
