# ABC377B
import sys


def solve():
    grid = list(sys.stdin.read().split())
    results = [[1] * 8 for _ in range(8)]
    for i in range(8):
        for j in range(8):
            if grid[i][j] == "#":
                for k in range(8):
                    results[i][k] = 0
                    results[k][j] = 0
    answer = sum(sum(row) for row in results)
    print(answer)

if __name__ == "__main__":
    solve()

