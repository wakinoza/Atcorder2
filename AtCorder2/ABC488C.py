# ABC488C
import sys

def solve():
    N = int(input())
    S = list(input())
    period = S.count('1')
    current_0_count = S[:period].count('0')
    answer = current_0_count
    for i in range(1, N - period + 1):
        if S[i - 1] == '0':
            current_0_count -= 1
        if S[i + period - 1] == '0':
            current_0_count += 1
        answer = min(answer, current_0_count)
    print(answer)

if __name__ == "__main__":
    solve()


