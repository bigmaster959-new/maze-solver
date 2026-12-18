# Fastest Python 3.13 Maze Shortest-Path Solver.
#
# Approach: bidirectional breadth-first search on a flat, wall-padded grid.
#   * The maze is flattened into one bytearray with a one-cell wall border,
#     so neighbour steps are plain +/-1 and +/-width index arithmetic with
#     no bounds checks and no row-wrap risk in the inner loop.
#   * Two BFS frontiers grow from S and E, always expanding the smaller
#     one; on open mazes this visits roughly the square root of the cells
#     a one-sided BFS would, and on unreachable mazes it still terminates
#     as soon as either side runs out of reachable cells.
#   * Visited marks live in two bytearrays and distances in two int lists,
#     so the meeting test is a couple of array reads per neighbour.
# Reads the single file in /input and writes one answer line per maze to
# /output/<id>.out; with no /input (running by hand) it uses stdin/stdout.

import os
import sys

WALL = 35  # ord('#')


def shortest(rows):
    """Shortest S->E move count for one maze (list of bytes rows), or -1."""
    height = len(rows)
    width0 = len(rows[0])
    width = width0 + 2
    # Flat grid with a wall border on every side.
    grid = bytearray(b"#" * (width * (height + 2)))
    start = goal = -1
    for r, row in enumerate(rows):
        base = (r + 1) * width + 1
        grid[base:base + width0] = row
        s = row.find(b"S")
        if s >= 0:
            start = base + s
        e = row.find(b"E")
        if e >= 0:
            goal = base + e

    total = len(grid)
    seen_a = bytearray(total)
    seen_b = bytearray(total)
    dist_a = [0] * total
    dist_b = [0] * total
    seen_a[start] = 1
    seen_b[goal] = 1
    front_a = [start]
    front_b = [goal]
    depth_a = 0
    depth_b = 0

    while front_a and front_b:
        # Expand the smaller frontier by one level.
        if len(front_a) <= len(front_b):
            depth_a += 1
            nxt = []
            append = nxt.append
            for cell in front_a:
                for nb in (cell - 1, cell + 1, cell - width, cell + width):
                    if grid[nb] != WALL and not seen_a[nb]:
                        if seen_b[nb]:
                            return depth_a + dist_b[nb]
                        seen_a[nb] = 1
                        dist_a[nb] = depth_a
                        append(nb)
            front_a = nxt
        else:
            depth_b += 1
            nxt = []
            append = nxt.append
            for cell in front_b:
                for nb in (cell - 1, cell + 1, cell - width, cell + width):
                    if grid[nb] != WALL and not seen_b[nb]:
                        if seen_a[nb]:
                            return depth_b + dist_a[nb]
                        seen_b[nb] = 1
                        dist_b[nb] = depth_b
                        append(nb)
            front_b = nxt
    return -1


def run(data):
    """Split the file into mazes (one empty line between) and answer each."""
    answers = []
    rows = []
    for line in data.split(b"\n"):
        if line:
            rows.append(line)
        elif rows:
            answers.append(str(shortest(rows)))
            rows = []
    if rows:
        answers.append(str(shortest(rows)))
    return "\n".join(answers) + "\n"


def main():
    # Graded runs: exactly one file in /input, answer to /output/<id>.out.
    try:
        names = os.listdir("/input")
    except OSError:
        names = []
    if names:
        name = names[0]
        with open(os.path.join("/input", name), "rb") as fh:
            data = fh.read()
        result = run(data)
        os.makedirs("/output", exist_ok=True)
        out_name = name[:-3] + ".out" if name.endswith(".in") else name + ".out"
        with open(os.path.join("/output", out_name), "w") as fh:
            fh.write(result)
    else:
        sys.stdout.write(run(sys.stdin.buffer.read()))


if __name__ == "__main__":
    main()
