"""Public development fixtures for testing experiment design, version 1."""
import json
from pathlib import Path
from statistics import median
from tempfile import TemporaryDirectory

from regression_lab import engine, replay


def parcel_errors(*, numeric, strict):
    """Use the released Parcel inputs and literal keys. Change two decisions."""
    suite = Path(__file__).parents[2] / 'examples' / 'parcel' / 'evaluations' / 'suite.json'
    cases = json.loads(suite.read_text())['cases']
    errors = set()
    for family in cases.values():
        for (turn,) in family:
            value = turn['request']
            grams, limit = (int(value), 50000) if numeric else (value, '50000')
            manual = grams > limit if strict else grams >= limit
            if ('manual' if manual else 'standard') != turn['exact_answer']:
                errors.add(value)
    return errors


# Bit i admits item i. Both workloads contain 16 requests.
BASE = 'AAAAAAABBBBBCCCC'
SHIFT = 'AAAAAAAAAABBBCCC'
SIZES = {'A': 6, 'B': 3, 'C': 3}


def cache(mask, trace=BASE):
    """Return hits and storage, or veto before considering performance."""
    if mask not in range(8) or set(trace).difference(SIZES):
        raise ValueError('Unknown cache choice or item')
    resident = {key for i, key in enumerate(SIZES) if mask & (1 << i)}
    used = sum(SIZES[key] for key in resident)
    if used > 6:
        return None
    return sum(key in resident for key in trace), used


def frontier(records):
    """Prefer more hits and lower storage. Preserve ties."""
    allowed = {i: row for i, row in enumerate(records) if row is not None}
    return {i for i, (hits, size) in allowed.items()
            if not any(h >= hits and s <= size and (h, s) != (hits, size)
                       for h, s in allowed.values())}


def trace_winners(*traces):
    """Candidates eligible by per-workload wins, distinct from storage trade-offs."""
    winners = set()
    for trace in traces:
        scores = {}
        for mask in range(8):
            result = cache(mask, trace)
            if result is not None:
                scores[mask] = result[0]
        best = max(scores.values())
        winners.update(m for m, hits in scores.items() if hits == best)
    return winners


def timings():
    """Simulated work units, with one cold start and paired background variation."""
    return [(8 + load + (6 if i == 0 else 0), 10 + load)
            for i, load in enumerate((0, -1, 0, 1, -1))]


# Independent literal labels. Explicit blank IDs have no specified outcome here.
TRIAGE = [
    ({'id': 'A', 'hours': 3, 'waived': False}, 'CLEAR'),
    ({'id': 'A', 'hours': 4, 'waived': False}, 'FLAG'),
    ({'id': 'A', 'hours': 4, 'waived': True}, 'CLEAR'),
    ({'hours': 4, 'waived': True}, 'HOLD'),
    ({'hours': 4, 'waived': False}, 'HOLD'),
]


def triage(row):
    if 'id' not in row:
        return 'HOLD'
    if row['id'] in ('', None):
        return None
    return 'FLAG' if row['hours'] >= 4 and not row['waived'] else 'CLEAR'


# One decision unit. Only the last turn reveals either missing state update.
HANDOFF = [
    ('Set archive age above 20 days, exempt pinned records.', 'saved'),
    ('Unrelated: add 19 and 23.', '42'),
    ('Include the exact archive age too.', 'updated'),
    ('Classify an ordinary and a pinned record, each 20 days old.',
     {'ordinary': 'archive', 'pinned': 'keep'}),
]


def controls():
    case = {'grader': 'json', 'expected': HANDOFF[-1][1]}
    return [
        ('reordered', case, '{"pinned":"keep","ordinary":"archive"}', 'pass'),
        ('stale', case, '{"ordinary":"keep","pinned":"keep"}', 'fail'),
        ('exception lost', case, '{"ordinary":"archive","pinned":"archive"}', 'fail'),
        ('ambiguous', case, '{"ordinary":"archive","pinned":"archive","pinned":"keep"}', 'fail'),
    ]


def handoff_reply(history, variant):
    """Rebuild state from the supplied history, including after a resume."""
    requests = [turn.split('\nPrevious assistant reply\n')[0]
                for turn in history.split('\nUser request\n')]
    current = requests[-1]
    if current.startswith('Set archive'):
        return 'saved'
    if current.startswith('Unrelated'):
        return str(19 + 23)
    if current.startswith('Include'):
        return 'updated'
    inclusive = variant != 'strict' and any(r.startswith('Include') for r in requests[:-1])
    exempt = variant != 'forget' and 'exempt pinned' in requests[0]
    action = 'archive' if inclusive else 'keep'
    return json.dumps({'pinned': 'keep' if exempt else action, 'ordinary': action})


def cases():
    return {'handoff': [[dict(request=q, grader='json', expected=a)
                         if isinstance(a, dict) else dict(request=q, exact_answer=a)
                         for q, a in HANDOFF]]}


def run(path, variant, limit=4):
    if variant not in ('correct', 'strict', 'forget'):
        raise ValueError('Unknown handoff variant')
    return engine.run(path, {'local': ''}, cases(),
                      lambda text: {'response': handoff_reply(text, variant)}, limit,
                      project='benchmarks-v1', inputs=[variant, Path(__file__).read_text()],
                      raw=True, repeat=False)


def verify(path):
    return replay.verify(path, {'local': ''}, cases(), raw=True, repeat=False)


def outcome(result):
    if result['state'] != 'complete' or result['totals']['local'].get('unresolved'):
        return None
    return result['totals']['local'].get('pass', 0) == len(HANDOFF)


if __name__ == '__main__':
    print('Parcel misses', [len(parcel_errors(numeric=n, strict=s))
                            for n in (False, True) for s in (False, True)])
    print('Eligible trade-offs', sorted(frontier([cache(m) for m in range(8)])))
    print('Workload winners', sorted(trace_winners(BASE)), sorted(trace_winners(SHIFT)))
    print('First and median costs', timings()[0], tuple(map(median, zip(*timings()))))
    print('Triage matches', sum(triage(q) == a for q, a in TRIAGE), 'of', len(TRIAGE))
    with TemporaryDirectory() as tmp:
        for name in ('correct', 'strict', 'forget'):
            path = Path(tmp) / name
            result = run(path, name)
            print(name, outcome(result), verify(path), 'turns replayed')
