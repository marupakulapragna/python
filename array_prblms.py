import array
nums = array.array('i',[5,6,7,8])
print("first elemenr",nums[0])
print("last element",nums[-1])

nums = array.array('i',[2,3,4,6,7])
print(nums[2:5])

nums = array.array('i',[1,2,3,4,5,6,7,8])
print(nums[-2:-5])

nums = array.array('i',[3,4,5,6])
print(nums[1::2])

nums = array.array('i',[6,7,8,9,0])
print(nums[::-1])

arr = array.array('i',[5,10,15,20,25,30])
slice_arr = arr[:4]
total = 0
for num in slice_arr:
    total += num
    print("sliced array:",slice_arr)
    print("Sum:",total)

numbers = array.array('i',[1,2,3,4,5,6,7,8])
print(len(numbers))
print(sum(numbers))
print(max(numbers))
print(min(numbers))
