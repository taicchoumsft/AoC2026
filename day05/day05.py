from typing import List, Set
import sys
sys.setrecursionlimit(5000)

def part1(data):
    def backtrack(arr: List[str], cnt: int, cur: int, res: Set[int]):
        if cnt == 0:
            res.add(cur)
            return

        for a in arr:
            if a.isdigit():
                new_cur = 10 * cur + int(a)
            elif a.startswith("*"):
                new_cur = cur * int(a[1:])
            elif a.startswith("/"):
                new_cur = cur // int(a[1:])
            elif "->" in a:
                l, r = a.split("->")
                new_cur = int(str(cur).replace(l, r))
            elif a == 'oct':
                new_cur = int(oct(cur)[2:])
            elif a == 'bksp':
                new_cur = cur // 10
            else:
                assert(False) # honestly can't hit here, just putting this here for the linter
                new_cur = 0
            backtrack(arr, cnt - 1, new_cur, res)

    res = []
    for row in data:
        arr = [a[1:-1] for a in row.split(" ")]
        st = set()
        backtrack(arr, 3, 0, st)
        res.append(sum(st))
    return res

def part2(data):
    def backtrack(arr: List[str], cur: int, res: Set[int]):
        res.add(cur)

        for a in arr:
            if a.isdigit():
                new_cur = 10 * cur + int(a)
            elif a.startswith("*"):
                new_cur = cur * int(a[1:])
            elif a.startswith("/"):
                new_cur = cur // int(a[1:])
            elif "->" in a:
                l, r = a.split("->")
                new_cur = int(str(cur).replace(l, r))
            elif a == 'oct':
                new_cur = int(oct(cur)[2:])
            elif a == 'bksp':
                new_cur = cur // 10
            else:
                assert(False) # honestly can't hit here, just putting this here for the linter
                new_cur = 0
            if new_cur > 9999 or new_cur in res: continue
            backtrack(arr, new_cur, res)

    res = []
    for row in data:
        arr = [a[1:-1] for a in row.split(" ")]
        st = set()
        backtrack(arr, 0, st)
        res.append(sum(st))
    return res

if __name__ == "__main__":
    data = [line.strip() for line in open("./input.txt", "r")]
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))