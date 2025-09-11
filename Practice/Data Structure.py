# lists 

my_list= ["apple","banana","cherry",1,2,3,True,False]

# print(my_list[4])  #2
# print(my_list[-1]) #False
# print(my_list[1:5]) #['banana', 'cherry', 1, 2]
# print(len(my_list)) #8
# print(type(my_list)) #<class 'list'>
# print(my_list[::-1]) #reverse the list


# print(my_list.append("orange"))
# print(my_list) #['apple', 'banana', 'cherry', 1, 2, 3, True, False, 'orange']
# print(my_list.pop()) #remove the last item of the list
# print(my_list.insert(1,"grape")) #insert the item in the specific index
# print(my_list) #['apple', 'grape', 'banana', 'cherry', 1, 2, 3, True, False]
# print(my_list.remove("banana")) #remove the specific item from the list
# list2=["grape","banana"]
# list2.sort() #sort the list in ascending order
# print(list2) #['banana', 'grape']
# my_list.reverse() #reverse the list 



# matrix=[
#     [1,2,3],
#     [4,5,6],
#     [7,8,9]
# ]

# print(matrix[2][2])     #9
# print(matrix[0][1])     #2
# print(matrix[1])        #[4, 5, 6]
# print(matrix[1][0])     #4

# print(matrix.append([10,11,12]))  
# print(matrix) #[[1, 2, 3], [4, 5, 6], [7, 8, 9], [10, 11, 12]] 
# print(matrix.pop())  #remove the last item of the list
# print(matrix) #[[1, 2, 3], [4, 5, 6], [7, 8, 9]]      

# Dictionaries or objects dict
 
# person={
#     "name":"Mohamed Adam Ahmed",
#     "age":23,
#     "country":"somalia"
# }

# print(person)
# print(person.get("name"))
# person["Gender"]="Male"
# print(person)
# print(person["name"]," and age is :" ,person["age"])
# print(person.get("name"))
# print(person.pop("Gender"))
# print(person)

# Tuples as list but is imutable

# my_tuples=(1,2,3,4,"hello")

# print(my_tuples)
# print(my_tuples[::-1])

# sets as list and tuple but it does not allow duplicate values

# my_set={1,2,3,4,5,5,5,5,"hello","hello"}
# print(my_set) # {1, 2, 3, 4, 5, 'hello'}
# print(type(my_set)) #<class 'set'>
# my_set.add("world")
# print(my_set) # {1, 2, 3, 4, 5, 'hello', 'world'}
# my_set.remove(3)
# print(my_set) # {1, 2, 4, 5, 'hello', 'world'}
# my_set.pop()    #remove a random item from the set
# print(my_set) # {2, 4, 5, 'hello', 'world'}
# my_set.clear()  #clear the set
# print(my_set) # set()

set1={1,2,3,4}
set2={3,4,5,6}  
print(set1.union(set2)) # {1, 2, 3, 4, 5, 6}
print(set1.intersection(set2)) # {3, 4}
print(set1.difference(set2)) # {1, 2}
print(set1.symmetric_difference(set2)) # {1, 2, 5, 6}
print(set1.issubset(set2)) # False
print(set1.issuperset(set2)) # False    






