#one version of code using import

# from collections import Counter

# l = [1,1,3,2,2,6,6]
# c = Counter(l)
# print('couting the duplicates',c)
# print('-----------Removing duplicates----------')
# c1 = set(l)
# print('-----------after Removing duplicates----------',c1)

#without import
l = [1,1,3,2,2,6,6]

uniq_list = []

for i in l:
    if i not in uniq_list:
        uniq_list.append(i)

print('unique list:', uniq_list)

for i in uniq_list:
    counter = 0
    for x in l:
        if x == i:
            counter += 1
    print(i, "occurs", counter, "times")

#with DICT    
l = [1, 1, 3, 2, 2, 6, 6]
counts = {}

for i in l:
    counts[i] = counts.get(i, 0) + 1

print(counts) 
# Output: {1: 2, 3: 1, 2: 2, 6: 2}


    
