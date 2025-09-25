num = int(input("enter number:"))

if num%2==0:
    print("even")
else:
    print("odd")

numbers = [1,3,7,10,5,8]

for num in numbers:
    if num % 2 == 0:
        print("First even number found:",num)
        break

else:
    print("no even number is found")

while True:
    user_input = input("enter 'rajasri'to stop:")
    if user_input == 'rajasri':
        print("logined")
        break
    else:
        print("try again")


    
