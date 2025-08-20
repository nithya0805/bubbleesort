my_list= [6,2,5,4,3]

#ascending order
my_list.sort() 
print(my_list)

#descending order
my_list.sort(reverse = True)
print(my_list)

#bubble sort

list = [9,2,15,6,1]

for i in range(0,len(list)):
    for x in range(i,len(list)):
        if list[i]>list[x]:
            list[i],list[x] = list[x],list[i]

print(list)