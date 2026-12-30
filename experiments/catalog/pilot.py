"""Bounded synthetic search experiment. No network, generated code or real data."""
from bisect import bisect_right
from collections import Counter, defaultdict
import json
from pathlib import Path
import random
from statistics import median, quantiles
from tempfile import TemporaryDirectory
from time import perf_counter_ns
import tracemalloc

from regression_lab import engine, replay

POLICIES = ('random', 'local', 'population')


def reference(rows, query):
    if not isinstance(query, str) or not query.isascii() or not query.strip():
        return []
    return [i for i, row in enumerate(rows)
            if any(term.strip().casefold() == query.strip().casefold() for term in row)]


def check(rows, queries, find):
    for query in queries:
        if find(query) != reference(rows, query):
            raise AssertionError(query)


def bucket(word):
    return bisect_right('afkpu', word[0])


def normalize(query):
    return query.strip().lower() if isinstance(query, str) and query.isascii() else ''


class Catalog:
    def __init__(self, rows, mask):
        self.mask = mask
        self.rows = [{normalize(x) for x in row} for row in rows]
        self.index = defaultdict(list)
        for i, terms in enumerate(self.rows):
            for word in terms:
                if mask & (1 << bucket(word)):
                    self.index[word].append(i)

    def find(self, query):
        word = normalize(query)
        if not word:
            return []
        if self.mask & (1 << bucket(word)):
            return list(self.index.get(word, ()))
        return [i for i, terms in enumerate(self.rows) if word in terms]


def workload(seed, fresh=False):
    rng = random.Random(seed)
    names = ('Amber', 'Fern', 'Kite', 'Pear', 'Wave') if not fresh else (
        'Cedar', 'Grove', 'Moss', 'River', 'Vale')
    def term():
        return rng.choice(names) + str(rng.randrange(60))
    rows = [(term(), term(), rng.choice(names), str(rng.randrange(1990, 2010) + 25 * fresh))
            for _ in range(400)]
    weights = (1, 2, 6, 1) if fresh else (5, 2, 1, 2)
    queries = [rng.choice(rows)[j] for j in rng.choices(range(4), weights, k=120)]
    queries.extend(['', None, 'missing', '  '+rows[0][0].upper()+' '])
    return rows, queries


def costs(rows, queries):
    # Bucket costs and demand come only from the given workload.
    sizes = Counter(bucket(term) for row in rows for term in set(map(normalize, row)))
    hits = Counter(bucket(normalize(q)) for q in queries if normalize(q))
    limit = sum(sizes.values()) // 2

    def score(mask):
        used = sum(sizes[i] for i in range(6) if mask & (1 << i))
        work = sum(hits[i] for i in range(6) if not mask & (1 << i))
        return used > limit, work * len(rows) / len(queries), used, mask

    greedy = 0
    for i in sorted(sizes, key=lambda i: (-hits[i] / sizes[i], i)):
        candidate = greedy | (1 << i)
        if not score(candidate)[0]:
            greedy = candidate
    return score, greedy


def search(policy, score, seed):
    rng = random.Random(seed)
    seen = {0: score(0)}
    while len(seen) < 12:
        ranked = sorted(seen, key=seen.get)
        # Draw only unseen masks. Fall back to uniform exploration if stuck.
        options = []
        if policy == 'local':
            options = [ranked[0] ^ (1 << i) for i in range(6)]
        elif policy == 'population' and len(seen) >= 4:
            parents = [m for m in ranked if not seen[m][0]][:4]
            if len(parents) >= 2:
                left, right = rng.sample(parents, 2)
                take = rng.randrange(64)
                child = (left & take) | (right & ~take)
                options = [child ^ (1 << i) for i in range(6)]
        remaining = [m for m in options if m not in seen]
        mask = rng.choice(remaining or [m for m in range(64) if m not in seen])
        seen[mask] = score(mask)
    return list(seen)


def verify(rows, queries, masks):
    # Reuse the released runner for correctness. Each offline revision has its own run.
    cases = {'catalog': [[dict(request=json.dumps(q), grader='json', expected=reference(rows, q))]
                         for q in queries]}
    arms = {'local': ''}
    with TemporaryDirectory() as tmp:
        for mask in sorted(set(masks)):
            catalog = Catalog(rows, mask)
            dest = Path(tmp) / str(mask)
            def reply(request):
                return {'response': json.dumps(catalog.find(json.loads(request)))}
            result = engine.run(dest, arms, cases, reply, len(queries), raw=True,
                                inputs=[rows, mask, Path(__file__).read_text()], repeat=False)
            if (result['totals']['local'].get('pass') != len(queries) or
                    replay.verify(dest, arms, cases, raw=True, repeat=False) != len(queries)):
                raise AssertionError(mask)


def benchmark(rows, queries, masks):
    order = sorted(set(masks))
    timings = {m: [] for m in order}
    builds = {m: [] for m in order}
    for block in range(7):
        random.Random(block).shuffle(order)
        for m in order:
            start = perf_counter_ns()
            c = Catalog(rows, m)
            builds[m].append(perf_counter_ns() - start)
            for q in queries:
                c.find(q)
            for q in queries:
                start = perf_counter_ns()
                c.find(q)
                timings[m].append(perf_counter_ns() - start)
            del c
    for m in sorted(order):
        tracemalloc.start()
        c = Catalog(rows, m)
        peak = tracemalloc.get_traced_memory()[1]
        tracemalloc.stop()
        del c
        print(m, 'build us, peak bytes, query p50/p95 ns', median(builds[m])/1000,
              peak, median(timings[m]), quantiles(timings[m], n=20)[-1])


def main():
    rows, queries = workload(81)
    score, greedy = costs(rows, queries)
    for m in range(64):
        check(rows, queries, Catalog(rows, m).find)
    finalists = {'scan': 0, 'years': 1, 'greedy': greedy}
    winners = {}
    for policy in POLICIES:
        choices = [min(search(policy, score, seed), key=score) for seed in range(30)]
        counts = Counter(choices)
        finalists[policy] = min(counts, key=lambda m: (-counts[m], score(m)))
        winners[policy] = choices
    best = min(range(64), key=score)
    print('development optimum', score(best), 'frozen', finalists, flush=True)
    for policy, choices in winners.items():
        print(policy, 'exact optimum count, median extra rows',
              choices.count(best), median(score(m)[1] - score(best)[1] for m in choices))
    for name, data in [('development', (rows, queries)), ('fresh', workload(121, True))]:
        score, _ = costs(*data)
        print(name, 'over limit, scans, postings, mask', sorted({score(m) for m in finalists.values()}))
        verify(*data, finalists.values())
        benchmark(*data, [m for m in finalists.values() if not score(m)[0]])


if __name__ == '__main__':
    main()
