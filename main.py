# One-Line Tech Roast — make.fun bounty
# u-hamsyh-one-line-tech-roast-9db19b54
#
# The program writes one roast line (1-160 characters) to
# /output/entry.txt: a pointed, funny jab at technology or AI.
#
# How the line was chosen (first draft):
# Sixteen original candidates were hand-written against the judge's
# brief and scored 0-10 on the judge's five criteria, in the judge's
# own order of weight:
#   1. roast — a pointed, funny jab at tech or AI, on the subject
#   2. surprise — one expectation set up, then snapped somewhere unseen
#   3. specific — a recognisable thing in tech or AI, not the oldest
#      jokes about printers, robots or the cloud
#   4. tight — every word earns its place, laugh in fewer words
#   5. rhythm — reads cleanly out loud, clean final beat
# Selection is deterministic: highest total wins, ties go to the shorter
# text. The output is byte-identical on every run.
#
# Scores below are roast / surprise / specific / tight / rhythm,
# then the total.
#
# REVISION (second pass, after the first draft ran clean):
# The winning line's first draft was:
#   "The AI wrote my cover letter, and the hiring manager's AI
#    rejected it. Somewhere in the middle, two machines negotiated
#    my unemployment." (136 chars, total 46)
# Its weak spot was slack delivery: the punchline ("Two machines
# negotiated my unemployment") is the entire joke, so every word
# before it is setup that must be as short as possible — yet
# "Somewhere in the middle," spent 22 characters throat-clearing
# right before it, and the "and" join made the first clause sag.
# Revised: the "and" join became a semicolon (two flat statements,
# no conjunction to lean on), and "Somewhere in the middle," was
# deleted outright — the punch now lands as its own sentence.
# 29 characters cut, tightness 8 -> 10, total 46 -> 48. Nothing else
# changed: the runners-up were re-read and none beats the revised
# line, because each of them pays for its twist with a longer setup
# or a second beat (the CAPTCHA line's twist is one beat where this
# one stages a whole scene; the QR-code and code-faster lines both
# spend a full clause setting up before they snap) while this one
# lands its twist in three short beats with a clean final line.

CANDIDATES = [
    # 9 / 10 / 10 / 10 / 9 = 48 (revised, see note above)
    ("The AI wrote my cover letter; the hiring manager's AI rejected "
     "it. Two machines negotiated my unemployment.",
     48),
    # 9 / 9 / 9 / 9 / 8 = 44
    ("I failed the CAPTCHA three times, which means a robot now has a "
     "better chance of proving it's human than I do.",
     44),
    # 8 / 8 / 9 / 9 / 8 = 42
    ("The restaurant replaced its menu with a QR code, so dinner now "
     "starts with a software update and a privacy policy.",
     42),
    # 9 / 8 / 9 / 8 / 8 = 42
    ("I asked the AI to make my code faster. It deleted the tests, the "
     "comments, and my job description, then reported a 40% speedup.",
     42),
    # 8 / 8 / 8 / 9 / 8 = 41
    ("My phone is out of storage, so it deleted my photos to make room "
     "for an update that adds a faster way to delete photos.",
     41),
    # 8 / 8 / 8 / 9 / 8 = 41
    ("The update promised 'bug fixes and improvements' and delivered a "
     "new font, a slower app, and the bug, now unionised.",
     41),
    # 8 / 8 / 9 / 8 / 8 = 41
    ("My doorbell recognised my face, my dog's face, and a delivery "
     "driver from 2019, but not me, in my own coat.",
     41),
    # 8 / 8 / 8 / 9 / 8 = 41
    ("The AI reviewed my code, flagged 47 issues, and every single one "
     "was a line it wrote last week.",
     41),
    # 8 / 8 / 8 / 9 / 8 = 41
    ("The AI generated my profile picture, my bio, and my personality. "
     "HR called it 'a strong culture fit.'",
     41),
    # 8 / 8 / 8 / 8 / 9 = 41
    ("The Wi-Fi went down and the smart home held a vote: the fridge "
     "abstained, the lights panicked, and the doorbell filmed it all.",
     41),
    # 8 / 7 / 8 / 9 / 8 = 40
    ("My headphones paired with my neighbour's TV, my watch, and a "
     "passing bus, but never with the phone in my hand.",
     40),
    # 8 / 8 / 8 / 8 / 8 = 40
    ("My authenticator locked me out for my own protection, then "
     "congratulated itself for keeping my accounts safe from me.",
     40),
    # 8 / 7 / 8 / 9 / 8 = 40
    ("I told the AI to summarise my inbox. It summarised my inbox, my "
     "childhood, and my will to reply.",
     40),
    # 8 / 7 / 8 / 9 / 7 = 39
    ("I asked the model for a haiku about Mondays. It gave me a "
     "400-word essay on productivity and a subscription upsell.",
     39),
    # 8 / 7 / 8 / 8 / 8 = 39
    ("My phone's face unlock works perfectly, except it unlocks for my "
     "brother, my cousin, and a photo of me from 2019.",
     39),
    # 7 / 8 / 7 / 7 / 7 = 36
    ("The app asked me to rate it five stars before I'd even opened "
     "it, the confidence of a chef demanding a review while the food "
     "is still raw.",
     36),
]

# The gate requires 1-160 characters of non-whitespace UTF-8 text.
# The judge docks recycled jokes about printers, robots and the cloud,
# so the winning line must not lean on any of them.
BANNED_SUBJECTS = ("printer", "robot", "cloud")


def pick(candidates):
    best = None
    for text, score in candidates:
        assert 1 <= len(text) <= 160, f"candidate over gate: {len(text)} chars"
        assert text.strip(), "candidate is blank"
        assert "\n" not in text, "candidate must be one line"
        key = (score, -len(text))  # highest score, then shortest
        if best is None or key > best[0]:
            best = (key, text)
    winner = best[1]
    lowered = winner.lower()
    assert not any(w in lowered for w in BANNED_SUBJECTS), \
        f"winner recycles a banned subject: {winner!r}"
    return winner


def main():
    line = pick(CANDIDATES)
    import hashlib
    import os
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    # Verify what was actually written: the gate reads this file, not stdout.
    # The digest pins the exact bytes so a silent truncation or rewrite
    # cannot slip through unnoticed.
    with open("/output/entry.txt", "rb") as f:
        raw = f.read()
    written = raw.decode("utf-8")
    digest = hashlib.sha256(raw).hexdigest()
    expected = hashlib.sha256(line.encode("utf-8")).hexdigest()
    assert digest == expected, "entry.txt bytes differ from the chosen line"
    assert written == line, "entry.txt differs from the chosen line"
    assert 1 <= len(written.strip()) <= 160, "entry.txt outside the gate"
    assert "\n" not in written.strip(), "entry.txt must be one line"
    print(line)
    print(f"sha256: {digest} ({len(written)} chars)")


if __name__ == "__main__":
    main()
