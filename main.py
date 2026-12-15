import os
import sys
sys.setrecursionlimit(10000)


def mis_size(adj, verts):
    # Maximum independent set size on induced subgraph `verts` (bitmask),
    # adj[v] = neighbour bitmask. Branch and bound with degree<=1 forcing.
    best = 0
    # greedy lower bound: fewest-neighbours-first
    cand = verts
    greedy = 0
    while cand:
        # pick min-degree vertex in cand
        m = cand
        bv = -1
        bd = 99
        while m:
            lsb = m & -m
            v = lsb.bit_length() - 1
            d = (adj[v] & cand).bit_count()
            if d < bd:
                bd = d
                bv = v
                if d <= 1:
                    break
            m ^= lsb
        greedy += 1
        cand &= ~(adj[bv] | (1 << bv))
    best = greedy
    # Early exit: MIS <= |verts| - (any matching). If greedy meets that
    # bound with a greedy maximal matching, it is already optimal.
    used = 0
    matching = 0
    m = verts
    while m:
        lsb = m & -m
        v = lsb.bit_length() - 1
        m ^= lsb
        if (used >> v) & 1:
            continue
        nb = adj[v] & verts & ~used
        if nb:
            used |= lsb | (nb & -nb)
            matching += 1
    if best >= verts.bit_count() - matching:
        return best

    def expand(cand, size):
        nonlocal best
        # forced takes: isolated or leaf vertices
        while True:
            if not cand:
                if size > best:
                    best = size
                return
            if size + cand.bit_count() <= best:
                return
            m = cand
            forced = 0
            bv = -1
            bd = -1
            while m:
                lsb = m & -m
                v = lsb.bit_length() - 1
                d = (adj[v] & cand).bit_count()
                if d <= 1:
                    forced = v
                    break
                if d > bd:
                    bd = d
                    bv = v
                m ^= lsb
            else:
                break
            # take forced vertex v (degree <=1): remove v and its neighbour
            size += 1
            cand &= ~(adj[forced] | (1 << forced))
        # branch on max-degree vertex bv: include it, or exclude it
        expand(cand & ~(adj[bv] | (1 << bv)), size + 1)
        expand(cand & ~(1 << bv), size)

    expand(verts, 0)
    return best


def solve_graph(n, adj):
    # split into connected components over vertices with edges
    seen = 0
    total_cover = 0
    for s in range(n):
        if (seen >> s) & 1 or adj[s] == 0:
            seen |= 1 << s
            continue
        comp = 0
        stack = [s]
        seen |= 1 << s
        while stack:
            v = stack.pop()
            comp |= 1 << v
            nb = adj[v] & ~seen
            while nb:
                lsb = nb & -nb
                u = lsb.bit_length() - 1
                seen |= lsb
                stack.append(u)
                nb ^= lsb
        total_cover += comp.bit_count() - mis_size(adj, comp)
    return total_cover


def main():
    names = os.listdir('/input')
    name = names[0]
    with open('/input/' + name, 'rb') as f:
        data = f.read()
    nums = list(map(int, data.split()))
    it = iter(nums)
    t = next(it)
    out = []
    for _ in range(t):
        n = next(it)
        m = next(it)
        adj = [0] * n
        for _ in range(m):
            u = next(it)
            v = next(it)
            adj[u] |= 1 << v
            adj[v] |= 1 << u
        out.append(str(solve_graph(n, adj)))
    stem = name[:-3] if name.endswith('.in') else name
    with open('/output/' + stem + '.out', 'w') as f:
        f.write('\n'.join(out) + '\n')


if __name__ == '__main__':
    main()
