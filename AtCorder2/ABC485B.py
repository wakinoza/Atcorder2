# ABC485B
import sys


def solve():
    N, M, *grid = sys.stdin.read().split()
    N , M = int(N), int(M)
    for i in range(N):
        false_count = 0
        first_false_index = -1
        for j in range(M):
            if grid[i][j] ==  "x":
                false_count += 1
                first_false_index = j
        if false_count == 1:
            answer = "Drain " + str(first_false_index + 1)
            print(answer)
            return
        elif false_count == M:
            answer = "Faucet " + str(i + 1)
            print(answer)
            return

if __name__ == "__main__":
    solve()

