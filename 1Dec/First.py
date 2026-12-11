di = dict()

def val(e):
    k,v = e
    return v

with open("input/input.txt", 'r') as file:
    for line in file:
        number = line.strip()
        tmp = di.get(number)
        print(tmp)
        if tmp is None:
            tmp = 1
        else:
            tmp += 1
        di[number] = tmp
print(di)

item = list(di.items())

print(item)

item.sort(key=val)

print(item)

highest = item[:3]

print(highest)

result = 1

for it in highest:
    k , v = it
    result *= int(k)

print(result)

#answer: 147517440





