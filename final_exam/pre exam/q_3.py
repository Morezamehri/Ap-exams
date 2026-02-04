l = [5, 9, 6, 11, 1, 15, 13, 12, 78, 9, 7, 2, 1 ]
l_out = 0
len_max_l = 0
for i in range(len(l)):
    l_l = []
    l_l.append(l[i])
    for j in range(i + 1, len(l)):
        if(l[j] < l[j - 1]):
            l_l.append(l[j])
        else:
            break
    if(len_max_l < len(l_l)):
        l_out = l_l
        len_max_l = len(l_l)
print(l_out)