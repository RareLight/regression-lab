"""Bounded offline comparison of orders for a synthetic regression suite."""
from fractions import Fraction
from itertools import combinations, permutations
from random import Random

COST = dict(zip('ABCDEFG', (3, 2, 4, 5, 4, 2, 3)))
START = ''.join(COST)
LEGAL = tuple(''.join(p) for p in permutations(START) if 'A' in p[:3])
ALLOWED = frozenset(LEGAL)


def elapsed(order, incidents):
    """Sum work through the first failing check, or the full suite on green."""
    if order not in ALLOWED:
        raise ValueError('Missing, repeated or late required check')
    total = 0
    for failures in incidents:
        if not set(failures) <= COST.keys():
            raise ValueError('Unknown check')
        for check in order:
            total += COST[check]
            if check in failures:
                break
    return total


def direct(incidents):
    """Cover as many remaining incidents per unit of work as possible."""
    pending = list(incidents)
    order = ''
    while len(order) < len(START):
        choices = [c for c in START if c not in order]
        if len(order) == 2 and 'A' not in order:
            choices = ['A']
        choice = max(choices, key=lambda c: Fraction(sum(c in f for f in pending), COST[c]))
        order += choice
        pending = [f for f in pending if choice not in f]
    return order


def front(values):
    """Indices of nondominated pairs of costs. Keep the first on a tie."""
    result = []
    seen = set()
    for i, (a, b) in enumerate(values):
        if (a, b) in seen:
            continue
        seen.add((a, b))
        if not any(x <= a and y <= b and (x, y) != (a, b) for x, y in values):
            result.append(i)
    return result


def parent(policy, values, attempts):
    if policy == 'local':
        return min(range(len(values)), key=lambda i: sum(values[i]))
    if policy == 'retain':
        return min(front(values), key=attempts.__getitem__)
    raise ValueError('Unknown parent policy')


def swaps(order):
    for i, j in combinations(range(len(order)), 2):
        changed = list(order)
        changed[i], changed[j] = changed[j], changed[i]
        candidate = ''.join(changed)
        if candidate in ALLOWED:
            yield candidate


def search(policy, seed, evaluate, budget=24):
    """Return (order, two costs, parent index) for each charged evaluation."""
    if policy not in ('random', 'local', 'retain') or not 1 <= budget <= len(LEGAL):
        raise ValueError('Invalid policy or budget')
    rng = Random(seed)
    history, values, attempts = [], [], []
    seen = set()
    for step in range(budget):
        source, order = None, START
        if step:
            choices = []
            if policy != 'random':
                source = parent(policy, values, attempts)
                choices = [p for p in swaps(history[source][0]) if p not in seen]
            if not choices:
                source = None
                choices = [p for p in LEGAL if p not in seen]
            order = rng.choice(choices)
        scores = evaluate(order)
        if source is not None:
            attempts[source] += 1
        history.append((order, scores, source))
        seen.add(order)
        values.append(scores)
        attempts.append(0)
    return history


def finalist(runs):
    order, _, _ = min((row for run in runs for row in run),
                      key=lambda r: (sum(r[1]), max(r[1]), r[0]))
    return order


def cohort(engineered, evaluate, seeds):
    """Run matched isolated trials. Only the scorer sees the incident graphs."""
    policies = ('random', 'local', 'retain')
    runs = {'original': [[(START, evaluate(START), None)]],
            'direct': [[(engineered, evaluate(engineered), None)]],
            **{p: [] for p in policies}}
    for i, seed in enumerate(seeds):
        order = policies[i % 3:] + policies[:i % 3]
        for policy in order[::-1] if i % 2 else order:
            runs[policy].append(search(policy, seed, evaluate))
    return runs


if __name__ == '__main__':
    # Public smoke example only. In the study a separate process provides scores.
    left, right = ['A', 'F'], ['B', 'D']
    trials = cohort(direct(left + right),
                    lambda p: (elapsed(p, left), elapsed(p, right)), range(4))
    for method, histories in trials.items():
        print(method, finalist(histories))
