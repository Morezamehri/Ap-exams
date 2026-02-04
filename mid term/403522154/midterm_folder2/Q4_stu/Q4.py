def reconstruct_sentence(str):
    l = []
    for i in range(0,len(str)):
        a = ''
        for j in range(len(str[i])):
            if(str[i][j] in '0987654321'):
                a += str[i][j]
        if(a != ''):
            l.append(int(a))
    d = str.split(' ')
    q = ''
    for i in range(1,len(d) + 1):
        for j in range(len(l)):
            if(l[j] == i):
                u = ''
                for z in d[j]:
                    if not z in '0987654321':
                        u += z
                q += u 
                break
        if i != len(d):
            q += ' '
    a = q[0].title()
    for i in range(1,len(q)):
        a+= q[i]
    
    return a
print(reconstruct_sentence("life3 is2 beautiful1"))
