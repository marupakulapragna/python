fruits = ('apple','banana','mango','grapes','orange')
print(fruits[1:3])
print(fruits[:3])
print(fruits[2:])
print(fruits[::2])
print(fruits[::-1])

numbers = (1,2,3,2,1,2)
count_2 = numbers.count(2)
print(count_2)

fruits = ('apple','banana','mango','apple')
index_apple = fruits.index('apple')
print(index_apple)
index_banana = fruits.index('banana')
print(index_banana)

unique_numbers={3,4,2,1}
print(unique_numbers)
unique_numbers.remove(2)
print(unique_numbers)
unique_numbers.add(2)
print(unique_numbers)

student = {
    'name': 'john',
    'age': 20,
    'grade': 'A'
}
print(student)
print(student['name'])
student['course']='CS'
print(student)