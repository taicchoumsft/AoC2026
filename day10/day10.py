import heapq
from math import inf
from collections import defaultdict

dirs = [(0, 1), (1, 0), (-1, 0), (0, -1)]

def parse(data):
    # separate each arena out 
    grids = [[]]

    for row in data:
        if len(row) == 0:
            grids.append([])
        else:
            grids[-1].append(row)
    
    return grids

def part1(grids):
    # all the robots are separated into their own sections of the grid
    total = 1

    for grid in grids:
        m, n = len(grid), len(grid[0])
        
        q = [(i, j) for i in range(m) for j in range(n) if grid[i][j] == '@']
        
        def dfs(i, j, p_i, p_j, cnt):
            if grid[i][j] == 'S':                       
                return cnt

            best = 0
            
            for d_i, d_j in dirs:
                n_i, n_j = i + d_i, j + d_j
                if n_i == p_i and n_j == p_j: continue
                if 0 <= n_i < m and 0 <= n_j < n and \
                    grid[n_i][n_j] != '#':
                    best = max(best, dfs(n_i, n_j, i, j, cnt + 1))
            return best

        total *= sum(dfs(i, j, i, j, 0) for i, j in q)
    return total

def part2(grids):
    # try BFS simultaneously? encode every step as tuple of all the elements in the grid
    # takes too long to run in base form. Also uses gobs of memory if we just use naked sets
    # try first to precompute all transitions to speed up inner loop. 
    # Then try to encode the data to use less mem if still needed

    # edit: Regular BFS TLEs. Had to consult AI for optimization. This is A* search.  The A* heuristic here is to look for
    # the longest distance from shelter at any moment - couldn't figure that out. 
     
    # First, BFS TLEs.  Djikstra is no better since the cost of each step is 1.  So the search order might be different
    # but the state space is equally large. A* should have been the next logical tool to reach for - but I couldn't figure out the heuristic.  

    # A* with this "max distance from shelter" heuristic is optimal, but why? It cuts search space dramatically because
    # if any bot ends up stuck in a deadend, the max distance increases (so the pq picks another set of candidate locations first).  
    # We prefer not to do this.  Another way of putting it is - max distance from shelter at any moment is the guaranteed shortest 
    # path at this moment, and will not overshoot.  It's the tightest heuristic we have - manhattan distance to shelter also works,
    # but is dramatically slower.  Think of it as adding additional path weights to even-path weight Djikstra.

    def a_star(grid):
        m, n = len(grid), len(grid[0])

        # precalculate the heuristic h - the distance from all cells to the shelter. Standard BFS from each S
        q = [(i, j) for i in range(m) for j in range(n) if grid[i][j] == 'S']
        dist = defaultdict(lambda: 0)

        while q:
            i, j = q.pop(0)
            for d_i, d_j in dirs:
                n_i, n_j = i + d_i, j + d_j
                if 0 <= n_i < m and 0 <= n_j < n and \
                    grid[n_i][n_j] != '#' and \
                    (n_i, n_j) not in dist:
                    dist[(n_i, n_j)] = dist[(i, j)] + 1
                    q.append((n_i, n_j))

        h = lambda bots: max(dist[b] for b in bots) # the A* heuristic function - take the max precalc'd dist from all bots at any moment

        # main start of A* algo - structure is similar to Djikstra, just with the addition of the heuristic to guess which node to take next
        
        start = tuple((i, j) for i in range(m) for j in range(n) if grid[i][j] == '@')
        
        best = defaultdict(lambda: inf) # instead of usual assignment of best cells to best seen, we track the group of bots in one state
        best[start] = 0

        q = [(h(start), 0, start)] # cost, distance, the group of bots at their locs

        while q:
            _, cnt, bots = heapq.heappop(q)

            if all(grid[i][j] == 'S' for i, j in bots): return cnt

            for d_i, d_j in dirs:
                new_pos = []
                for i, j in bots:
                    n_i, n_j = i + d_i, j + d_j
                    if 0 <= n_i < m and 0 <= n_j < n and \
                        grid[n_i][n_j] != '#':
                        new_pos.append((n_i, n_j))
                    else:
                        new_pos.append((i, j))
                new_pos = tuple(new_pos)

                if cnt + 1 < best[new_pos]:
                    best[new_pos] = cnt + 1
                    heapq.heappush(q, (cnt + 1 + h(new_pos), cnt + 1, new_pos))

        return 0

    total = 1
    for grid in grids:
        total *= a_star(grid)
        
    return total            
    

if __name__ == "__main__":
    data = [line.strip() for line in open("./input.txt", "r")]
    grids = parse(data)
    print("Part 1:", part1(grids))
    print("Part 2:", part2(grids))