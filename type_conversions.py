my_list = [1,2,3,4]
my_tuple = tuple(my_list)
print(my_tuple)
print(type(my_tuple))

my_tuple = (5,6,7)
my_list = list(my_tuple)
print(my_list)
print(type(my_list))

my_list = [1,2,2,3,3,4]
my_set = set(my_list)
print(my_set)
print(type(my_set))

my_set = {10,20,30}
my_list = list(my_set)
print(my_list)
print(type(my_list))

student = {'name':'john','age':20,'grade':'A'}
keys_list = list(student.keys())
print(keys_list)

student = {'name':'john','age':20,'grade':'A'}
values_list = list(student.values())
print(values_list)

student = {'name':'john','age':20}
items_list = list(student.items())
print(items_list)