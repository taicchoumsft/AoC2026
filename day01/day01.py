from collections import Counter
from functools import reduce
import operator 

if __name__ == "__main__":
    cnt = Counter()
    with open("input01.txt") as f:        
        for line in f:
            cnt[int(line)] += 1

    part1 = reduce(operator.mul, [id for id, _ in cnt.most_common(3)])
    print("Part 1: ", part1)

    part2 = reduce(operator.mul, [id for id, _ in sorted(cnt.items(), key=lambda x: x[1])[:3]])    
    print("Part 2: ", part2)

