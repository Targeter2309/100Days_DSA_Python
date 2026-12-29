def second_large(nums):
    largest=nums[0]
    second_largest=None
    for num in nums:
        if num>largest:
            second_largest=largest
            largest=num
        elif num!=largest and (second_largest is None or num>second_largest):
            second_largest=num
    return second_largest
numbers=list(map(int,input("Enter elements of the list: ").split()))
if not numbers:
    print("The list is empty")
else:
    result=second_large(numbers)
    if result is None:
        print("Second largest element does not exist in the given list")
    else:
        print("The second largest element from the list:",result)