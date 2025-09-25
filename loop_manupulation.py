for number in range (1,10):
    if number == 5:
        print("breaking the loop at number 5")
        break
    print("Number:",number)

numbers = [1,3,7,10,5,8]
for num in numbers:
    if num % 2 == 0:
        print("first even number found:",num)
        break
    else:
        print("no even no. is found")

for numbers in range (1,6):
    if number == 3 :
        print("skipping number 3")
        continue
    print("Number",number)

for number in range(1,4):
    if number ==2:
        pass
    print("Number:",number)


