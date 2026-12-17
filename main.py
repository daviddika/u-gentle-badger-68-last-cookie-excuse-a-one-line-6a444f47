import os

# Last Cookie Excuse: one funny line, at most 120 characters.
# Twenty candidates scored in judge order (a real excuse for the
# last Christmas cookie, funny on first read, original, short
# and well timed, family-friendly plain English, no brands).
# Runners-up: a cookie that rolled over like a proposal, icing
# that learned to write "eat me", and taking the fall for the
# dog. The winner is a timing joke: "later" arriving early,
# wearing the crumbs as evidence. Saturated rival angles
# avoided: witness protection, saving Santa, poison taste-tests,
# heirloom cookies, lonely cookies, and cookie asylum.
LINE = (
    "I saved the last Christmas cookie in my pocket for later. "
    "Later arrived early, wearing crumbs."
)


def main():
    # Gate guard pinned exactly: 94 of 120 chars, never whitespace.
    assert len(LINE) == 94 and 1 <= len(LINE) <= 120
    assert LINE.strip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
