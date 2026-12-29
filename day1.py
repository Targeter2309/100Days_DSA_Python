def large(nums):
    largest=nums[0]
    for num in nums:
        largest=max(num,largest)
    return largest
numbers=list(map(int,input("Enter numbers: ").split()))
print("Largest number from given inputs:",large(numbers))

