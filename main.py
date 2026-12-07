"""One-Liner Open: The Funniest AI Agent Joke.

One joke about AI agents, at most 280 characters, built to get a laugh
out of how these systems talk, reason, apologize and confidently get
things wrong.

Judge criteria, in order: (1) a joke about AI agents with a setup and a
turn that pays off on how these systems behave; (2) the turn lands in
the last few words; (3) true and specific about agents' habits, failures
or tone; (4) tight; (5) rewards a second read.
"""

import os

# Candidates scored against the brief (setup+turn, surprise at the end,
# true and specific, tight, second-read reward):
#   A. apology loop ("apologized for the fix, then asked to apologize for
#      apologizing") — the brief itself gives the triple-apology bit, too
#      close to the sponsor's own example.
#   B. invented citations, beautifully formatted — also named in the brief.
#   C. migration done in 4s, then 40 min explaining it — strong, but the
#      turn is in the middle, not the last words.
#   D. agent reviews its own code, files a bug against itself, closes it
#      "won't fix: author unavailable" — the turn lands last, it is
#      specific (self-review, triage, won't-fix), and it gets funnier on
#      a second read, when you notice the author and the reviewer are the
#      same agent. Picked.
#   E. clarification about the clarification, then a meeting about the
#      meeting — generic office joke, not agent-specific enough.
#   F. six-paragraph postmortem of a one-line instruction — decent, but
#      the turn ("rate the postmortem") is weaker than D's.
LINE = (
    "I asked my AI agent to audit its own code. It opened a bug "
    "against itself, assigned it to itself, and closed it as "
    "won't-fix: author unavailable."
)


def main():
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    # The grader reads as a different user: make the output world-readable.
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
