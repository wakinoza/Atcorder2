# ABC485C
import sys


def solve():
    _, *C = map(int, sys.stdin.read().split())
    compress_count = []
    prev_c = C[0]
    same_count = 1
    for c in C[1:]:
        if prev_c == c:
            same_count += 1
        else:
            compress_count.append(same_count)
            same_count = 1
            prev_c = c
    compress_count.append(same_count)

    results = []
    for j in range(len(compress_count)):
        count = compress_count[j]
        if count == 1:
            results.append(1)
        else:
            if j == 0:
                for i in range(count, 0, -1):
                    results.append(i)
            elif j == len(compress_count) - 1:
                for i in range(1, count + 1):
                    results.append(i)
            else:
                for i in range(1, count // 2 + 1):
                    results.append(i)
                if count % 2 == 1:
                    results.append((count + 1) // 2)
                for i in range(count // 2, 0, -1):
                    results.append(i)
    print(" ".join(map(str, results)))

if __name__ == "__main__":
    solve()

