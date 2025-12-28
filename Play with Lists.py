l=[4,5,6,7,8,9,10]
print("Original list", l)

count=0

for i in l:
    count+=i

avg=count/len(l)

print("sum=", count)
print("average=",avg)
l.sort()

print("Smallest element is", l[0])
print("Largest element is ", l[-1])
