from itertools import combinations


def transformed_count(n, edges):
    adj = [set() for _ in range(n)]
    for u, v in edges:
        adj[u].add(v)
        adj[v].add(u)
    total = 0
    for u in range(n):
        dist = {u: 0}
        queue = [u]
        for x in queue:
            for y in adj[x]:
                if y not in dist:
                    dist[y] = dist[x] + 1
                    queue.append(y)
        if len(dist) != n:
            return None
        total += sum(dist[v] >= min(len(adj[u]), len(adj[v]))
                     for v in range(u + 1, n))
    return total


def enumerate_order(n):
    pairs = list(combinations(range(n), 2))
    counts = {}
    connected = 0
    for mask in range(1 << len(pairs)):
        edges = [p for i, p in enumerate(pairs) if mask & (1 << i)]
        t = transformed_count(n, edges)
        if t is not None:
            connected += 1
            counts.setdefault(len(edges), set()).add(t)
    violation = any(min(a) < max(b) for k, a in counts.items()
                    for l, b in counts.items() if k < l)
    return connected, violation


if __name__ == '__main__':
    G = [(u, v) for u in (0, 1) for v in (2, 3, 4)]
    H = list(combinations(range(4), 2)) + [(0, 4)]
    assert (len(G), transformed_count(5, G)) == (6, 3)
    assert (len(H), transformed_count(5, H)) == (7, 4)
    print('G: (6, 3); H: (7, 4)')
    for n in range(2, 6):
        count, violation = enumerate_order(n)
        assert violation == (n == 5)
        print(f'n={n}: {count} connected labelled graphs; violation={violation}')
