from collections import defaultdict, Counter

# reading the question, topo sort stands out. 

# essentially generate a graph from the instructions so we can topo sort the thing
# "at" instructions are as is - no ingress
# "from" are eval'd next. 
# "between" are eval'd last
# this should allow us to not have to topo sort the thing
def parse(data):
    at = defaultdict(list)
    frm = defaultdict(list)
    btw = defaultdict(list) # the debug graphs really
    adj_list = defaultdict(list) # full graph that only keeps the relationships between nodes

    # hand parse the whole thing, not too hard
    for row in data:
        arr = row.split(" ")
        key = arr[0]

        if "is at" in row:
            coord = [int(i) for i in arr[-1].split(",")]
            at[key] = coord
        elif arr[3] == "from":
            coord = [int(i) for i in arr[2].split(",")]
            frm[key] = [arr[-1], coord]
            adj_list[arr[-1]].append(key)
        elif arr[2] == "between":
            btw[key] = [arr[3], arr[5]]
            adj_list[arr[3]].append(key)
            adj_list[arr[5]].append(key)

    # for mp in [at, frm, btw, adj_list]:
    #     print(mp.__str__())
    #     for k, v in mp.items():
    #         print(k, v)

    return at, frm, btw, adj_list

def part1(data):
    at, frm, btw, adj_list = parse(data)

    # topo sort the adj_list
    ingress = defaultdict(int)
    for node, nbrs in adj_list.items():
        for nbr in nbrs:
            ingress[nbr] += 1

    ws = (list(at.keys()))

    master = defaultdict(list) # store all the coords as we build them from previous relationships

    while ws:
        node = ws.pop(0)

        if node in at:
            master[node] = at[node]
        elif node in frm:
            frm_node, rel_coord = frm[node]
            frm_coord = master[frm_node]
            new_coord = [frm_coord[0] + rel_coord[0], frm_coord[1] + rel_coord[1]]
            master[node] = new_coord
        elif node in btw:
            btw1, btw2 = btw[node]
            btw1_coord = master[btw1]
            btw2_coord = master[btw2]

            new_coord = [(btw1_coord[0] + btw2_coord[0]) // 2, (btw1_coord[1] + btw2_coord[1]) // 2]
            master[node] = new_coord

        if node == "SHOVEL":
            return master[node]

        for nbr in adj_list[node]:
            ingress[nbr] -= 1
            if ingress[nbr] == 0:
                ws.append(nbr)
    return master
    

def part2(data):
    # hmm, there must be a cycle in the graph, part 1 doesn't contain any data on X, and if we expand the topo search to include all elements, not just at keys
    # we run into cycle issues.

    # edit: can't solve easily.  Used hugecoleman's z3 solution here: https://github.com/hughcoleman/advent-of-code/blob/main/2026/07.py
    # as usual - I can't easily model these, as in previous years. Sigh. 
    # Could not model a graph solution, so looked for a linear solver solution. 
    
    import sys
    import z3

    s = z3.Solver()
    P = lambda S: z3.Reals(f"{S}_x {S}_y")
    for instruction in data:
        match instruction.split():
            case [a, "is", "at", xy]:
                s.add(*(p == int(v) for p, v in zip(P(a), xy.split(","))))
            case [a, "is", d, "from", b]:
                s.add(*(p == q + int(v) for p, q, v in zip(P(a), P(b), d.split(","))))
            case [a, "is", "between", b, "and", c]:
                s.add(*(2 * p == q + r for p, q, r in zip(P(a), P(b), P(c))))
            case _:
                assert False

    assert s.check() == z3.sat
    m = s.model()
    return ", ".join(m[v].as_string() for v in P("X"))

if __name__ == "__main__":
    data = [line.strip() for line in open("./input.txt", "r")]\

    print("Part 1:", part1(data))
    print("Part 2:", part2(data))