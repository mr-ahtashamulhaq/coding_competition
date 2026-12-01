with open("input.txt", "r") as f:
    puzzleinput = [int(x.strip()) for x in f.readlines()]

# Part 1
def part1_get_solution(inputvar):
    countlist = []
    for number in set(inputvar):
        countlist.append((inputvar.count(number), number))
    topcounts = [x[1] for x in sorted(countlist, reverse=True)[:3]]
    return topcounts[0] * topcounts[1] * topcounts[2]
print("Part 1 : ", part1_get_solution(puzzleinput))

# Part 2
def part2_get_solution(inputvar):
    countlist = []
    for number in set(inputvar):
        countlist.append((inputvar.count(number), number))
    bottomcounts = [x[1] for x in sorted(countlist, reverse=False)[:3]]
    return bottomcounts [0] * bottomcounts [1] * bottomcounts [2]
print("Part 2 : ", part2_get_solution(puzzleinput))

# Output : 
"""
Part 1 :  183804900
Part 2 :  205555632
"""