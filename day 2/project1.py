text = "python python is easy  and powerful python python python is powerful python powerful"


words = text.split()
counter = {}


for word in words:
    if word in counter:
        counter[word] += 1
    else:
        counter[word] = 1


print(counter)
