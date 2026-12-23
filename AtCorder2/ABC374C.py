# ABC374C
import sys


def solve():
    N, *K = map(int, sys.stdin.read().split())
    K_sum = sum(K)
    K_sum_half = (K_sum + 1) // 2
    total_pattern = 2 ** N
    answer = K_sum
    for i in range(1, total_pattern + 1):
          wariate = format(i, 'b').zfill(N)
          current_total = 0
          for j in range(N):
              if wariate[j] == "1":
                  current_total += K[j]
          if abs(K_sum_half - answer) > abs(K_sum_half - current_total):
              if current_total >= K_sum_half:
                  answer = current_total
              else:
                  answer = K_sum - current_total
    print(answer)

if __name__ == "__main__":
    solve()
