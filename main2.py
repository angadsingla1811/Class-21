# Finding average in a list
list=[2,3,5,7,11,13]
print(list)
count=0
for i in list:
    count+=i
avg=count/len(list)
print("Sum =", count)
print("Average =", avg)

#Sorting the elements of the list

list2=[456,446,906,778,889,798]
list2.sort()
print(list2)
print("Smallest number is", list2[0])
print("Largest number is", list2[-1])