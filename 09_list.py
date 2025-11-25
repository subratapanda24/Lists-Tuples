my_tuple = (14,56,34,3,7,8,10)
nums = int(input("Enter the value: "))

if nums in my_tuple:
    print("Index value:" , my_tuple.index(nums))
else:
    print("Not Found")