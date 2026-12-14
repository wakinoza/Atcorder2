# ABC376C
import sys


def solve():
    it = map(int, sys.stdin.read().split())
    N = next(it)
    A = [next(it) for _ in range(N)]
    A = sorted(A, reverse=True)
    B = [next(it) for _ in range(N - 1)]
    B = sorted(B, reverse=True)
    new_box_size = -1
    box_index = 0
    for toy in A:
        if box_index == N - 1:
            new_box_size = toy
            break
        if toy <= B[box_index]:
            box_index += 1
        else:
            if new_box_size == -1:
                new_box_size = toy
            else:
                print(-1)
                return
    print(new_box_size)

if __name__ == "__main__":
    solve()
