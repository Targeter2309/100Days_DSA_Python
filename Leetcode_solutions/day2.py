class Solution:
    def smallestEvenMultiple(self, n: int) -> int:
        if n%2==0:
            return n
        else:
            return n*2
sol=Solution()
n=int(input("Enter value for n: "))
print(f"The smallest multiple of both {n} and 2 is",sol.smallestEvenMultiple(n))