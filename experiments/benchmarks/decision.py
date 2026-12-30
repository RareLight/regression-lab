"""Frozen Stage 34D hypothesis for two measured strata, never a runtime hook."""


def choose(start, repair, *, work=False, established=True, interacts=False,
           protected=True, remaining=2):
    """Use only charged probe results. Lower is better in each stratum.

    For error counts the target is zero. For work, require a 5% total saving
    and at most a 10% increase in either group. Reserve confirmation first.
    The caller must still check every finalist against the original.
    """
    if not established:
        return 'abstain'
    if sum(start) == 0:
        return 'stop'
    if repair is None:
        return 'probe' if remaining > 0 else 'defer'
    if work:
        protected = protected and all(10 * x <= 11 * y for x, y in zip(repair, start))
        target = 100 * sum(repair) <= 95 * sum(start)
    else:
        target = sum(repair) == 0
    if protected and target:
        return 'direct'
    if remaining <= 0:
        return 'defer'
    left, right = (x - y for x, y in zip(repair, start))
    if interacts and protected and remaining >= 2 and left * right < 0:
        return 'retain'
    return 'local'
