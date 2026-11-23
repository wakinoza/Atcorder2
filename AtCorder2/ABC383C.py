# ABC383C
import sys
from collections import deque

def solve():
    H, W, D, *grid = iter(sys.stdin.read().split())
    H, W, D = int(H), int(W), int(D)
    checked = [[False] * W for _ in range(H)]
    stock = deque()
    answer = 0
    for i in range(H):
        for j in range(W):
            if grid[i][j] == "H":
                checked[i][j] = 1
                stock.append((i, j))

    answer = len(stock)
    directions = [(0, 1), (0, -1), (1, 0), (-1, 0)]
    for _ in range(D):
        for _ in range(len(stock)):
            i, j = stock.popleft()
            for di, dj in directions:
                ni = i + di
                nj = j + dj
                if not (0 <= ni < H and 0 <= nj < W):
                    continue

                if checked[ni][nj] or grid[ni][nj] == "#":
                    continue

                checked[ni][nj] = 1
                stock.append((ni, nj))
                answer += 1
    print(answer)

if __name__ == "__main__":
    solve()

