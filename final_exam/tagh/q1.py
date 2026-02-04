l = []
for i in range (4):
    l.append(input()+'\n')
with open("file.txt", "w") as f:
    for i in l:
        f.write(i)
with open("file.txt", "r") as f:
    lines= f.readlines()
for i in lines:
    i = i.replace("\n", '')
    print(i)
