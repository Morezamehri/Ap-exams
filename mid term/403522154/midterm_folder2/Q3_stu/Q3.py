def longest_increasing_sublist(nums):
    l = []
    a = []
    for i in range(len(nums)):
        a.append(nums[i])
        for j in range(i + 1,len(nums)):
            if(nums[j] > a[-1]):
                a.append(nums[j])
            else:
                break
        if(len(l) < len(a)):
            l = a
            a = []
        else:
            a = []
    return l
l = [1, 2, 1, 3, 2, 4, 3, 5]
print(longest_increasing_sublist(l))