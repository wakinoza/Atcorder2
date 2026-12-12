# ABC488B
import sys

def solve():
    S_list = list(input())
    S_set = set(S_list)
    S_set_list = list(S_set)
    answer = "".join(S_set_list)
    print(answer)

if __name__ == "__main__":
    solve()

