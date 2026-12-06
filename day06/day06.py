from collections import defaultdict, Counter

def part1(adj_list):

    cnt = Counter()
    for k, lst in adj_list.items():
        cnt[k] = len(lst)

    # the last node hould converge on a bfs from the corners since this is a square
    # i.e. the last seen element from all 4 corners
    q = [n for n, cnt in cnt.items() if cnt == 2]
    seen = set()
    last = None
    while q:
        sz = len(q)
        while sz > 0:
            node = q.pop(0)

            if node in seen:
                sz -= 1
                continue
            seen.add(node)
            last = node

            for nbr in adj_list[node]:
                if nbr not in seen:
                    q.append(nbr)

            sz -= 1

    return last

def part2(adj_list):
    # get one aligntment of the grid, rotate and flip (along the main diag) as necessary
    # until all 3 points are in relative position? But how to build a general algo to
    # do this? The flips and rotations have to be generated and tested individually
    # if we do it like this... but I have no better idea for now.

    cnt = Counter()
    for k, lst in adj_list.items():
        cnt[k] = len(lst)
    n = int(len(cnt) ** 0.5) # input is 41 x 41
    corners = [n for n, cnt in cnt.items() if cnt == 2]
    interior = {n for n, cnt in cnt.items() if cnt == 4}

    # assemble candidate grid
    # try reconstructing row by row
    # the idea here is to construct first row from only 2 and 3 rank candidates
    # once a row is established,
    # every subsequent row can then be constructed accordingly if we track all nodes we've taken
    grid = [[0 for _ in range(n)] for _ in range(n)]
    seen = set()

    cand = corners[3] # this provided the solution, along with whatever cand.pop() picked for top left - this was found by hand
    grid[0][0] = cand
    seen.add(cand)

    # Establish first row from 2 or 3 rank nodes first
    for j in range(1, n):
        nbr = grid[0][j-1]
        cand = adj_list[nbr] - seen - interior
        grid[0][j] = cand.pop()
        seen.add(grid[0][j])

    # from here we can fill up the rest of grid row by row
    # we pick the intersection of the available neighbor candidates, should always be size 1
    locs = defaultdict(list)

    for i in range(1, n):
        for j in range(n):
            cands = adj_list[grid[i-1][j]]
            cand = cands - seen # intersect
            grid[i][j] = cand.pop()
            seen.add(grid[i][j])

            if grid[i][j] in [1,2,3,2026]:
                locs[grid[i][j]] = [i, j]
                print("ID: ", grid[i][j], i, j)

    # ok not optimally done, but at this point we have a candidate grid
    # now we have to establish relative position of these 3 IDs from the question
    # The light with ID 1 goes at coordinates 47,30. (0, 0)
    # The light with ID 2 goes at coordinates 29,59. (-18, +29) relative to ID1
    # The light with ID 3 goes at coordinates 56,35. (+9, +5)
    # Hand calculated the rest after grid was found, properly rotated (hand tested the grid and relative positions)
    # OK I had to stop here, correct solution, but half coded to get grid, the rest was hand calculated
    # TODO: automate the rotations/flips, and automate the absolute to relative grid calculations after

if __name__ == "__main__":
    data = [line.strip() for line in open("./input.txt", "r")]\

    adj_list = defaultdict(set)

    for row in data:
        node, nbr_str = row.split("-")
        nbr_lst = nbr_str.split(",")

        for nbr in nbr_lst:
            adj_list[int(node)].add(int(nbr))
            adj_list[int(nbr)].add(int(node))

    print("Part 1:", part1(adj_list))
    print("Part 2:", part2(adj_list))