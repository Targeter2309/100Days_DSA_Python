class Solution:
    def fizzBuzz(self, n: int) -> list[str]:
        ans=[]
        for j in range(1,n+1):
            if j%3==0 and j%5==0:
                ans.append("FizzBuzz")
            elif j%3==0:
                ans.append("Fizz")
            elif j%5==0:
                ans.append("Buzz")
            else:
                ans.append(str(j))
        return ans

sol=Solution()
n=int(input("Enter a positive integer: "))
print("FizzBuzz array:",sol.fizzBuzz(n))