# ABC376A
import sys


def solve():
    _, C ,*T= map(int, sys.stdin.read().split())
    answer = 1
    prev_candy_time = T[0]
    for time in T[1:]:
        if time - prev_candy_time >= C:
            answer += 1
            prev_candy_time = time
    print(answer)

if __name__ == "__main__":
    solve()

