# ABC487B

import sys

def solve():
    A, B = map(int, input().split())
    if B >= A * 2:
        print(-1)
        return
    current_A = A
    total = A
    count = 1
    while total < B:
        current_A = current_A / 2
        total += current_A
        count += 1
    print(count)

if __name__ == "__main__":
    solve()

