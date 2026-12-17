"""Fastest maze shortest-path solver.

Bidirectional breadth-first search, one whole level at a time, always
expanding the smaller frontier (alternating on ties).  Each maze is
copied into a bytearray padded with a one-cell wall border, so the four
neighbours of a cell are plain index offsets with no bounds checks.
Cell states: 0 = open, 1 = wall, 2 = reached from S, 3 = reached
from E.  A parallel list holds the distance of every reached cell,
which makes the meeting point of the two searches exact: the search
stops once the best meeting found is no longer than any meeting the
two current frontiers could still produce.  Wall-free grids and
adjacent S/E are answered directly with the Manhattan distance.
"""

import os
import sys

# '#' -> 1 (wall); '.', 'S', 'E' -> 0 (open).  Other bytes never occur.
_TABLE = bytes(1 if i == 35 else 0 for i in range(256))


def solve(block):
    """Shortest S->E move count for one maze block (rows joined by LF)."""
    nl = block.find(b"\n")
    cols = len(block) if nl < 0 else nl
    flat = block.replace(b"\n", b"")
    rows = len(flat) // cols
    s_idx = flat.find(83)  # 'S'
    e_idx = flat.find(69)  # 'E'
    sr, sc = divmod(s_idx, cols)
    er, ec = divmod(e_idx, cols)
    manhattan = abs(sr - er) + abs(sc - ec)
    if manhattan == 1:
        return 1
    cells = flat.translate(_TABLE)
    if not cells.count(1):
        # No walls at all: a monotone row/column walk is shortest.
        return manhattan

    width = cols + 2
    state = bytearray(b"\x01") * ((rows + 2) * width)
    pos = width + 1
    src = 0
    for _ in range(rows):
        state[pos:pos + cols] = cells[src:src + cols]
        pos += width
        src += cols

    start = (sr + 1) * width + sc + 1
    goal = (er + 1) * width + ec + 1
    state[start] = 2
    state[goal] = 3
    dist = [0] * len(state)
    front_a = [start]
    front_b = [goal]
    depth_a = 0
    depth_b = 0
    best = -1
    w = width
    st = state
    di = dist

    while front_a and front_b:
        if len(front_a) < len(front_b) or (
            len(front_a) == len(front_b) and depth_a <= depth_b
        ):
            frontier, own, other, depth = front_a, 2, 3, depth_a
            expand_a = True
        else:
            frontier, own, other, depth = front_b, 3, 2, depth_b
            expand_a = False
        # Expand a batch of levels while the frontier stays small
        # (corridors, perfect mazes): meeting candidates stay exact
        # because every reached cell's distance is stored, so checking
        # the stopping rule only between batches cannot overshoot the
        # answer, it can only explore a few levels past the meeting.
        budget = 256
        while frontier:
            nd = depth + 1
            nxt = []
            append = nxt.append
            for cell in frontier:
                nb = cell - w
                v = st[nb]
                if not v:
                    st[nb] = own
                    di[nb] = nd
                    append(nb)
                elif v == other:
                    cand = nd + di[nb]
                    if best < 0 or cand < best:
                        best = cand
                nb = cell + w
                v = st[nb]
                if not v:
                    st[nb] = own
                    di[nb] = nd
                    append(nb)
                elif v == other:
                    cand = nd + di[nb]
                    if best < 0 or cand < best:
                        best = cand
                nb = cell - 1
                v = st[nb]
                if not v:
                    st[nb] = own
                    di[nb] = nd
                    append(nb)
                elif v == other:
                    cand = nd + di[nb]
                    if best < 0 or cand < best:
                        best = cand
                nb = cell + 1
                v = st[nb]
                if not v:
                    st[nb] = own
                    di[nb] = nd
                    append(nb)
                elif v == other:
                    cand = nd + di[nb]
                    if best < 0 or cand < best:
                        best = cand
            budget -= len(frontier)
            frontier = nxt
            depth = nd
            if budget <= 0:
                break
        if expand_a:
            front_a = frontier
            depth_a = depth
        else:
            front_b = frontier
            depth_b = depth
        # Any still-undiscovered meeting joins the two current
        # frontiers, so it costs at least depth_a + depth_b + 1.
        if 0 <= best <= depth_a + depth_b + 1:
            return best
    return best


def main():
    in_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        names = [n for n in os.listdir(in_dir) if n.endswith(".in")]
    except OSError:
        names = []
    if names:
        name = names[0]
        with open(os.path.join(in_dir, name), "rb") as fh:
            data = fh.read()
    else:
        name = "stdin.in"
        data = sys.stdin.buffer.read()
    answers = []
    for block in data.strip(b"\n").split(b"\n\n"):
        if block:
            answers.append(str(solve(block)))
    text = "\n".join(answers) + "\n"
    if names:
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, name[:-3] + ".out")
        with open(out_path, "w") as fh:
            fh.write(text)
    else:
        sys.stdout.write(text)


if __name__ == "__main__":
    main()
