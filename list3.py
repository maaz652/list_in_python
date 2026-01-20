l = [4,5,1,2,9,7,10,8]
print(l)

count = 0

for i in l:
    count += 1

    avg = count / len(l)

    print("sum = " , count)
    print("average = " , avg)

    l.sort()

    print("smallest number = ", l[0])

    print("largest number = ", l[-1])