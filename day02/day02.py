from collections import Counter, defaultdict

seq = "roygbv"

def part1(data):
    for program in data:
        total = 0
        pos = 0

        for ch in program:
            next = seq.index(ch)
            total += next - pos + (0 if next > pos else len(seq))
            pos = next

        print("Part 1:", total)

def part2(data):
    # optimal next chars are always same pattern:
    # if r: rvbgyo - the same char causes largest jump (6), every other jump is less
    # if o: orvbgy
    # algo is to flip the start and end of str - ro => or, then ygbv => vbgy, then concat
    # pregen the flips, iterate the flips in order, use counters to track
    mp = { seq[i]: (seq[i + 1:] + seq[:i + 1])[::-1] for i in range(len(seq)) }

    for program in data:
        remaining = Counter(program)
        total = 0

        ch = seq[0]

        while remaining:
            opt_seq = mp[ch]
            for idx, opt_ch in enumerate(opt_seq):
                if remaining[opt_ch] > 0:
                    total += len(seq) - idx
                    remaining[opt_ch] -= 1
                    if remaining[opt_ch] == 0: del remaining[opt_ch]
                    ch = opt_ch
                    break

        print("Part 2:", total)

if __name__ == "__main__":
    data = [line.strip() for line in open("./input01.txt", "r")]
    part1(data)
    part2(data)