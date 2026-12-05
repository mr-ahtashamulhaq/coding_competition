def create_button(label):
    match label:
        case l if l.isnumeric():
            return lambda current: 10 * current + int(l)
        case l if l.startswith('*'):
            return lambda current: current * int(l[1:])
        case l if l.startswith('/'):
            return lambda current: current // int(l[1:])
        case l if '->' in l:
            return lambda current: int(str(current).replace(*l.split('->')))
        case "oct":
            return lambda current: int(oct(current)[2:])
        case "bksp":
            return lambda current: current // 10

with open("input.txt" , "r") as file:
    input = file.read().split()

buttons = [*(create_button(label[1:-1]) for label in {*input})]

results, next = {0}, [{0}]

i = 0
while next[i]:
    next.append({button(current)
                for current in next[i]
                for button in buttons
                if button(current) <= 9999} - results)

    results |= next[i + 1]
    i += 1

print("Part 1 :", sum(sum(presses) for presses in (next[1:4])))
print("Part 2 :", sum(sum(presses) for presses in next))