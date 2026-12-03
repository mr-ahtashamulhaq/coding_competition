trees = {x + y*1j for y, r in enumerate(open("input.txt"))
                  for x, c in enumerate(r) if c == "#"}

p1 = p2 = 0
for a in trees:
    for b in trees:
        if (d := b - a).real <= 0 or d.imag < 0: continue
        if a + (v := d * 1j) in trees and b + v in trees:
            p1 += d.imag == 0
            p2 += 1

print("Part 1 : ", p1)
print("Part 2 : ", p2)