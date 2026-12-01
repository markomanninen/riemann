"""The holds of Part 3, moments at which the narration waits while the picture goes on.

A hold lies in a pause of the narrator, between two sentences. The picture gets the seconds of the
hold to show something that takes longer to read than the narrator leaves. The scenes, the join of
the clips and the mix all read this table, so a hold moves everything after it by its length.
"""
# moment of the cut narration at which the hold begins -> its length in seconds
HOLDS = {564.6: 4.0}  # station 4, the four conditions that the station tells, each with a few words


def held(a, b):
    """The seconds of the holds that begin at or after the moment a and before the moment b."""
    return sum(d for h, d in HOLDS.items() if a - 1e-6 <= h < b - 1e-6)
