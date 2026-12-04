

def part1(data):
    # test each length, overlay all the chars on top of each other % ln
    # if each position is unambiguous (i.e. every char is the same on that slot, or we only overwrite ? with a char, or that spot is always ?),
    # we are good

    best = 0
    for row in data:        
        for ln in range(1, len(row) + 1):
            ambig = False
            arr = ["?"] * ln

            for idx, ch in enumerate(row):
                if (arr[idx % ln] == "?" and ch != "?") or arr[idx % ln] == ch:
                    arr[idx % ln] = ch
                elif arr[idx % ln] != "?" and ch == "?":
                    # don't rewrite a existing spot with a qn mark, or it breaks our algo invariant
                    pass
                else:
                    # ambiguous, break out of this and try larger ln
                    ambig = True                    
                    break        

            if not ambig:
                best += len(arr)
                break

    return best        


def part2(data):    
    return part1(["".join(data)])

if __name__ == "__main__":
    data = [line.strip() for line in open("./input.txt", "r")]
    print("Part 1:", part1(data))
    print("Part 2:", part2(data))