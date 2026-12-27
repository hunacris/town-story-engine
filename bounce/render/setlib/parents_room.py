"""parents_room: the same room as sleep_room (bed, closet, door in the same places) in the parents' colours."""
from setlib import sleep_room as R


def build(rng, lk):
    R.build(rng, lk, dict(pre="pr", wall="#e8a38f", low="#c97b6b", cover="#6a5bd8", cover2="#cfc8ff", frame="#5a3a28", rug="#cfe3ff", rug2="#9cc1f5", closet="#e8d8ff"))
