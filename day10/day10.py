import queue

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


    #WIP

    def bfs(grid):
        m, n = len(grid), len(grid[0])
        q = queue.Queue()
        q.put(tuple((i, j) for i in range(m) for j in range(n) if grid[i][j] == '@'))

        seen = set()
        cnt = 0
        while q:
            sz = q.qsize()
            while sz > 0:
                bots = q.get()

                if all(grid[i][j] == 'S' for i, j in bots):
                    print(cnt)                    
                    return cnt # 21, 16, 34 for samples

                if bots in seen: 
                    sz -= 1
                    continue
                seen.add(bots)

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
                    if new_pos not in seen: q.put(tuple(new_pos))

                sz -= 1
            cnt += 1
        return 0
    
    total = 1
    for grid in grids:
        print(len(grid), len(grid[0]), len(grid) * len(grid[0]))
        #total *= bfs(grid)
        
    return total            
    

if __name__ == "__main__":
    data = [line.strip() for line in open("./input.txt", "r")]
    grids = parse(data)
    print("Part 1:", part1(grids))
    print("Part 2:", part2(grids))