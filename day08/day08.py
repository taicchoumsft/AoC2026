from collections import defaultdict, Counter

def parse(data):
    return [r.split(" ")[-1] for r in data]

def part1(data):
    seed, start, ln = data
    start, ln = int(start), int(ln)

    s = seed
    step = 1
    while len(s) < start + ln:
        a = s[step - 1: step + step - 1][::-1]
        s += a
        step += 1

    return s[start - 1: start + ln - 1]

def part2(data):
    seed, start, ln = data
    start, ln = int(start), int(ln)
    start += 100000000000000
    n = len(seed)

    # recursion, with ap for determining which segment.  Then flipping input as needed
    # gotta find which step added the char we wanted.
    # e.g. step 8 would be len(n) + ap(8) we can bin search whether we can recover that char at idx i in 8 steps

    def ap(i): return (i * (i + 1)) // 2 # standard arith progression, the way the len of the string grows

    # gives us the way to go from absolute position (1 indexed) to step number
    # easier than to store table for this data
    def steps(idx):
        # the step search range
        begin, end = 0, 10**9

        while begin <= end:
            mid = (begin + end) // 2

            ln = n + ap(mid)
            if ln >= idx:
                end = mid - 1
            else:
                begin = mid + 1
        return begin

    # actual recursion algo - find the step number that contains i
    # flip the i relative to the step, jump to step. 0-indexed now - the start is 1-indexed
    def f(i):
        if i < n: return seed[i]

        step = steps(i + 1)
        start, end = n + ap(step - 1), n + ap(step) - 1
        dist = end - start + 1
        rel = i - start # loc of i relative to start position
        new_i = dist - rel - 1
        return f(step + new_i - 1)

    return "".join(f(i) for i in range(start - 1, start + ln - 1))

if __name__ == "__main__":
    data = [line.strip() for line in open("./input.txt", "r")]

    print("Part 1:", part1(parse(data)))
    print("Part 2:", part2(parse(data)))