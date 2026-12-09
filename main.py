import os
import sys

# 64-Maze Blitz: fastest Python solver.
# Bidirectional BFS over a flat bytearray grid padded with walls.
# Layer by layer, always expanding the smaller frontier (so a maze whose
# start is boxed in a small pocket costs almost nothing, while open grids
# meet in the middle at roughly half the work of a one-sided BFS).
# Correctness: every meeting is a real S-E path, so best is an upper bound
# on the answer; any path not yet found is at least (S-frontier depth +
# E-frontier depth) long, so once the frontier depths sum to >= best, best
# is the shortest path. A side that runs dry with no meeting means -1
# (or best, which is then already exact).
# Reads /input/<id>.in, writes /output/<id>.out. Falls back to stdin/stdout
# only when /input does not exist (local sample check).

WALL = 35  # ord('#')

def solve_one(grid, w, s, e):
    # One distance array, sign-encoded: >0 is the S-side distance + 1,
    # <0 is -(E-side distance + 1), 0 unvisited. One list means one index
    # per neighbour check instead of two, and half the allocation.
    n = len(grid)
    dist = [0] * n
    dist[s] = 1
    dist[e] = -1
    cur_s = [s]
    cur_e = [e]
    dep_s = 0
    dep_e = 0
    best = -1
    g = grid
    wall = WALL  # local bind: avoids a module-global lookup in the hot loop
    while cur_s and cur_e:
        if len(cur_s) <= len(cur_e):
            nxt = []
            ap = nxt.append
            du = dep_s + 1
            val = du + 1
            for u in cur_s:
                v = u - 1
                if g[v] != wall:
                    d = dist[v]
                    if d < 0:
                        c = du - d - 1
                        if best < 0 or c < best:
                            best = c
                    elif d == 0:
                        dist[v] = val
                        ap(v)
                v = u + 1
                if g[v] != wall:
                    d = dist[v]
                    if d < 0:
                        c = du - d - 1
                        if best < 0 or c < best:
                            best = c
                    elif d == 0:
                        dist[v] = val
                        ap(v)
                v = u - w
                if g[v] != wall:
                    d = dist[v]
                    if d < 0:
                        c = du - d - 1
                        if best < 0 or c < best:
                            best = c
                    elif d == 0:
                        dist[v] = val
                        ap(v)
                v = u + w
                if g[v] != wall:
                    d = dist[v]
                    if d < 0:
                        c = du - d - 1
                        if best < 0 or c < best:
                            best = c
                    elif d == 0:
                        dist[v] = val
                        ap(v)
            cur_s = nxt
            dep_s += 1
            if best >= 0 and dep_s + dep_e >= best:
                return best
        else:
            nxt = []
            ap = nxt.append
            du = dep_e + 1
            val = -du - 1
            for u in cur_e:
                v = u - 1
                if g[v] != wall:
                    d = dist[v]
                    if d > 0:
                        c = du + d - 1
                        if best < 0 or c < best:
                            best = c
                    elif d == 0:
                        dist[v] = val
                        ap(v)
                v = u + 1
                if g[v] != wall:
                    d = dist[v]
                    if d > 0:
                        c = du + d - 1
                        if best < 0 or c < best:
                            best = c
                    elif d == 0:
                        dist[v] = val
                        ap(v)
                v = u - w
                if g[v] != wall:
                    d = dist[v]
                    if d > 0:
                        c = du + d - 1
                        if best < 0 or c < best:
                            best = c
                    elif d == 0:
                        dist[v] = val
                        ap(v)
                v = u + w
                if g[v] != wall:
                    d = dist[v]
                    if d > 0:
                        c = du + d - 1
                        if best < 0 or c < best:
                            best = c
                    elif d == 0:
                        dist[v] = val
                        ap(v)
            cur_e = nxt
            dep_e += 1
            if best >= 0 and dep_s + dep_e >= best:
                return best
    return best

def solve(data):
    toks = data.split()
    t = int(toks[0])
    i = 1
    out = []
    for _ in range(t):
        r = int(toks[i])
        c = int(toks[i + 1])
        i += 2
        w = c + 2
        grid = bytearray(b'#' * ((r + 2) * w))
        s = -1
        e = -1
        for rr in range(r):
            row = toks[i]
            i += 1
            base = (rr + 1) * w + 1
            grid[base:base + c] = row
            j = row.find(b'S')
            if j >= 0:
                s = base + j
            j = row.find(b'E')
            if j >= 0:
                e = base + j
        out.append(str(solve_one(grid, w, s, e)))
    return ('\n'.join(out) + '\n').encode()

def main():
    # The harness mounts the case at /input and /output in its sandbox; its
    # process driver passes the same mounts as MAKEFUN_INPUT_DIR /
    # MAKEFUN_OUTPUT_DIR instead, so honour those when set.
    in_dir = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    out_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    if os.path.isdir(in_dir):
        names = [n for n in os.listdir(in_dir) if n.endswith('.in')]
        names.sort()
        name = names[0]
        with open(os.path.join(in_dir, name), 'rb') as f:
            data = f.read()
        res = solve(data)
        os.makedirs(out_dir, exist_ok=True)
        out_path = os.path.join(out_dir, name[:-3] + '.out')
        with open(out_path, 'wb') as f:
            f.write(res)
        os.chmod(out_path, 0o644)
    else:
        sys.stdout.buffer.write(solve(sys.stdin.buffer.read()))

if __name__ == '__main__':
    main()
