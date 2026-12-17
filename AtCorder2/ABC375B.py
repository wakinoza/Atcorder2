# ABC375B
import sys
import math


def solve():
    it = map(int, sys.stdin.read().split())
    N = next(it)
    answer = 0
    prev_x = 0
    prev_y = 0
    for _ in range(N):
        X, Y = next(it), next(it)
        answer += math.sqrt((prev_x - X) ** 2 + (prev_y - Y) ** 2)
        prev_x = X
        prev_y = Y
    answer += math.sqrt((prev_x - 0) ** 2 + (prev_y - 0) ** 2)
    print(answer)

if __name__ == "__main__":
    solve()
