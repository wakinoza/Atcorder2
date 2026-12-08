# ABC376B
import sys
from collections import deque


def solve():
    it= iter(sys.stdin.read().split())
    N, Q = int(next(it)), int(next(it))
    L_position = deque()
    R_position = deque()
    for i in range(1, N + 1):
        L_position.append(i)
        R_position.append(i)
    R_position.append(R_position.popleft())
    answer = 0
    for _ in range(Q):
        H, T = next(it), int(next(it))
        if H == "L":
            action_count = 0
            path_other_hand = False
            while not L_position[0] == T:
                L_position.append(L_position.popleft())
                action_count += 1
                if L_position[0] == R_position[0]:
                    path_other_hand = True
            if path_other_hand:
                answer += (N - action_count)
            else:
                answer += action_count
        else:
            action_count = 0
            path_other_hand = False
            while not R_position[0] == T:
                R_position.append(R_position.popleft())
                action_count += 1
                if R_position[0] == L_position[0]:
                    path_other_hand = True
            if path_other_hand:
                answer += (N - action_count)
            else:
                answer += action_count
    print(answer)

if __name__ == "__main__":
    solve()
