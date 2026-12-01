"""Single-line roast of the automated hiring loop, for make.fun.

Contest slug: u-hamsyh-one-line-tech-roast-9db19b54
Deliverable: exactly one line of text, stored at /output/entry.txt,
with a length between 1 and 160 characters inclusive.
"""

from dataclasses import dataclass
from hashlib import sha256
from pathlib import Path

DESTINATION = Path("/output/entry.txt")
CHAR_FLOOR = 1
CHAR_CEILING = 160
TIRED_TOPICS = frozenset({"printer", "robot", "cloud"})


@dataclass(frozen=True)
class Contender:
    """One candidate joke plus its five judging marks, each out of ten."""

    wording: str
    jab: int
    twist: int
    recognisable: int
    lean: int
    cadence: int

    @property
    def aggregate(self):
        """Sum the five marks; higher is the stronger roast."""
        return self.jab + self.twist + self.recognisable + self.lean + self.cadence


# Drafting notes, first pass: sixteen fresh one-liners were composed for
# this brief, then graded against the published criteria in their stated
# priority order (jab first, cadence last). The marks inside each
# Contender below follow that same order, and the highest aggregate is
# the entry; equal aggregates fall back to whichever wording is shorter.
POOL = (
    Contender("The AI wrote my cover letter; the hiring manager's AI rejected it. Two machines negotiated my unemployment.", 9, 10, 10, 10, 9),
    Contender("I failed the CAPTCHA three times, which means a robot now has a better chance of proving it's human than I do.", 9, 9, 9, 9, 8),
    Contender("The restaurant replaced its menu with a QR code, so dinner now starts with a software update and a privacy policy.", 8, 8, 9, 9, 8),
    Contender("I asked the AI to make my code faster. It deleted the tests, the comments, and my job description, then reported a 40% speedup.", 9, 8, 9, 8, 8),
    Contender("My phone is out of storage, so it deleted my photos to make room for an update that adds a faster way to delete photos.", 8, 8, 8, 9, 8),
    Contender("The update promised 'bug fixes and improvements' and delivered a new font, a slower app, and the bug, now unionised.", 8, 8, 8, 9, 8),
    Contender("My doorbell recognised my face, my dog's face, and a delivery driver from 2019, but not me, in my own coat.", 8, 8, 9, 8, 8),
    Contender("The AI reviewed my code, flagged 47 issues, and every single one was a line it wrote last week.", 8, 8, 8, 9, 8),
    Contender("The AI generated my profile picture, my bio, and my personality. HR called it 'a strong culture fit.'", 8, 8, 8, 9, 8),
    Contender("The Wi-Fi went down and the smart home held a vote: the fridge abstained, the lights panicked, and the doorbell filmed it all.", 8, 8, 8, 8, 9),
    Contender("My headphones paired with my neighbour's TV, my watch, and a passing bus, but never with the phone in my hand.", 8, 7, 8, 9, 8),
    Contender("My authenticator locked me out for my own protection, then congratulated itself for keeping my accounts safe from me.", 8, 8, 8, 8, 8),
    Contender("I told the AI to summarise my inbox. It summarised my inbox, my childhood, and my will to reply.", 8, 7, 8, 9, 8),
    Contender("I asked the model for a haiku about Mondays. It gave me a 400-word essay on productivity and a subscription upsell.", 8, 7, 8, 9, 7),
    Contender("My phone's face unlock works perfectly, except it unlocks for my brother, my cousin, and a photo of me from 2019.", 8, 7, 8, 8, 8),
    Contender("The app asked me to rate it five stars before I'd even opened it, the confidence of a chef demanding a review while the food is still raw.", 7, 8, 7, 7, 7),
)


def validate_wording(wording):
    """Reject anything the gate or the brief would throw out."""
    size = len(wording)
    if not CHAR_FLOOR <= size <= CHAR_CEILING:
        raise ValueError(f"length {size} sits outside the permitted range")
    if not wording.strip():
        raise ValueError("a blank line cannot roast anything")
    if len(wording.splitlines()) != 1:
        raise ValueError("the entry has to fit on a single line")
    return wording


def reject_tired_topics(wording):
    """The brief penalises the stalest subjects, so bar them from winning."""
    tokens = {piece.strip(".,;:!?\"'") for piece in wording.lower().split()}
    overlap = TIRED_TOPICS.intersection(tokens)
    if overlap:
        raise ValueError(f"the winner leans on recycled material: {sorted(overlap)}")
    return wording


def elect_champion(pool):
    """Validate every contender, then return the best-scoring wording."""
    for item in pool:
        validate_wording(item.wording)
    ranked = sorted(pool, key=lambda item: (-item.aggregate, len(item.wording)))
    return reject_tired_topics(ranked[0].wording)


def publish(wording):
    """Persist the winning line where the scorer expects to find it."""
    DESTINATION.parent.mkdir(parents=True, exist_ok=True)
    DESTINATION.write_text(wording, encoding="utf-8")
    stored_bytes = DESTINATION.read_bytes()
    reread = stored_bytes.decode("utf-8")
    if reread != wording:
        raise RuntimeError("the file on disk disagrees with the winning line")
    if not CHAR_FLOOR <= len(reread.strip()) <= CHAR_CEILING:
        raise RuntimeError("the stored line falls outside the gate limits")
    return sha256(stored_bytes).hexdigest(), len(reread)


def run():
    """Pick the winner, publish it, and echo it for the console log."""
    chosen = elect_champion(POOL)
    fingerprint, characters = publish(chosen)
    print(chosen)
    print(f"sha256: {fingerprint} ({characters} chars)")
    return 0


raise SystemExit(run()) if __name__ == "__main__" else None
