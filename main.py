"""Fast exact shortest paths for batches of small grid mazes."""

from collections import deque
from pathlib import Path
import os


def solve(data: bytes) -> bytes:
    p = 0
    n = len(data)

    def number():
        nonlocal p
        while p < n and data[p] <= 32:
            p += 1
        value = 0
        while p < n and 48 <= data[p] <= 57:
            value = value * 10 + data[p] - 48
            p += 1
        return value

    t = number()
    answers = []
    for _ in range(t):
        rows, cols = number(), number()
        while p < n and data[p] <= 32:
            p += 1
        size = rows * cols
        grid = bytearray(size)
        for row in range(rows):
            grid[row * cols:(row + 1) * cols] = data[p:p + cols]
            p += cols
            while p < n and data[p] in (10, 13):
                p += 1
        start = grid.find(b"S")
        end = grid.find(b"E")
        if start == end:
            answers.append("-1")
            continue
        # Preserve the goal marker while marking explored cells in-place.
        q = deque([start])
        grid[start] = 35
        dist = 0
        found = -1
        # Layered BFS avoids a per-cell distance array.
        while q and found < 0:
            dist += 1
            for _ in range(len(q)):
                x = q.popleft()
                c = x % cols
                if c and grid[x - 1] != 35 and grid[x - 1] != 88:
                    if x - 1 == end:
                        found = dist
                        break
                    grid[x - 1] = 88
                    q.append(x - 1)
                if c + 1 < cols and grid[x + 1] != 35 and grid[x + 1] != 88:
                    if x + 1 == end:
                        found = dist
                        break
                    grid[x + 1] = 88
                    q.append(x + 1)
                y = x - cols
                if y >= 0 and grid[y] != 35 and grid[y] != 88:
                    if y == end:
                        found = dist
                        break
                    grid[y] = 88
                    q.append(y)
                y = x + cols
                if y < size and grid[y] != 35 and grid[y] != 88:
                    if y == end:
                        found = dist
                        break
                    grid[y] = 88
                    q.append(y)
        answers.append(str(found))
    return ("\n".join(answers) + "\n").encode()


def main():
    for name in os.listdir("/input"):
        source = Path("/input") / name
        if not source.is_file() or not name.endswith(".in"):
            continue
        target = Path("/output") / (name[:-3] + ".out")
        target.write_bytes(solve(source.read_bytes()))


if __name__ == "__main__":
    main()
