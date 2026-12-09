import sys

U, D, L, R = (-1, 0), (1, 0), (0, -1), (0, 1)
TRACE_SHAPES = {
    "|": {U, D},
    "-": {L, R},
    "F": {D, R},
    "7": {D, L},
    "L": {U, R},
    "J": {U, L},
}
TRACE_COSTS = {
    "|":  2,
    "-":  3,
    "F":  5,
    "7":  7,
    "L": 11,
    "J": 13,
}
TRACE_SHAPE_COSTS = {
    frozenset(TRACE_SHAPES[ch]): TRACE_COSTS[ch]
        for ch in TRACE_SHAPES.keys()
}

with open("input.txt") as file:
    data = file.read()
board = {
    (r, c): ch
        for r, ln in enumerate(data.strip().split("\n"))
        for c, ch in enumerate(ln)
        if ch != "#"
}

# Construct the graph.
nbrs = {
    (r, c): [ q for dr, dc in [U, D, L, R] if (q := (r + dr, c + dc)) in board ]
        for (r, c) in board
}
edge = lambda p, q: (min(p, q), max(p, q))
edges = {
    edge(p, q) for p in board for q in nbrs[p]
}

# Essentially, we are searching for a Hamiltonian cycle in this graph (subject to various
# limitations). We'll keep track of which edges definitely are or are not part of this cycle using
# `H_edges`, and, for efficiency, we'll also track the endpoints of "partial paths" in `H_jump`.
H_edges = {}
H_size  = 0
H_jump  = {}

part2 = False

def deduce_from(deductions):
    global H_size
    get  = lambda e: H_edges.get(e)
    jump = lambda p: H_jump.get(p, p)

    def check(p):
        edges = [
            edge(p, q) for q in nbrs[p]
        ]

        # Determine if the used and available edges are consistent, and, if any available edges of p
        # are necessarily forced as a result.
        used      = sum(get(e) is True for e in edges)
        available = [ e for e in edges if get(e) is None ]
        assert used <= 2 and used + len(available) >= 2, "Too many or not enough edges."
        if available and used == 2:
            return [ (e, False) for e in available ] # all available must be unused
        elif available and used + len(available) == 2:
            return [ (e, True ) for e in available ] # all available must be used
        else:
            return []

    queue = list(deductions)
    while queue:
        e, v = queue.pop()
        if get(e) is not None:
            assert get(e) == v, "Edge is both used and unused."
            continue

        p, q = e
        if v:
            # Adding pq joins the path ending at p with the path ending at q. In Part 2, this is
            # only valid if this does not create a premature loop.
            a, b = jump(p), jump(q)
            if a == q:
                if part2:
                    assert H_size + 1 == len(board), "Loop closed early."
            else:
                H_jump[a], H_jump[b] = b, a
                if part2 and edge(a, b) != e and edge(a, b) in edges and H_size + 2 != len(board):
                    queue.append((edge(a, b), False))

        H_edges[e] = v
        H_size     = H_size + v
        for p in e:
            queue.extend(check(p))

def cost():
    # The shape of a cell is only determined if all its edges are.
    dirs = {
        (r, c): { (qr - r, qc - c) for qr, qc in nbrs[r, c] if H_edges[edge((r, c), (qr, qc))] }
            for (r, c) in board
            if all(edge((r, c), q) in H_edges for q in nbrs[r, c])
    }
    return sum(
        (1 + r + 1000*c) * TRACE_SHAPE_COSTS[frozenset(d)]
            for (r, c), d in dirs.items()
    )

givens = []
for (r, c), ch in board.items():
    if ch in TRACE_SHAPES:
        assert all((r + dr, c + dc) in board for dr, dc in TRACE_SHAPES[ch])
        givens.extend(
            (edge((r, c), (qr, qc)), (qr - r, qc - c) in TRACE_SHAPES[ch])
                for qr, qc in nbrs[r, c]
        )
    elif len(nbrs[r, c]) == 2:
        givens.extend(
            (edge((r, c), q), True) for q in nbrs[r, c]
        )

deduce_from(givens)
print("Part 1:", cost())

# Any two path ends which are already adjacent can't be joined (unless that would finish the cycle).
part2 = True
deduce_from([
    (edge(p, q), False)
        for p, q in H_jump.items()
        if edge(p, q) in edges and edge(p, q) not in H_edges and H_size + 1 != len(board)
])
assert len(H_edges) == len(edges), "Naive algorithm failed!"

print("Part 2:", cost())