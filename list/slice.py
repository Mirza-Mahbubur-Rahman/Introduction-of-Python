
#doesn't modify original list
my_list = [2,8,6,2,9,10,12,3,7,15]

print(my_list)

# [start: stop: step]
new_list1 = my_list[2:5] #the stop index number 5 is excluded while start index 2 is included
print(new_list1)

#from the desired index to last of the list
new_list2 = my_list[5:] #start index is 5 & stop is none so it takes to the last
print(new_list2)

# from the first of the list to desired index
new_list3 = my_list[:3]
print(new_list3)

#steps
new_list4 = my_list[::2] # here star and stop are none the step is 2. so it will create a list with 2nd index after taking one
print(new_list4) # result: [2, 6, 9, 12, 7]

#reverse
reversed_list = my_list[::-1] # creates a reverse list
print(reversed_list)