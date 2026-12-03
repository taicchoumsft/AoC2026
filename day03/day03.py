

def part1(grid):
    m, n = len(grid), len(grid[0])

    total = 0
    for i in range(m):
        for j in range(n):
            for ln in range(1, min(m - i, n - j)):
                if grid[i][j + ln] == '#' and \
                    grid[i + ln][j] == '#' and \
                    grid[i][j] == '#' and \
                    grid[i + ln][j + ln] == '#':
                    total += 1
    return total

def part2(grid):
    # brute-forceish way is to take a ln, split it into 2 segments, then walk through all the shifts?
    # e.g. ln == 4.  start at (0, 1) top left.
    # a possible split of ln 4 is 3 + 1.  Then bottom left corner is (0 + 3, 1 - 1) = (3, 0)
    # we have to consider only rotation clockwise OR counter clockwise so as not to overcount
    # top right is (0 + 1, 1 + 3) = (1, 4) etc.  So long as 4 corners fit, this should be ok?

    # will swing down (clockwise) for this

    # pass in the top left corner, and the other 3 will be relative counterclockwise
    # slow but gets right answer.
    # no overcounting possible - we only swing counterclockwise

    m, n = len(grid), len(grid[0])

    def test(ln, i, j):
        total = 0

        for rot in range(ln):
            r, d = rot, ln - rot

            t_l = (i, j)
            t_r = (i + d, j + r)
            b_l = (t_l[0] + r, t_l[1] - d)
            b_r = (t_r[0] + r, t_r[1] - d)

            # range and square checks
            if all(0 <= x[0] < m and 0 <= x[1] < n and \
                   grid[x[0]][x[1]] == '#' for x in [t_l, t_r, b_l, b_r]):
                total += 1
        return total

    total = 0
    for i in range(m):
        for j in range(n):
            if grid[i][j] == '#':
                for ln in range(1, max(m, n)):
                    total += test(ln, i, j)
    return total

if __name__ == "__main__":
    grid = [line.strip() for line in open("./input.txt", "r")]
    print("Part 1:", part1(grid))
    print("Part 2:", part2(grid))